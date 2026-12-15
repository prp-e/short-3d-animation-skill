# Short 3D Animation Skill

Turn a photo or an idea into a narrated Blender short with a matching subtitle track.

The default direction is inspired by Zack D Films. Stage an original scene, reveal the mechanism in close-up and follow its physical consequences. Characters, props, lights and cameras share one 3D space. See the [directing notes](references/direction.md) for examples.

Codex adapts the set, controls and animation to each story. The [Blender helpers](scripts/rigging.py) handle mechanical chains, hinge pivots, skin binding and camera moves. Organic characters still need fitted bones, vertex weights and performance animation.

## Install

Clone this repository into the skills directory under your Codex home and start a new session.

From that directory, run the following command.

```text
git clone https://github.com/prp-e/short-3d-animation-skill.git
```

## Try it

> Use $short-3d-animation-skill with my photo to make a 45-second story about an illustrator rediscovering her craft, with a female English narrator and captions.

> Use $short-3d-animation-skill to explain why a lamp casts a shadow in 20 seconds, generating all the references and using a male narrator.

## Setup

The helpers use portable Python paths and argument lists so they can run wherever compatible builds of the dependencies are available.

The production smoke test ran on macOS with a local PLY runner and Blender's Python module, while Windows and Linux remain unverified.

Use a Codex environment with image generation and reference editing enabled for the visual preparation step.

Keep [TripoSR](https://github.com/VAST-AI-Research/TripoSR), [Blender](https://www.blender.org/download/) and [Kokoro ONNX](https://github.com/thewh1teagle/kokoro-onnx) in their own compatible environments to avoid native library conflicts.

Install Python 3.10 or later with Pillow for export, put FFmpeg with libx264 and ffprobe on PATH, and choose a local bold TrueType font.

For local speech, install kokoro-onnx and NumPy in the voice environment and download matching model and voice files from the linked project.

You can skip Kokoro by supplying any TTS engine's full-duration 16-bit PCM WAV with pauses aligned to the same cues.

## Start with a moving scene

The six-second [workshop](examples/workshop.py) builds a furnished set, a two-bone lamp arm, a swivel carrying a real light, a rolling ball and three cameras. It uses procedural geometry and runs without image generation or TripoSR. The [speech timeline](examples/shadow.json) drives the cuts. Build in a fresh Blender process because the script resets the open scene.

Run from the repository root. Replace the example work paths with a new production folder outside the skill. The workshop creates its destination folder. Use a separate frames folder per production.

```text
blender -b --python-exit-code 1 -P examples/workshop.py -- ../workshop/scene.blend
blender -b --python-exit-code 1 -P scripts/review.py -- ../workshop/scene.blend ../workshop/check 42 161
```

With standalone bpy, use these equivalent commands.

```text
python examples/workshop.py ../workshop/scene.blend
python scripts/review.py ../workshop/scene.blend ../workshop/check 42 161
```

Review renders the first and last frames, camera cuts and supplied event frames with up to two neighbors on either side. Choose a new check directory each time. Inspect the ball stopping at frame 42, the cuts at 55 and 109 and the follow-through near frame 161. Check that the shadow travels while the ball stays planted.

To make the narrated preview, use the voice environment, Blender and the export environment in order. The sample uses 720 × 1280 for speed. For a new story use the requested resolution or 1080 × 1920. Generate and time the speech before committing to the camera moves.

```text
python scripts/voice.py examples/shadow.json "<model.onnx>" "<voices.bin>" ../workshop/voice.wav --voice am_michael --speed 1.08
blender -b ../workshop/scene.blend -a
python scripts/finish.py examples/shadow.json ../workshop/frames ../workshop/voice.wav "<bold-font.ttf>" ../workshop/film.mp4
```

Adapt the example for a new production by changing the geometry, subjects, joints, poses and shot timing together. Its contact frames assume the supplied six-second timeline. In a project script import the helpers from the installed skill's scripts directory.

## Optional reconstruction and single-mesh inspection

The included [timeline](examples/story.json) specifies the resolution, frame rate, duration and spoken text for a small test.

Run these examples from the repository root with a new work directory, replacing quoted placeholders with local paths and using the Python executable for each step.

Generate a centered lamp on a transparent background and save it as `work/lamp.png` before reconstruction.

Run the standard TripoSR entry point in its configured Python environment.

```text
python scripts/mesh.py "<TripoSR>/run.py" work/lamp.png work/mesh --python "<TripoSR Python>"
```

For a compatible custom runner that accepts `--out` and `--resolution` and writes a stem-matched PLY, pass its script path with `--ply` and use the printed output path for staging.

Generate the narration in the Kokoro environment with `af_heart` for female English or `am_michael` for male English.

```text
python scripts/voice.py examples/story.json "<model.onnx>" "<voices.bin>" work/voice.wav --voice af_heart
```

If a phrase runs long, change the cue boundaries or speech rate and regenerate the track before rendering.

Start a fresh Blender background process to build a lit scene with a camera move and timeline markers.

```text
blender -b --python-exit-code 1 -P scripts/stage.py -- examples/story.json work/mesh/0/mesh.glb work/scene.blend
```

In an environment with the standalone bpy module, run `python scripts/stage.py` followed by the same three paths after the separator.

The starter creates a camera study of one mesh, so add your set, character rig and story action to the saved scene before the production render.

Render the PNG sequence and encode the finished short with a new output filename.

```text
blender -b work/scene.blend -a
python scripts/finish.py examples/story.json work/frames work/voice.wav "<bold-font.ttf>" work/film.mp4
```

The exporter burns the spoken cues into the video, checks the streams and frame count, decodes the MP4 and writes a matching SRT beside it.

To export the captions without rendering, run `python scripts/story.py examples/story.json work/captions.srt`.

## Tests

Run `python -m unittest discover -s tests` to check cue boundaries, subtitle timing and simulated runner calls in paths containing spaces without downloading any models.

With standalone bpy installed the same command also checks skin deformation, lamp attachment, rolling contact and camera cuts in a fresh process. The Blender tests reset the scene. The workshop was tested with bpy 5.3.1 on macOS.

## Limitations

A single image leaves hidden surfaces uncertain, so inspect side views and rebuild missing geometry before animating wide turns.

The repository includes scripts and sample timelines. Personal reference photos, trained weights and finished client projects stay outside it.
