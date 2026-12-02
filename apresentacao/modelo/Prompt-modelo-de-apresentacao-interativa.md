# Prompt — apresentação interativa em HTML (arquivo único)

> **Como usar:** preencha os campos entre `[colchetes]` na seção 1, anexe o que tiver (logo, slides antigos, PDF, roteiro) e, de preferência, o arquivo **Modelo-apresentacao-Senac.html** (o esqueleto pronto com núcleo, menu, celular e zoom). Cole tudo numa conversa nova. O restante descreve o modelo e não precisa ser alterado.

---

## 1. O que eu quero

Crie uma **apresentação interativa** sobre **[TEMA]**, para **[PÚBLICO: quem assiste e o que já sabe]**, com duração de **[TEMPO]** e cerca de **[N]** slides.

- **Instituição / evento (linha do topo da capa):** [TEXTO]
- **Marcador da capa:** [ex.: "AULA 2 DE 10" — ou nada]
- **Título e subtítulo:** [TEXTO]
- **Disciplina / trilha:** [TEXTO]
- **Autor principal (com e-mail):** [NOME]
- **Segundo autor (menor, em cinza) — opcional:** [NOME]
- **Logo:** [anexado / não tenho]
- **Cores:** [manter azul-marinho `#112F83` + laranja `#DB860E` / trocar por `#______` e `#______`]
- **Conteúdo-fonte:** [anexos, tópicos ou roteiro]
- **Slides que precisam de simulador ou animação:** [liste as ideias, ou "sugira você"]

Antes de construir, **proponha o roteiro slide a slide** (título, o que aparece, qual interação) e espere eu aprovar.

---

## 2. Formato de entrega

- **Um único arquivo `.html`**, que abre com dois cliques em qualquer navegador, **sem internet**: todo o CSS e o JavaScript ficam dentro do arquivo, imagens e logo embutidos em base64. Nenhuma biblioteca externa (nada de reveal.js, Chart.js, D3, MathJax): gráficos e diagramas são desenhados à mão em **SVG** ou **canvas**.
- Palco fixo de **1920 × 1080 px**, redimensionado por `transform: scale()` para caber em qualquer janela, centralizado, mantendo a proporção 16:9. Todas as medidas dos slides são em pixels desse palco.
- Idioma: português do Brasil. Vírgula como separador decimal nos números mostrados.
- Fontes Open Sans embutidas no arquivo (woff2 em base64), para a aparência não mudar em computadores sem a fonte.
- **Se eu anexar o `Modelo-apresentacao-Senac.html`, parta dele:** mantenha núcleo, CSS, menu, celular e zoom como estão e troque só os slides, a lista de símbolos e as funções de inicialização.

## 3. Identidade visual

- **Cores:** azul-marinho `#112F83` (títulos, série 1, destaques frios), laranja `#DB860E` (ênfase, série 2), texto `#1F1F1F`, cinza `#5A5A5A` (texto secundário), linhas `#D9D9D9`, fundo branco. Tons suaves para caixas: `#E7EBF5` (azul) e `#FBF0E0` (laranja). Verde `#2E7D32` e vermelho `#B3261E` só para certo/errado ou uma terceira série.
- **Fontes:** Open Sans (com Segoe UI/Arial de reserva) para texto; Courier New para equações, código e números que mudam.
- **Título do slide:** canto superior esquerdo (x = 64, y = 88), 64 px, negrito, MAIÚSCULAS, azul. Um complemento do título pode vir em laranja.
- **Margem lateral:** 64 px. **Número da página:** canto inferior direito.
- **Barra de progresso:** linha laranja fina na base, proporcional ao slide atual.
- **Tamanhos mínimos:** corpo 26–34 px; nada abaixo de 19 px (é para projetor).
- **Componentes prontos:** cartão com filete colorido no topo; caixa com borda (azul ou laranja) e rótulo pequeno em maiúsculas; caixa de equação com barra colorida à esquerda; tabela simples com cabeçalho sublinhado; bloco de código azul com texto branco; botões retangulares com borda (o ativo fica preenchido); controle deslizante com rótulo à esquerda e valor em Courier à direita.
- **Transição entre slides:** fade com leve deslocamento horizontal (~0,45 s).

## 4. Slides obrigatórios

1. **Capa** — linha da instituição centralizada no topo; marcador em laranja; título enorme (≈96 px) em azul; subtítulo em cinza; embaixo à esquerda: disciplina (negrito), autor principal com e-mail e, numa linha menor e cinza, o segundo autor; logo embaixo à direita.
2. **Objetivos** — 3 a 4 itens numerados (01, 02…), números alternando azul e laranja.
3. **Como usar este arquivo** — cartões explicando cada tecla do menu (seção 6), com símbolos de exemplo para testar o tooltip.
4. **Conteúdo**, agrupado em **seções** (cada slide declara a sua; o sumário usa isso).
5. **Recapitulação** — 3 a 4 colunas numeradas com as ideias-chave.
6. **Glossário** — todos os símbolos, em colunas, gerado automaticamente da mesma lista dos tooltips.

