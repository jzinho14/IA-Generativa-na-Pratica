# Guia do condutor

Para quem vai dar a aula: João e o prof. Jorge no dia 3, o prof. Raphael no dia 4. Serve também de roteiro de fala.

Arquivo da aula: `apresentacao/IA-Generativa-na-Pratica.html` (dois cliques, abre no Chrome, funciona sem internet).

## Antes de sair de casa

- [ ] Abrir a apresentação no computador que vai ao projetor e percorrer os 89 slides uma vez.
- [ ] **Testar os prompts do `kit/PROMPTS.md` numa conta gratuita** de pelo menos duas IAs. Ainda não foram testados; ajuste o que não funcionar em `apresentacao/src/pratica.py` e rode `python3 apresentacao/build.py`.
- [ ] Preencher o que está entre colchetes na apresentação: endereço do kit (slide 71), endereço do formulário (slide 82), e-mails (slide 89), repositório (slide 86). Os códigos QR e os logos são espaços reservados.
- [ ] Criar o formulário: `formulario/criar_formulario.gs` (instruções no próprio arquivo).
- [ ] Decidir como o `REGRAS.md` chega às duplas: link curto, pasta compartilhada ou pendrive.
- [ ] Copiar a pasta `kit/` para um pendrive (plano B sem internet).
- [ ] Demonstrações: testar cada uma e gravar um vídeo curto de reserva.

| Demonstração | Slide | O que precisa estar pronto |
|---|---|---|
| Conselho de IAs | 27 | Skill instalada; uma pergunta de decisão em saúde escolhida |
| Contas com código | 50 | Uma conta grande para pedir com e sem código |
| Pesquisa no PubMed | 55 | Conector ligado; tema escolhido; duas fontes para abrir |
| App que chama a API | 60 | Chave configurada **só na sua máquina**, com teto de gasto; versão do gabarito com o botão "explicar" |
| Fusion por MCP | 63 | Fusion aberto antes da aula (o servidor só conecta com o programa aberto); peça simples ensaiada |
| IA dirigindo o navegador | 83 | Extensão instalada; gabarito aberto |

A versão do gabarito com o botão de API **não existe ainda**: é uma pendência (ver o fim deste guia).

## Tempo

| Bloco | Slides | Minutos | Se o relógio apertar |
|---|---|---|---|
| A. Abertura | 1–5 | 4 | — |
| B. Por que agora | 6–8 | 4 | Só o slide 8 |
| C. Como a IA gera texto | 9–16 | 10 | Pular 13 e 14 |
| D. Onde mora o contexto | 17–21 | 6 | Só 18 e 20 |
| E. Dá para confiar? | 22–27 | 9 | — |
| F. Como escolher | 28–36 | 10 | Pular 32; mostrar 34 ou 35 |
| G. Engenharia de prompt | 37–46 | 14 | — |
| H. De chatbot a agente | 47–55 | 10 | Pular 54 |
| I. Ensinar e conectar | 56–64 | 10 | Pular 58; uma demonstração só |
| J. Cuidados | 65–67 | 3 | Só 67 |
| **Teoria** | | **80** | **≈ 60 com os cortes** |
| K. Prática | 68–84 | 100 | Passos 6 e 8 viram demonstração: ≈ 80 |
| L. Fechamento | 85–89 | 5 | — |

## Roteiro de fala, bloco a bloco

**A. Abertura.** Diga logo que a segunda metade é mão na massa e que qualquer IA serve. Peça para formarem duplas já.

**B. Por que agora.** Conte o caso do laboratório virtual em uma frase e deixe a pergunta no ar: o que separa aquilo de um chat? A resposta é o slide 8, que volta no resumo.

**C. Como a IA gera texto.**
- Slide 9: clique em "sortear 1" várias vezes; depois mexa na variedade. Mensagem: há sorteio, por isso a mesma pergunta dá respostas diferentes.
- Slide 11: digite o nome de alguém da sala e um termo médico. Mensagem: palavra rara vira vários pedaços.
- Slide 12: peça à sala para contar os "r" de "otorrinolaringologista" e explique por que a IA erra isso.
- Slide 15: encha a janela até transbordar e clique em "novo chat". É o hábito mais barato do curso.

**D. Onde mora o contexto.** Abra, ao vivo, as configurações de memória e de treino de uma IA. Em saúde, a regra é uma só: caso fictício.

