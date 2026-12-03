# Roteiro slide a slide — para aprovação

Versão 2.2, 03/12/2026, 0h. Capa fixa com os dois dias; tema claro em todos os slides. Inclui o bloco de engenharia de prompt, a seleção de modelo por etapa e os cartões de necessidade que viram. Segue o `Prompt — apresentação interativa em HTML` e parte do `Modelo-apresentacao-Senac.html` (núcleo, menu, celular e zoom mantidos; trocam-se slides, lista de termos, cores e funções de inicialização). Nada será construído antes da sua aprovação.

## 1. Campos do modelo

| Campo | Proposta |
|---|---|
| Tema | IA generativa na prática: do chat ao agente |
| Público | Iniciantes, de fora da área de tecnologia, com interesse em saúde; já usaram algum chat de IA, sem base técnica |
| Duração | até 80 min de teoria (67 slides) + 60 a 90 min de prática guiada (16 slides) |
| Slides | cerca de 88 |
| Linha do topo da capa | SEMANA DE TECNOLOGIA E IA EM SAÚDE · CENTRO UNIVERSITÁRIO FMABC · PARQUE TECNOLÓGICO DE SANTO ANDRÉ |
| Marcador da capa | 03 E 04 DE DEZEMBRO DE 2026 |
| Título | IA GENERATIVA NA PRÁTICA |
| Subtítulo | Do chat ao agente: como funciona, como confiar e como construir com IA |
| Disciplina / trilha | Curso gratuito · 19h às 22h |
| Autores na capa | Os dois dias, fixos: **03/12** · Prof. Dr. Jorge de O. Echeimberg e João Henrique Teixeira · **04/12** · Prof. Me. Raphael Prado Ruiz (e-mails a informar) |
| Logos | Espaços reservados: FMABC, NIACE, Parque Tecnológico de Santo André (CITE), Prefeitura de Santo André |
| Símbolos | Vira **lista de termos** (token, contexto, agente, skill, MCP, API…), com tooltip, legenda e glossário |

**Dois dias, um arquivo:** a capa traz os dois dias e os três nomes, fixos, como no banner do evento. Nada muda de um dia para o outro.

## 2. Identidade visual proposta

Tema claro em todos os slides, inclusive a capa: fundo branco, melhor para projetor. As cores vêm do banner do evento (azul-noite e ciano), usadas em títulos e destaques, nunca como fundo.

| Papel | Cor | Uso |
|---|---|---|
| Cor 1 | Azul-noite `#0B2545` | Títulos, série 1, destaques frios |
| Cor 2 | Ciano-petróleo `#087F98` | Ênfase, série 2 (tracejada) |
| Destaque | Âmbar `#E8930C` | Barra de progresso, selo "demonstração", atenção |
| Texto | `#1F1F1F` e cinza `#5A5A5A` | Corpo e secundário |
| Caixas | `#E6ECF3` (azul) e `#E3F3F6` (ciano) | Fundos suaves |
| Certo / errado | Verde `#2E7D32` e vermelho `#B3261E` | Só para isso |

- Capa e slides de abertura de bloco também em fundo branco, com título em azul-noite e um filete ciano.
- Fonte Open Sans embutida (já vem no modelo); Courier New para prompts, código e números.
- Selos fixos nos slides: **DEMONSTRAÇÃO** (o apresentador faz ao vivo), **SUA VEZ** (a sala faz), **ILUSTRATIVO** (simulação didática, sem dados reais), **DADOS DE 02/12/2026** (retrato real, com data).

## 3. Slides

Interações marcadas com ◆ são simuladores ou animações novas. "Etapas" = revelação a cada →.

### A. Abertura (5)

| # | Título | O que aparece | Interação |
|---|---|---|---|
| 1 | Capa | Linha do evento, marcador, título, subtítulo, os dois dias com seus nomes, espaços dos logos | — |
| 2 | Objetivos | 01 entender como a IA gera texto · 02 saber quando confiar · 03 entender o que faz de uma IA um agente · 04 construir um sistema pequeno com IA | — |
| 3 | Como usar este arquivo | Cartões das teclas (→, S termos, L legenda, G glossário, M sumário, F tela cheia), como no modelo | Tooltip de teste |
| 4 | Para onde vamos | Seis cartões: como funciona · confiar · agentes · conectar · escolher · construir | — |
| 5 | Combinados | Duplas, casos fictícios, qualquer IA serve, dúvidas a qualquer hora | — |

