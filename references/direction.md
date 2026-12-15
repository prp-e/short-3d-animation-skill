# Directing a short 3D explainer

## Translate a fact into action

Start from an observable puzzle. In the [workshop example](../examples/workshop.py) a ball rolls to a stop. Its shadow keeps moving. The camera moves from the room to the articulated light and back to the stationary ball. The resting ball gives the eye a reference for the shadow's travel.

For a cat-in-a-box thought experiment, build a period study with a bench, books, a latched box and a detector. Let the cat track the lid, shift weight onto its paws and flick an ear as the latch clicks. Follow the signal from the detector into the imagined alternatives. Return to the same bench and frame the observer's reaction. Present the alternatives as a visualization of the model. Do not imply that consciousness causes a quantum outcome or that a real cat was used.

Use public references when helpful for mechanics, material detail, lighting or shot rhythm. Keep designs, blocking and narration original. Check asset licenses before reuse and retain source links and required credits. Avoid copying a creator's footage, branding or voice.

## Make the set hold up during a move

- Work in metres. Decide where the floor and contact surfaces are before posing subjects. Build the camera-facing returns on walls, thickness on lids and visible interiors. Dress the room with objects that explain who uses it.
- Let a near edge pass the lens during a dolly. Give the main action value and color separation from the distant set. Use bevels, variations in roughness and modest wear where hands touch. Match reflections and shadows to windows and practical lights.
- Frame faces and contact points clear of subtitles. Start with a moderate wide lens for geography, move closer for action, then isolate the mechanism with a longer lens. Adjust for sensor fit and vertical cropping. Focus on the contact plane, then shift to the reaction. Watch the entire move for clipping.
- For an internal view, cut or animate a section of the actual mesh. Shade its exposed surfaces. Track one moving part through the transition so the viewer can follow it back outside.

## Put controls where motion originates

Import [rigging.py](../scripts/rigging.py) in a project-specific Blender script. The [example](../examples/workshop.py) shows the import path and control setup.

- Use `pivot` on unanimated parts to place a hinge at the axle. Use `linkage` for rigid chains with one section per pair of joints. Apply scale and align meshes in the rest pose first. Use `follow_tip` to attach a separately rotating tool or light. Parent small details, cables and highlights to the correct moving part.
- For bodies, fit a species-appropriate skeleton and use painted or computed weights. `bind_skin(mesh, rig, influences)` accepts one mapping per vertex, such as `{"Upper arm": 0.7, "Forearm": 0.3}`. It normalizes supplied weights on an unbound mesh. Inspect bending shoulders, jaw, wrists, paws and spine at extreme poses. Repair collapsed volume and stray weights. Test eye targets and eyelid shapes before facial close-ups.
- Plant feet with IK during support. Shift the pelvis before a reach. Match hand and prop transforms on the grip frame, animate constraint influence while preserving the world transform, then release with matching velocity. Delay flexible parts and let heavy items settle. For wheels and balls, check distance traveled against radius times angle in radians.
- Drive secondary changes from the same event. A switch moves under the finger, a bulb brightens, the cast shadow changes and the eyes react. Tie sound to contact. Keep stillness where it provides a reference.

## Inspect the result

Check the action with sound and text off first. Can you tell what moved, what caused it and what changed? Scrub the frames either side of every cut, impact, grip and release. Confirm camera continuity, stable scale, clean silhouettes and credible contact. Compare the saved scene with the final composite at those frames. Review the export at phone size with audio on.
