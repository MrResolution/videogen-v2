// Ep02 "The Letter", the full episode. Order: ../render_sets*.sh, ../bake.py, mix_full.py, render_full.mjs. speed.json sets the pace.
import React from "react";
import { AbsoluteFill, Composition, registerRoot, Sequence, staticFile } from "remotion";
import { FPS, H, OUT_FPS, Shot, W } from "./lib";
import { Leak } from "./kit";
import { LEAKS, STORY } from "./story";
import { EXPLAIN } from "./explain";
export const END = 408; // the disclaimer card holds about 20 s
const SHOTS = [...STORY, ...EXPLAIN];
const Episode = () => <AbsoluteFill style={{ background: "#000" }}>
  <style>{`@font-face{font-family:Inter;src:url("${staticFile("inter.woff2")}") format("woff2");font-weight:100 900;}`}</style>
  {SHOTS.map(([a, tr, C], i) => { const from = Math.round(a * FPS), n = SHOTS[i + 1], to = n ? Math.round(n[0] * FPS) + (n[1] === "cut" ? 0 : Math.ceil(0.5 * FPS)) : Math.round(END * FPS); return <Sequence key={i} from={from} durationInFrames={to - from}><Shot a={from / FPS} tr={tr}><C /></Shot></Sequence>; })}
  {LEAKS.map((a) => <Leak key={a} at={a} />)}
</AbsoluteFill>;
registerRoot(() => <Composition id="Ep02Full" component={Episode} width={W} height={H} fps={OUT_FPS} durationInFrames={Math.round(END * FPS)} />);
