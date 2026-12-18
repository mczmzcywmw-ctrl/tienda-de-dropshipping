const { chromium } = require('playwright');
const fs = require('fs');
(async () => {
  const [,, htmlFile, out, margin, foot] = process.argv;
  const b = await chromium.launch(); const pg = await b.newPage();
  await pg.setContent(fs.readFileSync(htmlFile, 'utf8'), { waitUntil: 'load' });
  const m = margin === '0' ? { top: '0', bottom: '0', left: '0', right: '0' } : { top: '12mm', bottom: '20mm', left: '14mm', right: '14mm' };
  const opt = { path: out, format: 'A4', margin: m, printBackground: true };
  if (foot) { opt.displayHeaderFooter = true; opt.headerTemplate = '<span></span>'; opt.footerTemplate = fs.readFileSync(foot, 'utf8'); }
  await pg.pdf(opt); await b.close();
})();
