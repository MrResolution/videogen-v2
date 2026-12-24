// Shots 15-29: how it works, the playbook, the close (2:08-5:31). Times are episode seconds from words.json.
import React from "react";
import { AbsoluteFill, Img, staticFile } from "remotion";
import hill from "../../../../public/ep01/full/hill_points.json";
import { back, Bag, Ball, Calendar, Cam, CARD, Card, Clock, Coin, CORAL, Cup, CYAN, Depth, Envelope, Finish, Globe, H, Haze, INK, inn, Item, iv, lin, money, NAVY, out, Pup, rand, Sheets, Sky, Snow, Stage, Strip, Svg, Tile, twos, useT, W } from "./lib";
import { Drops, Office, Yard } from "./story";
type SV = React.CSSProperties;
const abs = (x: number, y: number, more: SV = {}): SV => ({ position: "absolute", left: x, top: y, ...more });
const Ring = ({ r, w, c, k, turn = 0 }: { r: number; w: number; c: string; k: number; turn?: number }) => <circle r={r} fill="none" stroke={c} strokeWidth={w} strokeDasharray={`${2 * Math.PI * r * k} ${2 * Math.PI * r}`} transform={`rotate(${-90 + turn})`} />;

// ------------------------------------------------------------ 15 returns on returns
const S15 = () => {
  const t = useT(), a = iv(t, 130.3, 131.3), b = iv(t, 131.9, 133.1), z = iv(t, 128.1, 134, 1, 1.12, lin);
  return (
    <Stage tone="ink" a={128.1} b={134}>
      <div style={abs(960, 540, { transform: `scale(${z})` })}>
        <Svg w={1000} shadow={false}><Ring r={222} w={64} c={CYAN} k={a} turn={t * 12} /><Ring r={318} w={112} c="#8bdffa" k={b} turn={-t * 9} />{b > 0 ? Array.from({ length: 24 }, (_, i) => { const u = (t * 0.5 + rand(i)) % 1, an = i * 0.262 + t * 0.3; return <circle key={i} cx={Math.cos(an) * (250 + 170 * u)} cy={Math.sin(an) * (250 + 170 * u)} r={8 * (1 - u)} fill="#fff" opacity={b} />; }) : null}</Svg>
        <Ball x={0} y={0} r={192 * iv(t, 128.2, 128.8, 0.4, 1, back)} turn={t * 0.35} shadow={false} />
      </div>
    </Stage>
  );
};
// ------------------------------------------------------------ 16 $1,000 at 7%
const S16 = () => {
  const t = useT();
  if (t < 147.75) {
    const y1 = iv(t, 137.9, 138.6), y2 = iv(t, 143.6, 144.5), r = 130;
    return (
      <Stage a={133.9} b={147.75} ground={905}>
        <div style={{ ...abs(0, 0), transform: `translateX(${iv(t, 138.4, 139.5, 0, -260) }px)` }}>
          <Ball x={960} y={740} r={r * iv(t, 134.1, 134.6, 0.3, 1, back) + 16 * y1 + 18 * y2} turn={iv(t, 136.6, 139, 0, 0.8) + iv(t, 139.4, 144.5, 0, 1.2)} />
          <Item x={960} y={500} at={134.5} off={141.5} from="slap"><Strip text="$1,000" size={120} /></Item>
          <Item x={960} y={480} at={141.68} from="slap"><Strip text="$1,070" size={128} /></Item>
          <Item x={1410} y={520} at={135.74} off={138.0} from="slap"><Strip text="7%" size={170} bg={CYAN} tilt={3} /></Item>
        </div>
        <Item x={1060 + 0} y={280} at={138.06} off={139.5} from="slap"><Strip text="+$70" size={140} bg={CYAN} tilt={3} /></Item>
        <Item x={1350} y={660} at={139.55} from="right" s={0.9}><Strip text="+$70" size={110} bg={CYAN} tilt={-2} /></Item>
        <Item x={1400} y={400} at={143.72} from="slap"><Strip text="+$74.90" size={150} bg={CYAN} tilt={2} /></Item>
        <div style={abs(1440, 296, { opacity: iv(t, 146.06, 146.2) })}><Svg w={420} h={220} shadow={false}><ellipse rx={330 * iv(t, 146.06, 146.5, 0.7, 1, back)} ry={118} cy={105} cx={-36} fill="none" stroke={CORAL} strokeWidth={13} strokeDasharray={`${iv(t, 146.06, 146.7, 0, 1500)} 1600`} strokeLinecap="round" /></Svg></div>
      </Stage>);
  }
  const g = iv(t, 148.2, 151.3, 0, 30.99, (x) => x), sm = iv(t, 154.5, 155.2), X = (i: number) => 236 + i * 46, S = 690 / 7612;
  return (
    <Stage a={147.75} b={156.2} push={0.03}>
      <svg width={W} height={H} style={{ position: "absolute" }}>
        {Array.from({ length: Math.floor(g) }, (_, i) => { const n = i + 1, e = Math.min(1, back(Math.min(1, (g - n) / 1.4 + 0.25))), h = 1000 * 1.07 ** n * S * e, s = (1000 + 70 * n) * S * sm; return <g key={n}><rect x={X(i)} y={930 - h} width={36} height={h} fill={CYAN} stroke={INK} strokeWidth={4} />{sm > 0 ? <rect x={X(i)} y={930 - s} width={36} height={s} fill={INK} /> : null}</g>; })}
        <line x1={200} x2={1660} y1={930} y2={930} stroke={INK} strokeWidth={8} strokeLinecap="round" />
      </svg>
      {g > 1 ? <Ball x={X(Math.min(29, g - 1)) + 18} y={930 - 1000 * 1.07 ** Math.min(30, g) * S - 24 - 26 * (g / 31)} r={20 + 34 * (g / 31)} turn={g * 0.22} shadow={false} /> : null}
      <Item x={1130} y={235} at={151.35} from="slap"><Strip text="$7,600" size={150} bg={CYAN} /></Item>
      <Item x={1748} y={690} at={155.0} from="slap"><Strip text="$3,100" size={62} bg={INK} c={CARD} tilt={2} /></Item>
    </Stage>
  );
};
// ------------------------------------------------------------ 17 the longer hill
const S17 = () => {
  const t = useT();
  if (t < 160.45) { // the ball on the real hill, fattening every turn
    const u = iv(t, 155.9, 160.7, 0, 1, lin), r = 70 + 190 * u ** 1.6, x = 300 + 1080 * u, y = 790 - 40 * u;
    return (
      <Cam x={iv(t, 156, 160.6, -80, 90)} z={0.12} oy={0.7}>
        <Sky a="#5b5f66" b="#c9ccd0" /><Depth d={0.2} src="hill_bg" /><Haze y={50} /><Depth d={0.7} src="hill_mid" />
        <Finish />
        <Depth d={1.1}><svg width={W} height={H} style={{ position: "absolute", opacity: 0.42 }}>{Array.from({ length: 30 }, (_, i) => { const q = (u * i) / 30, p = (u * (i + 1)) / 30; return <line key={i} x1={300 + 1080 * q} y1={790 - 40 * q + (70 + 190 * q ** 1.6) * 0.86} x2={300 + 1080 * p} y2={790 - 40 * p + (70 + 190 * p ** 1.6) * 0.86} stroke="#565a62" strokeWidth={(70 + 190 * q ** 1.6) * 0.42} strokeLinecap="round" />; })}</svg>
          <Ball x={x} y={y - r * 0.12} r={r} turn={u * 3.1} />
          <div style={abs(x, y - r * 0.12)}><Svg w={700} shadow={false}><Ring r={r * 1.1} w={9 + 9 * u} c={CYAN} k={(u * 3.1) % 1} /></Svg></div></Depth>
        <Depth d={2} src="hill_fg" /><Snow n={26} seed={9} size={[6, 12]} v={120} blur={2} wind={-40} o={0.6} />
      </Cam>);
  }
  const wide = iv(t, 162.2, 165.2), sep = iv(t, 165.3, 166.0), short = iv(t, 165.6, 166.3, 0, 1, back), zoom = 2.7 - 1.7 * wide;
  const du = iv(t, 166.3, 167.5, 0, 1, inn), mu = iv(t, 167.5, 169.5, 0, 1, (x) => x ** 1.3);
  const q2 = (u: number, a: number[], b: number[], c: number[]) => [0, 1].map((k) => (1 - u) ** 2 * a[k] + 2 * u * (1 - u) * b[k] + u * u * c[k]);
  const LH = [[-80, 330], [900, 390], [2020, 690]], SH = [[1210, 196], [1420, 215], [1720, 372]];
  const long = (dy: number) => `M${LH[0][0]} ${LH[0][1] + dy} Q${LH[1][0]} ${LH[1][1] + dy} ${LH[2][0]} ${LH[2][1] + dy} L2020 1500 L-80 1500 Z`;
  const M = q2(0.1 + 0.84 * mu, LH[0], LH[1], LH[2]), D = q2(0.05 + 0.88 * du, SH[0], SH[1], SH[2]), rm = 26 + 128 * mu, rd = 84 + 14 * du;
  const tree = (x: number, y: number, k: number, key: number) => <g key={key} transform={`translate(${x} ${y}) scale(${k})`}><rect x={-7} y={-8} width={14} height={26} fill={INK} /><path d="M0 -150 L36 -84 L-36 -84 Z M0 -108 L48 -40 L-48 -40 Z M0 -66 L60 0 L-60 0 Z" fill="#4b4d51" /><path d="M0 -150 L18 -117 L-18 -117 Z M0 -90 L22 -66 L-22 -66 Z" fill={CARD} /></g>;
  return (
    <Stage tone="grey" a={160.45} b={169.3} push={0.02}>
      {t > 165.6 ? <div style={abs(0, 0, { transform: `translateY(${(1 - short) * 760 + 36}px)` })}>
        <svg width={W} height={H} style={{ position: "absolute", filter: "drop-shadow(0 -6px 7px rgba(0,0,0,.25))" }}><path d="M860 1300 Q960 205 1190 196 L1210 196 Q1420 215 1720 372 Q1850 440 2000 455 L2000 1300 Z" fill={CARD} /><path d="M874 1300 Q974 221 1192 212 L1210 212 Q1420 231 1716 388 Q1850 457 2000 472 L2000 1300 Z" fill="#a39e90" />{tree(1120, 330, 0.62, 1)}{tree(1300, 400, 0.8, 2)}{tree(1600, 470, 0.66, 3)}</svg>
        <Pup n="dev_22" x={1130} y={222} h={205} from="none" seed={2} /><Ball x={D[0]} y={D[1] - rd * 0.86} r={rd} turn={du * 1.1} />
      </div> : null}
      <div style={abs(0, 0, { width: W, height: H, transform: `translateY(${300 * sep}px) scale(${zoom})`, transformOrigin: "110px 335px" })}>
        <svg width={W} height={H} style={{ position: "absolute", overflow: "visible", filter: "drop-shadow(0 -7px 7px rgba(0,0,0,.25))" }}><path d={long(0)} fill={CARD} /><path d={long(15)} fill="#d6cfbf" />{Array.from({ length: 11 }, (_, i) => { const p = q2(0.08 + i * 0.09, LH[0], LH[1], LH[2]); return tree(p[0] + 40, p[1] + 150 + 70 * rand(i), 0.7 + rand(i * 4) * 0.55, i); })}</svg>
        {t > 167.4 ? <Pup n="maya_22" x={100} y={356} h={215} at={167.45} from="drop" seed={3} flip /> : null}
        <Ball x={M[0]} y={M[1] - rm * 0.86} r={rm} turn={mu * 5} />
      </div>
    </Stage>
  );
};
// ------------------------------------------------------------ 18 is 7% real?
const Market = () => <Svg w={760} h={640}><path d="M-340 -110 L0 -290 L340 -110 Z" fill={CARD} stroke={INK} strokeWidth={9} strokeLinejoin="round" /><path d="M-230 -130 L0 -250 L230 -130 Z" fill="#b9b3a5" stroke={INK} strokeWidth={6} /><rect x={-330} y={-108} width={660} height={44} fill={INK} />{[-265, -160, -53, 53, 160, 265].map((x) => <g key={x}><rect x={x - 27} y={-62} width={54} height={270} fill={CARD} stroke={INK} strokeWidth={7} />{[-10, 6].map((d) => <line key={d} x1={x + d} x2={x + d} y1={-50} y2={196} stroke="#a9a294" strokeWidth={6} />)}</g>)}<rect x={-320} y={208} width={640} height={36} fill="#b9b3a5" stroke={INK} strokeWidth={7} /><rect x={-360} y={244} width={720} height={40} fill={CARD} stroke={INK} strokeWidth={7} /></Svg>;
const S18 = () => {
  const t = useT();
  if (t < 179.2) {
    const k = iv(t, 173.9, 178.5, 0, 1, lin), N = 110, f = (u: number) => 1010 - 640 * (1.028 ** (u * 100) - 1) / (1.028 ** 100 - 1) - 26 * Math.sin(u * 41) * (0.3 + u) - 16 * Math.sin(u * 97) - (u > 0.28 && u < 0.36 ? -60 * Math.sin(((u - 0.28) / 0.08) * Math.PI) : 0);
    return (
      <Stage a={169.3} b={179.2} ground={905}>
        <Item x={960 + iv(t, 172.7, 173.4, 0, -470)} y={600} at={171.5} from="up" idle={0.2}><Market /></Item>
        <Item x={960} y={430} at={170.14} off={171.55} from="slap"><Strip text="7%?" size={300} bg={CYAN} tilt={-3} /></Item>
        <Pup n="dev_22" x={330} y={1120} h={860} at={169.4} off={171.5} from="left" head={-6} seed={2} />
        <svg width={W} height={H} style={{ position: "absolute" }}>{k > 0 ? [[INK, 21], [CYAN, 13]].map(([c, w]) => <polyline key={c as string} points={Array.from({ length: Math.floor(N * k) + 1 }, (_, i) => `${900 + (i / N) * 930},${f(i / N) - 120}`).join(" ")} fill="none" stroke={c as string} strokeWidth={w as number} strokeLinejoin="round" strokeLinecap="round" />) : null}</svg>
        <Item x={1230} y={330} at={176.72} from="slap"><Strip text="10%" size={210} tilt={-3} /></Item>
        <div style={{ position: "absolute", left: 0, right: 0, bottom: 0, height: 74, background: INK, overflow: "hidden" }}><div style={{ whiteSpace: "nowrap", transform: `translateX(${-(t - 169) * 150}px)` }}>{Array.from({ length: 60 }, (_, i) => <span key={i} style={{ display: "inline-block", margin: "21px 26px", width: 0, height: 0, borderLeft: "17px solid transparent", borderRight: "17px solid transparent", ...(rand(i * 3) > 0.42 ? { borderBottom: `29px solid ${CARD}` } : { borderTop: `29px solid #77787b` }) }} />)}</div></div>
      </Stage>);
  }
  const gone = (i: number) => iv(t, 179.7 + i * 0.13, 180.5 + i * 0.13, 0, 1, inn), real = t > 181.5;
  return (
    <Stage a={179.2} b={187} ground={905}>
      {!real ? <>{Array.from({ length: 10 }, (_, i) => { const u = i > 6 ? gone(9 - i) : 0; return <div key={i} style={abs(320 + i * 142, 640 + u * 700, { transform: `rotate(${u * 60}deg)`, opacity: 1 - u * 0.6 })}><Svg w={150} h={420}><rect x={-58} y={-190} width={116} height={380} fill={i > 6 ? CORAL : CYAN} stroke={INK} strokeWidth={8} /></Svg></div>; })}
        <Item x={960} y={250} at={179.2} off={180.85} idle={0.5}><Strip text="10%" size={190} /></Item><Item x={740} y={250} at={180.9} from="slap"><Strip text="7%" size={230} bg={CYAN} /></Item></>
        : <><Item x={620} y={520} at={181.55} idle={0.5}><Globe r={300} ball={0.62} turn={t * 0.2} /></Item><Item x={620} y={160} at={182.1} from="slap"><Strip text="$309,000" size={110} bg={CYAN} /></Item>
          {t > 183.4 ? <><svg width={W} height={H} style={{ position: "absolute" }}><path d="M970 540 L1130 540 M1090 500 L1134 540 L1090 580" fill="none" stroke={INK} strokeWidth={18} strokeLinecap="round" strokeLinejoin="round" strokeDasharray="400" strokeDashoffset={iv(t, 183.5, 183.9, 400, 0)} /></svg><Item x={1410} y={600} s={1.9} at={183.7} from="drop"><Bag /></Item><Item x={1640} y={730} s={1.4} at={184.9} from="drop"><Cup /></Item><Item x={1410} y={330} s={1.1} at={185.6} from="drop"><Coin r={74} c={CYAN} /></Item></> : null}</>}
    </Stage>
  );
};
// ------------------------------------------------------------ 19 an average, not a promise
const DEC = [0.3, 1.45, 0.75, 0.12, 1.3, -0.22, 1.6, 1.2, 0.05, 1.38];
const S19 = () => {
  const t = useT(), avg = DEC.reduce((a, b) => a + b, 0) / 10, shown = (i: number) => iv(t, 187.1 + i * 0.13, 187.6 + i * 0.13, 0, 1, back);
  const great = iv(t, 189.4, 189.8) * iv(t, 190.8, 191.0, 1, 0), flat = iv(t, 190.9, 191.1) * iv(t, 191.9, 192.2, 1, 0), dip = iv(t, 192.4, 192.8), Y0 = 800;
  return (
    <Stage a={186.9} b={196.8}>
      <svg width={W} height={H} style={{ position: "absolute" }}>
        {DEC.map((d, i) => { const h = d * 330 * shown(i), hi = d > 1 ? great : d < 0.4 ? Math.max(flat, d < 0 ? dip : 0) : 0, mute = Math.max(great, flat, dip) * (1 - hi); return <rect key={i} x={170 + i * 118} y={h > 0 ? Y0 - h : Y0} width={88} height={Math.abs(h) + 5} fill={d < 0 ? CORAL : d > 1 ? CYAN : "#8b8c8f"} stroke={INK} strokeWidth={6} opacity={1 - 0.62 * mute} />; })}
        <line x1={130} x2={1370} y1={Y0} y2={Y0} stroke={INK} strokeWidth={8} strokeLinecap="round" />
        <line x1={130} x2={130 + 1240 * Math.max(iv(t, 187.4, 188.3), 0)} y1={Y0 - avg * 330} y2={Y0 - avg * 330} stroke={INK} strokeWidth={9 + 6 * iv(t, 194.9, 195.6)} strokeDasharray="30 18" />
      </svg>
      <Pup n="maya_22" x={1620} y={1130} h={930} at={187.3} from="right" seed={6} head={iv(t, 192.8, 193.2, 0, -5) + iv(t, 194.2, 194.6, 0, 6)} />
    </Stage>
  );
};
// ------------------------------------------------------------ 20 the Rule of 72
const S20 = () => {
  const t = useT(), dbl = iv(t, 202.2, 202.65, 0, 1, back), ans = t > 204.4;
  return (
    <Stage tone="ink" a={196.7} b={205.7}>
      <Item x={960 - iv(t, 200.2, 200.6, 0, 310)} y={330} at={198.4} from="slap"><Strip text="72" size={290} bg={CYAN} tilt={-3} /></Item>
      <Item x={1045} y={330} at={200.35} from="slap"><Svg w={170} shadow={false}><line x1={-55} x2={55} stroke={CARD} strokeWidth={20} strokeLinecap="round" /><circle cy={-48} r={14} fill={CARD} /><circle cy={48} r={14} fill={CARD} /></Svg></Item>
      <Item x={1355} y={330} at={200.75} off={203.35}><Svg w={250} shadow={false}><rect x={-105} y={-125} width={210} height={250} fill="none" stroke={CARD} strokeWidth={9} strokeDasharray="22 15" /></Svg></Item>
      <Item x={1355} y={330} at={203.44} from="slap"><Strip text="7" size={290} tilt={3} /></Item>
      <Ball x={960 - 150 * dbl} y={760} r={120} turn={t * 0.3} shadow={false} />{dbl > 0 ? <Ball x={960 + 150 * dbl} y={760} r={120} turn={-t * 0.3} shadow={false} /> : null}
      {ans ? <Item x={960} y={770} at={204.5} from="slap"><Strip text="10 years" size={190} bg={CYAN} /></Item> : null}
    </Stage>
  );
};
// ------------------------------------------------------------ 21-25 the playbook
const S21 = () => <Stage a={205.6} b={209.75} ground={905}><Pup n="maya_22" x={430} y={1120} h={960} at={205.8} from="left" seed={1} flip head={4} />{[0, 1, 2, 3].map((i) => <Item key={i} x={1000 + (i % 2) * 380} y={330 + Math.floor(i / 2) * 330} at={206.5 + i * 0.36} from="slap"><Tile n={i + 1} s={250} on={i % 3 === 0 ? 1 : 0} /></Item>)}</Stage>;
const Num = ({ n, at }: { n: number; at: number }) => { const t = useT(), k = iv(t, at + 0.75, at + 1.25); return t < at ? null : <div style={abs(960 + (150 - 960) * k, 520 + (150 - 520) * k, { transform: `scale(${(1 - 0.62 * k) * iv(t, at, at + 0.2, 1.7, 1, out)})` })}><Tile n={n} s={330} on={1} /></div>; };
const S22 = () => {
  const t = useT(), u = iv(t, 210.6, 217.0, 0, 1, lin), dbl = iv(t, 217.1, 217.7, 0, 1, back), cut = iv(t, 219.9, 220.5, 0, 1, out), r = (90 + 110 * u) * (1 + 0.41 * dbl), x = 2100 - 760 * u, hit = iv(t, 217.1, 217.2) * iv(t, 217.3, 217.9, 1, 0);
  return (
    <Stage tone="grey" a={209.7} b={223.8} ground={905}>
      <div style={{ transform: `translate(${Math.sin(t * 70) * 9 * hit}px, ${Math.cos(t * 60) * 9 * hit}px)` }}>
        {t > 210.0 ? <Pup n="maya_22" x={420 - 50 * u * (1 - cut)} y={1110} h={850} at={210.05} from="left" seed={3} flip lean={-5 * u * (1 - cut)} head={-6 * u * (1 - cut) + 5 * cut} /> : null}
        {t < 219.9 ? (t > 210.6 ? <Ball x={x} y={930 - r * 0.92} r={r} turn={-u * 3.2 - (t > 217 ? (t - 217) * 0.4 : 0)} tone="dk" /> : null) : Array.from({ length: 34 }, (_, i) => { const q = t - 219.9, a = i * 1.7, v = 380 + 720 * rand(i); return <div key={i} style={{ transform: `translate(${Math.cos(a) * v * q}px, ${Math.sin(a) * v * q * 0.7 + 900 * q * q}px)` }}><Ball x={1340} y={650} r={18 + 44 * rand(i * 3)} turn={rand(i) + q} tone="dk" shadow={false} /></div>; })}
        <Item x={980} y={330} at={215.3} from="slap" r={-5}><Card cut={cut} /></Item>
        <Item x={1290} y={185} at={216.14} off={219.8} from="slap"><Strip text="20%" size={150} bg={CORAL} tilt={3} /></Item>
        {t > 218.7 && t < 219.9 ? [0, 1, 2, 3].map((i) => <Item key={i} x={655 + i * 128} y={660} s={0.4} at={218.76 + i * 0.12} from="drop"><Calendar accent={CORAL} /></Item>) : null}
        {cut > 0.5 ? <Item x={980} y={740} at={221.2} from="slap"><Svg w={300} shadow={false}><circle r={120} fill={CYAN} stroke={INK} strokeWidth={9} /><path d="M-56 4 L-14 46 L62 -44" fill="none" stroke={INK} strokeWidth={26} strokeLinecap="round" strokeLinejoin="round" /></Svg></Item> : null}
      </div>
      <Num n={1} at={209.75} />
    </Stage>
  );
};
const S23 = () => {
  const t = useT();
  if (t < 231.2) {
    const lift = iv(t, 230.2, 230.9, 0, 1, back);
    return (
      <Stage a={223.7} b={231.2} ground={905}>
        <Item x={960} y={520} at={225.0} idle={0.4}><Globe r={330} ball={iv(t, 226.8, 229, 0.25, 0.5) * (1 - lift)} turn={t * 0.3} /></Item>
        {t > 227.9 && t < 230.2 ? Array.from({ length: 9 }, (_, i) => { const at = 227.95 + i * 0.24, u = (t - at) / 0.42; if (u < 0) return null; const a = -2.6 + (i * 1.17) % 2.1, R = u < 1 ? 1050 - 670 * u : 380 + 640 * (u - 1), b = a + (u > 1 ? (u - 1) * 0.35 * (i % 2 ? 1 : -1) : 0); return <div key={i} style={abs(960 + Math.cos(b) * R * 1.15, 520 + Math.sin(b) * R, { opacity: u > 1 ? Math.max(0, 1 - (u - 1) * 0.7) : 1, transform: `rotate(${u * 200}deg)` })}><Svg w={100} shadow={false}><path d="M-34 -30 L30 -38 L40 26 L-28 36 Z" fill={CORAL} stroke={INK} strokeWidth={7} strokeLinejoin="round" /></Svg></div>; }) : null}
        {t > 227.9 ? <div style={abs(960, 520)}><Svg w={820} shadow={false}><circle r={378} fill="none" stroke={CYAN} strokeWidth={14} opacity={0.4 + 0.6 * Math.abs(Math.sin(t * 13)) * (t < 230.2 ? 1 : 0.2)} /></Svg></div> : null}
        {lift > 0 ? <><Ball x={960 + 480 * lift} y={600 + 100 * lift} r={165} turn={lift} /></> : null}
        <Num n={2} at={223.8} />
      </Stage>);
  }
  if (t < 238.35) {
    const a = iv(t, 235.6, 236.8), Ht = 640;
    return (
      <Stage a={231.2} b={238.35} ground={905}>
        <div style={abs(960, 560)}><Svg w={420} h={760}><rect x={-150} y={-330} width={300} height={Ht} fill={CARD} stroke={INK} strokeWidth={10} /><rect x={-145} y={305 - (Ht - 10) * 0.32 * a} width={290} height={(Ht - 10) * 0.32 * a} fill={CYAN} />{Array.from({ length: 14 }, (_, i) => <line key={i} x1={-150} x2={-150 + (i % 5 ? 26 : 52)} y1={310 - (i + 1) * 42.6} y2={310 - (i + 1) * 42.6} stroke={INK} strokeWidth={5} />)}</Svg></div>
        <Item x={1420} y={250} at={233.02} from="slap"><Strip text="$7,500" size={150} tilt={2} /></Item><Item x={1370} y={765} at={235.7} from="slap"><Strip text="$2,400" size={130} bg={CYAN} /></Item>
        <Pup n="maya_22" x={430} y={1110} h={860} at={235.0} from="left" seed={2} flip head={iv(t, 237.3, 237.6, 0, 5)} />
        <div style={abs(150, 150, { transform: "scale(.38)" })}><Tile n={2} s={330} on={1} /></div>
      </Stage>);
  }
  const drop = iv(t, 244.3, 244.9, 0, 1, inn);
  return (
    <Stage a={238.35} b={247.3} ground={905}>
      <Pup n="maya_22" x={330} y={1110} h={800} at={238.5} from="left" seed={2} flip />
      <Item x={1600} y={690} at={238.8} from="right" idle={0.2}><Svg w={430} h={560}><rect x={-150} y={-250} width={300} height={470} fill="#8b8c8f" stroke={INK} strokeWidth={9} />{Array.from({ length: 12 }, (_, i) => <rect key={i} x={-116 + (i % 3) * 86} y={-214 + Math.floor(i / 3) * 84} width={58} height={50} fill={CARD} stroke={INK} strokeWidth={5} />)}<rect x={-40} y={130} width={80} height={90} fill={INK} /></Svg></Item>
      <Item x={960} y={640} at={240.2} idle={0.4}><Globe r={250} ball={0.28 + 0.2 * drop} turn={t * 0.2} /></Item>
      {[0, 1, 2].map((i) => { const pair = iv(t, 242.2 + i * 0.4, 242.7 + i * 0.4, 0, 1, back); return <React.Fragment key={i}>
        {drop < 1 ? <Item x={650 + iv(t, 241.0, 241.7, 0, 200) + 40 * drop} y={170 + i * 78 + drop * 330} at={239.3 + i * 0.22} from="left"><Coin r={56} c={CYAN} /></Item> : null}
        {drop < 1 && pair > 0 ? <div style={abs(1600 - (1600 - 1070) * pair - 40 * drop, 170 + i * 78 + drop * 330)}><Coin r={56} /></div> : null}</React.Fragment>; })}
      <div style={abs(150, 150, { transform: "scale(.38)" })}><Tile n={2} s={330} on={1} /></div>
      {t > 244.8 ? <Item x={960} y={215} at={244.8} from="slap"><Strip text="×2" size={210} bg={CYAN} /></Item> : null}
    </Stage>
  );
};
const S24 = () => {
  const t = useT(), belt = (t - 248) * 190;
  if (t < 254.8) return (
    <Stage tone="grey" a={247.3} b={254.8} ground={905}>
      <Item x={420} y={430} at={248.3} from="drop"><div style={{ transform: "scale(1.2)" }}><Calendar flip={t > 249.5 ? ((t - 249.5) / 1.5) % 1 : 0} /></div></Item>
      <svg width={W} height={H} style={{ position: "absolute" }}><rect x={330} y={742} width={1290} height={48} rx={24} fill={INK} />{Array.from({ length: 24 }, (_, i) => { const x = 350 + ((i * 54 + belt) % 1250); return <rect key={i} x={x} y={748} width={26} height={9} fill="#77787b" />; })}{[380, 780, 1180, 1570].map((x) => <circle key={x} cx={x} cy={790} r={26} fill={CARD} stroke={INK} strokeWidth={8} />)}</svg>
      {[249.6, 251.1, 252.6].map((a) => { const u = iv(t, a, a + 1.5, 0, 1, lin); return u > 0 && u < 1 ? <div key={a} style={abs(430 + 740 * u, u < 0.12 ? 560 + 130 * (u / 0.12) : 690 - (u > 0.8 ? 260 * Math.sin(((u - 0.8) / 0.2) * 1.5) : 0))}><Coin r={52} c={CYAN} /></div> : null; })}
      <Item x={1250} y={490} at={248.5} idle={0.4} s={0.86}><Globe r={250} ball={0.26 + 0.07 * Math.max(0, Math.floor((t - 249.6) / 1.5))} turn={t * 0.3} /></Item>
      {t > 253.3 ? <><Item x={1690} y={620} s={1.7} at={253.35} from="right"><Bag /></Item></> : null}
      <Num n={3} at={247.35} />
    </Stage>);
  const ticks = Math.floor(iv(t, 256.9, 258.6, 0, 15.9, lin));
  return (
    <Stage a={254.8} b={259.2} ground={905}>
      {t < 256.6 ? <><Item x={960} y={400} at={255.2} from="slap"><Strip text="$50" size={300} bg={CYAN} /></Item><Ball x={960} y={795} r={90 + 26 * iv(t, 255.7, 256.1, 0, 1, back)} turn={t * 0.4} /></> : <Item x={960} y={500} s={2} at={256.6}><Calendar ticks={Math.max(1, ticks)} /></Item>}
      <div style={abs(150, 150, { transform: "scale(.38)" })}><Tile n={3} s={330} on={1} /></div>
    </Stage>
  );
};
const S25 = () => {
  const t = useT();
  if (t >= 282.75) { const quiet = t > 285.9; return <Office crash={283.6} x={iv(t, 282.7, 287.4, -30, 10)} z={iv(t, 282.7, 287.4, 0.05, 0.36)} shake={(quiet ? 0 : 6) * iv(t, 283.7, 283.9)} panic={quiet ? 0.2 : iv(t, 283.8, 284.1)} dim={iv(t, 285.0, 286.0)} workers><Pup n="maya_22" x={960} y={1130} h={760} from="none" seed={8} head={iv(t, 286.1, 286.5, 0, -4)} /></Office>; }
  const shave = iv(t, 268.9, 272.8), back2 = iv(t, 278.2, 281.6), full = 300, r = full * Math.sqrt(1 - 0.5 * shave + 0.46 * back2), low = t > 276.6;
  return (
    <Stage tone={low ? "paper" : "grey"} a={259.1} b={282.75} ground={905} push={0.03}>
      {t > 262 && t < 268.4 ? <Pup n="maya_22" x={330} y={1110} h={820} at={263.6} from="left" seed={5} flip head={-4} /> : null}
      <div style={abs(0, 0, { opacity: iv(t, 262.0, 262.4) })}>
        {shave > 0.02 ? <div style={abs(960, 600)}><Svg w={700} shadow={false}><circle r={full * 1.0} fill="none" stroke={INK} strokeWidth={7} strokeDasharray="24 18" opacity={0.7} /></Svg></div> : null}
        <Ball x={960} y={600 + (full - r) * 0.92} r={r} turn={t * (shave > 0 && shave < 1 ? 0.7 : 0.16)} />
        {shave > 0 && shave < 1 ? Array.from({ length: 34 }, (_, i) => { const u = (t * 1.5 + rand(i)) % 1; return <div key={i} style={abs(960 + r * 0.8 + 560 * u, 460 - 180 * u * rand(i * 5) + 560 * u * u, { width: 30 * (1 - u * 0.5), height: 11, borderRadius: 9, background: "#fff", border: "2px solid #777", transform: `rotate(${i * 50 + u * 400}deg)`, opacity: 1 - u })} />; }) : null}
      </div>
      {t < 276.6 ? <Item x={1390 - 80 * shave} y={430 + 60 * shave} at={265.02} from="right" idle={shave > 0 && shave < 1 ? 5 : 0.5}><Svg w={460} h={260}><path d="M-190 -40 L120 -40 L120 34 L-190 34 Z" fill="#8b8c8f" stroke={INK} strokeWidth={8} /><path d="M-190 34 L120 34 L104 60 L-206 60 Z" fill={CARD} stroke={INK} strokeWidth={7} /><path d="M120 -26 L220 -44 L220 26 L120 22 Z" fill={INK} /></Svg><div style={abs(-30, -4)}><Strip text="2%" size={96} bg={CORAL} tilt={-2} /></div></Item> : null}
      <Item x={960} y={175} at={269.8} off={276.5} from="slap"><Strip text={money(iv(t, 270.5, 272.6, 300000, 150000), 1000)} size={150} bg={t > 272.6 ? CORAL : CARD} /></Item>
      {t > 275.5 && t < 276.6 ? <Pup n="dev_22" x={330} y={1110} h={880} at={275.55} from="left" seed={4} flip hop={14} /> : null}
      <Item x={1450} y={330} at={279.76} from="slap"><Strip text="0.2%" size={170} bg={CYAN} tilt={3} /></Item>
      <Num n={4} at={259.25} />
    </Stage>
  );
};
// ------------------------------------------------------------ 26 the whole playbook
const S26 = () => {
  const t = useT(), at = [287.74, 289.04, 290.22, 291.18];
  const art = [<div key={0} style={{ transform: "scale(.62)" }}><Card cut={iv(t, 288.2, 288.6)} /></div>, <div key={1} style={{ transform: "scale(.46) translateY(-26px)" }}><Globe r={250} ball={0.42} turn={t * 0.3} /></div>, <div key={2} style={{ transform: "scale(.74)" }}><Calendar flip={t > 290.6 && t < 292 ? ((t - 290.6) / 0.7) % 1 : 0} /></div>, <div key={3}><Strip text="0.2%" size={96} bg={CYAN} /></div>];
  return <Stage a={287.4} b={294.1} push={0.05}>{at.map((a, i) => <Item key={i} x={560 + (i % 2) * 800} y={300 + Math.floor(i / 2) * 470} at={a} from="slap"><Svg w={720} h={420}><rect x={-340} y={-195} width={680} height={390} fill={CARD} stroke={INK} strokeWidth={8} /></Svg><div style={abs(-270, -125)}><Tile n={i + 1} s={104} on={t > 292.5 ? 1 : 0} /></div><div style={abs(50, 5)}>{art[i]}</div></Item>)}</Stage>;
};
// ------------------------------------------------------------ 27-28 the backyard, forty years on, and the brand
const S27 = () => {
  const t = useT(), push = iv(t, 298.6, 302), roll = iv(t, 296.4, 302.5, 0, 1, lin);
  return (
    <Yard z={iv(t, 294, 302.4, 0.0, 0.12) + 0.14 * push} x={iv(t, 294, 302.4, 30, -20)} y={24 * push} sm={[-1, -1, -1]}>
      <Pup n="maya_65" x={1190} y={975} h={600} at={294.3} seed={3} arm={-6 * push + 5 * Math.sin(t * 2.6) * push} head={3 * push} />
      <Pup n="dev_65" x={1510} y={980} h={630} at={297.0} from="right" seed={6} />
      <Pup n="grandkid" x={620 + 150 * roll} y={1000} h={395} at={295.6} seed={1} lean={2.2 * Math.sin(t * 4.2)} hop={5} />
    </Yard>
  );
};
const S28 = () => {
  const t = useT(), p = iv(t, 303.1, 303.9);
  return (
    <>
      <Yard z={0.26} x={-20} y={24} sm={[-1, -1, -1]}><Pup n="maya_65" x={1190} y={975} h={600} from="none" seed={3} /><Pup n="dev_65" x={1510} y={980} h={630} from="none" seed={6} /><Pup n="grandkid" x={770} y={1000} h={395} from="none" seed={1} lean={2.2 * Math.sin(t * 4.2)} hop={5} /></Yard>
      <AbsoluteFill style={{ background: NAVY, transform: `translateY(${(1 - p) * 104}%)` }}>
        <AbsoluteFill style={{ background: `radial-gradient(ellipse 60% 60% at 50% 42%, rgba(5,191,246,.2), rgba(5,191,246,0))` }} />
        <Snow n={60} seed={4} size={[3, 7]} v={46} o={0.4} wind={14} />
        {t > 307.2 && t < 312 ? <Sheets at={307.3} n={34} seed={9} gap={370} /> : null}
        <Item x={960} y={420} at={303.72} idle={0}><div style={{ position: "absolute", left: -190, top: -190, width: 380, height: 380, background: "#fff", borderRadius: 34, boxShadow: "0 24px 60px rgba(0,0,0,.35)", display: "flex", alignItems: "center", justifyContent: "center" }}><Img src={staticFile("logo.png")} style={{ width: 300, height: 300 }} /></div></Item>
        <Item x={960} y={745} at={304.2} from="up" idle={0}><div style={{ position: "absolute", transform: "translate(-50%,-50%)", fontFamily: "Inter", fontWeight: 800, fontSize: 118, letterSpacing: "-0.04em", color: "#fff", whiteSpace: "nowrap" }}>{t > 314.3 ? <>finel<span style={{ color: CYAN }}>.ai</span></> : "Finel AI"}</div></Item>
        <Item x={960} y={905} at={313.6} from="up" idle={0}><div style={{ position: "absolute", transform: "translate(-50%,-50%)", background: CYAN, color: NAVY, fontFamily: "Inter", fontWeight: 700, fontSize: 46, padding: "20px 46px", borderRadius: 999, whiteSpace: "nowrap" }}>Book a consultation</div></Item>
      </AbsoluteFill>
    </>
  );
};
// ------------------------------------------------------------ 29 the end card
const S29 = () => {
  const t = useT(), q = twos(t), press = iv(t, 318.9, 319.0) * iv(t, 319.05, 319.25, 1, 0), done = t > 319.05, cx = iv(t, 318.2, 318.9, 1500, 700), cy = iv(t, 318.2, 318.9, 1000, 470);
  return (
    <AbsoluteFill style={{ background: NAVY }}>
      <AbsoluteFill style={{ background: "radial-gradient(ellipse 55% 60% at 74% 48%, rgba(5,191,246,.22), rgba(5,191,246,0))" }} />
      <Snow n={90} seed={14} size={[3, 8]} v={52} o={0.45} wind={12} />
      <Pup n="maya_22" x={1290} y={960} h={800} at={316.3} from="up" seed={2} shadow={false} head={iv(t, 324.6, 325, 0, 5)} /><Pup n="dev_22" x={1620} y={960} h={830} at={316.7} from="up" seed={5} shadow={false} head={iv(t, 325, 325.4, 0, -5)} />
      <div style={abs(0, 948, { width: W, height: 132, background: "#161f2b" })} />
      <Item x={600} y={430} at={318.02} idle={0}><div style={{ position: "absolute", transform: `translate(-50%,-50%) scale(${1 - 0.08 * press})`, background: done ? CARD : CYAN, color: NAVY, fontFamily: "Inter", fontWeight: 800, fontSize: 92, letterSpacing: "-0.03em", padding: "30px 72px 36px", borderRadius: 24, whiteSpace: "nowrap", boxShadow: "0 16px 40px rgba(0,0,0,.35)" }}>{done ? "Subscribed" : "Subscribe"}</div></Item>
      {t > 318.2 && t < 320 ? <div style={abs(cx, cy, { transform: `scale(${1 - 0.12 * press})` })}><Svg w={120} shadow={false}><path d="M-26 -44 L-26 34 L-6 16 L10 50 L26 42 L10 10 L36 8 Z" fill="#fff" stroke={INK} strokeWidth={6} strokeLinejoin="round" /></Svg></div> : null}
      <Item x={600} y={700} at={323.5} from="up"><Svg w={640} h={250} shadow={false}><path d="M-290 -100 L290 -100 L290 60 L-170 60 L-215 112 L-220 60 L-290 60 Z" fill={CARD} strokeLinejoin="round" />{[0, 1, 2].map((i) => <circle key={i} cx={-70 + i * 70} cy={-20 + Math.sin(q * 7 - i) * 11} r={19} fill={i === 1 ? CORAL : i ? NAVY : CYAN} />)}</Svg></Item>
      <div style={abs(110, 968, { width: 1700, fontFamily: "Inter", fontSize: 24, lineHeight: 1.42, color: "rgba(255,255,255,.86)" })}>General education, not personal financial advice. Returns are historical averages and are not guaranteed; investments can lose value. Check your own TFSA room with the CRA, and talk to a licensed professional about your situation.</div>
      <AbsoluteFill style={{ background: "#000", opacity: iv(t, 330.2, 331) }} />
    </AbsoluteFill>
  );
};
export const EXPLAIN: [number, "cut" | "wipe" | "fade", React.FC][] = [[128.0, "cut", S15], [133.8, "wipe", S16], [155.9, "wipe", S17], [169.2, "wipe", S18], [186.8, "wipe", S19], [196.6, "wipe", S20], [205.5, "wipe", S21], [209.65, "cut", S22], [223.6, "wipe", S23], [247.2, "wipe", S24], [259.05, "wipe", S25], [287.35, "wipe", S26], [293.9, "fade", S27], [301.95, "cut", S28], [315.9, "wipe", S29]];
void [Clock, Drops, Envelope, hill];
