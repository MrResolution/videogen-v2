// Final render:  node engine/render.mjs episodes/ep03-slug [segment numbers...]   (none = all)
// Renders the picture in segments of about 50 s, so one can be redone alone, joins them and adds public/<id>/audio/mix.wav.
import { bundle } from "@remotion/bundler";
import { renderMedia, selectComposition } from "@remotion/renderer";
import { execFileSync } from "child_process"; import path from "path"; import fs from "fs"; import { fileURLToPath } from "url";
const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), ".."), [dir, ...picks] = process.argv.slice(2);
if (!dir) { console.log("usage: node engine/render.mjs episodes/<episode> [segment...]"); process.exit(1); }
const ep = path.resolve(dir), { id, slug } = JSON.parse(fs.readFileSync(path.join(ep, "episode.json"), "utf8")), out = path.join(ep, "out"), seg = path.join(out, "segments");
fs.mkdirSync(seg, { recursive: true });
const serveUrl = await bundle({ entryPoint: path.join(ep, "Episode.tsx"), publicDir: path.join(root, "public"), rootDir: root });
const composition = await selectComposition({ serveUrl, id: "Episode" }), n = composition.durationInFrames, parts = Math.max(1, Math.round(n / 1500));
const cuts = Array.from({ length: parts + 1 }, (_, i) => Math.round((n * i) / parts)), file = (i) => path.join(seg, `s${i}.mp4`);
for (let i = 0; i < parts; i++) {
  if (picks.length && !picks.includes(String(i))) continue;
  const t0 = Date.now();
  await renderMedia({ serveUrl, composition, codec: "h264", crf: 17, pixelFormat: "yuv420p", muted: true, imageFormat: "jpeg", jpegQuality: 92, concurrency: Number(process.env.CONCURRENCY) || null, frameRange: [cuts[i], cuts[i + 1] - 1], outputLocation: file(i), x264Preset: "medium", colorSpace: "bt709" });
  console.log(`segment ${i} of ${parts - 1}: ${cuts[i + 1] - cuts[i]} frames in ${Math.round((Date.now() - t0) / 1000)}s`);
}
fs.rmSync(serveUrl, { recursive: true, force: true });
const missing = cuts.slice(0, -1).map((_, i) => i).filter((i) => !fs.existsSync(file(i)));
if (missing.length) { console.log("Not joined yet, missing segments:", missing.join(", ")); process.exit(0); }
fs.writeFileSync(path.join(seg, "list.txt"), cuts.slice(0, -1).map((_, i) => `file 's${i}.mp4'`).join("\n"));
const mix = path.join(root, `public/${id}/audio/mix.wav`), sound = fs.existsSync(mix), film = path.join(out, `${id}-${slug}.mp4`);
if (!sound) console.log("No mix.wav yet: writing a silent film. Run the episode's mix.py first for sound.");
execFileSync("ffmpeg", ["-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", path.join(seg, "list.txt"), ...(sound ? ["-i", mix, "-map", "0:v", "-map", "1:a", "-c:a", "aac", "-b:a", "256k", "-shortest"] : []), "-c:v", "copy", "-movflags", "+faststart", film]);
console.log("WROTE", film);
