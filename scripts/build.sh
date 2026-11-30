#!/usr/bin/env bash
# Baut die App:
#  - data/bundle/*.json     (Übungen + Animationen gebündelt)
#  - index.html             (installierbare PWA, Skripte eingebettet)
#  - dist/aki-sport.html    (Artifact-Version: gleiche Seite ohne eigenes HTML-Gerüst)
set -euo pipefail
cd "$(dirname "$0")/.."
node scripts/build-data.js
node -e '
const fs = require("fs");
let src = fs.readFileSync("src/app.html", "utf8");
for (const f of ["anim.js", "model.js"]) {
  const tag = `<script src="src/${f}"></script>`;
  if (!src.includes(tag)) throw new Error("Script-Tag fehlt: " + tag);
  src = src.replace(tag, () => "<script>\n" + fs.readFileSync("src/" + f, "utf8") + "\n</script>");
}
fs.mkdirSync("dist", { recursive: true });
fs.writeFileSync("dist/aki-sport.html", src);
const head = `<!doctype html>
<html lang="de">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="theme-color" content="#0A0A0B">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-status-bar-style" content="black-translucent">
<meta name="apple-mobile-web-app-title" content="Aki Sport">
<link rel="manifest" href="manifest.webmanifest">
<link rel="apple-touch-icon" href="icons/icon-180.png">
<link rel="icon" type="image/png" href="icons/icon-192.png">
<style>:root{padding-top:env(safe-area-inset-top,0px);padding-bottom:0}body{margin:0}[hidden]{display:none!important}</style>
`;
fs.writeFileSync("index.html", head + src + "\n</html>\n");
console.log("index.html und dist/aki-sport.html gebaut");
'
