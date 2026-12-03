# Training course module videos

One short narrated, subtitled animation per lesson ("module"). Pilot: Autism assessment in practice.

1. Words and scenes: `courses/video/<course>.json`. Each module has scenes (`title`, `big`, `points`, `compare`, `steps`,
   `case`, `grid`, `outro`); each scene has `lines` (`text` = subtitle, `say` = how the voice reads it, e.g. "C G one-two-eight").
2. Voice text: `node scripts/course-video/prompts.cjs <course> <out_dir>` writes one ElevenLabs text per module
   (0.9 s pauses between lines, 1.5 s between scenes). Voice: ElevenLabs "Clara V - Warm & Articulate"
   (0ggs85h7hrWz8ExXnsBc), eleven_multilingual_v2. Never the "Emma" voices.
3. Timing and subtitles: `python3 scripts/course-video/timing.py <course> <module> <voice.mp3> <work_dir>`
   finds each line in the recording from the pauses and writes `timing.json` and `captions.vtt`. Copy the mp3 to `<work_dir>/voice.mp3`.
4. Video: `NODE_PATH=$(npm root -g) node scripts/course-video/render.cjs <course> <module> <work_dir>` (add `--stills 5,30` to check frames).
   About 3 to 4 frames a second per module; run the modules side by side.
5. Copy `<course>-module-<n>.mp4`, `captions.vtt` and `poster.jpg` to `courses/media/<course>/module-<n>.mp4|.vtt|.jpg`.
6. Quick questions, flip cards and sorting tasks: `courses/interactive/<course>.cjs` (one entry per lesson).
   `scripts/courses/build.cjs` adds them and the transcript to the private lessons, copies the videos next to the
   private lessons (learn.php serves them only to learners) and copies lesson 1's video to `site/media/training/` for the free preview.
