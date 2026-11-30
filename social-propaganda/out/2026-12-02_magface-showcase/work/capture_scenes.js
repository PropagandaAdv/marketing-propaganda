// Cattura a frame (screencast JPEG q92) di 4 scene del sito Magface, con salti netti sui tagli.
// Banner cookie: "Rifiuta". Nessun form, nessun login.
const { chromium } = require('playwright');
const fs = require('fs');
const OUT = process.argv[2];
const W = 1200, H = 1060;
// Scene: hero + 3 sezioni trovate per testo del titolo reale. [scrollY, deriva px, durata in pagina s, secondi iniziali scartati]
const TARGETS = ['La posa delle superfici', 'Prestazioni elevate su ogni materiale', 'Soluzioni per ambienti'];
let SCENES = [[0, 0, 4, 0]];
(async () => {
  const b = await chromium.launch();
  const ctx = await b.newContext({ viewport: { width: W, height: H }, locale: 'it-IT' });
  const p = await ctx.newPage();
  await p.goto('https://www.magface.it/', { waitUntil: 'networkidle', timeout: 60000 }).catch(() => {});
  try { await p.getByText('Rifiuta', { exact: true }).first().click({ timeout: 4000 }); } catch (e) {}
  await p.waitForTimeout(1500);
  // scansione: trova lo scrollY in cui ogni titolo-bersaglio compare a ~330px dal bordo alto del viewport
  const total = await p.evaluate(() => document.documentElement.scrollHeight);
  const best = TARGETS.map(() => ({ y: null, d: 1e9 }));
  for (let y = 0; y <= total; y += 220) {
    await p.evaluate(v => scrollTo({ top: v, behavior: 'instant' }), y);
    await p.waitForTimeout(650);
    const tops = await p.evaluate(ts => ts.map(t => { const el = [...document.querySelectorAll('h1,h2,h3,h4')].find(e => e.innerText.replace(/\s+/g, ' ').includes(t)); return el ? el.getBoundingClientRect().top : null; }), TARGETS);
    tops.forEach((tp, i) => { if (tp !== null && tp > 120 && tp < 700) { const dd = Math.abs(tp - 330); if (dd < best[i].d) best[i] = { y: y + (tp - 330), d: dd }; } });
  }
  console.log('posizioni trovate', JSON.stringify(best));
  best.forEach(b => { if (b.y === null) throw new Error('titolo non trovato'); SCENES.push([Math.max(0, Math.round(b.y)), 160, 5.8, 1.8]); });
  await p.evaluate(() => scrollTo({ top: 0, behavior: 'instant' }));
  await p.waitForTimeout(2500);
  const cdp = await ctx.newCDPSession(p);
  const frames = [];
  cdp.on('Page.screencastFrame', async (f) => {
    const i = frames.length;
    fs.writeFileSync(`${OUT}/frames/f${String(i).padStart(5, '0')}.jpg`, Buffer.from(f.data, 'base64'));
    frames.push(f.metadata.timestamp);
    cdp.send('Page.screencastFrameAck', { sessionId: f.sessionId }).catch(() => {});
  });
  await cdp.send('Page.startScreencast', { format: 'jpeg', quality: 92, maxWidth: W, maxHeight: H, everyNthFrame: 1 });
  await p.waitForTimeout(400);
  // parte quando la slide "Superfici che si sostituiscono" è completamente visibile (la hero ruota da sola)
  const tw = Date.now(); let seen = false;
  while (Date.now() - tw < 40000 && !seen) {
    seen = await p.evaluate(() => [...document.querySelectorAll('h1,h2,h3')].filter(e => e.innerText.replace(/\s+/g, ' ').includes('Superfici che si sostituiscono')).some(e => {
      let o = 1, n = e; while (n && n !== document.body) { o *= parseFloat(getComputedStyle(n).opacity); n = n.parentElement; }
      const r = e.getBoundingClientRect(); return o > 0.97 && r.top >= 0 && r.top < innerHeight && r.height > 0; }));
    if (!seen) await p.waitForTimeout(40);
  }
  console.log('slide hero visibile:', seen);
  const t0 = await p.evaluate(({ scenes }) => new Promise(res => {
    const start = performance.now(); const epoch = performance.timeOrigin + start;
    const total = scenes.reduce((a, s) => a + s[2], 0) * 1000;
    const ease = t => 1 - Math.pow(1 - t, 2);
    (function f() {
      const el = performance.now() - start; if (el >= total) return res(epoch);
      let acc = 0;
      for (const [y, d, dur] of scenes) { const e = el - acc; if (e < dur * 1000) { scrollTo({ top: y + d * ease(Math.min(1, e / (dur * 1000))), behavior: 'instant' }); break; } acc += dur * 1000; }
      requestAnimationFrame(f);
    })();
  }), { scenes: SCENES });
  await p.waitForTimeout(400);
  await cdp.send('Page.stopScreencast');
  fs.writeFileSync(`${OUT}/frames.json`, JSON.stringify({ t0: t0 / 1000, ts: frames }));
  console.log('frames', frames.length, 'inizio', t0 / 1000);
  await b.close();
})();
