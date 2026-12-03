# Guia do condutor

Para quem vai dar a aula: João e o prof. Jorge no dia 3, o prof. Raphael no dia 4. Serve também de roteiro de fala.

Arquivo da aula: `apresentacao/IA-Generativa-na-Pratica.html` (dois cliques, abre no Chrome, funciona sem internet).

## Antes de sair de casa

- [ ] Abrir a apresentação no computador que vai ao projetor e percorrer os 90 slides uma vez.
- [ ] **Testar os prompts do `kit/PROMPTS.md` numa conta gratuita** de pelo menos duas IAs. Ainda não foram testados; ajuste o que não funcionar em `apresentacao/src/pratica.py` e rode `python3 apresentacao/build.py`.
- [ ] Digitar no próprio slide o endereço do kit (slide 72) e o do formulário (slide 83): o código QR aparece na hora e o endereço fica salvo naquele navegador. O do kit aparece também no slide 87. Dá para abrir o arquivo já preenchido: `IA-Generativa-na-Pratica.html?kit=ENDEREÇO&form=ENDEREÇO`.
- [ ] Criar o formulário: `formulario/criar_formulario.gs` (instruções no próprio arquivo).
- [ ] Decidir como o `REGRAS.md` chega às duplas: link curto, pasta compartilhada ou pendrive.
- [ ] Copiar a pasta `kit/` para um pendrive (plano B sem internet).
- [ ] Demonstrações: testar cada uma e gravar um vídeo curto de reserva.

| Demonstração | Slide | O que precisa estar pronto |
|---|---|---|
| Conselho de IAs | 28 | Skill instalada; uma pergunta de decisão em saúde escolhida |
| Contas com código | 51 | Uma conta grande para pedir com e sem código |
| Pesquisa no PubMed | 56 | Conector ligado; tema escolhido; duas fontes para abrir |
| App que chama a API | 61 | Chave configurada **só na sua máquina**, com teto de gasto; versão do gabarito com o botão "explicar" |
| Fusion por MCP | 64 | Fusion aberto antes da aula (o servidor só conecta com o programa aberto); peça simples ensaiada |
| IA dirigindo o navegador | 84 | Extensão instalada; gabarito aberto |

A versão do gabarito com o botão de API **não existe ainda**: é uma pendência (ver o fim deste guia).

## Tempo

| Bloco | Slides | Minutos | Se o relógio apertar |
|---|---|---|---|
| A. Abertura | 1–6 | 4 | — |
| B. Por que agora | 7–9 | 4 | Só o slide 9 |
| C. Como a IA gera texto | 10–17 | 10 | Pular 14 e 15 |
| D. Onde mora o contexto | 18–22 | 6 | Só 19 e 21 |
| E. Dá para confiar? | 23–28 | 9 | — |
| F. Como escolher | 29–37 | 10 | Pular 33; mostrar 35 ou 36 |
| G. Engenharia de prompt | 38–47 | 14 | — |
| H. De chatbot a agente | 48–56 | 10 | Pular 55 |
| I. Ensinar e conectar | 57–65 | 10 | Pular 59; uma demonstração só |
| J. Cuidados | 66–68 | 3 | Só 68 |
| **Teoria** | | **80** | **≈ 60 com os cortes** |
| K. Prática | 69–85 | 100 | Passos 6 e 8 viram demonstração: ≈ 80 |
| L. Fechamento | 86–90 | 5 | — |

## Roteiro de fala, bloco a bloco

**A. Abertura.** No slide 2 (oferecimento), espere os logos entrarem antes de avançar. Diga logo que a segunda metade é mão na massa e que qualquer IA serve. Peça para formarem duplas já.

**B. Por que agora.** Conte o caso do laboratório virtual em uma frase e deixe a pergunta no ar: o que separa aquilo de um chat? A resposta é o slide 9, que volta no resumo.

**C. Como a IA gera texto.**
- Slide 10: clique em "sortear 1" várias vezes; depois mexa na variedade. Mensagem: há sorteio, por isso a mesma pergunta dá respostas diferentes.
- Slide 12: digite o nome de alguém da sala e um termo médico. Mensagem: palavra rara vira vários pedaços.
- Slide 13: peça à sala para contar os "r" de "otorrinolaringologista" e explique por que a IA erra isso.
- Slide 16: encha a janela até transbordar e clique em "novo chat". É o hábito mais barato do curso.

**D. Onde mora o contexto.** Abra, ao vivo, as configurações de memória e de treino de uma IA. Em saúde, a regra é uma só: caso fictício.

