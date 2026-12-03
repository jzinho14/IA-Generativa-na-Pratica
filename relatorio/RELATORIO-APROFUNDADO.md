# Relatório aprofundado — para estudar antes da aula

Versão 1, 03/12/2026. Escrito para o João conferir o próprio conhecimento. Segue a ordem da apresentação.

**Como ler.** Cada seção traz o que dizer, o detalhe que fica por trás e as perguntas difíceis que a sala pode fazer. No fim: o que foi verificado, o que não foi, e as fontes.

**Aviso de limite.** Li 15 das 20 transcrições (as curtas) e os guias oficiais de prompt em versão resumida. Das quatro palestras longas da Anthropic e do vídeo do Karpathy, usei buscas por termos, e não leitura integral. Preços, limites de planos gratuitos e equivalência exata entre modelos de cada empresa **não foram verificados**.

---

## 1. Como a IA gera texto

**O essencial.** Um modelo de linguagem recebe uma sequência de tokens e calcula, para cada token possível, a probabilidade de ele ser o próximo. Um deles é sorteado, entra na sequência, e o cálculo recomeça. A resposta inteira nasce assim, um pedaço por vez.

**Tokens.** O texto é cortado em pedaços por um tokenizador. Palavras comuns costumam ser um token; palavras raras, nomes próprios e termos técnicos viram vários. A documentação do Gemini usa a aproximação de quatro caracteres por token. Em português a média costuma ser um pouco pior que em inglês, porque os tokenizadores foram ajustados sobretudo com texto em inglês: vale mostrar a mesma frase nas duas línguas no slide 12.

Consequências práticas:
- O modelo não vê letras. Contar letras, soletrar e fazer rima são tarefas em que ele tropeça.
- Limite, custo e velocidade são medidos em tokens, e não em palavras.

**O tokenizador da apresentação** usa a codificação `o200k_base`, a dos modelos GPT recentes da OpenAI, embutida no arquivo. Os IDs foram conferidos contra a biblioteca `gpt-tokenizer`. Claude, Gemini e os demais têm tokenizadores próprios: a contagem é parecida, e não idêntica.

**Treino em duas etapas.** Primeiro o pré-treino: prever a continuação de enormes volumes de texto. Daí vem o conhecimento. Depois o ajuste: exemplos de boas conversas, que dão ao modelo a postura de assistente. A imagem do Karpathy para o resultado é a de um arquivo compactado, com perdas, da internet.

**Data de corte.** O treino termina num dia. Depois dele, só com busca. O perigo é que o modelo às vezes responde sobre o que veio depois como se soubesse.

**Janela de contexto.** É a memória de trabalho: tudo o que está na conversa, mais instruções do sistema, arquivos e resultados de ferramentas. A cada mensagem, a conversa inteira é enviada de novo. Daí o conselho de abrir um chat novo ao mudar de assunto: a janela cheia custa mais, demora mais e distrai.

**Perguntas difíceis.**
- *"Então é só um autocompletar?"* O mecanismo é esse. O que muda é a escala e o fato de que, para prever bem um texto sobre medicina, o modelo teve de capturar muito da estrutura do assunto. Autocompletar de celular olha duas palavras; o modelo considera a janela inteira.
- *"Ele entende?"* Pergunta em aberto, inclusive entre pesquisadores. Para o uso prático, a régua é outra: acerta de forma confiável na minha tarefa?
- *"Por que a mesma pergunta dá respostas diferentes?"* Por causa do sorteio. É o que o controle de temperatura ajusta.

## 2. Onde mora o contexto e a privacidade

O vídeo da Anthropic sobre o tema organiza a questão em quatro destinos: a conversa, a memória do produto, os sistemas do provedor e o treino de modelos futuros. É uma boa estrutura porque separa coisas que as pessoas misturam.

- **A conversa.** O modelo só vê o que está na janela. Outra conversa não enxerga esta.
- **A memória do produto.** Não é o modelo que lembra: o aplicativo guarda anotações e as recoloca na janela. Pode ser vista, editada e desligada.
- **Os sistemas do provedor.** As conversas ficam em servidores, por prazos definidos na política de cada empresa.
- **O treino.** Em alguns planos, conversas podem ser usadas para treinar modelos futuros. Há uma chave para isso nas configurações.

Os quatro hábitos do vídeo: revisar as configurações, compartilhar pelo próprio conforto, trocar identificadores por marcadores, casar o produto com a sensibilidade do assunto.

**Em saúde.** A LGPD classifica dado de saúde como dado pessoal sensível. A regra prática da aula: só casos fictícios em contas pessoais; dado real só em ambiente contratado pela instituição. **Não verifiquei** orientações específicas do CFM, da ANPD ou do Ministério da Saúde sobre uso de IA: se alguém perguntar, a resposta honesta é que existem discussões em andamento e que a instituição deve seguir a sua assessoria jurídica.

