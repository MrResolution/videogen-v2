// Style-frame test: the same ep01 beat (the reveal at 65) drawn in five looks.
// Render:  npx remotion still styles/experimental/StyleFrames.tsx <Id> /tmp/<id>.png
import React from "react";
import { AbsoluteFill, Composition, Img, registerRoot, staticFile } from "remotion";

const NAVY = "#1E2A38",
  INK = "#18222E",
  CYAN = "#05BFF6",
  ICE = "#eff7fa",
  MUTED = "#6b7a89";

// Computed in Python: 7%/yr after inflation, $2,400 deposited at the end of each year.
// Index 0 = age 22 ... index 43 = age 65.
const MAYA = [0, 2400, 4968, 7716, 10656, 13802, 17168, 20770, 24624, 28747, 33159, 35481, 37964, 40622, 43465, 46508, 49763, 53247, 56974, 60962, 65230, 69796, 74681, 79909, 85503, 91488, 97892, 104745, 112077, 119922, 128317, 137299, 146910, 157193, 168197, 179971, 192569, 206049, 220472, 235905, 252418, 270088, 288994, 309223];
const DEV = [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2400, 4968, 7716, 10656, 13802, 17168, 20770, 24624, 28747, 33159, 37881, 42932, 48338, 54121, 60310, 66931, 74017, 81598, 89710, 98389, 107676, 117614, 128247, 139624, 151798, 164824, 178761, 193674, 209632, 226706, 244975, 264524, 285440];

const inter: React.CSSProperties = { fontFamily: "Inter", letterSpacing: "-0.03em" };
const Fonts = () => (
  <style>{`@font-face{font-family:Inter;src:url("${staticFile("inter.woff2")}") format("woff2");font-weight:100 900;}`}</style>
);
const Kicker = ({ children, color = CYAN, style }: any) => (
  <div style={{ ...inter, fontWeight: 700, fontSize: 26, letterSpacing: "0.22em", color, ...style }}>{children}</div>
);

// ---------------------------------------------------------------- 1. Clean 3D
const Clean3D = () => (
  <AbsoluteFill>
    <Fonts />
    <Img src={staticFile("lookdev/clean3d_scene.png")} style={{ width: "100%", height: "100%" }} />
    <AbsoluteFill style={{ alignItems: "center", paddingTop: 70 }}>
      <Kicker color={NAVY} style={{ opacity: 0.55 }}>AT 65</Kicker>
      <div style={{ ...inter, fontWeight: 650, fontSize: 76, color: NAVY, marginTop: 12 }}>
        Less in. More out.
      </div>
    </AbsoluteFill>
    {[
      { x: 640, name: "MAYA", big: "$309,000", small: "put in $24,000", hi: true },
      { x: 1275, name: "DEV", big: "$285,000", small: "put in $79,200", hi: false },
    ].map((p) => (
      <div key={p.name} style={{ position: "absolute", left: p.x - 300, width: 600, top: 238, textAlign: "center" }}>
        <div style={{ ...inter, fontWeight: 700, fontSize: 52, color: p.hi ? NAVY : "#55626f" }}>
          {p.big}
        </div>
        <div style={{ ...inter, fontWeight: 500, fontSize: 26, color: MUTED, letterSpacing: "0.02em" }}>
          {p.name} · {p.small}
        </div>
      </div>
    ))}
  </AbsoluteFill>
);