### B. Por que agora (3)

| # | Título | O que aparece | Interação |
|---|---|---|---|
| 6 | Um laboratório virtual | Caso do instituto de pesquisa médica: subagentes leem bases de dados e pessoas interpretam | Etapas |
| 7 | Chat × agente | Duas colunas: "responde" × "trabalha" | Alternância |
| 8 | A ideia central | Frase: uma IA generativa prevê texto; um agente é essa IA com contexto, ferramentas e um ciclo de trabalho, sob supervisão | — |

### C. Como a IA gera texto (8)

| # | Título | O que aparece | Interação |
|---|---|---|---|
| 9 | Prever a próxima palavra | Frase incompleta e barras de probabilidade das continuações | ◆ Botão "próxima palavra" e deslizante de "criatividade". **ILUSTRATIVO** |
| 10 | Teclado do celular × modelo | O teclado olha 2 ou 3 palavras; o modelo considera tudo o que veio antes | Etapas |
| 11 | Texto vira tokens | Tokenizador real embutido, com frase de saúde | ◆ Digitar, exemplos, contagem. **Codificação real da OpenAI** |
| 12 | Tokens são números | IDs e espaços visíveis; palavra rara vira vários pedaços | ◆ Mesmo tokenizador, modo IDs |
| 13 | Como o modelo aprendeu | Duas etapas: ler muito texto e prever; depois ser ajustado para responder bem | Etapas |
| 14 | A data de corte | Linha do tempo: o que o modelo sabe, o que precisa buscar | ◆ Deslizante de data. **ILUSTRATIVO** |
| 15 | A janela de contexto | Barra que enche com mensagens, arquivos e resultados de busca | ◆ Botões "adicionar mensagem / PDF / busca", "novo chat" esvazia |
| 16 | Uma imagem para guardar | O modelo como arquivo compactado e imperfeito da internet, com persona de assistente | — |

### D. Onde mora o contexto (5)

| # | Título | O que aparece | Interação |
|---|---|---|---|
| 17 | O que a IA sabe sobre você? | Pergunta de abertura do bloco | — |
| 18 | Quatro destinos do que você digita | Conversa · memória do produto · sistemas do provedor · treino de modelos futuros | ◆ Diagrama clicável: cada destino mostra quanto dura e qual é o controle |
| 19 | Chat, projeto, agente | Tabela: o que cada um enxerga e por quanto tempo | Etapas |
| 20 | Em saúde | Caso fictício sempre; dado de paciente só em ambiente contratado para isso | — |
| 21 | Hábitos | Revisar configurações · compartilhar pelo seu conforto · trocar nomes por marcadores · casar produto e sensibilidade | Etapas |

### E. Dá para confiar? (6)

| # | Título | O que aparece | Interação |
|---|---|---|---|
| 22 | Resposta bonita é resposta certa? | Duas respostas igualmente confiantes, uma errada | ◆ "Revelar". **ILUSTRATIVO** |
| 23 | Dois erros diferentes | Alucinação (inventa algo plausível) × bajulação (diz o que você quer ouvir) | Alternância |
| 24 | Confiança é um botão giratório | Do rascunho de ideias à decisão de saúde | ◆ Deslizante de risco: muda o que conferir |
| 25 | A forma da pergunta muda a resposta | "Eu acho X, concorda?" × "Quais os argumentos a favor e contra?" | Alternância |
| 26 | Quatro hábitos | Conferir conforme o risco · pedir e abrir fontes · não conduzir a testemunha · permitir "não sei" | Etapas |
| 27 | Conselho de IAs | Pareceres independentes → revisão anônima → síntese | ◆ Animação em 3 passos. Selo **DEMONSTRAÇÃO** (skill do conselho) |

### F. De chatbot a agente (9)