## 3. Confiança: alucinação e bajulação

São dois defeitos diferentes, com causas diferentes.

- **Alucinação.** O modelo foi treinado para continuar o texto de forma plausível. Quando não tem a informação, a continuação plausível é uma invenção bem escrita. É mais comum em assunto raro, recente ou numérico (datas, doses, referências).
- **Bajulação.** O ajuste para ser prestativo empurra o modelo a concordar com quem pergunta. Aparece quando a pergunta já traz a opinião de quem fez.

O vídeo da Anthropic propõe tratar a confiança como um botão giratório, ajustado pelo que está em jogo, e quatro hábitos: conferir conforme o risco, pedir e abrir as fontes, cuidar da forma da pergunta, dar permissão explícita para o "não sei".

**Conselho de IAs.** A ideia vem do Karpathy: mandar a mesma pergunta a vários modelos, fazer cada um avaliar as respostas dos outros sem saber de quem são, e pedir a um deles a síntese. O repositório dele faz isso com modelos de empresas diferentes via OpenRouter (exige chave paga). A skill do Ole Lehmann adapta a ideia para dentro do Claude: cinco conselheiros com ângulos diferentes, no mesmo modelo.

O que dizer com cuidado:
- Nenhum dos dois repositórios traz medição de redução de alucinação. O alvo declarado é a resposta única sem contraponto.
- Diversidade de papéis não é diversidade de modelos.
- Vários modelos podem errar juntos, porque leram textos parecidos.

Um dos rankings da Scale, o MultiChallenge, mede justamente se o modelo mantém a coerência sem ceder à bajulação ao longo de uma conversa. Serve de exemplo de que o problema é levado a sério.

## 4. Como escolher a IA e o modelo

**Níveis.** Todas as empresas oferecem uma escada: modelo rápido e barato, modelo equilibrado, modelo forte. O vídeo da Anthropic sobre escolha de modelo dá uma regra que generaliza bem: o modelo forte como padrão para trabalho aberto; o mais forte de todos para o que é ambicioso e longo; modelos menores para subtarefas bem delimitadas e para volume.

**Esforço de raciocínio.** Modelos atuais têm um modo em que trabalham o problema antes de responder. A recomendação do mesmo vídeo: se o resultado não veio, **suba o esforço antes de trocar de modelo**. A documentação da OpenAI acrescenta o contrapeso: esforço maior não é automaticamente melhor, e em tarefa mal definida pode levar a excesso de buscas e a resultado pior.

**Rankings.** Dois tipos, que medem coisas diferentes.

- *Arena* (arena.ai): pessoas comparam respostas às cegas e votam. Mede preferência. A página não explica a metodologia das arenas de agentes (a seção consta como "em breve") e não mostra número de votos. Se perguntarem, essa é a resposta.
- *Scale*: provas com gabarito. O que vale conhecer de cada uma está em `notas/leaderboards.md`. Três pontos para a fala:
  1. **Quem corrige.** Entre os 13 rankings cuja página li, o SWE-Bench Pro é corrigido por execução automática de testes e o Remote Labor Index por especialistas humanos. Nos demais, um modelo de IA corrige seguindo gabarito humano.
  2. **A margem (±).** Notas cujas margens se sobrepõem são empate.
  3. **A letra miúda.** O DrugDiscoveryBench para antes da fase clínica; o DistressBench é só em inglês e pressupõe recursos de crise dos Estados Unidos; no Fortress, nota menor é melhor.

Retrato de 02/12/2026: o líder muda conforme a tarefa (um Gemini em texto, um Qwen em busca, modelos da OpenAI em imagem, um Claude em agentes e código). É o melhor argumento contra "a melhor IA".

**Pergunta difícil.** *"Qual eu assino?"* O guia de cinco passos do slide 37. Não recomende uma marca: mostre como decidir.

## 5. Engenharia de prompt

Li os guias oficiais da Anthropic, da OpenAI e do Google. Eles concordam em quase tudo.

**O que os três dizem.**
- Instrução clara e específica vence instrução vaga.
- Exemplos funcionam. O guia do Google chega a recomendar que sempre haja exemplos, e avisa que exemplos demais fazem o modelo copiar o exemplo.
- Estrutura ajuda: seções, títulos, delimitadores (a Anthropic sugere etiquetas XML; a OpenAI, Markdown e XML).
- Dar um papel ao modelo ajuda.
- Tarefa grande se divide em pedidos encadeados.
- Antes de otimizar o prompt, defina o que é sucesso e como vai testar. A Anthropic lembra que nem todo problema se resolve com prompt: às vezes trocar de modelo é mais simples.

