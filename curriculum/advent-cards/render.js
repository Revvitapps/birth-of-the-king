const { chromium } = require('playwright');
(async () => {
  const [html, pdf] = process.argv.slice(2);
  const b = await chromium.launch(); const p = await b.newPage();
  await p.goto('file://' + html); await p.waitForLoadState('networkidle');
  await p.evaluate(() => document.fonts.ready);
  const over = await p.evaluate(() => [...document.querySelectorAll('.cb,.cf,.cv-panel,.info-body')].filter(e => e.scrollHeight > e.clientHeight + 1 || e.scrollWidth > e.clientWidth + 1).map(e => (e.querySelector('.cb-head,.cf-title,.cf-top')||e).textContent.slice(0,40) + ' ' + e.scrollHeight + '/' + e.clientHeight));
  console.log('overflow:', JSON.stringify(over));
  const fonts = await p.evaluate(() => [...document.fonts].filter(f=>f.status==='loaded').map(f=>f.family));
  await p.pdf({ path: pdf, width: '11in', height: '8.5in', printBackground: true, tagged: true, preferCSSPageSize: true, outline: false });
  await b.close();
})();
