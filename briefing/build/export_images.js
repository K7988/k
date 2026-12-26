// 인쇄용 브리핑 HTML → 페이지별 컬러 PNG (2배 해상도, PDF와 같은 레이아웃)
// 사용: node export_images.js briefing_YYYY-MM-DD.html 출력폴더 파일이름앞부분
// 페이지를 한 장씩만 보이게 해 (0,0)에서 같은 크기로 잘라, 모든 이미지가 같은 픽셀 크기가 된다.
const { chromium } = require('playwright');
const path = require('path');
const fs = require('fs');
(async () => {
  const [, , html, outDir, prefix] = process.argv;
  if (!html || !outDir || !prefix) {
    console.error('usage: node export_images.js in.html outDir prefix');
    process.exit(1);
  }
  fs.mkdirSync(outDir, { recursive: true });
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1123, height: 794 }, deviceScaleFactor: 2 });
  await page.goto('file://' + path.resolve(html));
  await page.addStyleTag({ content: 'html,body{margin:0!important;padding:0!important}' });
  await page.evaluate(() => document.fonts.ready);
  const n = await page.evaluate(() => document.querySelectorAll('.page').length);
  const files = [];
  for (let i = 0; i < n; i++) {
    const box = await page.evaluate((k) => {
      const ps = [...document.querySelectorAll('.page')];
      ps.forEach((p, j) => { p.style.display = j === k ? '' : 'none'; });
      window.scrollTo(0, 0);
      const r = ps[k].getBoundingClientRect();
      return { x: r.left, y: r.top, w: r.width, h: r.height };
    }, i);
    const f = path.join(outDir, `${prefix}_${String(i + 1).padStart(2, '0')}.png`);
    await page.screenshot({ path: f, clip: { x: Math.ceil(box.x), y: Math.ceil(box.y), width: Math.floor(box.w), height: Math.floor(box.h) } });
    files.push(path.basename(f));
  }
  console.log(JSON.stringify({ pages: n, files }));
  await browser.close();
})();