// ---------------------------------------------------------------- 2. Flat 2D motion graphics
const YearRow = ({ from, to, color }: { from: number; to: number; color: string }) => (
  <div style={{ display: "flex", gap: 6 }}>
    {Array.from({ length: 43 }, (_, i) => (
      <div
        key={i}
        style={{
          width: 14,
          height: 34,
          borderRadius: 4,
          background: i >= from && i < to ? color : "rgba(255,255,255,0.10)",
        }}
      />
    ))}
  </div>
);
const Flat2D = () => (
  <AbsoluteFill style={{ background: NAVY, padding: "110px 140px", color: "white" }}>
    <Fonts />
    <Kicker>AT 65</Kicker>
    <div style={{ ...inter, fontWeight: 750, fontSize: 104, lineHeight: 1.02, marginTop: 18 }}>
      10 years beat <span style={{ color: CYAN }}>33.</span>
    </div>
    <div style={{ marginTop: 150, display: "flex", flexDirection: "column", gap: 90 }}>
      {[
        { name: "Maya", range: [0, 10], total: "$309,000", put: "$24,000", color: CYAN, r: 74 },
        { name: "Dev", range: [10, 43], total: "$285,000", put: "$79,200", color: "#c9d6e2", r: 70 },
      ].map((p) => (
        <div key={p.name} style={{ display: "flex", alignItems: "center", gap: 48 }}>
          <div
            style={{
              width: p.r * 2,
              height: p.r * 2,
              borderRadius: "50%",
              background: "white",
              boxShadow: `inset -18px -18px 0 ${p.color === CYAN ? "#d7f3fd" : "#e3e9ef"}`,
              border: `5px solid ${p.color}`,
              flexShrink: 0,
            }}
          />
          <div>
            <div style={{ display: "flex", alignItems: "baseline", gap: 24, marginBottom: 16 }}>
              <span style={{ ...inter, fontWeight: 700, fontSize: 38 }}>{p.name}</span>
              <span style={{ ...inter, fontWeight: 500, fontSize: 26, color: "#9fb0c0" }}>
                put in {p.put}
              </span>
            </div>
            <YearRow from={p.range[0]} to={p.range[1]} color={p.color} />
          </div>
          <div style={{ ...inter, fontWeight: 750, fontSize: 68, marginLeft: "auto", color: p.color }}>
            {p.total}
          </div>
        </div>
      ))}
    </div>
    <div style={{ ...inter, position: "absolute", bottom: 60, left: 140, fontSize: 22, color: "#7f91a3", letterSpacing: "0.02em" }}>
      Each bar = one year of investing, age 22 to 65
    </div>
  </AbsoluteFill>
);

