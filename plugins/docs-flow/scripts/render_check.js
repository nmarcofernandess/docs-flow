// Confere um quadro de conceito: abre no Chromium, mede, fotografa e acusa vazamento e requisição externa.
// Uso: node render_check.js <quadro.html> <saida.png> [largura=1920]
// Saída: uma linha JSON {height, boards, external, overflowX}. Sai com código 1 se algo falhar.
const { chromium } = require('playwright');
const path = require('path');

(async () => {
  const [file, png, width = '1920'] = process.argv.slice(2);
  if (!file || !png) { console.error('uso: node render_check.js <card.html> <saida.png> [largura]'); process.exit(2); }
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: Number(width) + 64, height: 1200 } });
  const external = [];
  page.on('request', r => { const u = r.url(); if (!u.startsWith('file:') && !u.startsWith('data:')) external.push(u); });
  await page.goto('file://' + path.resolve(file));
  await page.evaluate(() => { const f = document.getElementById('fit'); if (f) { f.checked = false; f.dispatchEvent(new Event('change')); } const t = document.querySelector('.top'); if (t) t.style.display = 'none'; });
  await page.waitForTimeout(300);
  const info = await page.evaluate(() => {
    const boards = [...document.querySelectorAll('.board')];
    const b = boards[0];
    // Conteúdo que vaza para a direita do card indica tabela larga demais ou texto sem quebra.
    let overflowX = 0;
    if (b) {
      const right = b.getBoundingClientRect().right;
      b.querySelectorAll('*').forEach(el => { const r = el.getBoundingClientRect(); if (r.right > right + 1) overflowX++; });
    }
    return { boards: boards.length, height: b ? Math.ceil(b.getBoundingClientRect().height) : 0, overflowX };
  });
  const el = await page.$('.board');
  if (el) await el.screenshot({ path: png });
  await browser.close();
  const result = { ...info, external: external.length };
  console.log(JSON.stringify(result));
  if (!info.boards || !info.height || external.length || info.overflowX) process.exit(1);
})();