| # | Título | O que aparece | Interação |
|---|---|---|---|
| 28 | O modelo sozinho não tem mãos | Sem ferramentas: só texto para dentro e para fora | — |
| 29 | Ferramentas | Busca · arquivos · código · navegador · conectores | ◆ Cartões clicáveis com exemplo de saúde |
| 30 | Busca: o resultado entra no contexto | Página → janela de contexto → resposta com fontes | Etapas animadas |
| 31 | Contas: use a calculadora | O modelo erra conta "de cabeça" e acerta com código | **DEMONSTRAÇÃO** |
| 32 | O ciclo do agente | Reunir contexto → agir → verificar → responder | ◆ Animação contínua com pausa em cada estado |
| 33 | Subagentes | Um coordenador divide o trabalho entre especialistas | ◆ Diagrama clicável (cada nó mostra o papel) |
| 34 | Humano no circuito | O bom agente pergunta quando falta dado; a pessoa pode interromper e assumir | Etapas |
| 35 | Quanta autonomia? | Do "sugere" ao "faz e avisa" | ◆ Deslizante de autonomia: mostra o que pede aprovação |
| 36 | Ao vivo: pesquisa em saúde | Busca no PubMed por conector, abrindo duas fontes | **DEMONSTRAÇÃO** + plano B em captura |

### G. Ensinar e conectar um agente (9)

| # | Título | O que aparece | Interação |
|---|---|---|---|
| 37 | Instruções fixas | O "arquivo de regras": quem sou, como quero, o que nunca fazer | — |
| 38 | Skill | Anatomia: nome, descrição, passos; carrega só quando o assunto aparece | ◆ Digitar um pedido e ver qual skill "acorda". **ILUSTRATIVO** |
| 39 | Plugin | Uma pasta que empacota skills e conexões | Etapas |
| 40 | API | A porta por onde programas falam com o modelo | ◆ Montar um pedido (modelo, instrução, mensagem) e ver a resposta e o custo em tokens. **ILUSTRATIVO** |
| 41 | Ao vivo: um app que chama a API | O sistema da prática ganhando um botão "explicar em linguagem simples" | **DEMONSTRAÇÃO**; chave só na máquina do apresentador |
| 42 | MCP | A tomada padrão entre a IA e as ferramentas | ◆ Diagrama clicável: aplicativo, cliente, servidores |
| 43 | API × MCP | Tabela: quem usa, para quê, exemplo | — |
| 44 | Ao vivo: modelagem 3D por conversa | Fusion comandado por MCP | **DEMONSTRAÇÃO** + vídeo de reserva |
| 45 | Vitrine | Cartões: memória, código enxuto, revisão, navegador, design, segurança, saúde, negócio | ◆ Clicar abre o resumo e o link |

### H. Como escolher a IA e o modelo (9)

| # | Título | O que aparece | Interação |
|---|---|---|---|
| 46 | Não existe "a melhor IA" | Depende da tarefa | — |
| 47 | Níveis de modelo | Rápido e barato · equilibrado · máximo | ◆ Três deslizantes (ambição, clareza do escopo, volume) sugerem o nível |
| 48 | Esforço de raciocínio | O modo "pensar": quando ligar, quanto custa em tempo e tokens. Regra prática: subir o esforço antes de trocar de modelo | ◆ Alternância rápido × pensando, com tempo e tokens. **ILUSTRATIVO** |
| 49 | Qual modelo para qual etapa | Tabela: planejar e revisar pedem modelo forte e raciocínio; gerar arquivos repetitivos e resumir pedem modelo rápido; segunda opinião pede **outro** modelo | Etapas |
| 50 | Equivalentes entre provedores | Tabela Anthropic, OpenAI, Google, Qwen, DeepSeek; o que o plano gratuito deixa escolher | **A VERIFICAR** antes de fechar |
| 51 | Dois tipos de ranking | Degustação às cegas × prova com gabarito | Alternância |
| 52 | Arena | Líder por arena | ◆ Explorador com botões por arena. **DADOS DE 02/12/2026** |
| 53 | Scale | Prova, nota, quem corrige, limite de cada ranking | ◆ Explorador filtrável (agentes, saúde, código…). **DADOS DE 02/12/2026** |
| 54 | Margem de erro e 5 passos | Duas notas com ±: empate ou não? Depois o guia de escolha | ◆ Deslizantes das duas notas |

### I. Engenharia de prompt (10)

Bloco novo, colocado logo antes da prática para chegar fresco.

