# Finel video studio

**If a message is a title, a topic or an idea for a video, even with no other words, load the `create-video` skill first.** Not a script skill, not a general explainer skill. **Research comes first, always:** never offer a title, angle or question from memory. If there's no title, research what's current before suggesting any. Never write a script before its five questions are answered and its five reference frames are approved.

Code-made finance story videos: Remotion for the picture, Blender for 3D sets, Python for the sound.

- **A new video starts with the `create-video` skill:** research (on their title, or on what's current if they have none), title, five follow-up questions with suggestions, five reference frames (always, even if nobody asks), then the script and the build. Don't skip stages.
- **The style** is chosen there and saved in the episode's `brief.md`. The default is the house style: read `docs/STYLE_GUIDE.md` and look at `docs/reference-frames/sheet.jpg` before any visual work. The house style in colour is one setting (`"look": "colour"`). These are the only two styles: don't offer others.
- **The steps and commands** are in `docs/PIPELINE.md`. Run everything from the repository root, with `.venv` active.
- **This repository is for one company, Finel AI.** Videos use only that name, never a legal or parent company name, and only as the channel's name. **Videos end as a creator, not a company:** no pitch, services, website or call to book. Episodes 1 and 2 predate this, so don't copy their endings. Its facts come only from `brand/channel-bible.md`: never invent one. Its logos, backgrounds and outro are listed in `brand/ASSETS.md`: use those, never redraw or generate a logo.
- Skills: `create-video` runs the whole flow, `finel-script-writer` for scripts, `video-director` for shot plans, `video-editor-3d` for building and rendering.
- New episodes start with `npm run new -- epNN slug` and import from `engine/`. Improvements that later episodes can use go in `engine/`.
- `episodes/ep01-*` and `episodes/ep02-*` are finished and frozen. Read them as examples; don't edit or import from them.
- Research keys live in `.env`, which is never committed. Never ask for a key in chat, print it, or read `.env` aloud. Don't fetch Reddit: it blocks automated tools.
- Look at stills before saying a picture works. Run `npm run check` after changing any `.tsx`.
- **You generate the voice in ElevenLabs,** from the annotated narration you wrote: don't send the user to fetch it. Only after a clear yes to that generation, with the script final and the cost shown. One voice, one take: always pass `generations_count: 1`, no variants, no automatic retries. If ElevenLabs isn't connected, ask them to connect it or to bring the audio. The steps are in `finel-script-writer`, under "Generating the audio". **Character sheets come from ElevenLabs too,** under the same rules: a free price first, one yes for a named total, `generations_count: 1`. Steps and the model are in `.claude/skills/create-video/references/character-images.md`. **Images and voice only: never use a video model.** All movement is animated in code.
