// Demo of the subscribe pop-up over an ep02 place.
import React from "react";
import { AbsoluteFill, Audio, Composition, Img, registerRoot, staticFile, useCurrentFrame } from "remotion";
import { Cam, Depth, Finish, H, W } from "../../ep01-the-snowball/build/full/lib";
import { SubscribePopup } from "../../../shared/SubscribePopup";
const S = { position: "absolute", left: 0, top: 0, width: W, height: H } as const;
const Demo = () => { const t = useCurrentFrame() / 30; return <AbsoluteFill><style>{`@font-face{font-family:Inter;src:url("${staticFile("inter.woff2")}") format("woff2");font-weight:100 900;}`}</style>
  <Cam z={0.02 + t * 0.008}>{["hall", "room"].map((k, i) => <Depth key={k} d={0.86 + i * 0.14}><Img src={staticFile(`ep02/bw/door_${k}.png`)} style={S} /></Depth>)}</Cam><Finish />
  <SubscribePopup t={t} at={0.4} click={2.5} bell={3.9} off={6.2} /><Audio src={staticFile("shared/subscribe.wav")} /></AbsoluteFill>; };
registerRoot(() => <Composition id="PopupDemo" component={Demo} width={W} height={H} fps={30} durationInFrames={222} />);
