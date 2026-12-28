// Example shots, one per building block. Replace them. Every time is a story second, straight off words.json.
import React from "react";
import { AbsoluteFill } from "remotion";
import { Cam, CORAL, CYAN, Depth, Finish, Item, iv, lin, money, NAVY, Sky, Snow, Stage, Strip, useT, W, H } from "../../engine/lib";
import { Bubble, Check, Desk, Letter, Memory, Pen, Pup } from "../../engine/props";
import { SubscribePopup } from "../../engine/SubscribePopup";
import type { ShotRow } from "../../engine/episode";
import street from "../../public/template/bw/street_points.json";

// 1. A story place: black-and-white 3D layers, a slow push, snow, one warm window, a cut-out person
const Place = () => {
  const t = useT(), [x, y, w, h] = street.window, feet = street.stand.person.feet, head = street.stand.person.head, tall = (feet[1] - head[1]) * H;
  return <AbsoluteFill><Cam z={iv(t, 0, 4, 0.02, 0.14, lin)} x={iv(t, 0, 4, -30, 30, lin)}>
    <Sky time="night" /><Snow n={90} seed={2} size={[2, 5]} v={60} wind={12} o={0.5} />
    <Depth d={0.5} src="street_bg" />
    <Depth d={1} src="street_mid"><div style={{ position: "absolute", left: x * W, top: y * H, width: w * W, height: h * H, background: "#ffd991", mixBlendMode: "screen", opacity: 0.75 * iv(t, 1, 1.4), boxShadow: "0 0 70px 30px rgba(255,207,125,.45)" }} />
      <Pup n="nadia_smile" x={feet[0] * W} y={feet[1] * H} h={tall} at={0.6} seed={2} /></Depth>
    <Depth d={1.9} src="street_fg" /><Snow n={46} seed={7} size={[6, 13]} v={130} blur={1.5} wind={-24} o={0.7} />
  </Cam><Finish o={0.4} v={0.3} /></AbsoluteFill>;
};
// 2. The document moment: a desk from above, and the number lands on the word
const Paper = () => { const t = useT(); return <Desk a={4} b={7}><Item x={760} y={560} r={-5} at={4.05} from="drop"><Letter w={620} sign={iv(t, 5, 6.2, 0, 1, lin)} /></Item><div style={{ position: "absolute", left: 1010, top: 860 }}><Pen r={-38} /></div>
  <Item x={1380} y={400} at={5.4} from="slap"><Strip text="$12,000" size={180} bg={CORAL} tilt={3} /></Item></Desk>; };
// 3. A fact on paper: cyan is good, coral is the cost
const Fact = () => { const t = useT(); return <Stage a={7} b={10.5} ground={900}>
  {[1, 2, 3, 4, 5].map((n) => { const h = 90 * n * iv(t, 7.4 + n * 0.12, 7.9 + n * 0.12); return <div key={n} style={{ position: "absolute", left: 420 + n * 130, top: 900 - h, width: 100, height: h, background: n === 5 ? CORAL : CYAN, outline: "6px solid #161616" }} />; })}
  <Item x={960} y={250} at={8.6} from="slap"><Strip text={money(iv(t, 8.6, 9.4, 0, 33000), 100)} size={170} bg={CYAN} /></Item><Item x={1500} y={620} at={9.2}><Check u={iv(t, 9.3, 9.7)} /></Item></Stage>; };
// 4. A memory: warm print, white border, a light leak in and out (see LEAKS)
const Past = () => { const t = useT(); return <Memory><Cam z={iv(t, 10.5, 12.5, 0.1, 0.2, lin)}><Sky /><Depth d={0.5} src="street_bg" /><Depth d={1} src="street_mid" /></Cam></Memory>; };
// 5. The close: a creator's sign-off. The character, a comment question, the subscribe pop-up. No company pitch
const Close = () => { const t = useT(); return <AbsoluteFill style={{ background: NAVY }}><Pup n="nadia_smile" x={720} y={800} h={680} at={12.6} seed={5} /><Item x={1230} y={300} at={13.0}><Bubble w={440} h={200}><div style={{ position: "absolute", transform: "translate(-50%,-50%)", fontFamily: "Inter", fontWeight: 800, fontSize: 104, letterSpacing: "-0.035em" }}>You?</div></Bubble></Item><SubscribePopup t={t} at={12.8} click={14.2} bell={15.0} off={1e6} /></AbsoluteFill>; };

export const SHOTS: ShotRow[] = [[0, "cut", Place], [4, "cut", Paper], [7, "wipe", Fact], [10.5, "cut", Past], [12.5, "fade", Close]];
export const LEAKS = [10.5];
