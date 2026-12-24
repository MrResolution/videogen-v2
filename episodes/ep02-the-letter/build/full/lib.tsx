// Animation kit, copied from episode 1 (episodes/ep01-the-snowball/build/full/lib.tsx); sets come from public/ep02/bw.
import React, { createContext, useContext } from "react";
import pace from "./speed.json";
import { AbsoluteFill, Easing, Img, staticFile, useCurrentFrame } from "remotion";
import rig from "../../../../public/ep01/puppets/rig.json";

// All cues are written in story seconds (the original take). speed.json sets the pace: FPS = output frames per story second.
export const OUT_FPS = 30, FPS = OUT_FPS / pace.speed, W = 1920, H = 1080;
export const CYAN = "#05BFF6", CORAL = "#E8735A", INK = "#161616", CARD = "#fbfaf6", PAPER = "#e9e2d3", NAVY = "#1E2A38";
export const Start = createContext(0);
/** Global episode time in seconds, so every cue below reads straight off words.json. */
export const useT = () => useCurrentFrame() / FPS + useContext(Start);
export const io = Easing.bezier(0.33, 0, 0.2, 1), lin = (x: number) => x;
export const out = Easing.out(Easing.cubic), inn = Easing.in(Easing.quad), back = Easing.out(Easing.back(1.7));
export const iv = (t: number, a: number, b: number, from = 0, to = 1, e: (x: number) => number = io) => from + (to - from) * e(Math.max(0, Math.min(1, (t - a) / (b - a))));
export const twos = (t: number) => Math.floor(t * 12) / 12; // stop-motion cadence for paper things
export const rand = (n: number) => { const x = Math.sin(n * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); };
export const money = (v: number, r = 1) => "$" + (Math.round(v / r) * r).toLocaleString("en-US");
const px = (n: number) => `${n.toFixed(2)}px`;
type Kids = { children?: React.ReactNode };

// ------------------------------------------------------------ camera and 3D sets
const CamCtx = createContext({ x: 0, y: 0, z: 0, ox: 0.5, oy: 0.5 });
/** A camera over depth layers: x/y in px at depth 1, z = push. A little handheld drift keeps it alive. */
export const Cam = ({ x = 0, y = 0, z = 0, ox = 0.5, oy = 0.5, shake = 0, children }: { x?: number; y?: number; z?: number; ox?: number; oy?: number; shake?: number } & Kids) => {
  const t = useT();
  const dx = Math.sin(t * 0.7) * 3 + Math.sin(t * 1.9) * 1.2 + shake * Math.sin(t * 61), dy = Math.cos(t * 0.9) * 2 + shake * Math.cos(t * 47);
  return <CamCtx.Provider value={{ x: x + dx, y: y + dy, z, ox, oy }}><AbsoluteFill style={{ overflow: "hidden", background: "#222" }}>{children}</AbsoluteFill></CamCtx.Provider>;
};
export const Depth = ({ d, src, opacity = 1, blur = 0, children }: { d: number; src?: string; opacity?: number; blur?: number } & Kids) => {
  const c = useContext(CamCtx);
  // never let a pan uncover the edge of a layer
  const cover = 1.008 + Math.max(Math.abs(c.x * d) / (W * Math.min(c.ox, 1 - c.ox)), Math.abs(c.y * d) / (H * Math.min(c.oy, 1 - c.oy)));
  return (
    <AbsoluteFill style={{ transform: `translate(${px(-c.x * d)}, ${px(-c.y * d)}) scale(${Math.max(1.045 + c.z * d, cover).toFixed(5)})`, transformOrigin: `${c.ox * 100}% ${c.oy * 100}%`, opacity, filter: blur ? `blur(${blur}px)` : undefined }}>
      {src ? <Img src={staticFile(`ep02/bw/${src}.png`)} style={{ width: W, height: H }} /> : null}
      {children}
    </AbsoluteFill>
  );
};
export const Sky = ({ a = "#1b1d22", b = "#a3a6ab" }) => <AbsoluteFill style={{ background: `linear-gradient(180deg, ${a} 0%, ${b} 70%)` }} />;
export const Haze = ({ y = 58, o = 0.25 }) => <AbsoluteFill style={{ background: `linear-gradient(180deg, rgba(225,225,225,0) ${y - 18}%, rgba(225,225,225,${o}) ${y}%, rgba(225,225,225,0) ${y + 15}%)` }} />;
export const Snow = ({ n, seed, size, v, blur = 0, o = 0.7, wind = 0 }: { n: number; seed: number; size: [number, number]; v: number; blur?: number; o?: number; wind?: number }) => {
  const t = useT();
  return (
    <svg width={W} height={H} style={{ position: "absolute", filter: blur ? `blur(${blur}px)` : undefined }}>
      {Array.from({ length: n }, (_, i) => {
        const a = rand(seed + i * 3.1), b = rand(seed + i * 7.7), c = rand(seed + i * 1.3), r = (size[0] + (size[1] - size[0]) * c) / 2;
        const y = ((b * (H + 80) + v * (0.7 + 0.6 * c) * t) % (H + 80)) - 40;
        const x = ((((a * W + Math.sin(t * (0.6 + b) + i) * 9 * r + wind * t * (0.7 + 0.6 * c)) % W) + W) % W);
        return <circle key={i} cx={x.toFixed(1)} cy={y.toFixed(1)} r={r.toFixed(2)} fill="#fff" opacity={(o * (0.6 + 0.4 * a)).toFixed(2)} />;
      })}
    </svg>
  );
};
/** Paper grain over everything, plus a soft vignette. */
export const Finish = ({ o = 0.5, v = 0.32 }) => (
  <>
    <AbsoluteFill style={{ mixBlendMode: "multiply", opacity: o }}><Img src={staticFile("ep01/vox/paper.png")} style={{ width: W, height: H }} /></AbsoluteFill>
    <AbsoluteFill style={{ background: `radial-gradient(ellipse 80% 76% at 50% 50%, rgba(0,0,0,0) 58%, rgba(20,18,14,${v}) 100%)` }} />
  </>
);

