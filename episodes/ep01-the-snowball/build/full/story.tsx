// Shots 1-14: the hook and the story (0:00-2:08). Times are episode seconds from words.json.
import React from "react";
import { AbsoluteFill } from "remotion";
import dusk from "../../../../public/ep01/full/street_dusk_points.json";
import morning from "../../../../public/ep01/full/street_morning_points.json";
import living from "../../../../public/ep01/full/living_points.json";
import office from "../../../../public/ep01/full/office_points.json";
import hill from "../../../../public/ep01/full/hill_points.json";
import yard from "../../../../public/ep01/full/backyard_points.json";
import { back, Bag, Ball, Blocks, Calendar, Cam, CARD, Clock, Coin, CORAL, Cross, Cup, CYAN, Depth, DEV, Envelope, Finish, Globe, H, Haze, HouseIcon, INK, inn, Item, iv, lin, MAYA, money, out, Pup, rand, Sandwich, Sheets, Sky, Snow, Stack, Stage, Strip, Stroller, Svg, Tile, useT, W, Worker } from "./lib";

// ------------------------------------------------------------ 1-2 the street at dusk
const flick = (t: number, on: number) => (t < on ? 0 : t < on + 0.07 ? 0.7 : t < on + 0.13 ? 0.1 : t < on + 0.2 ? 0.9 : t < on + 0.27 ? 0.35 : 1);
const Glow = ({ x, y, r, o }: { x: number; y: number; r: number; o: number }) => <div style={{ position: "absolute", left: x - r, top: y - r, width: 2 * r, height: 2 * r, borderRadius: "50%", background: "radial-gradient(closest-side, rgba(255,255,250,1) 0%, rgba(255,252,240,.62) 9%, rgba(255,250,235,.2) 38%, rgba(255,250,235,0) 100%)", opacity: o, mixBlendMode: "screen" }} />;
const Smoke = ({ p }: { p: number[][] }) => { const t = useT(); return <>{p.flatMap((c, j) => Array.from({ length: 7 }, (_, i) => { const u = (t * 0.16 + i / 7 + j * 0.07) % 1; return <div key={`${j}${i}`} style={{ position: "absolute", left: c[0] * W + u * 90 + Math.sin(u * 7 + i) * 9 - 26, top: c[1] * H - 24 - u * 190, width: 52, height: 52, borderRadius: "50%", background: "radial-gradient(closest-side, rgba(238,238,238,.5), rgba(238,238,238,0))", transform: `scale(${0.4 + u * 2.2})`, opacity: Math.sin(u * Math.PI) * 0.75 }} />; }))}</>; };
const Dusk = ({ x = 0, y = 0, z, lamps, oy = 0.55, children }: { x?: number; y?: number; z: number; lamps: number[]; oy?: number; children?: React.ReactNode }) => {
  const t = useT();
  return (
    <Cam x={x} y={y} z={z} oy={oy}>
      <Sky a="#14161b" b="#9ea2a9" />
      <Depth d={0.25} src="street_dusk_bg" /><Haze y={62} o={0.3} />
      <Snow n={130} seed={11} size={[1.8, 3]} v={42} o={0.55} wind={-9} />
      <Depth d={1} src="street_dusk_mid">
        <Smoke p={dusk.chimneys} />
        <Glow x={dusk.street_lamp[0] * W} y={dusk.street_lamp[1] * H} r={210} o={0.75 + 0.05 * Math.sin(t * 3)} />
        {dusk.lamps.map((l, i) => <React.Fragment key={i}><Glow x={l.lamp[0] * W} y={l.lamp[1] * H} r={150} o={lamps[i]} /><div style={{ position: "absolute", left: l.pool[0] * W - 210, top: l.pool[1] * H - 46, width: 420, height: 96, borderRadius: "50%", background: "radial-gradient(closest-side, rgba(255,252,244,.55), rgba(255,252,244,0))", opacity: lamps[i], mixBlendMode: "screen" }} /></React.Fragment>)}
      </Depth>
      <Snow n={80} seed={37} size={[3, 5]} v={74} o={0.75} wind={-16} />
      <Depth d={2.3} src="street_dusk_fg" />
      <Snow n={22} seed={83} size={[9, 17]} v={165} blur={3} o={0.6} wind={-34} />
      <Finish />
      <Depth d={1}>{children}</Depth>
    </Cam>
  );
};
const S1 = () => { const t = useT(); return <><Dusk x={iv(t, 0, 7.6, -34, 0)} y={iv(t, 0, 7.6, 10, 0)} z={iv(t, 0, 7.6, 0.03, 0.15)} lamps={[flick(t, 1.6), flick(t, 3.0)]} /><AbsoluteFill style={{ background: "#000", opacity: iv(t, 0, 0.9, 1, 0) }} /></>; };
const S2 = () => {
  const t = useT(), k = iv(t, 16.6, 18.25), less = iv(t, 16.5, 16.7) - iv(t, 16.95, 17.2), won = t > 18.2, w = iv(t, 18.15, 18.5, 0, 1, back);
  return (
    <Dusk z={iv(t, 7, 19.2, 0.15, 0.27)} y={iv(t, 7, 19.2, 0, -26)} lamps={[1, 1]}>
      <Item x={dusk.roof_left[0] * W - 40} y={236} at={8.12} from="drop"><div style={{ transform: `scale(${1 + 0.14 * less + 0.34 * w})` }}><Strip text={money(24000 + 285000 * k, 1000)} bg={won ? CYAN : CARD} tilt={-2} /></div></Item>
      <Item x={dusk.roof_right[0] * W + 40} y={246} at={12.3} from="drop"><div style={{ transform: `scale(${1 - 0.16 * w})` }}><Strip text={money(79000 + 206000 * k, 1000)} tilt={1.6} bg={won ? "#cfc9bb" : CARD} /></div></Item>
    </Dusk>
  );
};
// ------------------------------------------------------------ 3 no luck, no trick
const S3 = () => {
  const t = useT();
  return (
    <Stage tone="paper" a={19} b={24}>
      <Item x={560} y={540} s={1.35} at={19.18} off={21.62} from="slap" r={-3}><Svg w={460}><rect x={-200} y={-200} width={400} height={400} fill={INK} /><path d="M-160 140 L-70 90 L-20 120 L60 -20 L110 10 L160 -140" fill="none" stroke={CARD} strokeWidth={20} strokeLinejoin="round" /><path d="M172 -170 L108 -128 L164 -90 Z" fill={CARD} /></Svg><Cross at={19.86} w={400} /></Item>
      <Item x={1360} y={540} s={1.35} at={20.5} off={21.62} from="slap" r={4}><Svg w={460}><rect x={-200} y={-200} width={400} height={400} fill="#a9a294" /><ellipse cy={70} rx={160} ry={34} fill={INK} /><path d="M-100 66 L-112 -110 L112 -110 L100 66 Z" fill={INK} /><rect x={-104} y={10} width={208} height={34} fill={CARD} />{[0, 1, 2, 3].map((i) => <path key={i} d="M0 -14 L5 -5 L14 0 L5 5 L0 14 L-5 5 L-14 0 L-5 -5 Z" fill={CARD} transform={`translate(${-120 + i * 80} ${-150 - (i % 2) * 22}) scale(${1.2 + 0.5 * Math.sin(t * 8 + i)})`} />)}</Svg><Cross at={21.08} w={400} /></Item>
      <Item x={960} y={620} at={21.66} idle={0}><Svg w={900} shadow={false}><circle r={400} fill={CYAN} /></Svg></Item>
      <Pup n="maya_22" x={960} y={1130} h={1010} at={21.72} from="up" head={iv(t, 22.7, 23.1, 0, -4)} seed={2} />
      <Item x={1450} y={430} at={22.84} from="slap"><Strip text="32" size={230} tilt={4} /></Item>
    </Stage>
  );
};
// ------------------------------------------------------------ 4 the title
const S4 = () => {
  const t = useT(), u = iv(t, 24.0, 30.3, 0, 1, (x) => x * x * 0.55 + x * 0.45), A = hill.ball_start, B = hill.ball_end, C = [0.72, 0.6];
  const P = (q: number) => [0, 1].map((i) => (1 - q) ** 2 * A[i] + 2 * (1 - q) * q * C[i] + q * q * B[i]);
  const p = P(u), rad = (q: number) => 9 + 96 * q ** 1.5, blow = iv(t, 30.2, 31.25, 0, 1, inn);
  const pts = Array.from({ length: 46 }, (_, i) => { const q = (u * i) / 45; return [...P(q), rad(q)]; });
  return (
    <Cam x={iv(t, 23.6, 31, -40, 20)} z={iv(t, 23.6, 31, 0.02, 0.14)} oy={0.62}>
      <Sky a="#14161b" b="#a6aab0" /><Depth d={0.2} src="hill_bg" /><Haze y={50} />
      <Snow n={120} seed={5} size={[1.8, 3]} v={40} o={0.5} wind={-12} />
      <Depth d={1} src="hill_mid">
        <svg width={W} height={H} style={{ position: "absolute", opacity: 0.4 }}>{pts.slice(1).map((c, i) => <line key={i} x1={pts[i][0] * W} y1={pts[i][1] * H + pts[i][2] * 0.8} x2={c[0] * W} y2={c[1] * H + c[2] * 0.8} stroke="#5c6068" strokeWidth={c[2] * 1.1} strokeLinecap="round" />)}</svg>
        {Array.from({ length: 16 }, (_, i) => { const v = (t * 2.3 + i / 16) % 1, r = rad(u); return <div key={i} style={{ position: "absolute", left: p[0] * W + (rand(i) - 0.2) * r * 2.4 * v + r * 0.4, top: p[1] * H + r * 0.7 - Math.sin(v * 3.1) * r * (0.4 + rand(i * 3)), width: r * 0.16, height: r * 0.16, borderRadius: "50%", background: "#fff", opacity: (1 - v) * (t < 30.3 ? 0.9 : 0) }} />; })}
      </Depth>
      <Depth d={2.2} src="hill_fg" />
      <Finish />
      <Item x={W / 2} y={250} at={24.22} off={29.9} from="slap" idle={0.5}><Strip text="THE SNOWBALL" size={138} bg={INK} c={CARD} tilt={-1.6} /></Item>
      <Depth d={1}><Ball x={p[0] * W + (W / 2 - p[0] * W) * blow} y={p[1] * H + (H / 2 - p[1] * H) * blow} r={rad(u) + 1500 * blow} turn={-(3 + u * 7)} shadow={blow < 0.05} /></Depth>
      <Snow n={18} seed={97} size={[9, 16]} v={150} blur={3} o={0.55} wind={-30} />
      <AbsoluteFill style={{ background: "#f4f5f6", opacity: iv(t, 30.75, 31.15) }} />
    </Cam>
  );
};
// ------------------------------------------------------------ 5 the backyard (shared with 27)
export const Yard = ({ x = 0, y = 0, z, sm, memory, children, front }: { x?: number; y?: number; z: number; sm: number[]; memory?: boolean; children: React.ReactNode; front?: React.ReactNode }) => {
  const t = useT();
  return (
    <Cam x={x} y={y} z={z} ox={0.52} oy={0.62}>
      <Sky a="#7c8088" b="#dcdcda" /><Depth d={0.2} src="backyard_bg" /><Haze y={52} o={0.35} />
      <Depth d={0.8} src="backyard_mid"><Glow x={yard.window[0] * W} y={yard.window[1] * H} r={260} o={0.3} /></Depth>
      <Snow n={70} seed={23} size={[2, 4]} v={36} o={0.7} wind={7} />
      {["sm1", "sm2", "sm3"].map((l, i) => t >= sm[i] ? <AbsoluteFill key={l} style={{ transform: `translateY(${iv(t, sm[i], sm[i] + 0.4, -240, 0, back)}px)`, opacity: Math.min(1, (t - sm[i]) * 9 + 0.05) }}><Depth d={1} src={`backyard_${l}`} /></AbsoluteFill> : null)}
      <Finish />{memory ? <AbsoluteFill style={{ background: "#c39a62", mixBlendMode: "soft-light", opacity: 0.42 }} /> : null}
      <Depth d={1.25}>{children}</Depth>
      <Depth d={2.4} src="backyard_fg" />{front}
      <Snow n={26} seed={61} size={[6, 12]} v={95} blur={2} o={0.55} wind={16} />
    </Cam>
  );
};
const S5 = () => {
  const t = useT(), push = iv(t, 37.9, 40.2), wind = iv(t, 34.6, 35.1) - iv(t, 35.2, 35.36, 0, 1, out), fly = iv(t, 35.28, 36.0, 0, 1, lin);
  const roll = iv(t, 32.4, 40.2, 0, 1, lin);
  return (
    <>
      <Yard memory z={iv(t, 31, 40.3, 0.0, 0.1) + 0.2 * push} x={iv(t, 31, 40.3, -30, 20) - 60 * push} y={30 * push} sm={[36.35, 36.8, 37.25]}
        front={fly > 0 && fly < 1 ? <Ball x={960 + 1100 * fly} y={560 - 330 * Math.sin(fly * 2.4) + 240 * fly} r={22 + 60 * fly} turn={fly * 2} shadow={false} /> : null}>
        <Pup n="grandma" x={1420} y={965} h={580} at={34.18} seed={3} arm={-7 * push + 5 * Math.sin(t * 2.6) * (t > 38 ? 1 : 0.3)} head={3 * push} />
        <Pup n="young_dev" x={1105} y={990} h={445} at={32.6} seed={2} arm={-34 * wind + 14 * (fly > 0 ? 1 - iv(t, 35.6, 36.2) : 0)} lean={-5 * wind} hop={t > 35.4 && t < 36.6 ? 18 : 0} />
        <Pup n="young_maya" x={640 + 130 * roll} y={1000} h={390} at={31.82} seed={1} lean={2.2 * Math.sin(t * 4.2)} hop={5} />
      </Yard>
      <AbsoluteFill style={{ background: "#f4f5f6", opacity: iv(t, 31.1, 31.7, 1, 0) }} />
    </>
  );
};
// ------------------------------------------------------------ 6 the same salary
const S6 = () => {
  const t = useT(), same = Math.max(0, Math.sin(iv(t, 43.62, 44.5, 0, 1, lin) * Math.PI * 2)) * 22;
  return (
    <Cam x={iv(t, 40.2, 45.5, -46, 30)} z={iv(t, 40.2, 45.5, 0.02, 0.09)}>
      <Sky a="#9fa4aa" b="#eceded" /><Depth d={0.2} src="street_morning_bg" /><Haze y={60} o={0.35} /><Depth d={0.75} src="street_morning_mid"><Smoke p={morning.chimneys} /></Depth>
      <Finish />
      <Depth d={1.2}>
        <Pup n="maya_22" x={600} y={1075} h={640} at={40.55} seed={4} head={iv(t, 42.4, 42.8, 0, 3)} flip />
        <Pup n="dev_22" x={1320} y={1075} h={668} at={41.0} seed={5} head={iv(t, 42.6, 43, 0, -3)} flip />
        {[828, 1096].map((x, i) => <Item key={x} s={0.86} x={x} y={720 - same} at={42.24 + i * 0.34} from="drop" r={i ? 3 : -3}><Envelope open={iv(t, 43.1, 43.5)} /><div style={{ transform: `translateY(${iv(t, 43.2, 43.62, 0, -132, back)}px)`, clipPath: "inset(-300px -200px -10px -200px)", opacity: iv(t, 43.15, 43.25) }}><Strip text="$ $ $" size={58} bg={i ? CORAL : CYAN} tilt={0} /></div></Item>)}
      </Depth>
      <Depth d={2} src="street_morning_fg" /><Snow n={34} seed={71} size={[3, 6]} v={48} o={0.7} wind={10} />
    </Cam>
  );
};
// ------------------------------------------------------------ 7 three boring things
/** Coins falling from (x, y0) into something at y1, one per beat. */
export const Drops = ({ x, y0, y1, at, every, n, c = CARD, x2 = x }: { x: number; y0: number; y1: number; at: number; every: number; n: number; c?: string; x2?: number }) => { const t = useT(); return <>{Array.from({ length: n }, (_, i) => { const u = (t - at - i * every) / 0.55; return u > 0 && u < 1 ? <div key={i} style={{ position: "absolute", left: x + (x2 - x) * u, top: y0 + (y1 - y0) * u * u, transform: `rotate(${u * 200 - 60}deg) scaleX(${Math.cos(u * 9)})`, opacity: u > 0.9 ? (1 - u) * 10 : 1 }}><Coin r={40} c={c} /></div> : null; })}</>; };
const S7 = () => {
  const t = useT(), g = iv(t, 49.3, 50.0), z = iv(t, 55.6, 57.0), turn = t * 0.12;
  const gx = 960 + 380 * g - 380 * z, gy = 520 - 10 * z;
  return (
    <Stage a={45.3} b={62} ground={905}>
      <Pup n="maya_22" x={960 - 560 * iv(t, 47.3, 47.9)} y={1120} h={960} at={45.42} off={49.1} from="up" seed={6} head={iv(t, 46, 46.4, 0, 4) - iv(t, 47.7, 48, 0, 6)} flip />
      {[0, 1, 2].map((i) => <Item key={i} x={1330 + i * 190} y={360} at={[46.1, 46.45, 46.9][i]} off={47.55}><Tile n={i + 1} /></Item>)}
      {t > 58.9 ? Array.from({ length: 26 }, (_, i) => { const a = i * 2.4 + (t - 59) * 0.35, e = iv(t, 59 + i * 0.07, 59.4 + i * 0.07, 0, 1, back), R = 470 + 190 * rand(i * 3), h = 44 + 60 * rand(i * 7); return <div key={i} style={{ position: "absolute", left: 960 + Math.cos(a) * R * 1.25 * e - 22, top: 520 + Math.sin(a) * R * 0.62 * e - h / 2, width: 44, height: h, background: ["#3a3b3e", CARD, "#8b8c8f"][i % 3], border: `4px solid ${INK}`, boxSizing: "border-box", backgroundImage: `repeating-linear-gradient(180deg, transparent 0 9px, ${i % 3 === 1 ? INK : CARD} 9px 14px)`, backgroundClip: "content-box", padding: 7, opacity: e, transform: `rotate(${Math.sin(a) * 8}deg)`, boxShadow: "5px 6px 0 rgba(0,0,0,.22)" }} />; }) : null}
      <Item x={gx} y={gy} at={47.85} idle={0.4} s={1.12 + 0.3 * z}><Globe r={270} ball={0.13 + 0.02 * Math.floor(Math.max(0, t - 51.6) / 0.8) * (t < 56 ? 1 : 0) + (t >= 56 ? 0.13 : 0)} turn={turn}>
        {z > 0.5 ? <svg width={540} height={540} style={{ position: "absolute" }}>{Array.from({ length: 13 }, (_, i) => { const e = iv(t, 57.0 + i * 0.14, 57.35 + i * 0.14, 0, 1, back), h = 60 + 120 * rand(i * 4.1), x = 14 + i * 40; return <g key={i} transform={`translate(0 ${(1 - e) * 240})`}><rect x={x} y={456 - h} width={36} height={h + 40} fill={["#3a3b3e", "#77797d", "#55575b"][i % 3]} stroke={INK} strokeWidth={3} />{Array.from({ length: Math.floor(h / 24) }, (_, k) => <rect key={k} x={x + 8} y={466 - h + k * 24} width={20} height={9} fill={(i + k) % 4 ? "#e8e8e8" : CYAN} />)}</g>; })}</svg> : null}
      </Globe></Item>
      <Item x={540} y={430} at={49.6} off={55.7} from="left"><div style={{ transform: "scale(1.45)" }}><Calendar flip={t > 50.4 && t < 55.4 ? ((t - 50.4) / 0.8) % 1 : 0} /></div></Item>
      <Item x={540} y={775} at={51.28} off={55.7}><Strip text="$200" size={120} bg={CYAN} tilt={-2.5} /></Item>
      {t < 55.7 ? <Drops x={700} x2={1340} y0={400} y1={330} at={51.5} every={0.8} n={5} c={CYAN} /> : null}
      <Item x={960} y={820} s={0.95} at={53.95} off={55.7} from="up"><Cup /></Item><Item x={1130} y={840} s={0.95} at={54.8} off={55.7} from="up"><Sandwich /></Item>
    </Stage>
  );
};
// ------------------------------------------------------------ 8 "I've got time"
const S8 = () => {
  const t = useT(), c = living.clock, spin = iv(t, 63.3, 66.4, 0, 9, (x) => x * x), day = t > 63.4 ? (Math.sin((t - 63.4) * 9) + 1) / 2 : 0;
  return (
    <Cam x={iv(t, 61.8, 66.5, 60, -40)} z={iv(t, 61.8, 66.5, 0.02, 0.16)} ox={0.68} oy={0.45}>
      <Depth d={0.8} src="living_mid"><div style={{ position: "absolute", left: living.window[0] * W, top: living.window[1] * H, width: living.window[2] * W, height: living.window[3] * H, background: "#0c0d10", opacity: day * 0.55, mixBlendMode: "multiply" }} /><div style={{ position: "absolute", left: (c[0] + c[2] / 2) * W, top: (c[1] + c[3] / 2) * H }}><Clock r={c[3] * H * 0.56} t={spin + 1.2} /></div></Depth>
      <Finish />
      <Depth d={1.15}><Pup n="dev_22" x={1060} y={1120} h={800} at={61.92} from="right" seed={7} head={3 * Math.sin((t - 62.6) * 5) * (t > 62.6 && t < 65.6 ? 1 : 0)} hop={t > 62.4 && t < 62.9 ? 10 : 0} /></Depth>
      <Depth d={2.1} src="living_fg" />
    </Cam>
  );
};
// ------------------------------------------------------------ 9 the crash (the office returns in shot 25)
const mkt = (u: number, crash: number) => { const i = u * 40; return 0.72 - 0.5 * u + 0.05 * Math.sin(i * 1.7) + 0.035 * Math.sin(i * 0.63 + 1) + (u > crash ? Math.min(0.66, (u - crash) * 3.6) : 0); };
export const Office = ({ crash, x, z, shake, panic, dim, workers, quiet, children }: { crash: number; x: number; z: number; shake: number; panic: number; dim: number; workers: boolean; quiet?: number; children?: React.ReactNode }) => {
  const t = useT(), prog = iv(t, crash - 1.1, crash + 1.5, 0.55, 1, lin), w = office.wall, cr = 0.78;
  const line = (n: number, r: number[], sw: number) => { const N = 90, a: string[] = [], b: string[] = []; for (let i = 0; i <= N * prog; i++) { const u = i / N, s = `${(r[0] + r[2] * (0.03 + 0.94 * u)) * W},${(r[1] + r[3] * (0.06 + 0.88 * Math.min(1, mkt(u, cr)))) * H}`; if (u <= cr) a.push(s); if (u >= cr - 0.012) b.push(s); } return <g key={n} fill="none" strokeWidth={sw} strokeLinejoin="round" strokeLinecap="round"><polyline points={a.join(" ")} stroke="#e9e9e9" />{b.length > 1 ? <polyline points={b.join(" ")} stroke={CORAL} strokeWidth={sw * 1.4} /> : null}</g>; };
  return (
    <Cam x={x} z={z} oy={0.5} shake={shake}>
      <Depth d={0.8} src="office_mid"><svg width={W} height={H} style={{ position: "absolute" }}>{[1, 2, 3, 4].map((i) => <line key={i} x1={w[0] * W} x2={(w[0] + w[2]) * W} y1={(w[1] + (w[3] * i) / 5) * H} y2={(w[1] + (w[3] * i) / 5) * H} stroke="#4a4c50" strokeWidth={2} />)}{line(0, w, 9)}{office.screens.map((r, i) => line(i + 1, r, 4))}</svg></Depth>
      <Finish v={0.4} />
      {workers ? <Depth d={1.05}><AbsoluteFill style={{ filter: dim ? `brightness(${1 - dim * 0.5})` : undefined }}>{[[330, 1], [640, 2], [1290, 3], [1610, 4]].map(([wx, s]) => <Worker key={s} x={wx} y={1080} h={620 + (s % 2) * 30} seed={s} panic={panic} />)}{t < 73.2 || quiet ? <Sheets at={crash + 2.4} n={30} /> : null}</AbsoluteFill></Depth> : null}
      <AbsoluteFill style={{ background: "#0c0c0d", opacity: dim * 0.38 }} />
      <Depth d={1.3}>{children}</Depth>
      <Depth d={2.2} src="office_fg" />
    </Cam>
  );
};
const S9 = () => {
  const t = useT(), hit = iv(t, 67.7, 67.9) * iv(t, 68.1, 68.9, 1, 0), focus = iv(t, 73.0, 74.2);
  if (t >= 68.85 && t < 71.05) return ( // her own account, down a third
    <Stage tone="ink" a={68.85} b={71.05}><Item x={960} y={500} at={68.8} idle={0.6 + 3 * hit}><Globe r={330} ball={iv(t, 69.6, 70.3, 0.5, 0.5 * Math.sqrt(2 / 3), back)} ring={CORAL} turn={t * 0.1}><AbsoluteFill /></Globe></Item>
      {t > 69.6 ? Array.from({ length: 22 }, (_, i) => { const u = (t - 69.6) * (1 + rand(i)); return <div key={i} style={{ position: "absolute", left: 960 + (rand(i * 3) - 0.5) * 330 * (1 + u * 0.5), top: 640 - 260 * u * rand(i * 5) + 240 * u * u, width: 15, height: 15, background: "#fff", borderRadius: 5, opacity: Math.max(0, 1 - u * 0.8) }} />; }) : null}</Stage>);
  return <Office crash={67.5} x={iv(t, 66.4, 72.9, -50, 40) * (1 - focus)} z={iv(t, 66.4, 72.9, 0.0, 0.08) + 0.3 * focus} shake={10 * hit + (t > 71 && t < 73 ? 2 : 0)} panic={iv(t, 71.3, 71.7)} dim={focus} workers={t > 71}>{t > 70 ? <Pup n="maya_22" x={960} y={1130} h={760} from="none" seed={8} head={-3 * iv(t, 74.0, 74.4)} /> : null}</Office>;
};
const S9b = () => { // the transfer keeps going, buying on sale
  const t = useT(), n = Math.max(0, Math.floor((t - 75.5) / 0.42));
  return (
    <Stage a={74.7} b={79.4} ground={905}>
      <Item x={560} y={450} at={74.7}><div style={{ transform: "scale(1.3)" }}><Calendar flip={((t - 74.9) / 0.84) % 1} /></div></Item>
      <Item x={1330} y={510} at={74.72} idle={0.4}><Globe r={280} ball={0.3 + 0.02 * Math.min(8, n)} turn={t * 0.15} /></Item>
      <Drops x={740} x2={1330} y0={410} y1={300} at={75.2} every={t > 77 ? 0.42 : 0.84} n={12} c={CYAN} />
      <Item x={960} y={760} at={77.75} from="slap" r={-9}><Svg w={420} h={240}><path d="M-180 -88 L110 -88 L188 0 L110 88 L-180 88 Z" fill={CORAL} stroke={INK} strokeWidth={8} strokeLinejoin="round" /><circle cx={118} r={15} fill={INK} /><text x={-34} y={38} textAnchor="middle" fontFamily="Inter" fontWeight={800} fontSize={104} fill={INK}>−33%</text></Svg></Item>
    </Stage>
  );
};
// ------------------------------------------------------------ 10 life happens
export const Kitchen = ({ x, z, party, table, children }: { x: number; z: number; party?: boolean; table?: React.ReactNode; children: React.ReactNode }) => (
  <Cam x={x} z={z} oy={0.45}><Depth d={0.8} src="kitchen_mid" />{party ? <Depth d={0.95} src="kitchen_party" /> : null}<Finish /><Depth d={1.15}><AbsoluteFill style={{ clipPath: "inset(-400px -400px 170px -400px)" }}>{children}</AbsoluteFill></Depth><Depth d={1.5} src="kitchen_fg">{table}</Depth></Cam>
);
const S10 = () => {
  const t = useT();
  if (t < 84.95) return (
    <Kitchen x={iv(t, 79.3, 85, 30, -30)} z={iv(t, 79.3, 85, 0.02, 0.12)} table={<><Item x={800} y={760} s={1.15} at={82.68} from="drop"><Stroller /></Item><Item x={1130} y={755} s={1.15} at={83.5} from="drop"><HouseIcon /></Item><Item x={1450} y={760} s={1.1} at={84.36} from="drop"><Blocks /></Item></>}>
      <Pup n="maya_22" x={500} y={1200} h={900} from="none" seed={9} flip head={iv(t, 82.6, 82.9, 0, 5) + iv(t, 84.3, 84.6, 0, 3)} />
    </Kitchen>);
  const stop = iv(t, 85.3, 86.1, 0, 1, out);
  return ( // the last coin, then nothing but growth
    <Stage tone="grey" a={84.95} b={89} ground={905}>
      <Item x={560} y={450} at={84.9}><div style={{ transform: "scale(1.3)", filter: `opacity(${1 - 0.45 * stop})` }}><Calendar accent={t > 86 ? "#cfcabd" : CYAN} /></div><div style={{ transform: "scale(1.2)" }}><Cross at={85.7} w={340} /></div></Item>
      <Item x={1330} y={510} at={84.9} idle={0.4}><Globe r={300} ball={iv(t, 85, 89.4, 0.46, 0.54, lin)} turn={t * 0.2} /></Item>
      <div style={{ position: "absolute", left: 900, top: 300 + iv(t, 87.2, 87.9, 0, 760, inn), transform: `rotate(${iv(t, 87.2, 87.9, 0, 200)}deg)`, opacity: iv(t, 85.6, 85.8) }}><Coin r={52} c="#cfcabd" /></div>
    </Stage>
  );
};
// ------------------------------------------------------------ 11 "my turn"
const S11 = () => {
  const t = useT();
  if (t < 93.0) return (
    <Stage a={88.9} b={93} ground={905}>
      <Item x={620} y={500} at={88.9} idle={0.4}><Globe r={320} ball={0.54} turn={t * 0.12} /></Item>
      <Item x={620} y={170} at={89.8} from="slap"><Strip text="$33,000" size={132} bg={CYAN} /></Item>
      <Pup n="dev_22" x={1350} y={1120} h={960} at={88.95} from="right" seed={3} head={iv(t, 91.5, 91.8, 0, -5) + iv(t, 92.3, 92.5, 0, 9)} hop={t > 92.3 && t < 92.8 ? 20 : 0} />
    </Stage>);
  const n = Math.max(0, Math.min(33, Math.floor(iv(t, 94.2, 99.5, 0, 33.99, lin)))), old = t > 99.0;
  return (
    <Stage a={93} b={100.7} ground={905}>
      <Pup n={old ? "dev_65" : "dev_22"} x={360} y={1120} h={900} from="none" seed={3} head={-4} hop={t < 98.9 ? 5 : 0} />
      {t > 98.95 && t < 99.3 ? <Item x={360} y={330} at={98.95}><Svg w={520} shadow={false}>{Array.from({ length: 12 }, (_, i) => <line key={i} y1={-190} y2={-240} stroke={INK} strokeWidth={9} transform={`rotate(${i * 30})`} />)}</Svg></Item> : null}
      <Item x={1610} y={285} at={93.1} idle={0.3} s={0.66}><Globe r={270} ball={0.06 + 0.5 * Math.sqrt(DEV[10 + n] / 309000)} ring={CORAL} turn={t * 0.2} /></Item>
      <Item x={1010} y={330} at={94.08}><Strip text="$200" size={130} bg={CORAL} tilt={2} /></Item>
      {Array.from({ length: n }, (_, i) => { const at = 94.2 + ((i + 1) / 33.99) * 5.3; return <Item key={i} x={700 + (i % 11) * 86} y={640 + Math.floor(i / 11) * 104} at={at} from="drop" idle={0.5}><Coin r={36} c={CORAL} /></Item>; })}
    </Stage>
  );
};
// ------------------------------------------------------------ 12 what each put in
const S12 = () => {
  const t = useT(), a = iv(t, 101.3, 102.2, 0, 10, lin), b = iv(t, 103.8, 105.5, 0, 33, lin);
  return (
    <Stage a={100.6} b={107} ground={930}>
      <Pup n="maya_22" x={330} y={1060} h={720} at={100.74} seed={2} flip /><Pup n="dev_22" x={1610} y={1060} h={750} at={103.5} seed={4} head={-5} />
      <div style={{ position: "absolute", left: 740, top: 1000 }}>{a > 0.2 ? <Stack n={a} c={CYAN} th={20} /> : null}</div><div style={{ position: "absolute", left: 1200, top: 1000 }}>{b > 0.2 ? <Stack n={b} c={CORAL} th={20} /> : null}</div>
      <Item x={740} y={650} at={101.6} from="slap"><Strip text="$24,000" size={96} bg={CYAN} /></Item><Item x={1200} y={190} at={104.8} from="slap"><Strip text="$79,000" size={108} bg={CORAL} tilt={1.5} /></Item>
    </Stage>
  );
};
// ------------------------------------------------------------ 13 the statements
const S13 = () => {
  const t = useT(), d = t > 110.95, m = t > 114.9, w = iv(t, 114.9, 115.4, 0, 1, back);
  return (
    <Kitchen party x={iv(t, 107, 110, 40, 0) + iv(t, 109.9, 110.7, 0, 130) - iv(t, 112.9, 114.2, 0, 260) + iv(t, 116.0, 117.2, 0, 130)} z={iv(t, 107, 109.8, 0, 0.07) + iv(t, 109.9, 110.8, 0, 0.07) - iv(t, 116.2, 117.4, 0, 0.09)}
      table={<>{[[620, 1], [1310, 0]].map(([x, isM]) => <Item key={x} x={x} y={800} at={107.0} r={isM ? -4 : 4} s={0.8}><Envelope open={isM ? iv(t, 113.2, 113.7) : iv(t, 109.0, 109.5)} c={isM ? "#d7f1fb" : "#f7d9d2"} /></Item>)}</>}>
      <Pup n="maya_65" x={600} y={1300} h={890} from="none" seed={2} flip head={-3 + iv(t, 116.3, 116.6, 0, 5)} />
      <Pup n="dev_65" x={1330} y={1300} h={925} from="none" seed={5} head={d ? 4 : 0} hop={d && t < 112 ? 10 : 0} />
      {m ? Array.from({ length: 46 }, (_, i) => { const u = t - 114.95 - rand(i * 3) * 0.5; return u > 0 ? <div key={i} style={{ position: "absolute", left: 640 + (rand(i) - 0.5) * 1300 * out(Math.min(1, u)), top: 420 - 420 * out(Math.min(1, u * 1.4)) * rand(i * 7) + 230 * u * u, width: 17, height: 27, background: [CYAN, CARD, INK][i % 3], transform: `rotate(${i * 40 + u * 300}deg) scaleY(${Math.cos(u * 7 + i)})` }} /> : null; }) : null}
      <Item x={1330} y={225} at={110.98} from="slap"><div style={{ transform: `scale(${1 - 0.22 * w})` }}><Strip text={money(iv(t, 110.98, 112.3, 79000, 285000, out), 1000)} size={116} bg={CORAL} tilt={2} /></div></Item>
      <Item x={600} y={225} at={114.94} from="slap"><div style={{ transform: `scale(${0.9 + 0.3 * w})` }}><Strip text={money(iv(t, 114.94, 116.15, 24000, 309000, out), 1000)} size={124} bg={CYAN} tilt={-2.5} /></div></Item>
    </Kitchen>
  );
};
// ------------------------------------------------------------ 14 the race, computed
const S14 = () => {
  const t = useT(), g = iv(t, 118.0, 121.3, 0, 43, lin), X = (i: number) => 170 + i * 29, Y = (v: number) => 930 - (v / 320000) * 720, hs = iv(t, 123.6, 124.6), time = iv(t, 126.6, 126.9);
  const pts = (a: number[], to: number) => { const p = a.slice(0, Math.floor(to) + 1).map((v, i) => `${X(i)},${Y(v)}`), i = Math.floor(to); if (i < 43) p.push(`${X(to)},${Y(a[i] + (a[i + 1] - a[i]) * (to - i))}`); return p.join(" "); };
  const val = (a: number[]) => { const i = Math.min(42, Math.floor(g)); return a[i] + (a[i + 1] - a[i]) * (g - i); };
  return (
    <Stage a={117.4} b={128.2} push={0.03}>
      <svg width={W} height={H} style={{ position: "absolute" }}>
        {Array.from({ length: 44 }, (_, i) => <line key={i} x1={X(i)} x2={X(i)} y1={930} y2={i % 10 ? 942 : 956} stroke={INK} strokeWidth={4} />)}
        <rect x={X(0)} y={930 - 760 * hs} width={X(10) - X(0)} height={760 * hs} fill={CYAN} opacity={0.32 + 0.6 * time} />
        <polygon points={`${X(0)},930 ${pts(MAYA, g)} ${X(g)},930`} fill={CYAN} opacity={0.2} />
        <line x1={140} x2={1450} y1={930} y2={930} stroke={INK} strokeWidth={8} strokeLinecap="round" />
        <polyline points={pts(DEV, g)} fill="none" stroke={INK} strokeWidth={19} strokeLinejoin="round" /><polyline points={pts(DEV, g)} fill="none" stroke={CORAL} strokeWidth={12} strokeLinejoin="round" />
        <polyline points={pts(MAYA, g)} fill="none" stroke={INK} strokeWidth={21} strokeLinejoin="round" /><polyline points={pts(MAYA, g)} fill="none" stroke={CYAN} strokeWidth={14} strokeLinejoin="round" />
      </svg>
      <Ball x={X(g)} y={Y(val(DEV))} r={12 + 17 * Math.sqrt(val(DEV) / 309000)} turn={g * 0.16} shadow={false} /><Ball x={X(g)} y={Y(val(MAYA))} r={12 + 21 * Math.sqrt(val(MAYA) / 309000)} turn={g * 0.16} shadow={false} />
      <Pup n="maya_65" x={1560} y={1075} h={720} at={121.0} from="right" seed={1} shadow={false} /><Pup n="dev_65" x={1775} y={1085} h={690} at={121.9} from="right" seed={2} shadow={false} head={iv(t, 122.4, 122.7, 0, 4)} />
      <Item x={(X(0) + X(10)) / 2} y={460} at={126.62} from="slap"><Clock r={120} t={0.2 + (t - 126.6) * 0.5} /></Item>
    </Stage>
  );
};
export const STORY: [number, "cut" | "wipe" | "fade", React.FC][] = [[0, "cut", S1], [7.0, "cut", S2], [18.95, "wipe", S3], [23.6, "wipe", S4], [31.1, "cut", S5], [40.15, "fade", S6], [45.2, "wipe", S7], [61.6, "wipe", S8], [66.25, "wipe", S9], [74.7, "wipe", S9b], [79.3, "wipe", S10], [88.8, "wipe", S11], [100.6, "cut", S12], [106.8, "wipe", S13], [117.4, "wipe", S14]];
void Bag;
