# From a reference to a performance

## Plan the assets before generating images

List each character, animal, featured prop and prominent furnishing alongside its PNG, TripoSR output, Blender object, control and proof frame. For example, a tabby needs a fitted spine and eyes, a box needs a hinged lid and a meter needs a moving pointer. The camera plan tells you which sides must withstand close inspection. Keep this list in the production workspace.

Generate one high-resolution transparent PNG per distinct subject. Include the whole silhouette and a margin. Use soft even light, a relaxed pose, separated limbs and an angle that shows the important surfaces. Avoid cast shadows on an invisible floor, cropped feet, text and overlapping objects. Give a person, seat and control separate images even when they will touch. Generate an environment design for spatial continuity when helpful. Build its foreground, furniture and contact surfaces in 3D.

Use the original reference as the anchor for new views. Preserve facial proportions, clothing, anatomy, assistive devices, materials and scale. On revisions reuse the approved PNG and corresponding reconstruction unless the design changes. Additional views guide repairs and texturing. Keep one consistent mesh and rig across cuts.

## Reconstruct, fit and preserve

Run [mesh.py](../scripts/mesh.py) in a new destination for each PNG. Keep the GLB or PLY and adjacent JSON together. The sidecar records the image and mesh hashes. For older pairs without a sidecar, check the original inference log and inspect the match. Do not treat a filename as proof of origin.

Import [reconstruction.py](../scripts/reconstruction.py) from a project script with the skill's scripts directory on the Python path. Call `import_subject(label, png, mesh)` for each pair in the same scene. It checks an available sidecar, preserves materials or maps vertex colors, packs the reference and returns the imported mesh objects. It keeps existing objects in the scene. The helper does not fit, project textures or choose a rig automatically.

- Inspect front, profile and silhouette with the reference beside the model. Correct axes, uniform scale, ground plane and pivot. Remove disconnected debris. Keep an original copy outside the render collection before editing.
- When color lacks detail, fit UVs to the subject's opaque bounds, preserve aspect ratio and use the packed PNG on the supported surface. Check nose, eyes, fabric edges and hardware at the extremes of motion. Use vertex colors or repaired materials on back-facing areas. Keep texture coordinates attached to the deforming surface.
- Split joined parts at real seams. Retain the reconstructed shell and model its hidden lining, hinge or articulated inserts. Remove baked moving details from the texture mapping before attaching their moving counterparts. A dial should show only one pointer.
- Parent rigid parts to their actual pivots. For a character, bind the reconstructed mesh itself, weight soft transitions and animate controls on that rig. Inspect the evaluated mesh in rest, contact and recovery poses. If a blink stretches the muzzle, limit the affected vertices or fit separate eyelid surfaces to the skull.
- Resolve missing surfaces with a revised isolation, another inference or a localized rebuild. If a subject cannot be reconstructed, state which stage failed. Continue independent work. Get the user's agreement before delivering a substitute for a featured reconstruction.

## Check the saved production

Pack dependencies, save, reopen in a fresh process and call `check_sources(bpy.context.scene, {"Cat", "Box", "Meter"})` with the actual subject labels. This verifies packed image bytes and object presence. It cannot confirm visible use, correct weights or good animation.

Check a rendered frame for each featured asset against the asset list. Confirm the final camera sees the reconstructed geometry, including the moving part. Compare evaluated vertices in local space for skin deformation, and check world-space contact for planted feet, switches and hinges. Compare nearby frames before and after the event. For custom rendering, sample evaluated geometry every animated frame and compare its materials and timing with the editable scene.
