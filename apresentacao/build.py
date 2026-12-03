"""Monta o arquivo único da apresentação.

Uso:  python3 apresentacao/build.py
Saída: apresentacao/IA-Generativa-na-Pratica.html (abre com dois cliques, sem internet)

Fontes em apresentacao/src/:
  deck.css, deck_extra.css   estilos (o primeiro vem do modelo, com as fontes embutidas)
  lib.py                     funções de montagem e lista de termos (glossário)
  slides_a.py, slides_b.py   conteúdo dos slides
  pratica.py                 passos da prática e prompts (gera também kit/PROMPTS.md)
  core_head.js, base.js, core_tail.js   navegação, menu, celular e zoom (do modelo)
  widgets.js                 simuladores
  slides.html, gloss.js      gerados aqui, para conferência
"""
import base64
import json
import pathlib
import re
import sys

AQUI = pathlib.Path(__file__).resolve().parent
SRC = AQUI / 'src'
sys.path.insert(0, str(SRC))

import lib  # noqa: E402
import slides_a  # noqa: E402,F401

try:
    import slides_b  # noqa: F401
except ModuleNotFoundError:
    pass


def ler(nome):
    return (SRC / nome).read_text(encoding='utf-8')


def main():
    slides = '\n\n'.join(lib.SLIDES)
    gloss = 'const G = ' + json.dumps(lib.G, ensure_ascii=False, indent=1) + ';\n'
    (SRC / 'slides.html').write_text(slides, encoding='utf-8')
    (SRC / 'gloss.js').write_text(gloss, encoding='utf-8')

    # conferências baratas antes de montar
    ids = re.findall(r'\bid="([^"]+)"', slides)
    repetidos = sorted({i for i in ids if ids.count(i) > 1})
    if repetidos:
        sys.exit(f'ids repetidos: {repetidos}')
    faltam = sorted(set(re.findall(r'data-s="([^"]+)"', slides)) - set(lib.G))
    if faltam:
        sys.exit(f'termos sem definição: {faltam}')
    inits = re.findall(r'data-init="([^"]+)"', slides)
    rep_init = sorted({i for i in inits if inits.count(i) > 1})
    if rep_init:
        sys.exit(f'data-init repetido: {rep_init}')
    if slides.count('<section') != slides.count('</section>'):
        sys.exit('seções desbalanceadas')
    for n, s in enumerate(lib.SLIDES, 1):
        if s.count('<div') != s.count('</div>'):
            sys.exit(f'slide {n}: <div> desbalanceado ({s.count("<div")} abre, {s.count("</div>")} fecha)')

    img_css = ''.join(
        f'.lg-{p.stem}{{background-image:url(data:image/webp;base64,{base64.b64encode(p.read_bytes()).decode()})}}\n'
        for p in sorted((SRC / 'img').glob('*.webp')))
    tk = (AQUI / 'demos' / 'o200k.bundle.js').read_text(encoding='utf-8')
    qr = (SRC / 'vendor' / 'qrcode.js').read_text(encoding='utf-8')   # qrcode-generator 2.0.4, licença MIT
    js = "(function(){\n'use strict';\n" + gloss + ler('core_head.js') + '\n' + ler('base.js') + '\n' + ler('widgets.js') + '\n' + ler('core_tail.js') + '})();\n'
    html = ('<!doctype html>\n<html lang="pt-BR"><head><meta charset="utf-8">'
            '<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">'
            '<meta name="mobile-web-app-capable" content="yes"><meta name="apple-mobile-web-app-capable" content="yes">\n'
            '<title>IA Generativa na Prática</title>\n<style>' + ler('deck.css') + '\n' + ler('deck_extra.css') + img_css + '</style></head><body>\n'
            '<div id="vp"><div id="pan"><div id="stage">\n' + slides + '\n\n' + ler('shell_tail.html')
            + '<script>' + tk.replace('</script', '<\\/script') + '</script>\n<script>' + qr.replace('</script', '<\\/script') + '</script>\n<script>' + js + '</script></body></html>\n')
    saida = AQUI / 'IA-Generativa-na-Pratica.html'
    saida.write_text(html, encoding='utf-8')
    # cópia para publicação (GitHub Pages lendo a pasta /docs da branch main)
    docs = AQUI.parent / 'docs'
    docs.mkdir(exist_ok=True)
    (docs / 'index.html').write_text(html, encoding='utf-8')
    (docs / 'REGRAS.txt').write_text((AQUI.parent / 'kit' / 'REGRAS.md').read_text(encoding='utf-8'), encoding='utf-8')
    print(f'{len(lib.SLIDES)} slides · {saida.stat().st_size / 1e6:.1f} MB · {saida.name}')


if __name__ == '__main__':
    main()