// ------------------------------------------------------------ puppets
type Rig = Record<string, { w: number; h: number; parts: Record<string, number[]> }>;
const R = rig as unknown as Rig;
export type PupProps = { n: string; x: number; y: number; h: number; at?: number; from?: "drop" | "left" | "right" | "up" | "none"; head?: number; arm?: number; lean?: number; flip?: boolean; seed?: number; dim?: number; off?: number; hop?: number; shadow?: boolean };
/** A jointed cut-out standing with its feet at (x, y). Moves on twos: breathing, small head turns, optional arm. */
export const Pup = ({ n, x, y, h, at = -1, from = "drop", head = 0, arm = 0, lean = 0, flip, seed = 1, dim = 0, off = 1e9, hop = 0, shadow = true }: PupProps) => {
  const t = useT();
  if (t < at || t > off + 0.4) return null;
  const q = twos(t), m = R[n], k = h / m.h, e = from === "none" ? 1 : back(Math.min(1, (t - at) / 0.42)), ex = t > off ? inn((t - off) / 0.4) : 0;
  const dx = from === "left" ? -(1 - e) * 700 : from === "right" ? (1 - e) * 700 : 0;
  const dy = (from === "drop" ? -(1 - e) * 130 : from === "up" ? (1 - e) * (h + 60) : 0) + ex * (h + 80) - Math.abs(Math.sin(q * 7)) * hop;
  const tilt = lean + Math.sin(q * 1.25 + seed * 2) * 0.55 + (1 - e) * (from === "left" ? 9 : -6);
  const nod = head + Math.sin(q * 0.9 + seed * 3.3) * 1.3 + Math.sin(q * 2.3 + seed) * 0.5;
  const swing = arm + Math.sin(q * 1.7 + seed) * 1.6;
  const breathe = 1 + Math.sin(t * 2 + seed) * 0.0035;
  const part = (p: string, deg: number) => m.parts[p] ? <Img key={p} src={staticFile(`ep01/puppets/${n}_${p}.png`)} style={{ position: "absolute", left: 0, top: 0, width: m.w * k, height: h, transform: `rotate(${deg.toFixed(2)}deg)`, transformOrigin: `${m.parts[p][0] * k}px ${m.parts[p][1] * k}px` }} /> : null;
  return (
    <>
      {shadow ? <div style={{ position: "absolute", left: x - m.w * k * 0.55, top: y - h * 0.035, width: m.w * k * 1.2, height: h * 0.07, borderRadius: "50%", background: "radial-gradient(closest-side, rgba(15,15,15,.5), rgba(15,15,15,0))", opacity: e * (1 - ex) }} /> : null}
      <div style={{ position: "absolute", left: x - (m.w * k) / 2, top: y - h, width: m.w * k, height: h, opacity: from === "drop" ? Math.min(1, (t - at) * 9) : 1, transform: `translate(${px(dx)}, ${px(dy)}) rotate(${tilt.toFixed(2)}deg) scale(${flip ? -1 : 1}, ${breathe.toFixed(4)})`, transformOrigin: "50% 100%", filter: `drop-shadow(8px 11px 7px rgba(15,13,10,.42))${dim ? ` brightness(${1 - dim})` : ""}` }}>
        {part("arm", swing)}{part("head", nod)}
        <Img src={staticFile(`ep01/puppets/${n}_body.png`)} style={{ position: "absolute", left: 0, top: 0, width: m.w * k, height: h }} />
      </div>
    </>
  );
};
/** An anonymous office silhouette, hands on head. */
export const Worker = ({ x, y, h, seed, panic }: { x: number; y: number; h: number; seed: number; panic: number }) => {
  const q = twos(useT()), j = Math.sin(q * 9 + seed * 4) * panic, a = 60 * panic;
  const limbs = (w: number, c: string) => (
    <g stroke={c} fill={c} strokeLinecap="round" strokeLinejoin="round" transform={`rotate(${j * 3} 100 400)`}>
      <circle cx={100 + j * 4} cy={56} r={34 + w / 2} strokeWidth={0} />
      <path d="M62 118 Q100 98 138 118 L146 258 L54 258 Z" strokeWidth={14 + w} />
      <path d={`M60 122 L${28 - a * 0.1 + j * 5} ${196 - a * 1.35} L${50 + a * 0.32} ${250 - a * 3.35}`} fill="none" strokeWidth={26 + w} />
      <path d={`M140 122 L${172 + a * 0.1 + j * 5} ${196 - a * 1.35} L${150 - a * 0.32} ${250 - a * 3.35}`} fill="none" strokeWidth={26 + w} />
      <path d={`M80 258 L${74 - j * 8} 396 M120 258 L${126 - j * 8} 396`} strokeWidth={34 + w} />
    </g>
  );
  return <svg width={h * 0.5} height={h} viewBox="0 0 200 420" style={{ position: "absolute", left: x - h * 0.25, top: y - h, overflow: "visible", filter: "drop-shadow(7px 9px 6px rgba(15,13,10,.4))" }}>{limbs(18, CARD)}{limbs(0, "#3a3b3e")}</svg>;
};