**E. Dá para confiar?**
- Slide 23: deixe a sala votar antes de revelar.
- Slide 25: gire o botão até "saúde".
- Slide 26: se der tempo, faça a pergunta que puxa e a neutra ao vivo, na mesma IA.
- Slide 28: três setas percorrem as etapas; depois a demonstração da skill. Diga em voz alta: cinco papéis no mesmo modelo não são cinco modelos, e vários modelos podem errar juntos.

**F. Como escolher.**
- Slide 30: mova os três controles. Mensagem: comece no equilibrado.
- Slide 31: a regra prática (melhorar o pedido → ligar o raciocínio → trocar de modelo) é a ponte para o bloco seguinte.
- Slide 33 tem o selo "muda com frequência": diga que os nomes mudam e mande abrir o seletor da própria IA.
- Slides 35 e 36: os dados são de 02/12/2026. Em 35, troque de aba e mostre o líder mudando. Em 36, abra DrugDiscoveryBench (gancho com a abertura) e DistressBench.
- Slide 37: aproxime as duas notas até virar empate.

**G. Engenharia de prompt.** É o bloco do prof. Jorge.
- Slide 39: as seis cores voltam nos cartões da prática. Vale repetir isso.
- Slide 40: ligue as partes uma a uma e mostre os tokens subindo. Bom prompt custa mais tokens de entrada e economiza idas e vindas.
- Slide 42: temperatura. O aviso em letra menor, embaixo do texto, é importante: há fabricante que recomenda não mexer no padrão em modelos novos.
- Slide 43: aumente o número de mensagens e mostre a conta crescer.
- Slide 44 tem o selo "muda com frequência".
- Slide 47 prepara o passo 7 da prática.

**H. De chatbot a agente.** O slide 52 (ciclo) é o centro do curso: a verificação é o que separa agente de gerador de texto. O slide 53 fecha a história da abertura.

**I. Ensinar e conectar.** Skill ensina, MCP conecta, plugin empacota, API é para programas. No slide 58, digite pedidos e mostre a skill "acordando". No slide 61, explique por que a chave não vai para a sala.

**J. Cuidados.** Três frases: texto lido é dado e não ordem; permissão mínima; em saúde a IA não assina.

## Condução da prática

**Regra de ouro:** em cada passo, as duplas escrevem o próprio prompt **antes** de o cartão virar. Dê dois ou três minutos, peça que uma dupla leia o dela em voz alta, e só então clique no cartão. Ao virar, aponte as cores: que parte da anatomia faltou no prompt da dupla?

| Passo | Slide | O que costuma travar | O que fazer |
|---|---|---|---|
| 0 Preparar | 73 | Criar conta; achar onde salvar | Dupla sem conta junta-se a outra; mostre as pastas no seu computador |
| 1 Regras | 74 | Colar o arquivo inteiro | Mostre onde ficam as instruções fixas em uma IA; nas outras, colar no chat |
| 2 Planejar | 75 | A IA já sai programando | É o "sem código" que faltou no pedido: bom gancho para restrições |
| 3 Construir | 76 | Salvar com extensão errada; arquivo incompleto | "Salvar como → Todos os arquivos → UTF-8"; pedir "o arquivo inteiro" |
| 4 Testar | 77 | Teste falha | Perguntar à IA se o erro é do código ou do teste (aconteceu no gabarito) |
| 5 Celular | 78 | Não acham o modo dispositivo | F12, depois Ctrl+Shift+M |
| 6 Segunda opinião | 79 | Só têm uma IA | Chat novo na mesma IA, com o papel de revisor |
| 7 Caminho de volta | 80–81 | Prompt enorme | O limite de 60 linhas é a restrição; compare com o prompt-mestre |
| 8 Publicar | 82 | Conta no GitHub | Opcional; faça você, com o gabarito, se a sala estiver cansada |
| 9 Mostrar | 83 | — | Planilha de respostas no telão |

Montar as pastas: faça junto, no seu computador, antes do passo 3. São quatro subpastas.

Se a IA de uma dupla atingir o limite de mensagens: abrir outra IA, colar o `REGRAS.md` e dizer em que arquivo parou.

## Pendências conhecidas

- Prompts não testados em contas gratuitas.
- Versão do gabarito com o botão de API para a demonstração do slide 61.
- Tabelas com o selo "muda com frequência" (slides 33, 44 e 57): o conteúdo não foi conferido nas páginas oficiais de cada empresa.
- Endereço público para o kit: o repositório é privado, então o `REGRAS.md` precisa de um link (pasta compartilhada, por exemplo) ou de pendrive.
- Formulário: rodar `formulario/criar_formulario.gs` e digitar o endereço no slide 83.
- Passo a passo atual do GitHub Pages: o cartão do passo 8 deixa a IA guiar; confirme uma vez antes da aula.
