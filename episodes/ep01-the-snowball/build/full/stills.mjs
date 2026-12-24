// Contact sheet stills: node stills.mjs <out_dir> <t1> <t2> ...   (seconds; bundles once, 4 pages in parallel)
import { bundle } from "@remotion/bundler";
import { openBrowser, renderStill, selectComposition } from "@remotion/renderer";
import path from "path"; import fs from "fs"; import { fileURLToPath } from "url";
const here = path.dirname(fileURLToPath(import.meta.url)), root = path.resolve(here, "../../../..");
const { speed } = JSON.parse(fs.readFileSync(path.join(here, "speed.json"), "utf8"));
const [out, ...ts] = process.argv.slice(2); fs.mkdirSync(out, { recursive: true });
const serveUrl = await bundle({ entryPoint: path.join(here, "Ep01Full.tsx"), publicDir: path.join(root, "public"), rootDir: root });
const browser = await openBrowser("chrome"), composition = await selectComposition({ serveUrl, id: "Ep01Full", puppeteerInstance: browser });
const q = ts.map(Number); let bad = 0;
await Promise.all([0, 1, 2, 3].map(async () => { while (q.length) { const t = q.shift(); try { await renderStill({ serveUrl, composition, frame: Math.round(t * 30 / speed), output: path.join(out, `t${t.toFixed(1).padStart(5, "0")}.jpeg`), imageFormat: "jpeg", jpegQuality: 80, scale: 1 / 3, puppeteerInstance: browser }); } catch (e) { bad++; console.log("FAILED", t, String(e).slice(0, 300)); } } }));
await browser.close({ silent: true }); fs.rmSync(serveUrl, { recursive: true, force: true }); console.log("stills done, failures:", bad);
