// Dev-Galerie: rendert Animationen im Raster (mehrere Phasen) und macht einen Screenshot.
// node scripts/dev/gallery.js <specs.json> <out.png> [cols]
const fs = require('fs'), path = require('path');
const A = require('../../src/anim.js');
const [specFile, out, colsArg] = process.argv.slice(2);
const specs = JSON.parse(fs.readFileSync(specFile, 'utf8'));
const cols = +colsArg || 6;
const css = `body{margin:0;font:11px -apple-system,system-ui,sans-serif;background:#fff}.g{display:grid;grid-template-columns:repeat(${cols},1fr);gap:4px;padding:4px}
.c{border:1px solid #ddd}.c b{display:block;padding:2px 4px;white-space:nowrap;overflow:hidden}.r{display:flex}.r svg{width:33.3%;height:auto}
.ak-ink{stroke:#111;stroke-linecap:round;stroke-linejoin:round;fill:none}.ak-far{stroke:#999;stroke-linecap:round;stroke-linejoin:round;fill:none}
.ak-head{fill:#111}.ak-torso{fill:#ddd;stroke:#111;stroke-linejoin:round}.ak-hi{stroke:#d70015;stroke-linecap:round;fill:#d70015;stroke-width:0}.ak-hi2{stroke:#f08a92;stroke-linecap:round;fill:#f08a92}
.ak-plate{fill:#8a8a90;fill-opacity:.45;stroke:#8a8a90}.ak-plate-front{stroke:#8a8a90}.ak-prop{stroke:#555;fill:#555}.ak-propline{stroke:#aaa;fill:#ccc}.ak-cable{stroke:#888}.ak-band{stroke:#c77;stroke-dasharray:.04 .03}
.ak-bench{fill:#bbb}.ak-bench-line{stroke:#bbb;stroke-linecap:round}.ak-box{fill:#e5e5ea;stroke:#bbb;stroke-width:.01}.ak-floor{stroke:#ccc}`;
let html = `<style>${css}</style><div class="g">`;
for (const s of specs) {
  let cell = `<div class="c"><b>${s.label || s.template}</b><div class="r">`;
  try { for (const t of [0, 0.3, 0.55]) cell += A.svg(s, t); } catch (e) { cell += `<pre style="color:red">${e.message}</pre>`; }
  html += cell + '</div></div>';
}
html += '</div>';
fs.writeFileSync(out + '.html', html);
(async () => {
  const { chromium } = require('playwright');
  const b = await chromium.launch(); const pg = await b.newPage({ viewport: { width: 1400, height: 800 } });
  await pg.goto('file://' + path.resolve(out + '.html')); await pg.screenshot({ path: out, fullPage: true }); await b.close();
})();
