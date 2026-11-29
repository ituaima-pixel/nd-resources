# Forum how-to video

Makes `site/media/forum-how-to.mp4`, its captions `forum-how-to.en.vtt` and poster.

1. Edit the words in `script.json` (`text` is the caption; optional `say` is how the voice should read it, e.g. numbers).
2. Voice: `pip install kokoro-onnx soundfile`, download `kokoro-v1.0.onnx` and `voices-v1.0.bin` from
   https://github.com/thewh1teagle/kokoro-onnx/releases/tag/model-files-v1.0, then
   `python3 voice.py <model_dir> <work_dir>` (British voice `bf_emma`; Kokoro is Apache 2.0, fine for commercial use).
3. Pictures: get Lexend and Atkinson Hyperlegible woff2 files (`npm pack @fontsource/lexend @fontsource/atkinson-hyperlegible`),
   then `node render.cjs <work_dir> <fonts_dir>` (needs Playwright + ffmpeg). Add `--stills 5,20` to check single frames.
4. Copy `forum-how-to.mp4`, `captions.vtt` (as `forum-how-to.en.vtt`) and `poster.png` (as JPEG) into `site/media/`.
   If the wording changes, update the transcript list in the Community page in `site/index.html` too.
