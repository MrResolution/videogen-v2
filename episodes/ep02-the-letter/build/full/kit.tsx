// Ep02 people, places and paper props. Times are story seconds (see words.json).
import React from "react";
import { AbsoluteFill, Img, staticFile } from "remotion";
import { back, Cam, CARD, CORAL, CYAN, Depth, Finish, H, INK, io, iv, lin, out, PAPER, rand, Sky, Snow, Svg, twos, useT, W } from "./lib";
import rig from "../../../../public/ep02/puppets/rig.json";
import night from "../../../../public/ep02/bw/night_points.json";
import door from "../../../../public/ep02/bw/door_points.json";
import street from "../../../../public/ep02/bw/street_points.json";
export { night, door, street };
export const YEL = "#F5B82E", full = { position: "absolute", left: 0, top: 0, width: W, height: H } as const;
export const Im = ({ n, left = 0, f }: { n: string; left?: number; f?: string }) => <Img src={staticFile(`ep02/bw/${n}.png`)} style={{ ...full, left, filter: f }} />;
export const abs = (left: number, top: number, o: React.CSSProperties = {}): React.CSSProperties => ({ position: "absolute", left, top, ...o });
export const S = { stroke: INK, strokeWidth: 7, strokeLinejoin: "round", strokeLinecap: "round" } as const;
type R = Record<string, { w: number; h: number; head?: number[]; arm?: number[] }>;
const RG = rig as unknown as R;
/** A cut-out on its feet at (x, y): head turns, arm swings, body breathes, all on twos. `at` slides it in. */
export const Pup = ({ n, x, y, h, head = 0, arm = 0, lean = 0, seed = 1, o = 1, sy = 1, shadow = true, at = -99, from = "drop", flip = false, dim = 0 }: { n: string; x: number; y: number; h: number; head?: number; arm?: number; lean?: number; seed?: number; o?: number; sy?: number; shadow?: boolean; at?: number; from?: "drop" | "left" | "right" | "up"; flip?: boolean; dim?: number }) => {
  const t = useT(); if (t < at) return null;
  const q = twos(t), m = RG[n], k = h / m.h, box = { position: "absolute", left: 0, top: 0, width: m.w * k, height: h } as const, e = back(Math.min(1, (t - at) / 0.45)), w = 1 - e;
  const part = (s: string, pv: number[] | undefined, deg: number) => pv ? <Img src={staticFile(`ep02/puppets/${n}_${s}.png`)} style={{ ...box, transform: `rotate(${deg.toFixed(2)}deg)`, transformOrigin: `${pv[0] * k}px ${pv[1] * k}px` }} /> : null;
  return <div style={{ position: "absolute", left: x - (m.w * k) / 2, top: y - h, width: m.w * k, height: h, opacity: o * (from === "drop" ? Math.min(1, (t - at) * 9) : 1), transformOrigin: "50% 100%", transform: `translate(${(from === "left" ? -w * 800 : from === "right" ? w * 800 : 0).toFixed(1)}px, ${(from === "drop" ? -w * 110 : from === "up" ? w * h : 0).toFixed(1)}px) rotate(${(lean + Math.sin(q * 1.2 + seed * 2) * 0.35 - w * 5).toFixed(2)}deg) scale(${flip ? -1 : 1}, ${(sy * (1 + Math.sin(t * 2 + seed) * 0.0035)).toFixed(4)})`, filter: `${shadow ? "drop-shadow(8px 10px 7px rgba(15,13,10,.45))" : ""}${dim ? ` brightness(${1 - dim})` : ""}` || undefined }}>
    {part("head", m.head, head + Math.sin(q * 0.9 + seed * 3) * 0.8)}<Img src={staticFile(`ep02/puppets/${n}_body.png`)} style={box} />{part("arm", m.arm, arm)}
  </div>;
};
/** Hand-drawn height marks on the door frame. u[i] = how much of mark i is drawn. */
export const Marks = ({ pts, jamb, u, w, glow = 0, only }: { pts: number[][]; jamb: number[]; u: number[]; w: number; glow?: number; only?: number }) => <svg width={W} height={H} style={{ position: "absolute", overflow: "visible" }}>{pts.map((p, i) => {
  if (!(u[i] > 0)) return null;
  const x0 = (jamb[0] + (jamb[1] - jamb[0]) * 0.1) * W, x1 = x0 + (jamb[1] - jamb[0]) * W * (0.68 + 0.1 * rand(i * 3)) * u[i], y = p[1] * H, j = (rand(i * 7) - 0.5) * w * 1.6, d = `M${x0} ${y + j} Q${(x0 + x1) / 2} ${y - w * 0.7} ${x1} ${y - j * 0.6}`, g = only === undefined || only === i ? glow : 0;
  return <g key={i} fill="none" strokeLinecap="round">{g > 0 ? <path d={d} stroke={YEL} strokeWidth={w * 5} opacity={0.5 * g} style={{ filter: `blur(${w * 2}px)` }} /> : null}<path d={d} stroke="#2b2b2e" strokeWidth={w} /><path d={d} stroke="#2b2b2e" strokeWidth={w * 0.5} transform={`translate(${w * 0.6} ${w * 1.1})`} opacity={0.5} /></g>;
})}</svg>;
/** Memory look: a warm old print with a white deckled border, a little gate weave, dust, breathing light. */
export const Memory = ({ cool = 0, children }: { cool?: number; children: React.ReactNode }) => {
  const t = useT(), q = twos(t), wx = (rand(Math.floor(t * 8)) - 0.5) * 2.4, wy = (rand(Math.floor(t * 8) + 9) - 0.5) * 2.4;
  const edge = (m: number, s: number) => { const p: string[] = [], n = 40; for (let i = 0; i <= n; i++) p.push(`${m + ((W - 2 * m) * i) / n},${m + rand(i * s) * 9}`); for (let i = 1; i <= 24; i++) p.push(`${W - m - rand(i * s + 5) * 9},${m + ((H - 2 * m) * i) / 24}`); for (let i = 1; i <= n; i++) p.push(`${W - m - ((W - 2 * m) * i) / n},${H - m - rand(i * s + 11) * 9}`); for (let i = 1; i < 24; i++) p.push(`${m + rand(i * s + 17) * 9},${H - m - ((H - 2 * m) * i) / 24}`); return p.join(" "); };
  return <AbsoluteFill style={{ background: "#fbf7ec" }}>
    <AbsoluteFill style={{ transform: `translate(${wx}px,${wy}px)` }}>{children}</AbsoluteFill>
    <AbsoluteFill style={{ background: "#d9ab66", mixBlendMode: "multiply", opacity: 0.5 * (1 - cool * 0.75) }} /><AbsoluteFill style={{ background: "#ffdf9e", mixBlendMode: "soft-light", opacity: 0.55 * (1 - cool) }} />
    <AbsoluteFill style={{ background: "#7d8793", mixBlendMode: "multiply", opacity: 0.5 * cool }} />
    <AbsoluteFill style={{ background: `radial-gradient(ellipse 60% 75% at ${12 + Math.sin(t * 0.5) * 5}% 20%, rgba(255,196,110,${0.34 * (1 - cool)}), rgba(255,196,110,0) 70%)`, mixBlendMode: "screen" }} />
    <svg width={W} height={H} style={{ position: "absolute" }}>{Array.from({ length: 34 }, (_, i) => { const a = rand(i * 3.7), y = (rand(i * 9.1) * 1200 - t * (10 + 16 * a)) % 1200; return <circle key={i} cx={rand(i * 5.3) * W + Math.sin(t * 0.6 + i) * 30} cy={y < 0 ? y + 1200 : y} r={1.6 + a * 3.4} fill="#fff3d6" opacity={0.16 + 0.3 * a} />; })}
      {rand(Math.floor(q * 4)) > 0.72 ? <path d={`M${rand(Math.floor(q * 4) + 3) * W} 0 l${rand(Math.floor(q * 4)) * 14} ${H}`} stroke="#fff" strokeWidth={1.5} opacity={0.3} /> : null}
      <path fillRule="evenodd" d={`M-20 -20 H${W + 20} V${H + 20} H-20 Z M${edge(38, 4.7).replace(/ /g, " L")} Z`} fill="#fbf7ec" style={{ filter: "drop-shadow(0 0 9px rgba(40,25,5,.5))" }} /></svg>
    <Finish o={0.55} v={0.34} />
  </AbsoluteFill>;
};
/** Warm light leak that opens and closes a memory. */
export const Leak = ({ at, d = 0.95 }: { at: number; d?: number }) => { const t = useT(), u = (t - at) / d; if (u < -0.5 || u > 1) return null; const o = u < 0 ? io(1 + u * 2) : 1 - io(u); return <AbsoluteFill style={{ mixBlendMode: "screen", opacity: o, background: `radial-gradient(ellipse 90% 130% at ${20 + 60 * (u + 0.5)}% 40%, #fff3cf 0%, #ffc566 32%, rgba(216,110,40,.75) 58%, rgba(60,20,0,0) 88%)` }} />; };

