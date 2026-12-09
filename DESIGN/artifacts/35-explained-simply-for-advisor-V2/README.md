# 35 · Tarun's project, explained simply (V2) — for Mr. Courtemanche, 9 Dec 2026

- `index.html`: the explainer page (also published at https://claude.ai/artifact/Bus1yioDAGYQf8qu9qYocs).
- `narration-parts.json`: the six narration texts for "How to read the picture".
- `make_tarun_voice_audio.py`: renders those texts with Chatterbox TTS from a reference voice clip.
  `python make_tarun_voice_audio.py --ref <reference.wav> --parts narration-parts.json --outdir out`

The six AI-generated audio files in Tarun's voice (`audio/tarun-b-part1..6.mp3`) are **not** in this repo,
because voice recordings stay out of it. They live only in the published artifact.
Opened from this folder, the "Tarun · natural voice" option will report missing audio; "Browser voice" works.