// ------------------------------------------------------------ paper stage and props
const DOTS = "radial-gradient(circle, rgba(22,22,22,.55) 27%, rgba(22,22,22,0) 31%)";
/** A tabletop of paper with halftone falloff and a torn ground strip, slowly pushed in. */
export const Stage = ({ tone = "paper", a, b, ground = 0, push = 0.045, children }: { tone?: "paper" | "ink" | "grey"; a: number; b: number; ground?: number; push?: number } & Kids) => {
  const t = useT(), bg = tone === "ink" ? "#1c1c1d" : tone === "grey" ? "#c9c5ba" : PAPER;
  const g = "M0 " + Array.from({ length: 49 }, (_, i) => `${ground + rand(i * 5.3 + a) * 15} L${(i + 1) * 40} `).join("") + `${ground} L${W} ${H} L0 ${H} Z`;
  return (
    <AbsoluteFill style={{ background: bg, overflow: "hidden" }}>
      <AbsoluteFill style={{ backgroundImage: tone === "ink" ? "radial-gradient(circle, rgba(255,255,255,.2) 27%, rgba(255,255,255,0) 31%)" : DOTS, backgroundSize: "13px 13px", opacity: 0.42, WebkitMaskImage: "linear-gradient(200deg, #000 0%, transparent 34%, transparent 70%, #000 108%)", transform: `translate(${-(t - a) * 3}px,0) scale(1.1)` }} />
      <AbsoluteFill style={{ transform: `scale(${iv(t, a, b, 1, 1 + push, lin)})` }}>
        {ground ? <svg width={W} height={H} style={{ position: "absolute", overflow: "visible", filter: "drop-shadow(0 -5px 6px rgba(0,0,0,.25))" }}><path d={g} fill={CARD} /><path d={g} transform="translate(0 13)" fill={tone === "ink" ? "#3a3a3b" : "#d3cbb9"} /></svg> : null}
        {children}
      </AbsoluteFill>
      <Finish o={tone === "ink" ? 0.25 : 0.7} v={0.28} />
    </AbsoluteFill>
  );
};
/** Any prop: pops in at `at`, leaves at `off`, idles on twos. Children are drawn around (0, 0). */
export const Item = ({ x, y, s = 1, at, off = 1e9, r = 0, from = "pop", idle = 1, children }: { x: number; y: number; s?: number; at: number; off?: number; r?: number; from?: "pop" | "drop" | "slap" | "up" | "left" | "right"; idle?: number } & Kids) => {
  const t = useT();
  if (t < at || t > off + 0.25) return null;
  const u = Math.min(1, (t - at) / (from === "slap" ? 0.2 : 0.4)), e = from === "slap" ? out(u) : back(u), o = t > off ? 1 - (t - off) / 0.25 : 1, w = (1 - e);
  const sc = from === "slap" ? 1 + w * 0.9 : from === "pop" ? 0.55 + 0.45 * e : 1;
  const q = twos(t);
  return <div style={{ position: "absolute", left: x, top: y, opacity: Math.min(1, u * 4) * o, transform: `translate(${px(from === "left" ? -w * 900 : from === "right" ? w * 900 : 0)}, ${px(from === "drop" ? -w * 260 : from === "up" ? w * 420 : 0)}) rotate(${(r + w * -7 + Math.sin(q * 1.3 + x) * 0.6 * idle).toFixed(2)}deg) scale(${(s * sc * (0.85 + 0.15 * o)).toFixed(4)})` }}>{children}</div>;
};
/** Words or a number on a strip of cut paper, centred on its position. */
export const Strip = ({ text, size = 92, bg = CARD, c = INK, tilt = -1.5 }: { text: string; size?: number; bg?: string; c?: string; tilt?: number }) => (
  <div style={{ position: "absolute", transform: `translate(-50%,-50%) rotate(${tilt}deg)`, background: bg, color: c, padding: `${size * 0.1}px ${size * 0.32}px ${size * 0.15}px`, whiteSpace: "nowrap", fontFamily: "Inter", fontWeight: 800, fontSize: size, lineHeight: 1.12, letterSpacing: "-0.035em", fontVariantNumeric: "tabular-nums", boxShadow: `${size * 0.09}px ${size * 0.11}px 0 rgba(15,13,10,.3)`, clipPath: undefined }}>{text}</div>
);
export const Svg = ({ w, h = w, children, shadow = true }: { w: number; h?: number; shadow?: boolean } & Kids) => <svg width={w} height={h} viewBox={`${-w / 2} ${-h / 2} ${w} ${h}`} style={{ position: "absolute", left: -w / 2, top: -h / 2, overflow: "visible", filter: shadow ? "drop-shadow(7px 9px 0 rgba(15,13,10,.24))" : undefined }}>{children}</svg>;
const S = { stroke: INK, strokeWidth: 7, strokeLinejoin: "round", strokeLinecap: "round" } as const;

