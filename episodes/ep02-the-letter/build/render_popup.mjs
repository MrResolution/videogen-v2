import { bundle } from "@remotion/bundler"; import { renderMedia, selectComposition } from "@remotion/renderer"; import path from "path"; import fs from "fs"; import { fileURLToPath } from "url";
const here = path.dirname(fileURLToPath(import.meta.url)), root = path.resolve(here, "../../..");
const serveUrl = await bundle({ entryPoint: path.join(here, "PopupDemo.tsx"), publicDir: path.join(root, "public"), rootDir: root }), composition = await selectComposition({ serveUrl, id: "PopupDemo" });
await renderMedia({ serveUrl, composition, codec: "h264", crf: 17, pixelFormat: "yuv420p", imageFormat: "jpeg", jpegQuality: 92, concurrency: 8, audioBitrate: "256k", colorSpace: "bt709", outputLocation: path.join(here, "out/subscribe-popup.mp4") });
fs.rmSync(serveUrl, { recursive: true, force: true }); console.log("done");