// ---------------------------------------------------------------- 3. Vox-style 2D (paper, cutouts, highlighter)
const serif = { fontFamily: "Liberation Serif, DejaVu Serif, serif" };
const Paper = ({ seed = 3, base = "#ece5d6" }) => (
  <svg width="1920" height="1080" style={{ position: "absolute", inset: 0 }}>
    <filter id={`paper${seed}`}>
      <feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves={4} seed={seed} />
      <feColorMatrix values="0 0 0 0 0.35  0 0 0 0 0.3  0 0 0 0 0.25  0 0 0 0.16 0" />
    </filter>
    <rect width="1920" height="1080" fill={base} />
    <rect width="1920" height="1080" filter={`url(#paper${seed})`} />
  </svg>
);
const Vox = () => (
  <AbsoluteFill style={{ overflow: "hidden" }}>
    <Fonts />
    <Paper />
    {/* halftone block */}
    <svg width="760" height="1080" style={{ position: "absolute", right: -40, top: 0 }}>
      <defs>
        <pattern id="dots" width="16" height="16" patternUnits="userSpaceOnUse">
          <circle cx="8" cy="8" r="4.2" fill={CYAN} opacity="0.55" />
        </pattern>
      </defs>
      <rect width="760" height="1080" fill="url(#dots)" />
    </svg>
    {/* headline cut strip */}
    <div
      style={{
        position: "absolute",
        left: 110,
        top: 110,
        background: "#111",
        color: "#f4efe4",
        padding: "18px 34px 22px",
        transform: "rotate(-1.6deg)",
        boxShadow: "6px 8px 0 rgba(0,0,0,0.18)",
        ...serif,
        fontSize: 66,
        lineHeight: 1.08,
        maxWidth: 900,
      }}
    >
      She stopped investing at 32.
      <br />
      She still won.
    </div>
    {/* the statement document */}
    <div
      style={{
        position: "absolute",
        left: 170,
        top: 410,
        width: 860,
        background: "#fbfaf6",
        padding: "46px 54px",
        transform: "rotate(-2.4deg)",
        boxShadow: "0 22px 40px rgba(40,30,10,0.28)",
        ...serif,
        color: "#222",
      }}
    >
      <div style={{ ...inter, fontWeight: 700, fontSize: 20, letterSpacing: "0.18em", color: "#777" }}>
        RETIREMENT ACCOUNT · STATEMENT
      </div>
      <div style={{ fontSize: 34, marginTop: 10 }}>Account holder: Maya, age 65</div>
      <div style={{ borderTop: "2px solid #ccc", margin: "26px 0" }} />
      <div style={{ display: "flex", justifyContent: "space-between", fontSize: 36, marginBottom: 22, position: "relative" }}>
        <span>Total contributions</span>
        <span>$24,000.00</span>
        {/* hand-drawn red circle */}
        <svg width="330" height="110" style={{ position: "absolute", right: -40, top: -30 }}>
          <path
            d="M20,58 C25,15 290,8 312,48 C330,88 120,104 40,86 C8,78 12,40 70,26"
            fill="none"
            stroke="#d8342c"
            strokeWidth="5"
            strokeLinecap="round"
          />
        </svg>
      </div>
      <div style={{ display: "flex", justifyContent: "space-between", fontSize: 44, fontWeight: 700 }}>
        <span>Balance</span>
        <span style={{ position: "relative" }}>
          <span
            style={{
              position: "absolute",
              left: -14,
              right: -14,
              top: 8,
              bottom: 2,
              background: "#ffe14d",
              opacity: 0.85,
              transform: "skew(-8deg) rotate(-1deg)",
            }}
          />
          <span style={{ position: "relative" }}>$309,223.00</span>
        </span>
      </div>
    </div>
    {/* Dev's torn card */}
    <div
      style={{
        position: "absolute",
        right: 170,
        top: 520,
        width: 470,
        background: "#fbfaf6",
        padding: "34px 40px",
        transform: "rotate(3.2deg)",
        boxShadow: "0 18px 34px rgba(40,30,10,0.25)",
        clipPath: "polygon(0 4%, 6% 0, 14% 3%, 25% 0, 38% 4%, 52% 1%, 66% 4%, 80% 0, 92% 3%, 100% 0, 100% 100%, 0 100%)",
        ...serif,
        color: "#222",
      }}
    >
      <div style={{ ...inter, fontWeight: 700, fontSize: 18, letterSpacing: "0.18em", color: "#777" }}>
        DEV, AGE 65
      </div>
      <div style={{ fontSize: 30, marginTop: 12 }}>Contributions $79,200</div>
      <div style={{ fontSize: 40, fontWeight: 700, marginTop: 8 }}>Balance $285,440</div>
    </div>
    {/* annotation */}
    <div
      style={{
        position: "absolute",
        left: 560,
        top: 820,
        ...serif,
        fontStyle: "italic",
        fontSize: 40,
        color: "#d8342c",
        transform: "rotate(-4deg)",
      }}
    >
      ↑ only 10 years of deposits
    </div>
    <div style={{ position: "absolute", left: 110, bottom: 46, ...inter, fontSize: 20, color: "#6d6656" }}>
      Illustration: 7% a year after inflation, $2,400 a year. Not a real account.
    </div>
  </AbsoluteFill>
);

