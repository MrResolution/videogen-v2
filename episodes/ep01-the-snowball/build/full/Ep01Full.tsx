// Ep01 "The Snowball", the full episode in the Vox look.
// Render: node render_full.mjs. Needs public/ep01/full/bw (bake.py) and the mix (mix_full.py).
import React from "react";
import { AbsoluteFill, Composition, registerRoot, Sequence, staticFile } from "remotion";
import { FPS, H, OUT_FPS, Shot, W } from "./lib";
import { STORY } from "./story";
import { EXPLAIN } from "./explain";
export const END = 331;
const SHOTS = [...STORY, ...EXPLAIN];
const Episode = () => (
  <AbsoluteFill style={{ background: "#000" }}>
    <style>{`@font-face{font-family:Inter;src:url("${staticFile("inter.woff2")}") format("woff2");font-weight:100 900;}`}</style>
    {SHOTS.map(([a, tr, C], i) => {
      const from = Math.round(a * FPS), n = SHOTS[i + 1], to = n ? Math.round(n[0] * FPS) + (n[1] === "cut" ? 0 : Math.ceil(0.5 * FPS)) : Math.round(END * FPS);
      return <Sequence key={i} from={from} durationInFrames={to - from}><Shot a={from / FPS} tr={tr}><C /></Shot></Sequence>;
    })}
  </AbsoluteFill>
);
registerRoot(() => <Composition id="Ep01Full" component={Episode} width={W} height={H} fps={OUT_FPS} durationInFrames={Math.round(END * FPS)} />);