| # | Título | O que aparece | Interação |
|---|---|---|---|
| 55 | Prompt é uma especificação | O mesmo pedido, vago e bem escrito, e o que cada um devolve | Alternância. **ILUSTRATIVO** |
| 56 | Anatomia de um bom prompt | Seis partes, cada uma com sua cor: papel e contexto · tarefa · restrições · formato de saída · exemplos · critério de pronto | ◆ Clicar numa parte mostra para que serve e um exemplo |
| 57 | Monte o seu | Um prompt que cresce conforme as partes são ligadas, com a contagem de tokens | ◆ Chaves liga/desliga por parte; tokens contados pelo tokenizador real |
| 58 | Cinco técnicas | Dar exemplos · separar com delimitadores · pedir o formato · dividir em etapas · mandar perguntar antes de agir | ◆ Cartões que viram: técnica na frente, antes e depois no verso |
| 59 | Temperatura | Como o sorteio da próxima palavra muda: baixa repete, alta varia | ◆ Deslizante de temperatura redesenha as barras e sorteia frases. Conta real, palavras ilustrativas |
| 60 | Tamanho da resposta e custo | Tokens de entrada e de saída; a conversa longa reenvia tudo a cada mensagem | ◆ Deslizantes de tamanho e de número de mensagens mostram o total de tokens. Preços **A VERIFICAR** |
| 61 | Onde ficam esses botões | No chat: quase nenhum (você controla pelo texto do pedido). Na API e nos estúdios: temperatura, limite de resposta, esforço | Tabela. **A VERIFICAR** por provedor |
| 62 | Gastar menos tokens | Chat novo ao mudar de assunto · pedir resposta curta · um arquivo por vez · colar só o trecho que importa · modelo menor para tarefa simples | Etapas |
| 63 | Iterar | Pedido → resultado → crítica → pedido melhor. Pedir à própria IA que melhore o seu prompt | ◆ Animação do ciclo |
| 64 | O caminho de volta | Depois de chegar ao resultado, pedir à IA o prompt único que o recriaria: é assim que nasce um bom prompt reutilizável | Etapas |

### J. Cuidados (3)

| # | Título | O que aparece | Interação |
|---|---|---|---|
| 65 | Agentes também são enganados | Instrução escondida numa página; permissões; confirmar antes do irreversível | Etapas |
| 66 | Em saúde, a IA não assina | Apoia, organiza e busca; quem responde é o profissional | — |
| 67 | Resumo da teoria | Seis frases | — |

### K. Prática: do zero ao ar (16)

Cada passo é um **cartão que vira**. Na frente, a **necessidade**: o que precisa sair daquele passo, o critério de pronto, a técnica de prompt em foco e o modelo e o esforço sugeridos. A dupla escreve o próprio prompt. Só depois o apresentador vira o cartão: no verso, **o prompt que nós usamos**, com as seis partes da anatomia pintadas nas mesmas cores do slide 56, e o botão copiar.

