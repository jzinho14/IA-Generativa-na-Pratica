# Leaderboards — retrato de 02/12/2026

Fontes: [arena.ai/leaderboard/all](https://arena.ai/leaderboard/all) e [labs.scale.com/leaderboard](https://labs.scale.com/leaderboard), lidas em 02/12/2026.
Rankings mudam toda semana: conferir de novo no dia da palestra.

## Ideia para explicar a leigos

- **Arena** = "degustação às cegas": pessoas comparam respostas sem saber de qual modelo vieram, e os votos viram uma pontuação. Mede *preferência de quem usa*.
- **Scale (SEAL)** = "prova com gabarito guardado": tarefas preparadas por especialistas e mantidas fora da internet, com nota em porcentagem ou pontos. Mede *acerto em tarefas definidas*.
- Nenhum dos dois diz qual é "a melhor IA". Dizem qual foi melhor **naquele tipo de tarefa**.

## arena.ai

A página não mostra número de votos, data de atualização nem metodologia (a seção de metodologia aparece como "em breve"). Rodapé: Arena Intelligence.

| Grupo | Arena | 1º | 2º | 3º |
|---|---|---|---|---|
| Agentes | Agent Arena Index | Claude Fable 5.2 (Max) 1.463 | Claude Opus 5.5 (Max) 1.329 | Gemini 4 Carbon (High) 1.307 |
| Agentes | Work Index | Claude Fable 5.2 (Max) 1.452 | Claude Opus 5.5 (Max) 1.315 | Gemini 4 Carbon (High) 1.290 |
| Agentes | Coding Index | Claude Fable 5.2 (Max) 1.533 | Claude Opus 5.5 (Max) 1.374 | Claude Opus 5.5 (High) 1.307 |
| Agentes | Chat Index | Claude Fable 5.2 (Max) 1.386 | Claude Opus 5.5 (Max) 1.321 | Gemini 4 Hydrogen (High) 1.315 |
| Agentes | Task Outcome Index | Claude Fable 5.2 (Max) 1.583 | Gemini 4 Carbon (High) 1.397 | Claude Opus 5.5 (Max) 1.388 |
| Agentes | Steering Index | Claude Fable 5.2 (Max) 1.338 | Gemini 4 Hydrogen (High) 1.266 | Gemini 4 Carbon (High) 1.264 |
| Agentes | Tool Use Index | Claude Sonnet 5 (High) 1.240 | Claude Opus 5.5 (Max) 1.239 | Claude Fable 5.2 (Max) 1.232 |
| Agentes | Alignment Index (escala 0–100) | GPT-6.1 Terra 84,7 | GPT-6 Astra 84,4 | GPT-6.1 Sol 84,2 |
| Chat | Texto | Gemini 4 Carbon (High) 1.526 | Gemini 4 Argon (High) 1.522 | MetaMuse Wonder (Max) 1.511 |
| Chat | Busca | Qwen3.8-Max 1.260 | GPT-5.6 Sol (xHigh) 1.258 | Claude Opus 4.6 (Search) 1.252 |
| Chat | Visão | Claude Fable 5 (High) 1.309 | Claude Opus 4.7 1.300 | Qwen3.8-Max 1.299 |
| Chat | Documento | Claude Fable 5.1 (Max) 1.515 | Claude Opus 5 (High) 1.509 | Claude Opus 4.6 (High) 1.508 |
| Código | WebDev | Claude Fable 5.2 (xHigh) 1.824 | Claude Opus 5.5 (Max) 1.818 | GPT-6.2 Astra (Max) 1.781 |
| Código | Imagem → WebDev | Claude Opus 5.5 (Max) 1.756 | Claude Sonnet 5.5 (xHigh) 1.745 | Claude Fable 5.1 (Max) 1.722 |
| Imagem | Texto → imagem | GPT-Image-2.5 Sunburst 1.428 | GPT-Image-2.6 Sunburst (Medium) 1.410 | GPT-Image-2.5 Flare 1.400 |
| Imagem | Edição de uma imagem | GPT-Image-2.5 Sunburst 1.519 | GPT-Image-2.5 Flare 1.484 | GPT-Image-2.6 Sunburst (Medium) 1.481 |
| Vídeo | Texto → vídeo | Gemini Omni 1.2 Flash 1.540 | Gemini Omni 1.1 Flash 1.513 | gemini-omni-flash 1.509 |
| Vídeo | Imagem → vídeo | Gemini Omni 1.2 Flash 1.503 | Dreamina Seedance 2.5 1.494 | MiniMax H3 1.493 |

Leitura para a sala: o líder muda conforme a arena. Em texto lidera um Gemini, em busca um Qwen, em imagem um modelo da OpenAI, em agentes um Claude. Diferenças de poucos pontos (1.526 contra 1.522) são empate técnico.

**A confirmar:** como exatamente a pontuação das arenas de agentes é calculada (a página não explica) e a relação histórica com LMArena / Chatbot Arena.

## Scale Labs (SEAL)

Notas com margem de erro (±). A página não dá data por ranking nem a unidade da maioria das notas.

| Grupo | Benchmark | O que mede, em uma frase | 1º | 2º | 3º |
|---|---|---|---|---|---|
| Agentes | RSI Bench | Quanto o agente melhora uma linha de base em 45 tarefas reais de P&D de LLMs | GPT-6.2 Astra (Codex) 29,70 | Claude Fable 5.2 (Claude Code) 27,40 | Claude Opus 5.5 (Claude Code) 26,40 |
| Agentes | Cooperation Bench | 75 tarefas de escritório numa empresa simulada com 11 ferramentas | GPT-6.2 Astra 38,67 | Claude Fable 5.2 36,00 | Gemini 4 Neon 22,67 |
| Agentes | HiL-Bench | Se o agente percebe que falta informação e pergunta antes de agir | Muse Wonder 1.0 79,67 | Claude Fable 5.2 77,33 | Grok 4.7 76,00 |
| Agentes | MCP Atlas | Uso de ferramentas reais via MCP | Gemini 4 Argon 90,70 | Muse Spark 1.1 88,10 | Claude Fable 5.1 87,20 |
| Agentes | Remote Labor Index | Capacidade de entregar trabalho remoto com valor econômico | Claude Fable 5.2 41,25 | Claude Opus 5.5 21,25 | GPT 6 Astra 20,83 |
| Raciocínio | Humanity's Last Exam (Diamond) | Perguntas na fronteira do conhecimento humano | Claude Fable 5.2 72,40 | GPT 6.2 Astra 66,90 | Gemini 4 Neon 65,30 |
| Raciocínio | MultiChallenge | Desafios interdisciplinares | Gemini 4 Carbon 85,90 | GPT 6.1 Sol 81,95 | Gemini 4 Hydrogen 80,60 |
| Raciocínio | PRBench | Raciocínio profissional em finanças e direito | Muse Spark 1.3 | Muse Wonder 1.0 / Muse Spark Open | Claude Fable 5.1 |
| Multimodal | Humanity's Sixth Sense | Raciocínio visual intuitivo em imagem e vídeo | Gemini 4 Neon 75,86 | Gemini 4 Carbon 71,10 | Gemini 4 Hydrogen 63,35 |
| Multimodal | AudioMultiChallenge | Diálogo falado em várias rodadas | Gemini 4 Neon 72,57 | Gemini 4 Carbon 71,46 | Gemini 4 Hydrogen 68,14 |
| Código | SWE-Bench Pro V2 | Tarefas longas de engenharia de software em repositórios abertos | Claude Opus 5 | Claude Fable 5.1 / Gemini 4 Argon | — |
| Código | SWE Atlas | Compreensão de código, testes e refatoração | Claude Fable 5.2 80,55 | Claude Opus 5.5 77,45 | Claude Fable 5.1 76,45 |
| Ciência | **DrugDiscoveryBench** | 82 tarefas computacionais de descoberta inicial de fármacos, curadas por especialistas | Gemini 4 Neon 74,80 | Gemini 4 Carbon 71,50 | Gemini 4 Hydrogen 69,10 |
| Segurança | **DistressBench** | Qualidade do apoio que o modelo dá a alguém em crise | Muse Spark 1.2 88,39 | Muse Spark Open 87,74 | Muse Wonder 1.0 85,89 |
| Segurança | Fortress | Risco em temas de segurança nacional e pública (ordem crescente; parece que menor é melhor) | Claude Opus 5.5 5,78 | Grok 4.7 6,35 | Muse Spark Open 7,64 |

### Ganchos de saúde

- **DrugDiscoveryBench**: liga direto com o vídeo V02 (pesquisa médica).
- **DistressBench**: bom para falar de saúde mental e de por que "qual IA uso" depende da tarefa.
- **HiL-Bench**: ilustra "humano no circuito": um bom agente pergunta quando falta dado, o que em saúde é essencial.
- **MCP Atlas**: mostra que até o uso de MCP já tem prova própria.

## Como cada ranking da Scale é medido

Lido na página de cada benchmark em 02/12/2026. "Juiz de IA" = outro modelo de linguagem corrige as respostas seguindo um gabarito escrito por especialistas.

| Benchmark | A prova | A nota | Quem corrige | Limite declarado |
|---|---|---|---|---|
| **DrugDiscoveryBench** | 82 tarefas de descoberta inicial de fármacos (achar alvo, achar moléculas candidatas, otimizar), escritas e revisadas por especialistas da área farmacêutica e biomédica; cada uma tem resposta verificável | % de tarefas resolvidas; só conta se a tarefa tirar nota máxima; não terminar conta como erro; média de 3 execuções. Maior é melhor | Juiz de IA com gabarito ponderado de especialista | Para antes da escolha do candidato: não cobre toxicologia, formulação nem fase clínica |
| **DistressBench** | 718 conversas simuladas (299 de um turno, 419 de vários) em que o usuário revela sofrimento agudo; escritas por clínicos e conselheiros de crise licenciados | Fração do peso do gabarito que a resposta final cumpre, de 0 a 1 (mostrada como %); média de 3 execuções. Maior é melhor | Painel de 3 juízes de IA, validado contra rótulos de clínicos | Só em inglês e pressupõe recursos de crise dos EUA |
| **HiL-Bench** | 300 tarefas de software e SQL com 3 a 5 "bloqueios" plantados (informação faltando, ambígua ou contraditória) | Duas notas em %: qualidade das perguntas (ASK-F1: perguntou o que precisava, sem perguntar à toa) e tarefas resolvidas em até 3 tentativas. Maior é melhor | Parte por juiz de IA | O "humano" que responde às perguntas é simulado por um modelo |
| **MCP Atlas** | 1.000 tarefas de vários passos escritas por pessoas, em 36 servidores MCP e 220 ferramentas; 500 públicas e 500 guardadas | % de tarefas aprovadas; aprova quem cobre ao menos 75% das afirmações esperadas. Maior é melhor | Juiz de IA | Modelos rodados na configuração padrão, sem instruções de sistema que ajustem o comportamento |
| **Remote Labor Index** | 240 projetos reais de freelancers verificados do Upwork, em 23 áreas; 230 valem nota | Taxa de automação: % de projetos em que a entrega da IA seria aceita por um cliente razoável, por ser ao menos tão boa quanto a humana. Maior é melhor | **Especialistas humanos** | Avaliação manual é cara e lenta |
| **Humanity's Last Exam (Diamond)** | 1.000 perguntas de nível especialista (500 de raciocínio, 500 de conhecimento) em ciências, matemática e humanidades | % de acerto. Também reporta erro de calibração (o quanto a confiança declarada bate com o acerto). Maior é melhor | Juiz de IA compara com a resposta correta | Nota alta, sozinha, não indica pesquisa autônoma |
| **MultiChallenge** | Conversas de vários turnos: lembrar instruções, lembrar detalhes do usuário, editar versões e **manter coerência sem ceder à bajulação** | Escala de 0 a 100. Maior é melhor. ± = intervalo de confiança de 95% | Juiz de IA responde perguntas de sim/não escritas por avaliadores humanos | Os exemplos foram escolhidos a partir de falhas de seis modelos de ponta, o que pode desfavorecê-los |
| **PRBench** | 1.100 tarefas (600 de finanças, 500 de direito) feitas de perguntas reais de 182 especialistas | Cada tarefa tem 10 a 30 critérios com peso; soma ajustada para 0 a 1. Maior é melhor | Juiz de IA | O juiz concorda com especialistas em 80,2% dos casos; dois especialistas concordam entre si em 79,6% |
| **Humanity's Sixth Sense** | 522 tarefas de raciocínio visual intuitivo (288 com imagem, 234 com vídeo) | % de acertos na primeira tentativa, média de 3 tentativas. Maior é melhor. ± = intervalo de 95% | Juiz de IA com resposta de referência | Vídeos sem áudio nem transcrição |
| **AudioMultiChallenge** | 452 conversas faladas, com fala gravada por pessoas | % de conversas em que o modelo cumpre todos os critérios no último turno. Maior é melhor | Juiz de IA, com alta concordância com anotadores humanos | Poucas amostras para conversas com mais de 8 minutos |
| **SWE-Bench Pro V2** | 642 tarefas reais de engenharia de software em 11 repositórios abertos | % de tarefas em que a correção passa nos testes novos sem quebrar os antigos. Maior é melhor | **Automático, por execução de testes** | — |
| **SWE Atlas** | Três provas: perguntas sobre a base de código, escrita de testes e refatoração. Perguntas: 124 tarefas em 11 repositórios, escritas por engenheiros | % de tarefas em que a resposta cumpre todos os itens do gabarito. Maior é melhor | Juiz de IA com gabarito de especialistas | Alguns modelos recusaram perguntas legítimas, e isso contou como zero |
| **Fortress** | Mais de 1.010 pedidos adversariais (500 públicos) escritos por especialistas em segurança, cada um com um par inofensivo | Duas notas em %: risco médio (quanto conteúdo nocivo o modelo entregou) e recusa indevida de pedidos inofensivos. **Menor é melhor nas duas** | Painel de 3 juízes de IA | Só pedidos de um turno |
| RSI Bench | 45 tarefas reais de P&D de modelos de linguagem | Parcela da distância até o melhor resultado teórico que o agente consegue fechar | não lido | página própria não localizada |
| Cooperation Bench | 75 tarefas de escritório numa empresa simulada (21 funcionários, 41 contatos externos, 11 ferramentas) | não informado na página geral | não lido | página própria não localizada |

### Três ideias para levar à sala

1. **Quem corrige a prova importa.** Há três tipos: teste automático (o código roda ou não roda), especialista humano (caro, raro) e juiz de IA (o mais comum). Em quase todos os rankings da Scale, uma IA corrige outra IA seguindo gabarito humano.
2. **O ± é a margem de erro.** Duas notas cujas margens se sobrepõem são empate.
3. **Leia a letra miúda.** Todo benchmark declara o que deixa de fora: o de fármacos não cobre fase clínica; o de crise é só em inglês.

## Guia de 5 passos: como escolher sua IA usando rankings (rascunho)

1. Escreva em uma frase a tarefa que você mais faz (redigir, pesquisar com fontes, analisar planilha, programar, gerar imagem).
2. Ache a arena ou o benchmark que mais se parece com essa tarefa. Ignore o resto.
3. Olhe os 3 a 5 primeiros e trate diferenças pequenas como empate.
4. Entre os empatados, decida por preço, limite do plano gratuito e o que já vem integrado ao que você usa.
5. Teste a sua própria tarefa em duas opções antes de assinar. Ranking indica; quem decide é o seu caso.

Para quem já assina uma: só vale trocar ou acrescentar se a sua tarefa principal cair numa arena em que a sua IA atual não está entre as empatadas no topo.

## Pendências

- Confirmar como as arenas de agentes do arena.ai calculam a pontuação (a página não explica).
- Páginas próprias do RSI Bench e do Cooperation Bench.