// ---------------------------------------------------------------- 4. Hybrid (flat 2D + one 3D hero)
const Hybrid = () => (
  <AbsoluteFill style={{ background: ICE }}>
    <Fonts />
    <div style={{ position: "absolute", left: 140, top: 150, width: 820, color: NAVY }}>
      <Kicker color={CYAN}>MAYA · AT 65</Kicker>
      <div style={{ ...inter, fontWeight: 750, fontSize: 96, lineHeight: 1.02, marginTop: 18 }}>
        The snowball
        <br />
        did the work.
      </div>
      <div style={{ marginTop: 80, display: "flex", flexDirection: "column", gap: 34 }}>
        {[
          { label: "She put in", value: "$24,000", w: 24000, color: NAVY },
          { label: "It grew to", value: "$309,000", w: 309000, color: CYAN },
        ].map((b) => (
          <div key={b.label}>
            <div style={{ ...inter, fontWeight: 500, fontSize: 28, color: MUTED, marginBottom: 10 }}>
              {b.label} <b style={{ color: NAVY, fontWeight: 700 }}>{b.value}</b>
            </div>
            <div style={{ height: 30, width: Math.max(26, (b.w / 309000) * 760), background: b.color, borderRadius: 15 }} />
          </div>
        ))}
      </div>
    </div>
    <Img
      src={staticFile("lookdev/clean3d_hero.png")}
      style={{ position: "absolute", right: 40, top: 120, width: 900, height: 900, WebkitMaskImage: "radial-gradient(ellipse 46% 44% at 52% 56%, black 62%, transparent 100%)", maskImage: "radial-gradient(ellipse 46% 44% at 52% 56%, black 62%, transparent 100%)" }}
    />
    {/* flat 2D callout on the 3D object */}
    <svg width="1920" height="1080" style={{ position: "absolute", inset: 0 }}>
      <path d="M1239,359 L1120,230 L980,230" stroke={NAVY} strokeWidth="3" fill="none" />
      <circle cx="1239" cy="359" r="9" fill={CYAN} />
    </svg>
    <div style={{ position: "absolute", left: 980, top: 180, ...inter, fontWeight: 600, fontSize: 26, color: NAVY }}>
      +$285,000 of growth
    </div>
  </AbsoluteFill>
);

// ---------------------------------------------------------------- 5. Data-first
const DataFirst = () => {
  const L = 210, R = 1680, T = 300, B = 930, maxY = 320000;
  const x = (i: number) => L + ((R - L) * i) / 43;
  const y = (v: number) => B - ((B - T) * v) / maxY;
  const path = (d: number[]) => d.map((v, i) => `${i ? "L" : "M"}${x(i).toFixed(1)},${y(v).toFixed(1)}`).join(" ");
  return (
    <AbsoluteFill style={{ background: INK, color: "white" }}>
      <Fonts />
      <div style={{ position: "absolute", left: 140, top: 80, display: "flex", gap: 120 }}>
        {[
          { n: "Maya", v: "$309,223", sub: "put in $24,000 · age 22–32", c: CYAN },
          { n: "Dev", v: "$285,440", sub: "put in $79,200 · age 32–65", c: "#c9d6e2" },
        ].map((k) => (
          <div key={k.n}>
            <div style={{ ...inter, fontWeight: 600, fontSize: 26, color: k.c }}>{k.n} at 65</div>
            <div style={{ ...inter, fontWeight: 750, fontSize: 84, fontVariantNumeric: "tabular-nums" }}>{k.v}</div>
            <div style={{ ...inter, fontSize: 22, color: "#8193a5" }}>{k.sub}</div>
          </div>
        ))}
      </div>
      <svg width="1920" height="1080" style={{ position: "absolute", inset: 0 }}>
        {/* contribution windows */}
        <rect x={x(0)} y={T} width={x(10) - x(0)} height={B - T} fill={CYAN} opacity="0.08" />
        <rect x={x(10)} y={T} width={x(43) - x(10)} height={B - T} fill="#c9d6e2" opacity="0.04" />
        {[0, 100000, 200000, 300000].map((v) => (
          <g key={v}>
            <line x1={L} x2={R} y1={y(v)} y2={y(v)} stroke="white" opacity={v ? 0.1 : 0.35} />
            <text x={L - 20} y={y(v) + 8} fill="#8193a5" fontSize="22" textAnchor="end" fontFamily="Inter">
              {v ? `$${v / 1000}K` : "$0"}
            </text>
          </g>
        ))}
        {[22, 32, 42, 52, 65].map((a) => (
          <text key={a} x={x(a - 22)} y={B + 40} fill="#8193a5" fontSize="22" textAnchor="middle" fontFamily="Inter">
            {a}
          </text>
        ))}
        <text x={x(5)} y={T + 36} fill={CYAN} fontSize="22" textAnchor="middle" fontFamily="Inter" opacity="0.9">
          Maya invests
        </text>
        <text x={x(26)} y={T + 36} fill="#c9d6e2" fontSize="22" textAnchor="middle" fontFamily="Inter" opacity="0.7">
          Dev invests
        </text>
        <path d={path(DEV)} stroke="#c9d6e2" strokeWidth="6" fill="none" strokeLinejoin="round" />
        <path d={path(MAYA)} stroke={CYAN} strokeWidth="8" fill="none" strokeLinejoin="round" />
        <circle cx={x(43)} cy={y(MAYA[43])} r="12" fill={CYAN} />
        <circle cx={x(43)} cy={y(DEV[43])} r="10" fill="#c9d6e2" />
        {/* gap bracket */}
        <line x1={x(43) + 30} x2={x(43) + 30} y1={y(MAYA[43])} y2={y(DEV[43])} stroke="white" strokeWidth="3" />
        <text x={x(43) + 44} y={(y(MAYA[43]) + y(DEV[43])) / 2 + 8} fill="white" fontSize="24" fontFamily="Inter" fontWeight="700">
          +$23,783
        </text>
        <text x={x(36)} y={y(110000)} fill="#8193a5" fontSize="24" fontFamily="Inter" fontStyle="italic">
          Dev never catches up
        </text>
      </svg>
      <div style={{ position: "absolute", left: 140, bottom: 44, ...inter, fontSize: 20, color: "#647689" }}>
        7% a year after inflation · $2,400 a year · illustrative
      </div>
    </AbsoluteFill>
  );
};

