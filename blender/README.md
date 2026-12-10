# Happy Alphabet Adventure — Blender Instructions

## Render

```bash
mkdir -p output
blender -b --python blender/render_video.py -- --output output/happy_alphabet_adventure.mp4
```

The script uses Blender Eevee, 3840×2160 resolution, 30 FPS, and a 300-second timeline.

## Add final audio

Place final 48 kHz stereo files in:

- `audio/music.wav`
- `audio/voiceover.wav`
- `audio/sfx.wav`

For FFmpeg mixing:

```bash
ffmpeg -i output/happy_alphabet_adventure.mp4 -i audio/music.wav -i audio/voiceover.wav -i audio/sfx.wav \
  -filter_complex "[1:a]volume=0.30[a1];[2:a]volume=1.0[a2];[3:a]volume=0.50[a3];[a1][a2][a3]amix=inputs=3:normalize=0,acompressor,loudnorm=I=-14:TP=-1:LRA=11[a]" \
  -map 0:v -map "[a]" -c:v copy -c:a aac -b:a 320k -ar 48000 -movflags +faststart \
  output/happy_alphabet_adventure_mixed.mp4
```
