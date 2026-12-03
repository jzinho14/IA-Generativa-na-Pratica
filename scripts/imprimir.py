"""Gera as versões para impressão (PDF, A4) do guia do condutor e do relatório.

Uso:  python3 scripts/imprimir.py
Saída: impressao/Guia-do-condutor.pdf e impressao/Relatorio-aprofundado.pdf
Requer: pandoc, playwright (pip) e Google Chrome.
"""
import asyncio
import pathlib
import re
import subprocess

from playwright.async_api import async_playwright

RAIZ = pathlib.Path(__file__).resolve().parents[1]
SAIDA = RAIZ / 'impressao'

DOCS = [
    ('atividades/GUIA-DO-CONDUTOR.md', 'Guia-do-condutor.pdf', 'Guia do condutor e roteiro de fala'),
    ('relatorio/RELATORIO-APROFUNDADO.md', 'Relatorio-aprofundado.pdf', 'Relatório aprofundado'),
]

# fontes Open Sans já embutidas na apresentação
FONTES = ''.join(re.findall(r'@font-face\{[^}]*\}', (RAIZ / 'apresentacao/src/deck.css').read_text(encoding='utf-8')))

CSS = FONTES + '''
@page { size: A4; margin: 20mm 18mm 18mm 18mm; }
html { font-family: 'Open Sans', 'Segoe UI', Arial, sans-serif; font-size: 11pt; line-height: 1.5; color: #1F1F1F; }
body { margin: 0; }
h1 { font-size: 22pt; color: #0B2545; margin: 0 0 4pt; line-height: 1.2; }
.sub { color: #5A5A5A; font-size: 10pt; margin-bottom: 14pt; padding-bottom: 8pt; border-bottom: 2pt solid #087F98; }
h2 { font-size: 15pt; color: #0B2545; margin: 18pt 0 6pt; border-bottom: 1pt solid #D9D9D9; padding-bottom: 2pt; break-after: avoid; }
h3 { font-size: 12pt; color: #087F98; margin: 12pt 0 4pt; break-after: avoid; }
p { margin: 0 0 7pt; orphans: 3; widows: 3; }
ul, ol { margin: 0 0 8pt; padding-left: 18pt; }
li { margin: 2pt 0; }
ul.task-list { list-style: none; padding-left: 2pt; } ul.task-list li { padding-left: 17pt; text-indent: -17pt; }
ul.task-list input[type=checkbox] { width: 10pt; height: 10pt; margin: 0 6pt 0 0; vertical-align: -1pt; }
strong { color: #0B2545; }
code { font-family: 'Courier New', monospace; font-size: 9.5pt; background: #F1F4F8; padding: 0 2pt; border-radius: 2pt; }
pre { background: #F1F4F8; padding: 6pt 8pt; border-radius: 3pt; white-space: pre-wrap; font-size: 9pt; break-inside: avoid; }
pre code { background: none; padding: 0; }
table { border-collapse: collapse; width: 100%; margin: 4pt 0 10pt; font-size: 9.5pt; line-height: 1.35; }
th { text-align: left; color: #5A5A5A; font-size: 8.5pt; text-transform: uppercase; letter-spacing: .4pt; border-bottom: 1.5pt solid #0B2545; padding: 4pt 6pt; }
td { border-bottom: .6pt solid #D9D9D9; padding: 4pt 6pt; vertical-align: top; }
tr { break-inside: avoid; }
td:first-child { font-weight: 600; color: #0B2545; }
hr { border: none; border-top: 1pt solid #D9D9D9; margin: 12pt 0; }
a { color: #087F98; text-decoration: none; }
a[href^="http"]::after { content: " (" attr(href) ")"; color: #5A5A5A; font-size: 8.5pt; word-break: break-all; }
'''


def html_de(md_path, titulo):
    md = (RAIZ / md_path).read_text(encoding='utf-8')
    md = re.sub(r'\A# [^\n]*\n', '', md)          # o título vai no cabeçalho próprio
    corpo = subprocess.run(['pandoc', '-f', 'gfm', '-t', 'html5'], input=md, capture_output=True,
                           text=True, check=True).stdout
    return (f'<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><style>{CSS}</style></head><body>'
            f'<h1>{titulo}</h1><div class="sub">IA Generativa na Prática · Semana de Tecnologia e IA em Saúde · FMABC · 03 e 04/12/2026</div>'
            f'{corpo}</body></html>')


RODAPE = ('<div style="width:100%;font-size:8pt;color:#5A5A5A;padding:0 18mm;display:flex;justify-content:space-between;font-family:Arial">'
          '<span>{titulo}</span><span><span class="pageNumber"></span> / <span class="totalPages"></span></span></div>')


async def main():
    SAIDA.mkdir(exist_ok=True)
    async with async_playwright() as p:
        b = await p.chromium.launch(channel='chrome', args=['--no-sandbox'])
        pg = await b.new_page()
        for md, pdf, titulo in DOCS:
            tmp = SAIDA / (pdf + '.html')
            tmp.write_text(html_de(md, titulo), encoding='utf-8')
            await pg.goto(tmp.as_uri())
            await pg.wait_for_timeout(300)
            await pg.pdf(path=str(SAIDA / pdf), format='A4', print_background=True, display_header_footer=True,
                         header_template='<div></div>', footer_template=RODAPE.replace('{titulo}', titulo),
                         margin={'top': '20mm', 'bottom': '18mm', 'left': '18mm', 'right': '18mm'})
            tmp.unlink()
            print(pdf)
        await b.close()


asyncio.run(main())
