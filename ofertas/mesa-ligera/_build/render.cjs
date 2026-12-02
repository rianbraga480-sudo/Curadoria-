(async()=>{
// Renderiza PDFs y PNGs a partir de jobs JSON usando Playwright (Chromium preinstalado)
const { chromium } = require('playwright');
const fs = require('fs');
const files = process.argv.slice(2);
const browser = await chromium.launch();
for (const f of files) {
  const jobs = JSON.parse(fs.readFileSync(f, 'utf8'));
  for (const j of jobs) {
    fs.mkdirSync(j.out.substring(0, j.out.lastIndexOf('/')), { recursive: true });
    if (j.type === 'pdf') {
      const page = await browser.newPage();
      await page.goto('file://' + j.html, { waitUntil: 'load' });
      await page.pdf({ path: j.out, preferCSSPageSize: true, printBackground: true });
      await page.close();
    } else {
      const page = await browser.newPage({ viewport: { width: j.w, height: j.h }, deviceScaleFactor: j.scale || 1 });
      await page.goto('file://' + j.html, { waitUntil: 'load' });
      await page.waitForTimeout(150);
      await page.screenshot({ path: j.out, clip: { x: 0, y: 0, width: j.w, height: j.h } });
      await page.close();
    }
    console.log('ok', j.out.split('/').slice(-2).join('/'));
  }
}
await browser.close();
})();