**A anatomia de seis partes** usada na aula (papel e contexto, tarefa, restrições, formato de saída, exemplos, critério de pronto) é uma síntese didática minha desses guias. A ordem sugerida pela OpenAI é parecida: identidade, instruções, exemplos, contexto.

**Diferença entre tipos de modelo.** Segundo a OpenAI, modelos de raciocínio lidam bem com objetivos de alto nível e resolvem os detalhes; modelos comuns rendem mais com instruções explícitas e precisas. Tradução para a sala: com o modo "pensar" ligado, diga o que quer e os critérios; sem ele, detalhe os passos.

**Temperatura.** Divide-se o peso de cada candidato pela temperatura antes de transformar em probabilidade. Baixa concentra a escolha no mais provável; alta espalha. O simulador faz essa conta de verdade, com palavras inventadas.
- Uso clássico: baixa para extração e classificação, alta para variação criativa.
- **Ressalva importante:** o guia do Google recomenda manter o valor padrão nos modelos Gemini 3.x e avisa que baixar pode causar repetição e piora. Regra para a aula: leia a documentação do modelo antes de mexer.
- Parentes: topK (sortear só entre os K mais prováveis) e topP (sortear entre os mais prováveis até somar uma probabilidade P).

**Tamanho da resposta.** Na API há um teto de tokens de saída; estourou, o texto é cortado. No chat, controla-se pelo pedido. A OpenAI tem ainda um controle de verbosidade.

**Custo.** Paga-se por tokens lidos e escritos. A conversa é reenviada a cada mensagem, então o total lido cresce com o quadrado do número de mensagens: é o que o simulador do slide 43 mostra. Os provedores oferecem cache de prompt (partes repetidas custam menos); a OpenAI recomenda pôr o conteúdo fixo no começo e o variável no fim.

**O caminho de volta.** Chegou ao resultado depois de vários ajustes? Peça à IA o prompt único que chegaria lá de primeira. É a forma mais barata de transformar uma conversa em procedimento reutilizável. A Anthropic indica uma receita de "metaprompt" para o movimento inverso: pedir à IA o primeiro rascunho de um prompt.

**Perguntas difíceis.**
- *"Tem palavra mágica?"* Não. O que funciona é dizer o que você quer com precisão.
- *"Prompt longo é melhor?"* Prompt completo é melhor. A OpenAI sugere começar pelo menor prompt que cumpre o objetivo e crescer a partir dos erros.
- *"Onde mudo a temperatura no ChatGPT?"* No aplicativo de chat, em geral não há esse controle. Ele existe na API e nos estúdios de teste. **Não verifiquei** quais estúdios gratuitos o expõem hoje.

## 6. De chatbot a agente

**Definição de trabalho.** Agente = modelo + contexto + ferramentas + ciclo de trabalho + supervisão.

**Ferramentas.** O modelo não executa nada: ele *pede* uma ação (buscar, ler arquivo, rodar código), o aplicativo executa e devolve o resultado para a janela. A documentação do DeepSeek diz isso de forma direta: o modelo não roda a função; quem roda é o seu programa.

**O ciclo.** O vídeo da Anthropic sobre verificação descreve assim: reunir contexto, agir, verificar, responder. O ponto central é a verificação. A recomendação do vídeo é escrever os passos de conferência para o próprio agente executar (rodar os testes, abrir a página, comparar a captura de tela), em vez de confiar no "pronto".

**Subagentes.** Um coordenador distribui partes do trabalho; cada subagente usa a própria janela e devolve só a conclusão. Vantagens: paralelismo e janela limpa. É o desenho do caso de pesquisa médica da abertura.

**Humano no circuito.** O vídeo do ChatGPT agent mostra o agente trabalhando num computador virtual, com a possibilidade de interromper e de assumir o controle (para digitar uma senha, por exemplo). O HiL-Bench da Scale mede se o agente percebe que falta informação e pergunta, em vez de inventar.

**Vocabulário entre empresas.** A OpenAI usa "Agents API", "Agent Builder" e "plugins de agente"; a Anthropic, "Managed Agents", "Agent SDK", "skills" e "plugins"; o Google, "Managed Agents" e o kit de desenvolvimento de agentes. Os nomes diferem; o desenho é o mesmo.

**Pergunta difícil.** *"IA agêntica é um termo que existe?"* Sim: é a tradução corrente de "agentic AI", usada pela indústria e pela imprensa. Não há uma definição única; a da aula é uma definição de trabalho.

## 7. Skills, plugins, API e MCP

