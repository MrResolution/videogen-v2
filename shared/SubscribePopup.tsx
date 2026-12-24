// Reusable subscribe pop-up for every episode. A paper card unrolls upward from the bottom, Subscribe is pressed, the bell rings, and it rolls away.
// <SubscribePopup at={s} click={s} bell={s} off={s} name="Finel AI" />  Times are seconds on the clock `t`. Sound: public/shared/subscribe.wav, placed with popupSound(at).
import React from "react";
import { Easing, Img, staticFile } from "remotion";
const io = Easing.bezier(0.33, 0, 0.2, 1), back = Easing.out(Easing.back(1.5));
const iv = (t: number, a: number, b: number, f = 0, g = 1, e: (x: number) => number = io) => f + (g - f) * e(Math.max(0, Math.min(1, (t - a) / (b - a))));
const CYAN = "#05BFF6", NAVY = "#1E2A38", CARD = "#fbfaf6", INK = "#161616", CW = 1120, CH = 214;
export const SubscribePopup = ({ t, at, click, bell, off, name = "Finel AI", x = 960, bottom = 74, scale = 1 }: { t: number; at: number; click: number; bell: number; off: number; name?: string; x?: number; bottom?: number; scale?: number }) => {
  if (t < at || t > off + 0.75) return null;
  const rise = iv(t, at, at + 0.35, 0, 1, back) * iv(t, off + 0.4, off + 0.75, 1, 0), open = iv(t, at + 0.25, at + 0.95) * iv(t, off, off + 0.5, 1, 0), h = CH * open, roll = 46 * (1 - open * 0.52);
  const pressed = t >= click, press = 1 - 0.09 * Math.max(0, 1 - Math.abs(t - click) / 0.12), rung = t >= bell, bt = t - bell, swing = rung ? 24 * Math.sin(bt * 21) * Math.exp(-bt * 2.1) : 0, bp = 1 - 0.12 * Math.max(0, 1 - Math.abs(bt) / 0.12);
  // the cursor: in from the right, presses Subscribe, then the bell, then leaves
  const cx = iv(t, click - 0.8, click - 0.1, CW + 160, 812) + iv(t, bell - 0.75, bell - 0.1, 0, 218) + iv(t, bell + 0.45, bell + 1.1, 0, 260), cy = iv(t, click - 0.8, click - 0.1, 250, 122) + iv(t, bell + 0.45, bell + 1.1, 0, 170);
  const tap = Math.max(0, 1 - Math.abs(t - click) / 0.12) + Math.max(0, 1 - Math.abs(bt) / 0.12);
  return (
    <div style={{ position: "absolute", left: x - CW / 2, bottom, width: CW, height: CH, transform: `translateY(${(1 - rise) * 330}px) scale(${scale})`, transformOrigin: "50% 100%", fontFamily: "Inter" }}>
      <div style={{ position: "absolute", left: 0, right: 0, bottom: 0, height: h, overflow: "hidden", background: CARD, boxShadow: "12px 14px 0 rgba(15,13,10,.32)", borderBottom: `9px solid ${CYAN}`, boxSizing: "border-box" }}>
        <div style={{ position: "absolute", left: 0, bottom: -9, width: CW, height: CH }}>
          <div style={{ position: "absolute", left: 34, top: 32, width: 146, height: 146, borderRadius: "50%", background: "#fff", border: `6px solid ${NAVY}`, overflow: "hidden", boxSizing: "border-box" }}><Img src={staticFile("logo.png")} style={{ width: "100%", height: "100%", objectFit: "contain", transform: "scale(.82)" }} /></div>
          <div style={{ position: "absolute", left: 212, top: 0, height: CH - 4, display: "flex", alignItems: "center", fontWeight: 800, fontSize: 76, letterSpacing: "-0.04em", color: NAVY, whiteSpace: "nowrap" }}>{name}</div>
          <div style={{ position: "absolute", left: 610, top: 58, width: 320, height: 94, borderRadius: 14, display: "flex", alignItems: "center", justifyContent: "center", background: pressed ? "#dfdbd0" : CYAN, color: INK, fontWeight: 800, fontSize: pressed ? 46 : 50, letterSpacing: "-0.03em", transform: `scale(${press})`, boxShadow: pressed ? "none" : "5px 6px 0 rgba(15,13,10,.22)" }}>{pressed ? "Subscribed" : "Subscribe"}</div>
          <div style={{ position: "absolute", left: 966, top: 50, width: 110, height: 110, borderRadius: "50%", background: rung ? CYAN : "#ece8dc", transform: `scale(${bp})` }}>
            <svg width={110} height={110} viewBox="-55 -55 110 110" style={{ position: "absolute", overflow: "visible" }}>
              {rung ? [0, 1].map((i) => { const u = (bt - i * 0.16) / 0.7; return u > 0 && u < 1 ? <circle key={i} r={55 + 34 * u} fill="none" stroke={CYAN} strokeWidth={7 * (1 - u)} /> : null; }) : null}
              <g transform={`rotate(${swing} 0 -26)`}><path d="M0 -31 C-17 -31 -21 -17 -21 -4 C-21 9 -27 13 -29 18 L29 18 C27 13 21 9 21 -4 C21 -17 17 -31 0 -31 Z" fill={INK} /><circle cy={-33} r={5} fill={INK} /><path d="M-9 23 A9 9 0 0 0 9 23 Z" fill={INK} transform={`translate(${swing * 0.25} 0)`} /></g>
            </svg>
          </div>
        </div>
      </div>
      {open > 0.01 || rise > 0 ? <div style={{ position: "absolute", left: -7, right: -7, bottom: h - roll * 0.4, height: roll, borderRadius: roll / 2, opacity: open > 0.985 ? iv(t, at + 0.95, at + 1.15, 1, 0) + iv(t, off - 0.12, off, 0, 1) : 1, background: "linear-gradient(180deg, #d9d4c6 0%, #fffdf7 34%, #e9e4d6 62%, #b9b3a3 100%)", boxShadow: "0 10px 14px rgba(15,13,10,.35)" }} /> : null}
      {t > click - 0.8 && t < bell + 1.1 ? <svg width={60} height={60} style={{ position: "absolute", left: cx, top: cy, overflow: "visible", transform: `scale(${1.25 - 0.17 * Math.min(1, tap)})`, transformOrigin: "0 0", filter: "drop-shadow(4px 5px 3px rgba(0,0,0,.35))" }}><path d="M0 0 L0 44 L11 34 L19 52 L28 48 L20 31 L35 30 Z" fill="#fff" stroke={INK} strokeWidth={4} strokeLinejoin="round" /></svg> : null}
    </div>
  );
};
