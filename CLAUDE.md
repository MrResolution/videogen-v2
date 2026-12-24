# Finel video studio

Code-made finance story videos: Remotion for the picture, Blender for 3D sets, Python for the sound.

- **The look is locked.** Read `docs/STYLE_GUIDE.md` and look at `docs/reference-frames/sheet.jpg` before any visual work. Don't propose other styles unless asked.
- **The steps and commands** are in `docs/PIPELINE.md`. Run everything from the repository root, with `.venv` active.
- **Company facts** come only from `brand/channel-bible.md`. Never invent one.
- Skills: `finel-script-writer` for scripts, `video-director` for shot plans, `video-editor-3d` for building and rendering.
- New episodes start with `npm run new -- epNN slug` and import from `engine/`. Improvements that later episodes can use go in `engine/`.
- `episodes/ep01-*` and `episodes/ep02-*` are finished and frozen. Read them as examples; don't edit or import from them.
- Look at stills before saying a picture works. Run `npm run check` after changing any `.tsx`.
- Voice and image generation cost the user money: give an estimate and wait for a yes.
