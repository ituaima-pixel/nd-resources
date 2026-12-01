# Autistic girls and women video

Makes `site/media/autistic-girls-and-women.mp4`, captions `autistic-girls-and-women.en.vtt` and poster, shown on the
family guide `/families/autistic-girls-and-women/`. Same pipeline as `scripts/forum-video/` (see its README for setup).

1. Words: `script.json` (`text` = caption, `say` = how the voice reads it). `elevenlabs-prompt.txt` is the same script with pauses, as sent to ElevenLabs.
2. Draft timing voice: `python3 voice.py <kokoro_model_dir> <work_dir>` (Kokoro bf_emma).
   Final voice: ElevenLabs "Clara V - Warm, Articulate" (eleven_multilingual_v2), one recording of `elevenlabs-prompt.txt`,
   then `python3 ../forum-video/split_voice.py <clara.mp3> <clips_dir> <work_dir>/timing.json` and `python3 voice.py --clips <clips_dir> <work_dir>`.
3. `node render.cjs <work_dir> <fonts_dir>` (add `--stills 5,20` to check frames).
4. Copy the MP4, `captions.vtt` (as `autistic-girls-and-women.en.vtt`) and `poster.png` (as JPEG) into `site/media/`.
   The transcript on the page is built from `script.json` by `scripts/guides/girls_women.py`; rerun it if the words change.
