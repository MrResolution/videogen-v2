# Style guide: the locked look

Both finished episodes use this look. The engine (`engine/`) already applies it, so build with its components and you get it for free. Frames from the finished videos are in `docs/reference-frames/`: **look at them before you make anything.**

This guide also covers the **house style in colour**, where only the 3D places change: see `styles/README.md`.

**In one sentence:** a black-and-white newsprint collage, where story places are real 3D sets drained of colour, people are paper cut-outs with one accent colour, and facts are flat paper.

## The five kinds of shot

| Shot | Component | Use it for |
|---|---|---|
| **Place** | `Cam` + `Depth` layers, `Snow`, `Sky`, `Finish` | Every story setting. Black-and-white 3D, slow push, one warm light |
| **Desk** | `Desk` + `Letter`, `Pen` | A document from above under one lamp |
| **Paper** | `Stage` + `Item`, `Strip`, icons | How it works, numbers, the moves |
| **Memory** | `Memory` + a time in `LEAKS` | Flashbacks: warm old print, white torn border, light leak in and out |
| **Close** | navy background, the main character, `Bubble`, `SubscribePopup` | The creator's sign-off, the subscribe ask and the disclaimer. No company pitch |

`episodes/_template/story.tsx` has one working example of each.

## Colour

| Name | Value | Meaning |
|---|---|---|
| `CYAN` | `#05BFF6` | The main character, a gain, the good choice |
| `CORAL` | `#E8735A` | Loss, cost, the wrong choice |
| `YEL` | `#F5B82E` | A child, or the object that carries the memory |
| `INK` | `#161616` | Outlines and text |
| `CARD` | `#fbfaf6` | Cut paper |
| `PAPER` | `#e9e2d3` | The explainer background |
| `NAVY` | `#1E2A38` | The close and the pop-up only |

Everything else is black, white and grey. One accent colour per person. Warm light (`#ffd991`) appears only in windows and lamps. One prop per episode may keep its colour if the story turns on it (ep02's tomatoes): `keepColour` in `episode.json`.

## Type

- Inter, weight 800, letter-spacing -0.035em, tabular numbers. Always on a `Strip` of cut paper, tilted 1 to 3 degrees, 72 to 330 px.
- On screen: the title, key amounts, percentages, time spans, the move numbers, the disclaimer. No captions, labels or explanations.

## Motion

- 1920 x 1080, 30 fps. Paper and people move **on twos**: 12 steps a second (`twos()`).
- `Item` arrives in 0.4 s; a number arrives with `from="slap"` in 0.2 s, exactly on the spoken word.
- The camera makes one slow move per shot, with a barely visible handheld drift (built into `Cam`).
- Between shots: `cut` by default, `wipe` (torn paper) between explainer ideas, `fade` for time or mood. Each lasts 0.5 s.

## 3D places

- Miniature sets with bevelled edges and matte materials, built from `engine/blender/setkit.py`. Render in colour, then `engine/bake.py` makes them black and white.
- Split each place into layers by distance (`bg`, `mid`, `fg`, or named ones such as `hall`, `room`, `table`). Depth values: far 0.5 to 0.86, main 1, near 1.3 to 1.9.
- The near layer is out of focus (blur about 4.5), the far one slightly (about 2).

## People

Black-and-white photographic cut-outs with halftone texture and a thick white paper border, one coloured garment each. They stand in the 3D sets and on paper. Their heads turn, one arm may swing, and they breathe. Never faces drawn in code, never 3D people. Prompts that work are in `episodes/ep02-the-letter/characters/image-prompts.md`.

## Video clips

Rare, at most two an episode, 6 seconds each. Only for movement that code can't do well, such as water, smoke or a crowd. They must look like the same miniature world, with the people still paper cut-outs on top.

## Sound

- One warm narrator, always the same: Michael C. Vincent - Confident, Expressive (ElevenLabs v4), mastered to -16 LUFS. Speed-up keeps the pitch.
- Score: felt piano, music box and soft strings, in D major for warmth (`MAJ`) and B minor for worry (`MIN`), light plucks under explaining (`EXP`, `pulse=.75`).
- Every paper object has a soft slap, every wipe a whoosh, every big number a `reveal()`. Music sits about 14 dB under the voice.
- Near-silence before the biggest line.

## Story shape

Paradox hook with real numbers (about 25 s), title, one character's story, how it works, four numbered moves, motif line, a creator's sign-off (no company pitch), subscribe, disclaimer. The subscribe pop-up appears once mid-episode and once at the end. Details are in the `finel-script-writer` skill.
