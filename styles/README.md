# Styles

![The six styles](styles.jpg)

| # | Style | What it looks like | Best for | State |
|---|---|---|---|---|
| 1 | **House style** | Black-and-white 3D places, paper cut-out people with one accent colour, flat paper facts | Story-led episodes | **Ready.** Full engine, template and guide (`docs/STYLE_GUIDE.md`) |
| 2 | **Clean 3D** | Soft-lit colour miniatures, matte forms, navy and cyan | Object metaphors, premium feel | Experimental |
| 3 | **Flat 2D** | Navy or ice background, simple shapes, crisp type, one cyan accent | Short explainers | Experimental |
| 4 | **Paper evidence** | Paper texture, cut-out documents, serif print, highlighter, red circle | Rules, statements, news | Experimental |
| 5 | **Hybrid 2D + 3D** | Pale layout with one 3D hero object and flat graphics | One strong object plus numbers | Experimental |
| 6 | **Data-first** | A full chart drawn from computed data, big numbers | Comparisons, "what if" | Experimental |

**Experimental** means there is one test frame and its code, `styles/experimental/StyleFrames.tsx` (ids `Clean3D`, `Flat2D`, `VoxStyle`, `Hybrid`, `DataFirst`), and nothing more. The test frames contain small labels; a real episode keeps the channel's rule of no support text.

## Using an experimental style

1. Say plainly that this look hasn't carried a full video yet, so it needs sample frames first.
2. Read its frame in `StyleFrames.tsx`. In the new episode, build the five reference frames that the `create-video` skill asks for. Reuse the engine for timing, camera, sound and rendering (`engine/episode.tsx`, `useT`, `iv`, `Cam`, `Depth`). Decide how people appear, because no test frame shows one.
3. Show the five frames and get a yes before building the rest.
4. Write the rules that worked (colours, type, motion, people) in the episode's `direction/look.md`, and follow them for the whole episode.
5. When the episode is finished and the owner likes it, move reusable parts to `engine/` and mark the style ready here.
