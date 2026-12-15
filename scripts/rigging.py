"""Small Blender building blocks. Work in metres and world coordinates."""
import bpy
from mathutils import Vector


def frame(seconds, fps):
    return 1 + round(seconds * fps)


def key(obj, prop, values):
    for number, value in values:
        setattr(obj, prop, value)
        obj.keyframe_insert(data_path=prop, frame=number)


def pivot(name, position, parts):
    """Attach unanimated parts to a hinge, preserving their world transforms."""
    control = bpy.data.objects.new(name, None)
    bpy.context.scene.collection.objects.link(control)
    control.location = position
    bpy.context.view_layer.update()
    for part in parts:
        world = part.matrix_world.copy()
        part.parent = control
        part.matrix_world = world
    return control


def linkage(name, joints, sections):
    """Bind rigid mesh sections to connected bones in their rest pose."""
    if len(joints) != len(sections) + 1 or not sections:
        raise ValueError("Provide one more joint than sections")
    if any((Vector(a) - Vector(b)).length < 1e-6 for a, b in zip(joints, joints[1:])):
        raise ValueError("Separate adjacent joint centers")
    bpy.ops.object.armature_add(enter_editmode=True)
    rig = bpy.context.object
    rig.name = name
    rig.show_in_front = True
    bones = rig.data.edit_bones
    bones.remove(bones[0])
    parent = None
    for i, (start, end) in enumerate(zip(joints, joints[1:])):
        bone = bones.new(f"Link {i + 1}")
        bone.head, bone.tail = start, end
        bone.parent = parent
        bone.use_connect = parent is not None
        parent = bone
    bpy.ops.object.mode_set(mode="OBJECT")
    for bone, parts in zip(rig.pose.bones, sections):
        for part in parts:
            group = part.vertex_groups.new(name=bone.name)
            group.add(range(len(part.data.vertices)), 1.0, "REPLACE")
            part.modifiers.new(name, "ARMATURE").object = rig
    return rig


def follow_tip(obj, rig):
    """Keep the object's origin on the end effector while it rotates independently."""
    constraint = obj.constraints.new("COPY_LOCATION")
    constraint.target = rig
    constraint.subtarget = rig.pose.bones[-1].name
    constraint.head_tail = 1.0
    return constraint


def shot(scene, name, first, last, start, end, focus, lens, aperture=4):
    """Cut on the marker and dolly toward a world-space focus point."""
    bpy.ops.object.camera_add()
    cam = bpy.context.object
    cam.name = name
    cam.data.lens = lens
    cam.data.dof.use_dof = True
    cam.data.dof.aperture_fstop = aperture
    for number, pos in [(first, start), (last, end)]:
        cam.location = pos
        delta = Vector(focus) - cam.location
        cam.rotation_euler = delta.to_track_quat("-Z", "Y").to_euler()
        cam.data.dof.focus_distance = delta.length
        for prop in ("location", "rotation_euler"):
            cam.keyframe_insert(prop, frame=number)
        cam.data.dof.keyframe_insert("focus_distance", frame=number)
    scene.timeline_markers.new(name, frame=first).camera = cam
    if first == scene.frame_start:
        scene.camera = cam
    return cam
