# IA Generativa na Prática — FMABC (curso de 03/12/2026)

Material de preparação da palestra de 03/12/2026 (19h às 22h, Parque Tecnológico de Santo André).

## Por onde começar

- [`CONTEXTO.md`](CONTEXTO.md): o evento, os requisitos, as entregas e o que ficou em aberto.
- [`REFERENCIAS.md`](REFERENCIAS.md): índice de todas as fontes e de tudo o que foi produzido, com situação e uso.

## Onde está cada coisa

| Você quer | Abra |
|---|---|
| Dar a aula | `apresentacao/IA-Generativa-na-Pratica.html` (dois cliques; funciona sem internet) |
| Saber como conduzir | `atividades/GUIA-DO-CONDUTOR.md` |
| Imprimir o guia e o relatório | `impressao/` (PDF, A4); para refazer: `python3 scripts/imprimir.py` |
| Estudar o conteúdo | `relatorio/RELATORIO-APROFUNDADO.md` |
| Entregar as regras às duplas | `kit/REGRAS.md` |
| Ver os prompts de cada passo | `kit/PROMPTS.md` |
| Ver o sistema pronto | `kit/gabarito/agenda-clinica/index.html` |
| Criar o formulário de galeria e avaliação | `formulario/criar_formulario.gs` |
| Mudar um slide | `apresentacao/src/` e depois `python3 apresentacao/build.py` |
| Conferir os slides por capturas | `python3 apresentacao/capturas.py pasta` (requer Playwright e Chrome) |
| Saber de onde veio cada informação | `REFERENCIAS.md` |

## Estrutura

```
apresentacao/   arquivo final, fontes (src/), build.py, capturas.py, roteiro aprovado, modelo
atividades/     guia do condutor
kit/            REGRAS.md, PROMPTS.md e o sistema-gabarito
formulario/     script que cria o formulário do Google
relatorio/      relatório aprofundado
roteiro/        proposta inicial (histórico)
notas/          leaderboards, conselho de IAs, tokenizadores, skills e agentes
referencias/    transcrições dos vídeos
scripts/        utilitários
```

## Observações

- Manter o repositório **privado**: as transcrições são de vídeos de terceiros e servem só como material de estudo.
- Rankings, preços e nomes de modelos mudam rápido: toda informação desse tipo leva a data em que foi conferida.