**E. Dá para confiar?**
- Slide 22: deixe a sala votar antes de revelar.
- Slide 24: gire o botão até "saúde".
- Slide 25: se der tempo, faça a pergunta que puxa e a neutra ao vivo, na mesma IA.
- Slide 27: três setas percorrem as etapas; depois a demonstração da skill. Diga em voz alta: cinco papéis no mesmo modelo não são cinco modelos, e vários modelos podem errar juntos.

**F. Como escolher.**
- Slide 29: mova os três controles. Mensagem: comece no equilibrado.
- Slide 30: a regra prática (melhorar o pedido → ligar o raciocínio → trocar de modelo) é a ponte para o bloco seguinte.
- Slide 32 tem o selo "a verificar": diga que os nomes mudam e mande abrir o seletor da própria IA.
- Slides 34 e 35: os dados são de 02/12/2026. Em 34, troque de aba e mostre o líder mudando. Em 35, abra DrugDiscoveryBench (gancho com a abertura) e DistressBench.
- Slide 36: aproxime as duas notas até virar empate.

**G. Engenharia de prompt.** É o bloco do prof. Jorge.
- Slide 38: as seis cores voltam nos cartões da prática. Vale repetir isso.
- Slide 39: ligue as partes uma a uma e mostre os tokens subindo. Bom prompt custa mais tokens de entrada e economiza idas e vindas.
- Slide 41: temperatura. O aviso do rodapé é importante: há fabricante que recomenda não mexer no padrão em modelos novos.
- Slide 42: aumente o número de mensagens e mostre a conta crescer.
- Slide 43 tem o selo "a verificar".
- Slide 46 prepara o passo 7 da prática.

**H. De chatbot a agente.** O slide 51 (ciclo) é o centro do curso: a verificação é o que separa agente de gerador de texto. O slide 52 fecha a história da abertura.

**I. Ensinar e conectar.** Skill ensina, MCP conecta, plugin empacota, API é para programas. No slide 57, digite pedidos e mostre a skill "acordando". No slide 60, explique por que a chave não vai para a sala.

**J. Cuidados.** Três frases: texto lido é dado e não ordem; permissão mínima; em saúde a IA não assina.

## Condução da prática

**Regra de ouro:** em cada passo, as duplas escrevem o próprio prompt **antes** de o cartão virar. Dê dois ou três minutos, peça que uma dupla leia o dela em voz alta, e só então clique no cartão. Ao virar, aponte as cores: que parte da anatomia faltou no prompt da dupla?

| Passo | Slide | O que costuma travar | O que fazer |
|---|---|---|---|
| 0 Preparar | 72 | Criar conta; achar onde salvar | Dupla sem conta junta-se a outra; mostre as pastas no seu computador |
| 1 Regras | 73 | Colar o arquivo inteiro | Mostre onde ficam as instruções fixas em uma IA; nas outras, colar no chat |
| 2 Planejar | 74 | A IA já sai programando | É o "sem código" que faltou no pedido: bom gancho para restrições |
| 3 Construir | 75 | Salvar com extensão errada; arquivo incompleto | "Salvar como → Todos os arquivos → UTF-8"; pedir "o arquivo inteiro" |
| 4 Testar | 76 | Teste falha | Perguntar à IA se o erro é do código ou do teste (aconteceu no gabarito) |
| 5 Celular | 77 | Não acham o modo dispositivo | F12, depois Ctrl+Shift+M |
| 6 Segunda opinião | 78 | Só têm uma IA | Chat novo na mesma IA, com o papel de revisor |
| 7 Caminho de volta | 79–80 | Prompt enorme | O limite de 60 linhas é a restrição; compare com o prompt-mestre |
| 8 Publicar | 81 | Conta no GitHub | Opcional; faça você, com o gabarito, se a sala estiver cansada |
| 9 Mostrar | 82 | — | Planilha de respostas no telão |

Montar as pastas: faça junto, no seu computador, antes do passo 3. São quatro subpastas.

Se a IA de uma dupla atingir o limite de mensagens: abrir outra IA, colar o `REGRAS.md` e dizer em que arquivo parou.

## Pendências conhecidas

- Prompts não testados em contas gratuitas.
- Versão do gabarito com o botão de API para a demonstração do slide 60.
- Tabelas com o selo "a verificar" (slides 32, 43 e 56).
- Códigos QR, endereços, e-mails e logos.
- Passo a passo atual do GitHub Pages: o cartão do passo 8 deixa a IA guiar; confirme uma vez antes da aula.
