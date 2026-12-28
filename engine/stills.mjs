// Check frames before a full render:  node engine/stills.mjs episodes/ep03-slug <out_dir> <t1> <t2> ...   (story seconds)   SCALE=1 for full size, default half
import { bundle } from "@remotion/bundler";
import { openBrowser, renderStill, selectComposition } from "@remotion/renderer";
import path from "path"; import fs from "fs"; import { fileURLToPath } from "url";
const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), ".."), [dir, out, ...ts] = process.argv.slice(2);
if (!ts.length) { console.log("usage: node engine/stills.mjs episodes/<episode> <out_dir> <seconds...>"); process.exit(1); }
const ep = path.resolve(dir), { speed } = JSON.parse(fs.readFileSync(path.join(ep, "episode.json"), "utf8")); fs.mkdirSync(out, { recursive: true });
const serveUrl = await bundle({ entryPoint: path.join(ep, "Episode.tsx"), publicDir: path.join(root, "public"), rootDir: root });
const browser = await openBrowser("chrome"), composition = await selectComposition({ serveUrl, id: "Episode", puppeteerInstance: browser }), q = ts.map(Number); let bad = 0;
await Promise.all([0, 1, 2, 3].map(async () => { while (q.length) { const t = q.shift(); try { await renderStill({ serveUrl, composition, frame: Math.min(composition.durationInFrames - 1, Math.round((t * 30) / speed)), output: path.join(out, `t${t.toFixed(1).padStart(5, "0")}.jpeg`), imageFormat: "jpeg", jpegQuality: 85, scale: Number(process.env.SCALE) || 0.5, puppeteerInstance: browser }); } catch (e) { bad++; console.log("FAILED", t, String(e).slice(0, 400)); } } }));
await browser.close({ silent: true }); fs.rmSync(serveUrl, { recursive: true, force: true }); console.log("stills done, failures:", bad); process.exit(bad ? 1 : 0);