| # | Título | Frente do cartão (necessidade) | Técnica em foco | Modelo e esforço sugeridos |
|---|---|---|---|---|
| 68 | Sua vez | O que cada dupla terá no fim: um sistema funcionando, testado e, se quiser, publicado | — | — |
| 69 | O sistema | Agenda de uma clínica fictícia: cadastrar, listar, buscar, impedir conflito de horário. ◆ Miniatura navegável do gabarito | — | — |
| 70 | Cronograma | Linha do tempo com todos os passos e minutos, **sem prompts**. ◆ O passo atual fica aceso; cronômetro | — | — |
| 71 | O kit | `REGRAS.md` explicado, pasta vazia, como baixar. Código QR e link | — | — |
| 72 | Passo 0 · Preparar | Duplas, entrar ou criar conta numa IA, criar a pasta | — | Qualquer um |
| 73 | Passo 1 · Regras | A IA precisa conhecer as regras do projeto e dizer com as próprias palavras o que entendeu | Papel e contexto | Rápido |
| 74 | Passo 2 · Planejar | Requisitos, telas, pastas e plano de testes, **sem código**; a IA faz perguntas antes | Formato de saída + perguntar antes | Forte, com raciocínio |
| 75 | Passo 3 · Construir | Os arquivos, um por vez e completos; salvar com o Bloco de Notas e abrir no navegador. ◆ "Salvar como" tela a tela | Delimitadores + dividir em etapas | Equilibrado |
| 76 | Passo 4 · Testar | Uma página de testes que mostra o relatório; devolver as falhas à IA | Exemplos (um caso de teste como modelo) | Rápido |
| 77 | Passo 5 · Celular | Conferir no modo dispositivo do Chrome e corrigir o que quebrar. ◆ Atalhos | Critério de pronto | Rápido |
| 78 | Passo 6 · Segunda opinião | Outra IA revisa segurança, privacidade e simplicidade e escreve o `RELATORIO.md` | Papel crítico, sem conduzir a resposta | **Outro** modelo, com raciocínio |
| 79 | Passo 7 · O caminho de volta | Pedir à IA o prompt único que recriaria o sistema; comparar com o nosso prompt-mestre | Prompt reverso | Forte |
| 80 | Passo 8 · Publicar (opcional) | GitHub Pages em 6 cliques; alternativa: link de compartilhamento da própria IA. ◆ Abas | Passo a passo | Rápido |
| 81 | Passo 9 · Mostrar | Enviar o link; galeria no telão. Código QR | — | — |
| 82 | Ao vivo: a IA dirigindo o navegador | Extensão do Claude no Chrome construindo e testando. **DEMONSTRAÇÃO** | — | — |
| 83 | Plano B | Sem internet, sem conta ou limite estourado: o que fazer | — | — |

### L. Fechamento (5)

| # | Título | O que aparece | Interação |
|---|---|---|---|
| 84 | Recapitulação | Quatro ideias-chave | — |
| 85 | Para continuar | Vídeos, rankings, tokenizador, guias oficiais de prompt, repositório | Links |
| 86 | Agradecimentos | Apoiadores e patrocinadores: espaços para os logos | — |
| 87 | Glossário | Gerado da lista de termos | — |
| 88 | Contato | Nomes e e-mails dos dois dias | — |

## 4. A prática unificada

**Sistema proposto: Agenda da Clínica** (clínica e pessoas fictícias).

Por que este: tem cara de sistema de verdade, cabe em HTML, CSS e JavaScript, não exige conteúdo clínico (nada de faixas de pressão ou doses que precisariam de fonte), tem regras testáveis (campos obrigatórios, conflito de horário, datas) e puxa a conversa sobre dados pessoais.

Alternativas, se preferir: diário de hábitos com gráfico semanal (mais vistoso, menos "engenharia") ou fila de atendimento com senhas.

**Estrutura que cada dupla monta:**

```
agenda-clinica/
├── index.html          a tela
├── css/estilo.css      aparência e responsividade
├── js/dados.js         guardar e ler (no próprio navegador)
├── js/regras.js        validações e conflito de horário
├── js/app.js           liga a tela às regras
├── testes/testes.html  abre no navegador e mostra o relatório
├── docs/REGRAS.md      as regras entregues à IA
├── docs/RELATORIO.md   o que foi testado e revisado
└── README.md           o que é e como abrir
```

**O que o `REGRAS.md` traz pronto** (é a "skill" em versão universal): tecnologias permitidas, estrutura de pastas, como responder (um arquivo por vez, completo, sem explicações longas, para gastar poucas mensagens), regras de segurança e privacidade (só dados fictícios, nada de chave no código, tratar o que o usuário digita), acessibilidade, o que testar e como relatar, quando perguntar antes de agir.

**Caminho principal:** IA no navegador + Bloco de Notas + Chrome. Não depende de instalar nada nem de recurso pago. Pré-visualização na própria IA, extensão de navegador e publicação são atalhos para quem tiver.

**Como os nossos prompts nascem:** construo o gabarito conversando, com vários pedidos de ajuste, e depois faço o caminho de volta: destilo cada etapa num prompt limpo e o conjunto num prompt-mestre. Tudo fica em `kit/PROMPTS.md`, com as partes da anatomia marcadas. O cartão mostra o prompt limpo; o guia do condutor conta como ele foi refinado.

**Progressão:** cada passo põe uma técnica nova em foco. A dupla escreve, compara com o verso do cartão e leva o que aprendeu para o passo seguinte.