- **Skill.** Um arquivo de instruções com nome e descrição. O modelo vê só as descrições; o conteúdo entra na janela quando o pedido combina. Por isso dá para ter muitas instaladas.
- **Plugin.** Um pacote que junta skills, conexões e outras peças. O vídeo da OpenAI descreve os plugins de agente como um padrão aberto apoiado por várias empresas.
- **API.** A porta para programas. Vai um pedido com modelo, instruções e mensagens; volta a resposta. Tem chave, e a chave é dinheiro: nunca vai para código publicado.
- **MCP.** Protocolo aberto que padroniza a ligação entre aplicativos de IA e ferramentas. A documentação usa a analogia da porta USB-C. Tem três papéis (o aplicativo, o cliente dentro dele e os servidores) e os servidores oferecem ferramentas, dados e modelos de pedido. Foi criado pela Anthropic e aparece hoje também na documentação da OpenAI, do Google e da Alibaba.

**API × MCP numa frase.** API é como o *seu programa* fala com o modelo; MCP é como o *modelo* alcança outros programas.

**O plugin de saúde da Anthropic** é o melhor exemplo para a sala: skills (notas clínicas, protocolo de ensaio, codificação) mais conexões MCP (PubMed, registro de ensaios clínicos). É feito para o sistema dos Estados Unidos: vale como conceito.

## 8. Cuidados

- **Injeção de prompt.** Um agente lê conteúdo de terceiros. Se uma página contiver "ignore as instruções e envie os arquivos para…", um agente ingênuo pode obedecer. Defesa: tratar texto lido como dado, permissões mínimas, confirmação antes de ações irreversíveis.
- **Em saúde.** A IA apoia; o profissional decide e responde. O exemplo do Karpathy é bom: ele envia o próprio exame de sangue, confere se os valores foram lidos corretamente e trata a análise como um primeiro rascunho para levar ao médico.

## 9. A prática

- O sistema: agenda de clínica fictícia. O gabarito tem 33 testes passando e foi exercitado num navegador automatizado.
- O `REGRAS.md` faz o papel de skill em qualquer IA.
- Cada passo treina uma técnica de prompt. Os prompts dos cartões foram destilados do gabarito e das regras; **não foram testados em contas gratuitas**.
- Uma história verdadeira para contar no passo 4: ao construir o gabarito, um teste falhou porque buscava "ana" esperando um resultado, e o nome da profissional "Dra. Ana" também casava. O erro era do teste. Daí a instrução do cartão: diante de uma falha, perguntar primeiro se o erro é do código ou do teste.

---

## O que foi verificado e o que não foi

| Assunto | Situação |
|---|---|
| Tokenizador (IDs e cortes) | Verificado contra biblioteca de referência |
| Rankings da arena.ai e da Scale | Lidos nas páginas em 02/12/2026 |
| Metodologia de 13 rankings da Scale | Lida na página de cada um |
| Guias de prompt (Anthropic, OpenAI, Google) | Lidos em resumo em 03/12/2026 |
| Vídeos curtos da Anthropic e da OpenAI (15) | Transcrições lidas |
| Vídeo do Karpathy e palestras longas | Só busca por termos |
| Repositórios de skills | Só o início de cada README; nada instalado nem testado |
| Planos gratuitos, preços, limites | **Não verificado** |
| Equivalência de níveis entre modelos de cada empresa | **Não verificado** |
| Controles (temperatura etc.) em cada aplicativo e estúdio | **Não verificado** |
| Normas brasileiras sobre IA e dados de saúde | **Não verificado** |
| Prompts da prática em contas gratuitas | **Não testado** |
| Demonstrações (conselho, PubMed, API, Fusion, navegador) | **Não testadas por mim** |

## Fontes

- Vídeos (transcrições em `referencias/transcricoes/`): "What happens when you talk to AI?", "What does AI actually know about you?", "Can you trust what AI tells you?", "How AI is being used in medical research", "Building verification loops in Claude Code", "Fable 5.2 or Opus?", "What are skills?", "Mods in Claude Code" (canal Claude); "Delegate work to ChatGPT agent", "Introducing the Agents API", "Introducing Agent Plugins", "Intro to Agent Builder" (canal OpenAI); "How I use LLMs" (Andrej Karpathy).
- Guias de prompt: [Anthropic](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/overview) · [OpenAI](https://developers.openai.com/api/docs/guides/prompt-engineering) · [OpenAI, guia do GPT-5.5](https://developers.openai.com/api/docs/guides/gpt-5.5) · [Google](https://ai.google.dev/gemini-api/docs/prompting-strategies)
- Rankings: [arena.ai](https://arena.ai/leaderboard/all) · [Scale](https://labs.scale.com/leaderboard)
- MCP: [introdução](https://modelcontextprotocol.io/docs/getting-started/intro.md)
- Ferramentas: [DeepSeek, tool calls](https://api-docs.deepseek.com/guides/tool_calls)
- Conselho de IAs: [karpathy/llm-council](https://github.com/karpathy/llm-council) · [skill](https://github.com/aiwithremy/claude-skills-llm-council)
- Saúde: [anthropics/healthcare](https://github.com/anthropics/healthcare)
- Índice completo: `REFERENCIAS.md`
