// 기기 5종(아이폰·갤럭시·아이패드·갤럭시 탭·아이패드 가로) 화면 넘침·오류 검사. 사용: node device_test.js /절대경로/웹판.html [스크린샷폴더]
const { chromium, devices } = require('playwright');
(async () => {
  const b = await chromium.launch(); const S=(process.argv[3]||require('os').tmpdir())+'/';
  const list = [['iPhone 13','iph'],['Galaxy S9+','gs9'],['iPad Mini','ipadm'],['Galaxy Tab S4','tab'],['iPad Pro 11 landscape','ipadl']];
  for (const [d, n] of list) {
    const ctx = await b.newContext({ ...devices[d] }); const p = await ctx.newPage();
    const errs=[]; p.on('pageerror', e=>errs.push(e.message));
    await p.goto('file://' + process.argv[2]); await p.waitForTimeout(700);
    const info = await p.evaluate(() => ({cw: document.documentElement.clientWidth, sw: document.documentElement.scrollWidth, m: document.documentElement.classList.contains('m')}));
    await p.screenshot({ path: S+`d_${n}_1.png` });
    await p.evaluate(() => document.getElementById('p4').scrollIntoView()); await p.waitForTimeout(1600);
    await p.screenshot({ path: S+`d_${n}_2.png` });
    if (n==='iph') { await p.locator('.kwn').first().tap(); await p.waitForTimeout(600); await p.screenshot({ path: S+'d_iph_3.png' }); }
    console.log(d, JSON.stringify(info), errs.join('|')); await ctx.close();
  }
  await b.close();
})();