/** The kitchen from the table side. `who`: down = reading the letter, up = lifted head, phone = standing on the phone. */
export const Kitchen = ({ mode = "night", z = 0, x = 0, y = 0, ox, oy, who = "down", lift = 0, glow = 0, letter = true, dim = 0, children, front }: { mode?: "night" | "morning"; z?: number; x?: number; y?: number; ox?: number; oy?: number; who?: "down" | "phone" | "smile" | "none"; lift?: number; glow?: number; letter?: boolean; dim?: number; children?: React.ReactNode; front?: React.ReactNode }) => {
  const t = useT(), n = mode === "night", w = night.window, [mx, my] = night.marks[2], lx = night.lamp[0] * 100, ly = night.lamp[1] * 100, up = lift > 0.5, sq = 1 - 0.035 * Math.sin(Math.PI * Math.max(0, Math.min(1, lift)));
  const seat = (shadow: boolean) => <Pup n={up ? "nadia_look_up" : "nadia_look_down"} x={up ? 556 : 550} y={1311} h={up ? 932 : 921} head={up ? 1.5 - 1.5 * lift : 1.5 * lift} seed={2} sy={sq} shadow={shadow} />;
  return <AbsoluteFill><Cam z={z} x={x} y={y} ox={ox ?? mx} oy={oy ?? my}>
    <Depth d={0.86} src={`${mode}_hall`} />
    <Depth d={1} src={`${mode}_room`}>
      <AbsoluteFill style={{ clipPath: `inset(${w[1] * 100}% ${(1 - w[0] - w[2]) * 100}% ${(1 - w[1] - w[3]) * 100}% ${w[0] * 100}%)`, mixBlendMode: n ? "screen" : "multiply" }}>{n ? <Snow n={90} seed={3} size={[2, 6]} v={70} wind={14} o={0.8} /> : null}</AbsoluteFill>
      <Marks pts={night.marks} jamb={night.jamb} u={[1, 1, 1, 1, 1, 1]} w={2.2} glow={glow} />
      {glow > 0 ? <AbsoluteFill style={{ background: `radial-gradient(ellipse 9% 34% at ${mx * 100}% ${my * 100}%, rgba(255,214,130,${0.42 * glow}), rgba(255,214,130,0))`, mixBlendMode: "screen" }} /> : null}
      {n ? <AbsoluteFill style={{ background: `radial-gradient(ellipse 30% 46% at ${lx}% ${ly + 4}%, rgba(255,240,214,${0.4 + 0.02 * Math.sin(t * 9)}), rgba(255,240,214,0))`, mixBlendMode: "screen" }} /> : <AbsoluteFill style={{ background: "linear-gradient(115deg, rgba(255,244,214,.38) 8%, rgba(255,244,214,0) 52%)", mixBlendMode: "soft-light" }} />}
      {children}
    </Depth>
    {who === "none" ? null : <Depth d={1.16}><AbsoluteFill style={{ clipPath: "inset(-300px -300px 21% -300px)" }}>{who === "down" ? seat(true) : <Pup n={who === "phone" ? "nadia_phone" : "nadia_smile"} x={575} y={1300} h={1050} seed={4} />}</AbsoluteFill></Depth>}
    <Depth d={1.3} src={`${mode}_table`}>
      {letter ? <div style={{ position: "absolute", left: night.letter[0] * W - 60, top: night.letter[1] * H - 92, width: 250, height: 180, transform: "perspective(700px) rotateX(66deg) rotateZ(-9deg)", background: CARD, boxShadow: "0 10px 12px rgba(0,0,0,.45)", padding: 22, boxSizing: "border-box" }}><div style={{ width: 90, height: 20, background: INK, marginBottom: 14 }} />{[1, 0.92, 0.97, 0.6].map((k, i) => <div key={i} style={{ width: `${k * 100}%`, height: 7, background: "#a7a59e", marginBottom: 10 }} />)}<div style={{ width: 100, height: 4, background: CORAL, marginTop: 6 }} /></div> : null}
    </Depth>
    {who !== "down" || up ? null : <Depth d={1.16}><AbsoluteFill style={{ clipPath: "polygon(495px 690px, 495px 799px, 501px 808px, 513px 814px, 584px 816px, 598px 811px, 626px 813px, 640px 805px, 660px 798px, 660px 690px)" }}>{seat(false)}</AbsoluteFill></Depth>}
    {front}
  </Cam>{n ? <AbsoluteFill style={{ background: "radial-gradient(ellipse 72% 78% at 40% 50%, rgba(0,0,0,0) 45%, rgba(5,7,14,.62) 100%)" }} /> : null}{dim ? <AbsoluteFill style={{ background: "#07090e", opacity: dim }} /> : null}<Finish o={0.4} v={0.3} /></AbsoluteFill>;
};
/** Sofia measured at mark s (0 = three years old ... 5 = eight, 6 = nine). */
export const Sofia = ({ s, at = -9, seed = 4, x = 0 }: { s: number; at?: number; seed?: number; x?: number }) => { const t = useT(), top = s > 5 ? door.marks[5][1] - 0.021 : door.marks[s][1], h = (door.floor[1] - top) * H + 2, p = Math.max(0, 1 - (t - at) / 0.3); return <Pup n={s > 3 ? "sofia8" : "sofia3"} x={door.floor[0] * W + x} y={door.floor[1] * H} h={h} seed={seed} sy={1 - 0.09 * p * p + 0.03 * Math.sin(p * 9) * p} />; };

