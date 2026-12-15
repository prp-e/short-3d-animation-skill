---
name: short-3d-animation-skill
description: Create narrated 3D shorts and Zack D Films-style explainers from topics or images. Build Blender environments, rig characters and props, animate physical interactions and camera moves, and deliver synchronized speech and captions.
---

# Short 3D animation

Use an original, fast-paced Zack D Films-inspired visual treatment by default. Follow the user's requested look, duration, format, voice, wording and accessibility needs first. Otherwise use 30 seconds, vertical 1080 × 1920, 30 fps.

Check [tools and commands](README.md) before choosing a render path. Resolve scripts from this skill directory. Work in a fresh production folder outside the installation. Use a new Blender process for scripts that reset the scene.

## Direct the action

Open mid-action on a surprising physical detail. Establish where it happens, push in to reveal the cause, then show its consequence and a reaction. Anchor each cut on a spoken verb or visual reveal. Use a cutaway or scale change when the mechanism is hidden. Keep a familiar landmark or match the direction of motion across the cut.

Write [timed speech](examples/story.json) in seconds. Generate and listen to the voice before final animation, then adjust the cue windows. If given a recording to preserve, align to its actual words and reuse it. Check specialized claims and mark fictional biography as fiction.

For each beat record the frame range, subject, action, camera path, contact or reveal frame and resulting state. Give every visible object a role and motion plan, including what drives it and when it settles. A desk can stay planted while its drawer slides, its papers shift and its shadows change. Keep intentionally fixed objects grounded.

## Build the world

Read [production notes](references/direction.md) for staging, rigging and review. Use [the working Blender example](examples/workshop.py) as a pattern for a project-specific scene. Design a location that belongs to the story. Block out the floor, boundaries, work surfaces and props at coherent scale. Compose foreground, action and background with real depth, parallax, contact shadows and motivated lighting.

Use recognizable proportions, expressive faces, tactile materials, strong silhouettes and a warm/cool light contrast. Keep the action readable with captions hidden. Reserve graphic overlays for information the scene cannot communicate directly. Avoid a sequence of isolated rotating models, full-screen headings or animated image cards.

Inspect supplied images. For stylized variations attach the relevant source to the image editor and preserve identifying details, clothing and anatomy. For new subjects generate an original reference and reuse it for consistent views. Prepare isolated transparent images with margins for reconstructed assets. Model moving parts separately in Blender where exact joints or hidden surfaces matter. Background plates can extend distant scenery.

Run the mesh helper for each subject being reconstructed. Inspect scale, orientation, topology, color and silhouette. The stage helper is a single-mesh inspection tool. Clean geometry, separate fused parts, repair occluded surfaces and limit projection textures to supported views. If image tools are unavailable, record the prompts and continue with modeled geometry where feasible.

## Rig, animate and verify

Use [rigging helpers](scripts/rigging.py) or equivalent Blender controls. Weight deforming characters to anatomical skeletons. Rig rigid components around working joints and constrain moving attachments. Animate pose, eye focus, breathing, follow-through and reactions as appropriate. Show approach, contact, force transfer, release and settling in world space. Animate the mechanisms, supporting props and relevant environmental responses, even in close-ups.

Map cue onsets to frame `1 + round(seconds * fps)`. Use camera markers, deliberate lens changes, tracking and focus shifts to reveal the action. Render [review frames](scripts/review.py) around each cut and contact. Check for drifting feet, hovering props, intersections, missed eyelines, abrupt scale changes and hidden causes. Preview the motion at speed with narration. Fix failures before full rendering.

Render the animated Blender scene through the final frame as numbered PNGs. Pack dependencies and verify that the saved project reopens. Use the finish helper with a full-length PCM WAV and a suitable bold font. Keep sound effects and music under speech. Verify the encoded runtime, final frame, intelligibility, verbatim subtitles and safe framing.

Deliver MP4, SRT and editable scene unless requested otherwise. Disclose missing tools, limited viewing angles, unfinished work and any differences between the project and final composite. Keep private media out of shared repositories.