## 5. Navegação

- **Avançar:** → , PageDown, espaço, Enter (compatível com passador de slides); no celular, botão ▸ ou deslizar. **Voltar:** ← , PageUp, Backspace. **Home/End:** primeiro/último slide.
- **Clique do mouse NÃO muda de slide.** Isso é essencial: o clique fica livre para os controles.
- Depois de usar um controle deslizante ou botão, ele **perde o foco** sozinho, para as setas voltarem a navegar. Com o foco num deslizante, as setas mexem no deslizante, não no slide.
- O número do slide vai para a URL (`#12`); recarregar a página volta ao mesmo slide.
- **Revelação por etapas:** elementos marcados como "fragmento" começam invisíveis e aparecem um a cada → (fade + subida de 14 px). ← esconde o último. Ao **voltar** de um slide seguinte, o slide anterior aparece já com tudo revelado.
- **Etapas animadas:** um slide pode registrar passos próprios (ex.: passo 1 desenha duas curvas, passo 2 desenha a linha de referência). A seta percorre esses passos antes de mudar de slide; cada passo aparece junto com o texto que o explica.

## 6. Menu do rodapé (recolhível)

Barra discreta no canto inferior direito, com um botão ▸/◂ para recolher. Cada item funciona por **clique ou tecla** e mostra o estado atual (ativo/desativado, aberto/fechado):

| tecla | item | o que faz |
|:--|:--|:--|
| ← → | navegar | lembrete |
| **F** | Tela cheia | entra/sai de tela cheia |
| **S** | Símbolos | sublinha (pontilhado) todos os símbolos do slide, mostrando o que tem definição |
| **L** | Legenda | liga/desliga a faixa de legenda no rodapé do slide |
| **G** | Glossário | abre painel sobreposto com todos os símbolos, com rolagem; Esc ou ✕ fecha |
| **M** | Sumário | abre grade com todos os slides, agrupados por seção, com número e título; o atual fica destacado; clicar leva direto |
| **H** | recolher | esconde/mostra o próprio menu |
| Esc | — | fecha glossário e sumário |

Com o sumário aberto, as setas não mudam de slide.

## 7. Sistema de símbolos

- Existe **uma lista única** de símbolos no código: para cada um, a forma escrita (ex.: `η`), um nome curto ("taxa de aprendizado") e uma definição de uma frase.
- No texto dos slides, cada símbolo é marcado com uma referência a essa lista. Isso alimenta quatro coisas automaticamente:
  1. **Tooltip:** passar o mouse sobre o símbolo mostra nome + definição (inclusive em rótulos dentro de SVG).
  2. **Modo Símbolos (S):** sublinha todos os símbolos marcados.
  3. **Legenda do slide (L):** faixa no rodapé listando só os símbolos **que aparecem naquele slide** (símbolo em negrito + nome curto). Slides sem símbolos, ou marcados para isso, ficam sem legenda.
  4. **Glossário (G)** e o slide final de glossário.
- Todo símbolo novo deve ser **definido no slide em que aparece pela primeira vez** e entrar na lista.

## 8. Interatividade — padrões que quero

Use sempre que ajudar a explicar; cada slide interativo deve funcionar sozinho, sem depender de outro.

- **Simulador com deslizantes:** o gráfico/diagrama redesenha em tempo real; o valor aparece ao lado em Courier.
- **Botão de reset** em todo simulador que o usuário pode "bagunçar" (volta aos valores iniciais).
- **Botões de alternância:** trocar conjunto de dados, cenário, ou "caso real × caso ideal".
- **Animação contínua** com botões para pausar em estados específicos (ex.: "parar no original", "parar no transformado", "animação contínua").
- **Treinar / pausar:** laço de animação que só roda enquanto o slide está visível e **para sozinho ao sair do slide**. "Novos dados" e "reset" também param a animação e limpam o gráfico.
- **Curvas que se desenham** da esquerda para a direita (≈2 s) ao entrar no slide ou no passo; botão "animar de novo" quando fizer sentido.
- **Elementos clicáveis no diagrama** (ex.: clicar num nó para editar os parâmetros dele); o selecionado ganha contorno.
- **Caixa de leitura** ao lado do gráfico, em frases, dizendo o que os números atuais significam (em vez de anotações em cima do gráfico).
- **Dados reais:** quando houver resultados numéricos, gere-os de verdade (rode o experimento, embuta os dados no arquivo) em vez de inventar curvas. Se algum trecho for ilustrativo, **escreva isso no slide**.

