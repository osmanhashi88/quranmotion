// Copies the QuranMotion website (one folder up) into www/, which goes inside the app.
import { cpSync, mkdirSync, rmSync, existsSync } from "node:fs";
import { resolve, dirname } from "node:path";
import { fileURLToPath } from "node:url";
const here = dirname(fileURLToPath(import.meta.url));
const site = resolve(here, "../.."), www = resolve(here, "../www");
rmSync(www, { recursive: true, force: true }); mkdirSync(www, { recursive: true });
for (const f of ["index.html", "manifest.webmanifest", "privacy.html", "icons"]) {
  const from = resolve(site, f);
  if (existsSync(from)) cpSync(from, resolve(www, f), { recursive: true });
}
console.log("Copied the website into", www);