/** The night street of narrow brick houses. lit[i] = 0..1 for each of the seven kitchen windows. */
export const Street = ({ z = 0, x = 0, y = 0, lit, ox = 0.5, oy = 0.55, children }: { z?: number; x?: number; y?: number; lit: number[]; ox?: number; oy?: number; children?: React.ReactNode }) => {
  const t = useT();
  return <AbsoluteFill><Cam z={z} x={x} y={y} ox={ox} oy={oy}>
    <Sky a="#14161c" b="#6d727c" /><Snow n={90} seed={2} size={[2, 5]} v={60} wind={12} o={0.5} />
    <Depth d={0.5} src="street_bg" /><Depth d={1} src="street_mid">
      <svg width={W} height={H} style={{ position: "absolute" }}>{street.windows.map((w, i) => { const k = lit[i] ?? 0; if (k <= 0) return null; const [a, b, c, d] = w[2], X = a * W, Y = b * H, w1 = c * W, h1 = d * H, f = 0.96 + 0.04 * Math.sin(t * 7 + i * 2); return <g key={i} opacity={k * f} style={{ mixBlendMode: "screen" }}><rect x={X - 60} y={Y - 50} width={w1 + 120} height={h1 + 120} fill="#ffcf7d" opacity={0.35} style={{ filter: "blur(34px)" }} /><rect x={X + w1 * 0.13} y={Y + h1 * 0.07} width={w1 * 0.74} height={h1 * 0.84} fill="#ffd991" opacity={0.82} /></g>; })}</svg>
      {children}
    </Depth>
    <Depth d={1.9} src="street_fg" /><Snow n={46} seed={7} size={[6, 13]} v={130} blur={1.5} wind={-24} o={0.7} />
  </Cam><AbsoluteFill style={{ background: "radial-gradient(ellipse 80% 80% at 50% 52%, rgba(0,0,0,0) 50%, rgba(5,7,14,.5) 100%)" }} /><Finish o={0.4} v={0.3} /></AbsoluteFill>;
};
/** The table top seen from above, under one lamp. */
export const Desk = ({ a, b, light = 1, x = 50, y = 42, push = 0.05, children }: { a: number; b: number; light?: number; x?: number; y?: number; push?: number; children?: React.ReactNode }) => {
  const t = useT();
  return <AbsoluteFill style={{ background: "#55524d", overflow: "hidden" }}><AbsoluteFill style={{ transform: `scale(${iv(t, a, b, 1.02, 1.02 + push, lin)})` }}>
    <svg width={W} height={H} style={{ position: "absolute" }}>{Array.from({ length: 5 }, (_, i) => <rect key={i} x={-10} y={i * 218 - 10} width={W + 20} height={216} fill={["#5e5b55", "#57544f", "#625f59", "#55524c", "#5c5953"][i]} />)}{Array.from({ length: 70 }, (_, i) => { const yy = rand(i * 3.1) * H, xx = rand(i * 7.7) * W; return <path key={i} d={`M${xx} ${yy} q${120 + 200 * rand(i)} ${(rand(i * 5) - 0.5) * 16} ${280 + 420 * rand(i * 2)} 0`} fill="none" stroke="#3d3b37" strokeWidth={1 + 2 * rand(i * 9)} opacity={0.35} />; })}{[1, 2, 3, 4].map((i) => <rect key={i} x={0} y={i * 218 - 13} width={W} height={5} fill="#2e2c29" />)}</svg>
    {children}</AbsoluteFill>
    <AbsoluteFill style={{ background: `radial-gradient(ellipse 58% 74% at ${x}% ${y}%, rgba(255,238,205,${0.2 * light}) 0%, rgba(0,0,0,0) 38%, rgba(8,8,12,${0.4 + 0.42 * light}) 100%)` }} /><Finish o={0.45} v={0.3} /></AbsoluteFill>;
};
/** The renewal letter, big. sign = how much of the signature is written. */
export const Letter = ({ w = 640, sign = 0, stripe = CORAL, o = 1 }: { w?: number; sign?: number; stripe?: string; o?: number }) => { const k = w / 640; return <svg width={640 * k} height={830 * k} viewBox="0 0 640 830" style={{ position: "absolute", left: -320 * k, top: -415 * k, opacity: o, overflow: "visible", filter: "drop-shadow(14px 18px 12px rgba(10,8,5,.45))" }}><rect width={640} height={830} fill={CARD} /><path d="M0 276 H640 M0 552 H640" stroke="#e4dfd2" strokeWidth={5} /><rect x={54} y={56} width={76} height={76} fill={INK} /><path d="M66 118 V88 L92 70 L118 88 V118 Z" fill={CARD} /><rect x={150} y={70} width={210} height={20} fill={INK} /><rect x={150} y={102} width={140} height={12} fill="#a7a59e" />{Array.from({ length: 9 }, (_, i) => <rect key={i} x={54} y={186 + i * 32} width={[532, 498, 520, 300, 532, 510, 524, 480, 220][i]} height={12} fill="#b3b0a7" />)}<rect x={54} y={500} width={532} height={120} fill="none" stroke={stripe} strokeWidth={9} /><rect x={80} y={530} width={170} height={18} fill={INK} /><rect x={80} y={566} width={120} height={14} fill="#a7a59e" /><rect x={390} y={534} width={170} height={48} fill={stripe} /><path d="M330 752 H586" stroke={INK} strokeWidth={5} /><path d="M330 740 l14 -18 l14 18 M330 722 l28 0" stroke="none" fill="none" />{sign > 0 ? <path d="M344 742 C360 660 392 660 380 720 C372 760 404 742 414 712 C424 690 432 738 446 730 C462 718 458 690 474 704 C486 716 480 742 500 726 C520 706 540 716 574 700" fill="none" stroke="#1d3f8f" strokeWidth={7} strokeLinecap="round" pathLength={1} strokeDasharray={`${sign} 2`} /> : null}</svg>; };
export const Pen = ({ r = 0, s = 1 }: { r?: number; s?: number }) => <svg width={10} height={10} style={{ position: "absolute", overflow: "visible", transform: `rotate(${r}deg) scale(${s})`, transformOrigin: "0 0", filter: "drop-shadow(18px 24px 12px rgba(0,0,0,.45))" }}><path d="M0 0 L46 -20 H420 Q440 -20 440 0 Q440 20 420 20 H46 Z" fill={CARD} stroke={CARD} strokeWidth={13} strokeLinejoin="round" /><path d="M0 0 L46 -20 L46 20 Z" fill="#c9c6bd" /><path d="M0 0 L16 -7 L16 7 Z" fill={INK} /><path d="M46 -20 H420 Q440 -20 440 0 Q440 20 420 20 H46 Z" fill={INK} /><rect x={150} y={-20} width={12} height={40} fill="#c9c6bd" /><rect x={300} y={-29} width={128} height={9} rx={4} fill="#c9c6bd" /></svg>;
export const BankIcon = ({ c = INK, o = 1 }: { c?: string; o?: number }) => <Svg w={420} h={360}><g opacity={o}><path d="M-190 -66 L0 -164 L190 -66 Z" fill={CARD} {...S} /><path d="M-118 -80 L0 -140 L118 -80 Z" fill={c} /><rect x={-176} y={-66} width={352} height={26} fill={INK} />{[-142, -78, 50, 114].map((x) => <rect key={x} x={x} y={-40} width={30} height={150} fill={CARD} {...S} strokeWidth={6} />)}<rect x={-32} y={-14} width={64} height={124} fill={c} {...S} /><circle cx={18} cy={52} r={5} fill={CARD} /><rect x={-190} y={110} width={380} height={24} fill={CARD} {...S} /></g></Svg>;
export const Jar = ({ u, n = 26 }: { u: number; n?: number }) => <Svg w={360} h={460}><rect x={-96} y={-196} width={192} height={42} rx={10} fill={INK} /><path d="M-90 -154 Q-140 -130 -140 -84 V150 Q-140 190 -100 190 H100 Q140 190 140 150 V-84 Q140 -130 90 -154 Z" fill="rgba(251,250,246,.72)" {...S} />{Array.from({ length: Math.floor(n * u) }, (_, i) => { const r = Math.floor(i / 4), x = -88 + (i % 4) * 58 + (r % 2) * 14, y = 158 - r * 42; return <g key={i} transform={`translate(${x} ${y})`}><circle r={27} fill={CYAN} stroke={INK} strokeWidth={5} /><text textAnchor="middle" y={11} fontFamily="Inter" fontWeight={800} fontSize={31} fill={INK}>$</text></g>; })}<path d="M-108 -70 V100" stroke="#fff" strokeWidth={14} strokeLinecap="round" opacity={0.75} /></Svg>;
export const Bubble = ({ w = 520, h = 240, flip = false, children }: { w?: number; h?: number; flip?: boolean; children?: React.ReactNode }) => <><Svg w={w} h={h + 90}><path d={`M${-w / 2 + 10} ${-h / 2} H${w / 2 - 10} V${h / 2} H${flip ? w / 2 - 70 : -w / 2 + 150} L${flip ? w / 2 - 60 : -w / 2 + 50} ${h / 2 + 74} L${flip ? w / 2 - 150 : -w / 2 + 70} ${h / 2} H${-w / 2 + 10} Z`} fill={CARD} {...S} /></Svg>{children}</>;
export const Check = ({ r = 80, c = CYAN, u = 1 }: { r?: number; c?: string; u?: number }) => <Svg w={r * 2.4}><circle r={r} fill={c} {...S} strokeWidth={r * 0.09} /><path d={`M${-r * 0.42} ${r * 0.02} L${-r * 0.1} ${r * 0.36} L${r * 0.46} ${-r * 0.34}`} fill="none" stroke={INK} strokeWidth={r * 0.24} strokeLinecap="round" strokeLinejoin="round" pathLength={1} strokeDasharray={`${out(Math.max(0, Math.min(1, u)))} 2`} /></Svg>;
void PAPER;
