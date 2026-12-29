# Making an episode

In Claude Code, the `create-video` skill walks you through all of this, starting with a look at what viewers ask, five questions and five reference frames. These are the steps behind it.

Run everything from the repository root. `ep03 the-slug` stands for your episode.

| # | Step | How | You get |
|---|---|---|---|
| 1 | Start | `npm run new -- ep03 the-slug` | `episodes/ep03-the-slug/`, `public/ep03/` |
| 2 | Research and script | `finel-script-writer` skill. Research: [RESEARCH.md](RESEARCH.md) | `research.md`, `script.md`, `narration-annotated.txt` |
| 3 | Voice | `python3 engine/voice.py check episodes/ep03-the-slug`, then choose. **ElevenLabs:** after your yes to the cost, Claude generates one take and saves it with `engine/voice.py save`. **Kokoro, free and local:** `python3 engine/kokoro_voice.py make episodes/ep03-the-slug`. **Your own recording:** save it as `public/ep03/audio/vo.mp3` | the voice |
| 4 | Word timings | `python3 engine/transcribe.py episodes/ep03-the-slug` | `public/ep03/audio/words.json` |
| 5 | Direction | `video-director` skill, with `docs/STYLE_GUIDE.md` as the look bible | `direction/` |
| 6 | People | After your yes to the cost, Claude makes the character sheets in ElevenLabs and saves them with `engine/save_image.py` (or you put your own in `characters/`), fill in `puppets.json`, then `python3 engine/cut_puppets.py episodes/ep03-the-slug` | `public/ep03/puppets/` |
| 7 | Places | Write `sets.py`, preview with `SAMPLES=8 PCT=35 engine/render_sets.sh episodes/ep03-the-slug street`, then run it without those settings | `public/ep03/raw/` |
| 8 | Black and white | `python3 engine/bake.py episodes/ep03-the-slug` | `public/ep03/bw/` |
| 9 | Shots | Write `story.tsx`. Set `end` and `speed` in `episode.json` | the film |
| 10 | Check frames | `npm run stills -- episodes/ep03-the-slug /tmp/stills 3 12.5 40`, then `python3 engine/contact_sheet.py /tmp/stills /tmp/sheet` | frames to look at |
| 11 | Sound | Write `mix.py`, then `python3 episodes/ep03-the-slug/mix.py` | `public/ep03/audio/mix.wav` |
| 12 | Render | `npm run render -- episodes/ep03-the-slug` | `episodes/ep03-the-slug/out/ep03-the-slug.mp4` |

Live preview: `npm run studio -- episodes/ep03-the-slug/Episode.tsx`. Type check: `npm run check`.

## Things to know

- **The local voice.** `python3 engine/kokoro_voice.py setup` installs Kokoro once, about 1 GB in `~/.cache/kokoro`. It runs on the processor. `--voice blend`, `--voice deeper` or `--voice female` changes the voice, `--out file.mp3` writes a copy to compare or a free draft to hear before paying for ElevenLabs, and `pronounce.json` in the episode's folder fixes names. It never replaces a paid take.
- **Story seconds.** Every time in `story.tsx` and `mix.py` is a second in the original voice take, read off `words.json`. `speed` in `episode.json` then speeds up picture and sound together, so cues never need editing. After changing `speed` or a cue, run `mix.py` again before rendering.
- **words.json is a reference.** No code reads it. Whisper splits numbers ("$24", ",000") and misspells names, so trust its times, not its text.
- **Automatic sounds.** `foley_from("story.tsx")` only sees times written as plain numbers, such as `at={5.4}`. Computed times need their own line in `mix.py`.
- **One segment again.** `npm run render -- episodes/ep03-the-slug 2` redoes segment 2 and joins the film.
- **Options.** `CONCURRENCY=4` for a lighter render, `THREADS=6` and `BLENDER=/path/to/blender` for the sets.

## Re-rendering the finished episodes

They keep their own frozen copy of the code, so later engine changes can't alter them. The baked sets, people and voices are included; the big sound files are rebuilt first.

```bash
python3 episodes/ep02-the-letter/build/full/mix_full.py
node episodes/ep02-the-letter/build/full/render_full.mjs
```

The same two files exist under `episodes/ep01-the-snowball/build/full/`. The film lands in `build/out/`. To rebuild the 3D sets as well, run each episode's `render_sets*.sh <log folder>` and `bake.py`; ep01's `bake.py` must be run from its own folder. ep02's `nadia_smile` was edited by hand from `nadia_pencil`, so it has no script.
