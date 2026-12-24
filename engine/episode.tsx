// Turns a list of shots into the finished film. Each Episode.tsx calls registerRoot(episodeRoot(...)).
import React from "react";
import { AbsoluteFill, Composition, Sequence, staticFile } from "remotion";
import { configure, EpisodeJson, Rig } from "./config";
import { fps, H, OUT_FPS, Shot, W } from "./lib";
import { Leak } from "./props";
/** [start in story seconds, how it arrives, the shot]. Keep the list in time order. */
export type ShotRow = [number, "cut" | "wipe" | "fade", React.FC];
export const episodeRoot = (episode: EpisodeJson, shots: ShotRow[], { rig, leaks = [] }: { rig?: Rig; leaks?: number[] } = {}) => {
  configure(episode, rig);
  const F = fps(), frames = Math.round(episode.end * F);
  const Film = () => (
    <AbsoluteFill style={{ background: "#000" }}>
      <style>{`@font-face{font-family:Inter;src:url("${staticFile("inter.woff2")}") format("woff2");font-weight:100 900;}`}</style>
      {shots.map(([a, tr, C], i) => {
        const from = Math.round(a * F), n = shots[i + 1], to = n ? Math.round(n[0] * F) + (n[1] === "cut" ? 0 : Math.ceil(0.5 * F)) : frames;
        return <Sequence key={i} from={from} durationInFrames={to - from}><Shot a={from / F} tr={tr}><C /></Shot></Sequence>;
      })}
      {leaks.map((at) => <Leak key={at} at={at} />)}
    </AbsoluteFill>
  );
  return () => <Composition id="Episode" component={Film} width={W} height={H} fps={OUT_FPS} durationInFrames={frames} />;
};
