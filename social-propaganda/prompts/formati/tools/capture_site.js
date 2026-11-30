// Cattura automatica: scroll fluido (ease in/out) di un sito reale -> video .webm
// Uso: node capture_site.js <url> <cartella_output> [secondi=12] [larghezza=1440] [altezza=900]
// Richiede: playwright (già installato nell'ambiente cloud). Non salva credenziali, non compila form.
const { chromium } = require('playwright');
(async () => {
  const [url, out, secs = '12', w = '1440', h = '900'] = process.argv.slice(2);
  if (!url || !out) { console.error('uso: node capture_site.js <url> <out_dir> [secondi] [w] [h]'); process.exit(1); }
  const browser = await chromium.launch();
  const ctx = await browser.newContext({
    viewport: { width: +w, height: +h }, locale: 'it-IT',
    recordVideo: { dir: out, size: { width: +w, height: +h } },
  });
  const page = await ctx.newPage();
  await page.goto(url, { waitUntil: 'networkidle', timeout: 60000 }).catch(() => {});
  // Chiude il banner cookie scegliendo "Rifiuta" (mai accettare tracciamenti per una registrazione)
  for (const label of ['Rifiuta', 'Rifiuta tutti', 'Rifiuta tutto', 'Solo necessari', 'Reject', 'Reject all', 'Decline']) {
    try { await page.getByText(label, { exact: true }).first().click({ timeout: 2500 }); break; } catch (e) {}
  }
  const t0 = Date.now();
  await page.waitForTimeout(1500);
  const total = await page.evaluate(() => document.documentElement.scrollHeight - innerHeight);
  await page.evaluate(({ total, ms }) => new Promise(res => {
    const t0 = performance.now();
    const ease = t => t < .5 ? 2 * t * t : 1 - Math.pow(-2 * t + 2, 2) / 2;
    (function f() { const p = Math.min(1, (performance.now() - t0) / ms); scrollTo(0, total * ease(p)); p < 1 ? requestAnimationFrame(f) : res(); })();
  }), { total, ms: +secs * 1000 });
  await page.waitForTimeout(800);
  console.log('altezza pagina px:', total + (+h), '| scartare i primi ~4.5 s (caricamento + banner cookie): ffmpeg -ss 4.5 ...');
  await ctx.close(); await browser.close();
})();
