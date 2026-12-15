---
name: short-3d-animation-skill
description: Create short narrated 3D animations from a topic or supplied images using image editing or generation, TripoSR, Blender, speech synthesis and synchronized captions.
---

# Short 3D Animation Skill

Use the requested format or default to a 30-second vertical short at 1080 × 1920 and 30 fps.

Check the available image tools and local executables against the [setup and command guide](README.md) before choosing a render path.

Resolve helper paths from this skill directory and put each production in a fresh workspace outside the installation.

## Story and timing

Open with a visible question or surprising detail, follow the cause through close shots and finish on a consequence the viewer can see.

Keep user-specified facts, accessibility details, voice and wording intact, and identify invented biographical details as fiction.

Copy [the sample timeline](examples/story.json) and write each cue as a start time, end time and exact spoken phrase in seconds.

Generate the requested voice with the speech helper or another available TTS engine, listen for mispronunciations and adjust cue lengths before animating.

When given a recording to preserve, align cues to its actual words and reuse the original track.

## Reference preparation

When images are supplied, inspect each relevant image and use an image editing tool with that image attached to produce a stylized copy while preserving identity, anatomy, clothing and recognizable details.

When no image is supplied, generate an original character or object from the story and reuse that first image as the reference for later views.

For a light Zack D Films aesthetic, use realistic proportions, expressive brows, clear silhouettes, tactile surfaces, contrasting rim light and tight camera moves that reveal how the action works.

Generate isolated transparent PNGs with a margin around each character, prop and prominent piece of furniture, plus clean background plates without the foreground subjects.

If an image tool is unavailable, prepare the exact prompts, continue independent work and identify the missing capability before claiming any image was produced.

## Reconstruction and animation

Run the mesh helper once per isolated subject and check orientation, scale, silhouette, missing surfaces and vertex colors in Blender.

Clean loose geometry, remodel fused joints and project the approved reference onto the fitted front surface where vertex colors lose facial or fabric detail.

Keep the camera inside the reconstructed view range until you have modeled and textured the hidden surfaces.

Use the stage helper in a new process for initial framing, then import the remaining meshes and build the actual action in a project-specific Blender script.

For people, weight the spine, neck, head and relevant limbs to an armature, then add eyelid shapes, breathing, eye focus and delayed hair motion appropriate to the shot.

Key the approach, contact, weight transfer and release against the prop in world space so the body and object meet on the intended frame.

Map each cue onset to frame `1 + round(seconds * fps)` and cut between an establishing view, a detail of the action and a reaction as the story requires.

Render small previews at each cut and contact point, inspect several neighboring frames for clipping or sliding and correct defects before the full render.

## Delivery

Pack textures into the Blender file and render numbered PNGs from frame one through the exact final frame.

Keep any music below the voice and use the finish helper with a full-length PCM WAV and a font that covers the spoken language.

Check the encoded film for intelligible speech, verbatim subtitles, visible contact, readable framing and a complete ending before delivering the MP4, SRT and editable scene.

Describe any missing tools, unfinished stages or view-dependent assets accurately and keep private media out of shared repositories.
