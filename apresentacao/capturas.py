"""Abre a apresentação num Chrome automatizado, tira uma captura de cada slide
(com os fragmentos revelados) e aponta problemas de diagramação.

Uso:  python3 apresentacao/capturas.py [pasta_de_saida] [primeiro] [ultimo]
Requer: playwright (pip) e Google Chrome instalado.
"""
import asyncio
import pathlib
import sys

from playwright.async_api import async_playwright

AQUI = pathlib.Path(__file__).resolve().parent
ARQ = AQUI / 'IA-Generativa-na-Pratica.html'

CHECA = """
() => {
  const s = document.querySelector('.slide.active'), st = document.getElementById('stage').getBoundingClientRect();
  const k = st.width / 1920, out = [];
  const vis = e => { const c = getComputedStyle(e); return c.display !== 'none' && c.visibility !== 'hidden'; };
  for (const e of s.querySelectorAll('*')) {
    if (!vis(e) || e.closest('.pp:not(.on),.dl:not(.on),.cyt:not(.on),.fb')) continue;
    const r = e.getBoundingClientRect(); if (!r.width || !r.height) continue;
    const x0 = (r.left - st.left) / k, y0 = (r.top - st.top) / k, x1 = (r.right - st.left) / k, y1 = (r.bottom - st.top) / k;
    if (x1 > 1925 || y1 > 1085 || x0 < -5) out.push('fora do palco: ' + e.tagName + '.' + e.className + ' ' + Math.round(x1) + 'x' + Math.round(y1));
    if (e.scrollWidth > e.clientWidth + 4 && getComputedStyle(e).overflowX === 'hidden' && e.children.length === 0) out.push('texto cortado: ' + e.className);
    const fs = parseFloat(getComputedStyle(e).fontSize);
    if (e.children.length === 0 && e.textContent.trim() && fs < 19 && !e.closest('svg')) out.push('fonte ' + fs + 'px: ' + e.textContent.trim().slice(0, 30));
  }
  const kids = [...s.children].filter(e => e.classList.contains('abs') && vis(e));
  let bot = 0; kids.forEach(e => { bot = Math.max(bot, (e.getBoundingClientRect().bottom - st.top) / k); });
  const leg = s.querySelector('.legend'); const lim = leg ? (leg.getBoundingClientRect().top - st.top) / k : 1030;
  if (bot > lim + 2) out.push('conteúdo invade o rodapé: ' + Math.round(bot) + ' > ' + Math.round(lim));
  const t = s.querySelector('.t'); if (t) { const tb = (t.getBoundingClientRect().bottom - st.top) / k; let top = 1e9;
    kids.forEach(e => { if (e !== t) top = Math.min(top, (e.getBoundingClientRect().top - st.top) / k); }); if (top < tb - 2) out.push('conteúdo sobre o título: ' + Math.round(top) + ' < ' + Math.round(tb));
    if (t.getBoundingClientRect().height / k > 150) out.push('título em mais de duas linhas'); }
  const rod = s.querySelector('.rod');
  if (rod) { const R = rod.getBoundingClientRect();
    for (const e of s.querySelectorAll('*')) {
      if (e.closest('.rod,.legend,.pg') || !vis(e) || e.closest('.pp:not(.on),.dl:not(.on),.cyt:not(.on),.fb')) continue;
      if (e.children.length && !e.matches('button,input,select,textarea,.node,.logo,.lgi,.qr,td')) continue;
      const r = e.getBoundingClientRect(); if (!r.width || !r.height) continue;
      if (r.left < R.right + 8 && r.right > R.left && r.top < R.bottom && r.bottom > R.top - 8)
        out.push('encosta nos logos do rodapé: ' + (e.textContent || e.className).trim().slice(0, 40)); } }
  return [...new Set(out)].slice(0, 6);
}
"""


async def main():
    pasta = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else '/tmp/capturas')
    pasta.mkdir(parents=True, exist_ok=True)
    async with async_playwright() as p:
        b = await p.chromium.launch(channel='chrome', args=['--no-sandbox'])
        pg = await b.new_page(viewport={'width': 1920, 'height': 1080})
        erros = []
        pg.on('console', lambda m: erros.append(m.text) if m.type == 'error' else None)
        pg.on('pageerror', lambda e: erros.append(str(e)))
        await pg.goto(ARQ.as_uri())
        await pg.wait_for_timeout(800)
        n = await pg.evaluate("document.querySelectorAll('#stage > .slide').length")
        a = int(sys.argv[2]) if len(sys.argv) > 2 else 1
        z = int(sys.argv[3]) if len(sys.argv) > 3 else n
        await pg.evaluate("document.getElementById('hud').classList.add('closed');document.body.classList.add('rotok')")
        problemas = 0
        for i in range(a, z + 1):
            await pg.evaluate(f'deckShow({i - 1}, true)')
            await pg.wait_for_timeout(650)
            achados = await pg.evaluate(CHECA)
            await pg.screenshot(path=str(pasta / f's{i:02d}.png'))
            if achados:
                problemas += 1
                print(f'slide {i}: ' + ' | '.join(achados))
        print(f'{n} slides no arquivo · {z - a + 1} capturados · {problemas} com alerta · erros de console: {erros[:5]}')
        await b.close()


asyncio.run(main())
