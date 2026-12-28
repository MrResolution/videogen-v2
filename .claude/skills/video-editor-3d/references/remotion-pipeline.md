# The Remotion engine

Import from `../../engine/lib`, `../../engine/props` and `../../engine/SubscribePopup`. An episode's shots are a list: `[start second, "cut" | "wipe" | "fade", Component]`.

## Time

- `useT()` is the episode clock in story seconds. Never use frame numbers.
- `iv(t, a, b, from, to, ease)` moves a value between two times. Eases: `io` (default), `lin`, `out`, `inn`, `back`.
- `twos(t)` gives the 12-steps-a-second paper rhythm. `rand(n)` is repeatable randomness; never use `Math.random()`.

## Places

- `<Cam z x y ox oy>`: the camera. `z` is the push (0.02 to 0.16 over a shot), `ox`/`oy` the point it moves toward.
- `<Depth d src>`: one set layer, by file name without `.png`, from `public/<id>/bw`. Children move with that layer, so put glows, windows and people **inside** it.
- Positions come from `<scene>_points.json`, as fractions of the frame: multiply by `W` and `H`.
- `<Sky>`, `<Haze>`, `<Snow>` go between layers. `<Finish>` (paper grain and vignette) goes last. `Stage`, `Desk` and `Memory` include it already.

## People

`<Pup n x y h at from head arm lean flip seed>`: feet at `(x, y)`, `h` pixels tall. `at` with `from="left"` slides someone in. Give each person a different `seed`, so they don't move together.

## Paper

- `<Stage a b ground tone>`: the background, from second `a` to `b`. `ground` draws the torn floor at that height.
- `<Item x y at off from r s>`: wraps any prop, entering at `at` and leaving at `off`. Use `from="slap"` for numbers.
- `<Strip text size bg c tilt>`: the only way to put words on screen.
- Props in `lib`: `Coin`, `Calendar`, `Tile`, `Envelope`, `Cup`, `Sandwich`, `Bag`, `Stroller`, `HouseIcon`, `Blocks`, `Card`, `Clock`, `Cross`, `Stack`, `Sheets`, `Worker`, `Ball`, `Globe`. In `props`: `Letter`, `Pen`, `BankIcon`, `Jar`, `Bubble`, `Check`, `Marks`. `Logo` is for channel art and thumbnails, not for pitching the company in an episode.
- New props: draw them in `<Svg>` around (0, 0) with the outline style `S` (ink, 7 px, round joins).

## Video clips

`<Clip n from x y scale />` plays `public/<id>/clips/<n>.mp4` full screen in the episode's look, muted, from second `from` of the clip. Put cut-out people and paper on top of it. Clips are paid for, so use one only if it was approved in stage 6.

## Subscribe pop-up

`<SubscribePopup t={useT()} at click bell off name="Finel AI" />`, with the same times given to `s.subscribe(...)` in `mix.py`.

## Problems already solved

| Problem | Fix |
|---|---|
| A glow drifts off its lamp | Put it inside the same `Depth` as the lamp |
| A layer edge shows during a pan | `Depth` covers this. Don't scale layers yourself |
| Sound cue missing | The time was computed, so `foley_from` couldn't see it. Add it by hand |
| Film and sound drift apart | `speed` changed after the last mix. Run `mix.py` again |