**Modelo por etapa:** o cartão sugere o nível (rápido, equilibrado, forte) e se vale ligar o raciocínio. No plano gratuito a escolha costuma ser limitada; a instrução é "se a sua IA tiver o modo pensar, ligue aqui".

**Temperatura e limite de resposta na prática:** nos chats da web esses controles em geral não aparecem; a dupla controla pelo texto ("responda em até 10 linhas", "dê 3 variações"). Você mostra os controles de verdade na demonstração da API. A verificar: quais estúdios gratuitos expõem temperatura.

**Linhas de corte:** com tempo curto, os passos 6 e 8 viram demonstração; o passo 7 (caminho de volta) fica.

## 5. O que entra no repositório

| Pasta | Conteúdo |
|---|---|
| `kit/` | `REGRAS.md`, `PROMPTS.md`, pasta-modelo vazia |
| `kit/gabarito/` | O sistema completo, construído e testado antes |
| `atividades/` | Guia do condutor (serve ao prof. Raphael): tempos, falas, o que fazer quando trava |
| `apresentacao/` | Fontes separadas, `build.py` e o `.html` único |
| `roteiro/` | Roteiro de fala |

## 6. Avaliação franca: dá para fazer?

Dá. O conteúdo está levantado e o modelo de apresentação resolve a parte mais chata. Os riscos estão na sala, e não no material:

1. **Criar conta na hora.** Costuma exigir e-mail ou telefone, e 30 máquinas na mesma rede podem acionar bloqueios. Vale pedir hoje ao prof. Jorge que avise os inscritos para chegarem com conta em alguma IA. Reserva: roteador do celular e duplas.
2. **Limite dos planos gratuitos.** Não verifiquei os limites atuais. O `REGRAS.md` é desenhado para poucas mensagens grandes. Precisa do seu teste em casa com conta gratuita.
3. **Salvar pelo Bloco de Notas.** Erros clássicos: extensão `.txt` escondida e acentos trocados. O passo 3 mostra o "Salvar como" tela a tela.
4. **GitHub na hora.** Criar conta pede verificação e desafio visual. Fica opcional, com alternativa.
5. **Extensão do Claude no Chrome nas máquinas da sala.** Exige instalar e, pelo que sei, plano pago. Fica como demonstração sua. Equivalentes do ChatGPT e do Gemini: a verificar.
6. **API para 60 pessoas.** Recomendo a sua segunda opção: só você demonstra. Numa página web, a chave fica visível para quem abrir o código; se uma dupla publicar, a chave vaza. Defina um teto de gasto no console e confirme o saldo antes.
7. **Fusion.** Hoje à tarde o aplicativo do Claude no seu PC informava que o servidor MCP "Autodesk Fusion" não estava conectando (erro na negociação de versão). Teste antes e grave um vídeo de reserva.
8. **Galeria dos links.** Uma página estática no GitHub não recebe envios sozinha. O caminho sem risco é um formulário do Google com a planilha de respostas no telão. Uma galeria própria dá para fazer, mas é mais uma peça para testar.

9. **Tempo da teoria.** São 67 slides para até 80 minutos. Os blocos B (por que agora) e D (contexto) são os que comprimem melhor se o relógio apertar; engenharia de prompt e escolha de modelo ficam inteiros.
10. **Engenharia de prompt com fonte.** O bloco I vai se apoiar nos guias oficiais de prompt da Anthropic, da OpenAI e do Google, que ainda preciso ler. Comportamento de temperatura em modelos de raciocínio varia por provedor: a verificar.

## 7. Ordem de construção depois do "ok"

1. Kit: `REGRAS.md`, prompts e sistema-gabarito com testes.
2. Apresentação: blocos A a J, depois K e L; verificação por capturas de cada slide.
3. Guia do condutor e roteiro de fala.
4. Seu teste em casa com conta gratuita; ajustes no formato "Slide 7: …".

## 8. Preciso de você

1. Aprova o roteiro (ou diga "Slide N: …" para o que mudar)?
2. O sistema é a Agenda da Clínica?
3. API só como demonstração sua?
4. Seu e-mail para a capa, e os nomes exatos dos apoiadores na ordem em que devem aparecer.
5. Galeria por formulário do Google?