// ---------------------------------------------------------------- contact sheet
const FRAMES = [
  { id: "Clean3D", label: "1 · Clean 3D", C: Clean3D },
  { id: "Flat2D", label: "2 · Flat 2D motion graphics", C: Flat2D },
  { id: "VoxStyle", label: "3 · Vox-style 2D", C: Vox },
  { id: "Hybrid", label: "4 · Hybrid 2D + 3D", C: Hybrid },
  { id: "DataFirst", label: "5 · Data-first", C: DataFirst },
];
const Sheet = () => (
  <AbsoluteFill style={{ background: "#0e141b", padding: 40 }}>
    <Fonts />
    <div style={{ display: "grid", gridTemplateColumns: "repeat(3, 600px)", gap: "34px 30px", justifyContent: "center", marginTop: 60 }}>
      {FRAMES.map(({ id, label, C }) => (
        <div key={id}>
          <div style={{ width: 600, height: 337.5, overflow: "hidden", position: "relative", borderRadius: 8 }}>
            <div style={{ width: 1920, height: 1080, transform: "scale(0.3125)", transformOrigin: "0 0", position: "absolute" }}>
              <C />
            </div>
          </div>
          <div style={{ ...inter, color: "white", fontWeight: 600, fontSize: 24, marginTop: 12 }}>{label}</div>
        </div>
      ))}
      <div style={{ ...inter, color: "#8193a5", fontSize: 24, lineHeight: 1.45, padding: 24 }}>
        <div style={{ color: "white", fontWeight: 700, fontSize: 30, marginBottom: 10 }}>Style frame test</div>
        Same moment in every frame: the ep01 reveal at age 65.
        <br />
        Brand navy #1E2A38 and cyan #05BFF6.
      </div>
    </div>
  </AbsoluteFill>
);

registerRoot(() => (
  <>
    {FRAMES.map(({ id, C }) => (
      <Composition key={id} id={id} component={C} width={1920} height={1080} fps={30} durationInFrames={1} />
    ))}
    <Composition id="Sheet" component={Sheet} width={1920} height={1080} fps={30} durationInFrames={1} />
  </>
));
