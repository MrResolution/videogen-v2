# Styles

![The two styles](styles.jpg)

| # | Style | What it looks like | Best for | State |
|---|---|---|---|---|
| 1 | **House style** | Black-and-white 3D places, paper cut-out people with one accent colour, flat paper facts | Story-led episodes, serious or emotional ones above all | **Ready.** Used in both finished episodes |
| 2 | **House style in colour** | The same cut-outs, paper, motion and sound, with the 3D places in soft, natural colour | Warmer or more everyday stories | **New.** Same engine. Tested on five frames (`house-colour/`), not yet on a full video |

These are the only two. The channel owner removed the earlier experimental styles on 2026-12-28, so don't offer or invent others. Both follow `docs/STYLE_GUIDE.md`.

## Using the house style in colour

Set `"look": "colour"` in the episode's `episode.json`, then run `engine/bake.py` again. That one setting changes the places, sky and desk; `"mono"` changes them back. Everything else in `docs/STYLE_GUIDE.md` still applies, plus:

- **People stay black and white with one accent colour each.** That contrast is the point of the look.
- Keep cyan, coral and yellow for people, numbers and meaning. Don't build walls or furniture in them.
- Paper explainers and memories don't change. In `<Sky>`, choose `time="day"` or `"night"` and leave its colours alone.
