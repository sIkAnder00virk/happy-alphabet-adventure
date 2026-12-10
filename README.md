# Happy Alphabet Adventure

A 5-minute, 4K, 30 FPS children's alphabet musical video project.

## Files

- `script/production-script.md` — Complete timed screenplay and audio specification.
- `blender/render_video.py` — Blender project generator and render automation.
- `blender/README.md` — Local Blender and FFmpeg instructions.
- `LICENSE` — MIT license.

## Render

Requirements:

- Blender 4.0 or newer
- FFmpeg
- Optional: recorded 48 kHz stereo vocals and music

```bash
mkdir -p output
blender -b --python blender/render_video.py -- --output output/happy_alphabet_adventure.mp4
```

The script creates the stylized 3D scene and renders a 300-second master sequence.