## 9. Celular, toque e zoom

- Estrutura `#vp > #pan > #stage`: o palco 1920×1080 é escalado para caber na janela (usar `window.innerWidth/innerHeight`, barras de rolagem escondidas — evita o slide “piscando” com zoom em tela cheia).
- **Zoom do navegador (Ctrl + / −) funciona:** detectar pela variação de `devicePixelRatio` e, com zoom, deixar a área rolável em vez de reescalar.
- **Celular:** botões ◂ ▸ e o número do slide sobrepostos na tela; deslizar o dedo no palco troca de slide (desligado quando há zoom); pinça funciona normalmente fora da tela cheia e, **em tela cheia, com uma pinça própria de dois dedos** (o navegador desliga a pinça nativa ali).
- Tooltips de símbolo abrem com **toque** no celular. O menu do rodapé vira um botão ☰ compacto em telas de toque.
- Aviso inicial discreto: no celular “↻ Gire o celular para ver maior”; no PC “Use as setas ← → do teclado para navegar”, que some ao primeiro uso das setas ou no botão ok.

## 10. Regras de diagramação (aprendidas na prática)

- **Aproveitar o espaço:** nada de conteúdo espremido num canto com metade do slide vazia. Preencha com dados, exemplos ou aumente o gráfico.
- **Centralização vertical:** o bloco de conteúdo fica centralizado entre o título e o rodapé. Em slides de duas colunas (texto à esquerda, gráfico à direita), a **coluna de texto é centralizada verticalmente** em relação ao gráfico.
- **Legendas fora do gráfico**, em linha horizontal (acima ou abaixo), com **amostra da cor/traço** de cada série — nunca texto solto em cima de curvas ou barras.
- **Cor = significado, do começo ao fim:** a mesma categoria tem a mesma cor em todos os slides, no texto e no gráfico (palavra "treino" em azul ↔ curva azul). Segunda série tracejada, para não depender só da cor.
- **Nada sobreposto:** rótulos não encostam em barras, curvas, eixos ou no menu do rodapé. Confira com 1, 2 e 3 elementos, e nos valores extremos dos controles.
- **Um conceito por slide.** Se um slide tem explicação + gráfico grande + tabela, divida em dois.
- **Equação + definição dos símbolos** logo abaixo, na primeira vez que aparece.
- **Texto curto:** frases, não parágrafos; negrito só na palavra-chave.
- **Slide de contexto** ("para onde vamos agora") antes de mudar de bloco: cartões numerados com o que vem a seguir.
- Em tabelas de comparação, a última coluna pode trazer um **mini-visual** (ex.: uma matriz 2 × 2 colorida) em vez de mais números.

## 11. Como construir e verificar

- Organize o código em arquivos-fonte separados e um script `build.py` que monta o `.html` único: `deck.css`, `slides.html` (só as `<section class="slide">`), `gloss.js` (lista de símbolos), `core_head.js` / `core_tail.js` (navegação, menu, tooltips, sumário, celular/zoom, função `plot()` de gráfico em SVG), `base.js` (laço de animação que só roda no slide ativo) e `widgets.js` com uma função `INIT.nome` **por slide interativo** (`data-init="nome"`).
- Atributos dos slides: `data-sec` (seção do sumário), `data-init` (interação), `data-nolegend` (sem faixa de legenda), `data-nocenter` (não centralizar verticalmente); fragmentos com a classe `f`; símbolos com `<i data-s="chave">`.
- **IDs únicos no arquivo inteiro:** cada slide interativo usa um prefixo próprio nos ids (ex.: `pjT`, `pjP`). Dois slides com o mesmo id quebram um deles sem erro no console.
- Cuidado com `</div>` sobrando dentro de um slide: fecha o palco e faz os slides seguintes sumirem. Conferir que o número de `#stage > .slide` bate com o esperado.
- Antes de entregar: abra o arquivo num navegador automatizado, **tire uma captura de cada slide** (com os fragmentos revelados) e revise uma a uma procurando sobreposição, texto cortado, espaço vazio e erros no console. Teste os botões e os controles nos valores extremos, e confira também em viewport de celular (retrato e paisagem) e com zoom de 110–150 %.
- Entregue o `.html` final e um resumo curto do que foi feito e do que é ilustrativo.

## 12. Como vou pedir ajustes

Vou revisar e responder no formato "Slide 7: …; Slide 12: …". Aplique só o que foi pedido, mantenha o resto igual, refaça a verificação por capturas e diga em poucas linhas o que mudou — incluindo qualquer número meu que você tenha corrigido.
