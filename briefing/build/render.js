// HTML → PDF + 페이지별 PNG 미리보기
const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const [, , html, pdf, pngDir] = process.argv;
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1123, height: 794 } });
  await page.goto('file://' + path.resolve(html));
  await page.evaluate(() => document.fonts.ready);
  // 넘침 검사: 각 페이지에서 footer 위로 콘텐츠가 넘는지
  const over = await page.evaluate(() => [...document.querySelectorAll('.page')].map((p, i) => {
    const pb = p.getBoundingClientRect(); const f = p.querySelector('footer');
    const lim = f ? f.getBoundingClientRect().top : pb.bottom;
    let max = 0; p.querySelectorAll('.col > *, table, .three, .mxn').forEach(el => { max = Math.max(max, el.getBoundingClientRect().bottom); });
    return { page: i + 1, overflowPx: Math.round(max - lim) };
  }).filter(x => x.overflowPx > 0));
  console.log('overflow:', JSON.stringify(over));
  await page.pdf({ path: pdf, width: '297mm', height: '210mm', printBackground: true });
  if (pngDir) {
    const n = await page.evaluate(() => document.querySelectorAll('.page').length);
    for (let i = 0; i < n; i++) {
      const el = (await page.$$('.page'))[i];
      await el.screenshot({ path: path.join(pngDir, `p${String(i + 1).padStart(2, '0')}.png`) });
    }
  }
  await browser.close();
})();
