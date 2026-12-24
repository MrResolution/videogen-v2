// Final render: node render_full.mjs [segment numbers...]   (none = all). Segments join at shot boundaries, then the mix is added.
import { bundle } from "@remotion/bundler";
import { renderMedia, selectComposition } from "@remotion/renderer";
import { execFileSync } from "child_process"; import path from "path"; import fs from "fs"; import { fileURLToPath } from "url";
const here = path.dirname(fileURLToPath(import.meta.url)), root = path.resolve(here, "../../../.."), out = path.resolve(here, "../out"), { speed } = JSON.parse(fs.readFileSync(path.join(here, "speed.json"), "utf8")), tag = speed === 1.15 ? "" : `-${Math.round(speed * 100)}`, seg = path.join(out, "segments" + tag);
fs.mkdirSync(seg, { recursive: true });
const cuts = [0, 39.15, 87.35, 138.9, 186.05, 240.6, 291.8, 343.8, 408].map((t) => Math.round(t * 30 / speed)), pick = process.argv.slice(2).map(Number);
const serveUrl = await bundle({ entryPoint: path.join(here, "Ep02Full.tsx"), publicDir: path.join(root, "public"), rootDir: root });
const composition = await selectComposition({ serveUrl, id: "Ep02Full" });
for (let i = 0; i < cuts.length - 1; i++) {
  if (pick.length && !pick.includes(i)) continue;
  const t0 = Date.now();
  await renderMedia({ serveUrl, composition, codec: "h264", crf: 17, pixelFormat: "yuv420p", muted: true, imageFormat: "jpeg", jpegQuality: 92, concurrency: 8, frameRange: [cuts[i], cuts[i + 1] - 1], outputLocation: path.join(seg, `s${i}.mp4`), x264Preset: "medium", colorSpace: "bt709" });
  console.log(`segment ${i}: ${cuts[i + 1] - cuts[i]} frames in ${Math.round((Date.now() - t0) / 1000)}s`);
}
fs.rmSync(serveUrl, { recursive: true, force: true });
fs.writeFileSync(path.join(seg, "list.txt"), cuts.slice(0, -1).map((_, i) => `file 's${i}.mp4'`).join("\n"));
execFileSync("ffmpeg", ["-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", path.join(seg, "list.txt"), "-i", path.join(root, `public/ep02/audio/ep02-full-mix${tag}.wav`), "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "256k", "-movflags", "+faststart", "-shortest", path.join(out, `ep02-the-letter-full${tag}.mp4`)]);
console.log("WROTE", path.join(out, `ep02-the-letter-full${tag}.mp4`));
