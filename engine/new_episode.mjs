// Start an episode from the template:  npm run new -- ep03 the-slug
import fs from "fs"; import path from "path"; import { fileURLToPath } from "url";
const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), ".."), [id, slug] = process.argv.slice(2);
if (!/^ep\d{2,}$/.test(id ?? "") || !/^[a-z0-9-]+$/.test(slug ?? "")) { console.log("usage: npm run new -- ep03 the-slug"); process.exit(1); }
const to = path.join(root, "episodes", `${id}-${slug}`), pub = path.join(root, "public", id);
for (const p of [to, pub]) if (fs.existsSync(p)) { console.log("Already exists, nothing changed:", p); process.exit(1); }
fs.cpSync(path.join(root, "episodes/_template"), to, { recursive: true, filter: (s) => !/[\\/](out|__pycache__)$/.test(s) });
fs.cpSync(path.join(root, "public/template"), pub, { recursive: true, filter: (s) => !/[\\/]raw$|\.wav$/.test(s) }); fs.mkdirSync(path.join(pub, "audio"), { recursive: true });
const j = path.join(to, "episode.json"); fs.writeFileSync(j, JSON.stringify({ ...JSON.parse(fs.readFileSync(j, "utf8")), id, slug }, null, 2) + "\n");
for (const f of ["Episode.tsx", "story.tsx"]) { const p = path.join(to, f); fs.writeFileSync(p, fs.readFileSync(p, "utf8").replaceAll("public/template/", `public/${id}/`)); }
console.log(`Created episodes/${id}-${slug} and public/${id}. Next: write script.md, then follow docs/PIPELINE.md. Preview it with: npm run studio -- episodes/${id}-${slug}/Episode.tsx`);