/** The rolling 3D snowball. `turn` in revolutions; `tone` "dk" is debt. */
export const Ball = ({ x, y, r, turn = 0, tone = "bw", shadow = true, o = 1 }: { x: number; y: number; r: number; turn?: number; tone?: "bw" | "dk"; shadow?: boolean; o?: number }) => {
  const i = ((Math.floor(turn * 30) % 30) + 30) % 30, w = r * 2.14;
  return (
    <div style={{ position: "absolute", left: x, top: y, opacity: o }}>
      {shadow ? <div style={{ position: "absolute", left: -r * 1.15, top: r * 0.78, width: r * 2.4, height: r * 0.42, borderRadius: "50%", background: "radial-gradient(closest-side, rgba(15,15,15,.55), rgba(15,15,15,0))" }} /> : null}
      <Img src={staticFile(`ep01/full/bw/ball${tone}_${String(i).padStart(2, "0")}.png`)} style={{ position: "absolute", left: -w / 2, top: -w / 2, width: w, height: w }} />
    </div>
  );
};
export const Coin = ({ r = 46, c = CARD }: { r?: number; c?: string }) => (
  <Svg w={r * 2.4}><circle r={r} fill={c} stroke={INK} strokeWidth={r * 0.13} /><circle r={r * 0.76} fill="none" stroke={INK} strokeWidth={r * 0.05} strokeDasharray={`${r * 0.09} ${r * 0.11}`} /><text textAnchor="middle" y={r * 0.37} fontFamily="Inter" fontWeight={800} fontSize={r * 1.05} fill={INK}>$</text></Svg>
);
/** The snow globe: the TFSA. Whatever is inside keeps growing and nothing outside can melt it. */
export const Globe = ({ r = 250, ball = 0.4, ring = CYAN, turn = 0, tone = "bw" as "bw" | "dk", children }: { r?: number; ball?: number; ring?: string; turn?: number; tone?: "bw" | "dk" } & Kids) => {
  const t = useT();
  return (
    <div style={{ position: "absolute" }}>
      <Svg w={r * 2.4} h={r * 2.9}>
        <path d={`M${-r * 0.72} ${r * 0.72} L${r * 0.72} ${r * 0.72} L${r * 0.88} ${r * 1.22} L${-r * 0.88} ${r * 1.22} Z`} fill={INK} stroke={CARD} strokeWidth={r * 0.035} />
        <rect x={-r * 0.8} y={r * 0.9} width={r * 1.6} height={r * 0.09} fill={ring} />
        <circle r={r} fill="#d9dcdf" stroke={CARD} strokeWidth={r * 0.12} /><circle r={r} fill="#d4d8db" stroke={INK} strokeWidth={r * 0.04} />
      </Svg>
      <div style={{ position: "absolute", left: -r, top: -r, width: 2 * r, height: 2 * r, borderRadius: "50%", overflow: "hidden", background: "linear-gradient(180deg,#8f959b,#e9ebec 75%)" }}>
        {children}
        <div style={{ position: "absolute", left: -r * 0.2, top: r * 1.62, width: r * 2.4, height: r, borderRadius: "50%", background: "linear-gradient(180deg,#fff,#cfd2d5)" }} />
        <Ball x={r} y={r * 1.74 - ball * r * 0.94} r={ball * r} turn={turn} tone={tone} />
        <svg width={2 * r} height={2 * r} style={{ position: "absolute" }}>
          {Array.from({ length: 34 }, (_, i) => { const u = (rand(i * 3.7) + t * (0.05 + 0.05 * rand(i))) % 1; return <circle key={i} cx={2 * r * rand(i * 9.1) + Math.sin(t + i) * 12} cy={2 * r * u} r={2 + 3.4 * rand(i * 2.2)} fill="#fff" opacity={0.9} />; })}
          <path d={`M${r * 0.3} ${r * 0.95} A${r * 0.74} ${r * 0.74} 0 0 1 ${r * 0.95} ${r * 0.28}`} fill="none" stroke="#fff" strokeWidth={r * 0.075} strokeLinecap="round" opacity={0.8} />
        </svg>
      </div>
    </div>
  );
};
export const Calendar = ({ flip = 0, day = "$", accent = CYAN, ticks = 0 }: { flip?: number; day?: string; accent?: string; ticks?: number }) => (
  <>
    <Svg w={330} h={340}>
      <rect x={-140} y={-120} width={280} height={260} rx={14} fill={CARD} {...S} /><rect x={-140} y={-120} width={280} height={62} fill={INK} />
      {[-80, 80].map((x) => <rect key={x} x={x - 9} y={-146} width={18} height={50} rx={9} fill={CARD} {...S} strokeWidth={6} />)}
      {Array.from({ length: 15 }, (_, i) => { const x = -106 + (i % 5) * 53, y = -24 + Math.floor(i / 5) * 54; return i === 7 && !ticks ? <g key={i}><circle cx={x} cy={y} r={25} fill={accent} stroke={INK} strokeWidth={5} /><text x={x} y={y + 12} textAnchor="middle" fontFamily="Inter" fontWeight={800} fontSize={34} fill={INK}>{day}</text></g> : <g key={i}><rect x={x - 13} y={y - 13} width={26} height={26} fill={i < ticks ? accent : "#cfcabd"} />{i < ticks ? <path d={`M${x - 11} ${y} l8 10 l15 -20`} fill="none" stroke={INK} strokeWidth={6} strokeLinecap="round" /> : null}</g>; })}
    </Svg>
    {flip > 0 && flip < 1 ? <div style={{ position: "absolute", left: -140, top: -58, width: 280, height: 198, background: "#efece3", border: `6px solid ${INK}`, boxSizing: "border-box", transformOrigin: "50% 0%", transform: `perspective(900px) rotateX(${flip * 172}deg)`, opacity: flip > 0.85 ? 0 : 1 }} /> : null}
  </>
);
export const Tile = ({ n, on = 0, s = 150 }: { n: number; on?: number; s?: number }) => <div style={{ position: "absolute", left: -s / 2, top: -s / 2, width: s, height: s, background: on ? CYAN : INK, color: on ? INK : CARD, fontFamily: "Inter", fontWeight: 800, fontSize: s * 0.66, lineHeight: `${s}px`, textAlign: "center", boxShadow: "9px 11px 0 rgba(15,13,10,.28)" }}>{n}</div>;
export const Envelope = ({ open = 0, c = CARD }: { open?: number; c?: string }) => <Svg w={300} h={210}>{open > 0 ? <path d={`M-130 -80 L0 ${-80 - 95 * open} L130 -80 Z`} fill="#ddd7c9" {...S} /> : null}<rect x={-130} y={-80} width={260} height={165} fill={c} {...S} /><path d={`M-130 85 L-20 -5 M130 85 L20 -5`} {...S} fill="none" />{open < 0.5 ? <path d="M-130 -80 L0 22 L130 -80" fill="#efeadd" {...S} /> : null}</Svg>;
export const Cup = () => <Svg w={200}><path d="M-52 -52 L52 -52 L40 84 L-40 84 Z" fill={CARD} {...S} /><rect x={-60} y={-74} width={120} height={24} rx={8} fill={INK} /><path d="M-46 -8 L46 -8 L42 38 L-42 38 Z" fill="#b9b2a2" {...S} strokeWidth={5} /></Svg>;
export const Sandwich = () => <Svg w={220} h={160}><path d="M-84 -6 Q-84 -66 0 -66 Q84 -66 84 -6 Z" fill="#cfc7b4" {...S} /><path d="M-92 6 q23 22 46 0 t46 0 t46 0 t46 0" fill="none" {...S} /><rect x={-86} y={22} width={172} height={16} fill={INK} /><rect x={-84} y={38} width={168} height={30} rx={12} fill="#cfc7b4" {...S} /></Svg>;
export const Bag = () => <Svg w={220}><path d="M-34 -48 q0 -52 34 -52 t34 52" fill="none" {...S} /><path d="M-76 -48 L76 -48 L90 92 L-90 92 Z" fill="#a9a294" {...S} /><path d="M-40 -4 h80 M-40 26 h52" {...S} fill="none" /></Svg>;
export const Stroller = () => <Svg w={260}><path d="M-86 -20 A88 88 0 0 1 4 -106 L4 -20 Z" fill={INK} stroke={CARD} strokeWidth={6} /><path d="M-90 -14 L84 -14 Q80 52 10 52 L-26 52 Q-84 52 -90 -14 Z" fill={CARD} {...S} /><path d="M84 -14 L112 -66 L128 -66" fill="none" {...S} />{[-46, 46].map((x) => <g key={x}><circle cx={x} cy={86} r={27} fill={CARD} {...S} /><circle cx={x} cy={86} r={6} fill={INK} /></g>)}</Svg>;
export const HouseIcon = () => <Svg w={260}><path d="M-84 -10 L-84 92 L84 92 L84 -10" fill={CARD} {...S} /><path d="M-112 2 L0 -96 L112 2 Z" fill={INK} stroke={CARD} strokeWidth={6} /><rect x={-22} y={34} width={44} height={58} fill="#a9a294" {...S} strokeWidth={6} /><path d="M0 -34 a14 14 0 1 1 .1 0 M0 -34 v26" stroke={CARD} strokeWidth={7} fill="none" /></Svg>;
export const Blocks = () => <Svg w={260}>{([[-62, 44, "A"], [48, 44, "B"], [-8, -58, "C"]] as const).map(([x, y, l]) => <g key={l} transform={`translate(${x} ${y})`}><rect x={-50} y={-50} width={100} height={100} rx={8} fill={l === "C" ? "#a9a294" : CARD} {...S} /><text textAnchor="middle" y={24} fontFamily="Inter" fontWeight={800} fontSize={68} fill={INK}>{l}</text></g>)}</Svg>;
export const Card = ({ cut = 0 }: { cut?: number }) => <>{[0, 1].map((i) => <div key={i} style={{ position: "absolute", transform: `translate(${(i ? 1 : -1) * cut * 95}px, ${cut * cut * 60}px) rotate(${(i ? 1 : -1) * cut * 16}deg)` }}><Svg w={440} h={280}><clipPath id={`cc${i}`}><path d={cut <= 0.001 ? "M-230 -150 H230 V150 H-230 Z" : i ? "M10 -140 L-22 -40 L18 40 L-10 140 L220 140 L220 -140 Z" : "M10 -140 L-22 -40 L18 40 L-10 140 L-220 140 L-220 -140 Z"} /></clipPath><g clipPath={`url(#cc${i})`}><rect x={-200} y={-122} width={400} height={244} rx={24} fill="#2a2a2c" stroke={CARD} strokeWidth={8} /><rect x={-200} y={-74} width={400} height={50} fill="#0b0b0c" /><rect x={-164} y={6} width={66} height={50} rx={8} fill="#b9b2a2" />{[0, 1, 2, 3].map((k) => <rect key={k} x={-164 + k * 84} y={78} width={66} height={12} fill="#8d8d90" />)}</g></Svg></div>)}</>;
export const Clock = ({ r, t }: { r: number; t: number }) => <Svg w={r * 2.2} shadow={false}><circle r={r} fill={CARD} stroke={INK} strokeWidth={r * 0.1} />{Array.from({ length: 12 }, (_, i) => <line key={i} y1={-r * 0.82} y2={-r * 0.68} stroke={INK} strokeWidth={r * 0.06} transform={`rotate(${i * 30})`} />)}<line y2={-r * 0.45} stroke={INK} strokeWidth={r * 0.11} strokeLinecap="round" transform={`rotate(${t * 30})`} /><line y2={-r * 0.68} stroke={CORAL} strokeWidth={r * 0.07} strokeLinecap="round" transform={`rotate(${t * 360})`} /></Svg>;
/** Coins stacked one per year of $2,400. */
export const Stack = ({ n, c, th = 17, w = 250 }: { n: number; c: string; th?: number; w?: number }) => <svg width={w + 20} height={n * th + 90} style={{ position: "absolute", left: -w / 2 - 10, top: -(n * th + 60), overflow: "visible", filter: "drop-shadow(9px 7px 0 rgba(15,13,10,.22))" }}>{Array.from({ length: Math.ceil(n) }, (_, i) => { const y = n * th + 30 - i * th, x = w / 2 + 10 + (rand(i * 3.3) - 0.5) * 10, last = i === Math.ceil(n) - 1; return <g key={i}><path d={`M${x - w / 2} ${y - th} v${th} a${w / 2} 26 0 0 0 ${w} 0 v${-th}`} fill={i % 2 ? "#dcd5c6" : CARD} stroke={INK} strokeWidth={4} /><ellipse cx={x} cy={y - th} rx={w / 2} ry={26} fill={last ? c : CARD} stroke={INK} strokeWidth={4} /></g>; })}</svg>;
export const Cross = ({ at, w = 330 }: { at: number; w?: number }) => { const t = useT(); return <Svg w={w} shadow={false}>{[1, -1].map((d, i) => <line key={d} x1={-w / 2 * d} y1={-w / 2} x2={-w / 2 * d + w * d * iv(t, at + i * 0.12, at + 0.14 + i * 0.12, 0, 1, out)} y2={-w / 2 + w * iv(t, at + i * 0.12, at + 0.14 + i * 0.12, 0, 1, out)} stroke={CORAL} strokeWidth={t < at + i * 0.12 ? 0 : 30} strokeLinecap="round" />)}</Svg>; };
export const Sheets = ({ at, n = 22, seed = 3, gap = 0 }: { at: number; n?: number; seed?: number; gap?: number }) => {
  const t = useT(), u = twos(t) - at;
  if (u < 0) return null;
  return <>{Array.from({ length: n }, (_, i) => { const a = rand(seed + i * 2.1), b = rand(seed + i * 5.7), vx = (a - 0.5) * 900, vy = -500 - 620 * b, tt = u - b * 1.4; if (tt < 0) return null; const x0 = W * (0.12 + 0.76 * rand(seed + i * 9.3)) + vx * tt * 0.5, o0 = x0 - W / 2, x = gap ? W / 2 - 42 + (i % 2 ? 1 : -1) * (gap + Math.abs(o0) * 0.7) : x0, y = H * 0.8 + vy * tt + 330 * tt * tt; return <div key={i} style={{ position: "absolute", left: x, top: y, width: 84, height: 108, background: i % 4 ? CARD : "#d8d2c4", boxShadow: "5px 6px 5px rgba(0,0,0,.25)", transform: `rotate(${a * 360 + tt * 240 * (a - 0.5)}deg) rotateX(${tt * 200 * b}deg)`, backgroundImage: `repeating-linear-gradient(180deg, transparent 0 14px, #b5b0a4 14px 16px)`, backgroundClip: "content-box", padding: 11, boxSizing: "border-box" }} />; })}</>;
};
// ------------------------------------------------------------ maths, the same as the script's appendix
export const path = (from: number, to: number, r = 0.07) => { const v = [0]; for (let age = 23; age <= 65; age++) v.push(v[v.length - 1] * (1 + r) + (age > from && age <= to ? 2400 : 0)); return v; };
export const MAYA = path(22, 32), DEV = path(32, 65);

// ------------------------------------------------------------ transitions
const TR = 0.5;
export const Shot = ({ a, tr, children }: { a: number; tr: "cut" | "wipe" | "fade" } & Kids) => {
  const f = useCurrentFrame() / FPS, u = Math.min(1, f / TR);
  let body = <AbsoluteFill>{children}</AbsoluteFill>;
  if (tr === "fade" && u < 1) body = <AbsoluteFill style={{ opacity: io(u) }}>{children}</AbsoluteFill>;
  if (tr === "wipe" && u < 1) {
    const x = -120 + (W + 300) * io(u), edge = (o: number, s: number) => `polygon(0 0, ${Array.from({ length: 28 }, (_, i) => `${x + o + rand(i * s + a) * 34}px ${(i * H) / 27}px`).join(", ")}, 0 100%)`;
    body = <><AbsoluteFill style={{ background: "rgba(0,0,0,.35)", clipPath: edge(74, 3.1), filter: "blur(8px)" }} /><AbsoluteFill style={{ background: CARD, clipPath: edge(40, 7.7) }} /><AbsoluteFill style={{ clipPath: edge(0, 4.3) }}>{children}</AbsoluteFill></>;
  }
  return <Start.Provider value={a}>{body}</Start.Provider>;
};
