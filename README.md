# Finel video studio

Everything needed to make finance story videos in the Finel AI style: the look, the animation engine, the 3D set kit, the soundtrack kit, the Claude skills, and both finished episodes to learn from.

![Frames from the two finished episodes](docs/reference-frames/sheet.jpg)

## Start

You need [Node](https://nodejs.org) 22 or newer, Python 3.10 or newer and [FFmpeg](https://ffmpeg.org). [Blender](https://www.blender.org) 5.3 is needed only to build new 3D places.

```bash
bash setup.sh
source .venv/bin/activate
npm run render -- episodes/_template
```

`setup.sh` installs the packages and checks your tools. The last command makes a 16-second sample with every kind of shot, in `episodes/_template/out/`.

## Make a new video

**With Claude Code:** open this folder as the project and give it a title, for example *"Make a video: Why your RRSP refund isn't free money."* Claude checks what viewers already watch and ask about it (or, if you just say *"create a new video"*, finds what's current and suggests three researched titles), asks five follow-up questions with suggestions (style, angle, character, takeaway, length), shows you five reference frames of your video, writes the script, asks whether you want an ElevenLabs voice or the free local one (Kokoro), and builds the video once you approve each step.

![The styles to choose from](styles/styles.jpg)

There are two styles: the house style in black and white, and the same style in colour.

For the best research, add a free YouTube key once: [docs/RESEARCH.md](docs/RESEARCH.md). It works without one too.

**By hand:** `npm run new -- ep03 the-slug`, then follow [docs/PIPELINE.md](docs/PIPELINE.md).

## What's here

| Folder | What it holds |
|---|---|
| `docs/` | [The style guide](docs/STYLE_GUIDE.md), [the steps](docs/PIPELINE.md) and frames from the finished videos |
| `.claude/skills/` | The guided flow (`create-video`), script writer, director, and editor with 3D |
| `styles/` | [The styles to choose from](styles/README.md) |
| `brand/` | The channel bible (company facts, audience, rules, episode list) and the [company asset list](brand/ASSETS.md) |
| `engine/` | The shared code: animation, 3D sets, black-and-white bake, character cutter, sound, render |
| `episodes/_template/` | The starting point for new episodes |
| `episodes/ep01-…`, `ep02-…` | The finished episodes: scripts, direction, characters and frozen code |
| `public/` | Logo, font, and each episode's images and voice |

Finished films, sound mixes and raw 3D renders are not stored, because the code rebuilds them.

## Company assets

This repository is for Finel AI. Logos, backgrounds, the outro, website pages and product notes are listed in [brand/ASSETS.md](brand/ASSETS.md).

## Before sharing outside the company

The repository holds the Finel logo, company notes, recorded ElevenLabs voices and AI-generated characters, and it has no licence file. Keep it private until the owner has decided on those.
