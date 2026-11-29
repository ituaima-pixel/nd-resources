# Find a clinician video (home page)

Makes `site/media/find-a-clinician.mp4`, captions `find-a-clinician.en.vtt` and poster. Same pipeline as `scripts/forum-video/` (see its README for setup).

1. Words: `script.json` (`text` = caption, `say` = how the voice reads it).
2. Draft voice: `python3 voice.py <kokoro_model_dir> <work_dir>` (Kokoro bf_emma).
   Final voice: Elina generates ElevenLabs "Adela" from `website/directory-video/voiceover-script-elevenlabs.txt` (project files),
   then `python3 ../forum-video/split_voice.py <adela.mp3> <clips_dir> <work_dir>/timing.json` and `python3 voice.py --clips <clips_dir> <work_dir>`.
3. `node render.cjs <work_dir> <fonts_dir>` (add `--stills 5,20` to check frames).
4. Copy `find-a-clinician.mp4`, `captions.vtt` (as `find-a-clinician.en.vtt`) and `poster.png` (as JPEG) into `site/media/`.
   If wording changes, update `dirVidLines` (transcript) in the home page code in `site/index.html`.
