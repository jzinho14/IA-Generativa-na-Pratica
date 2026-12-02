# Referências — curso "IA Generativa na Prática" (FMABC, 03 e 04/12/2026)

Índice vivo de tudo o que entrou no projeto: o que é, por que importa, onde está salvo e onde foi usado.
Última atualização: 02/12/2026, 20h (horário de São Paulo).

## Como ler este arquivo

- **Importância** é uma avaliação provisória para ESTA palestra (público iniciante, viés saúde): Alta, Média ou Baixa.
- **Situação**:
  - `capturado` = o conteúdo está salvo, mas ainda não foi lido por inteiro;
  - `lido` = lido e com notas em `notas/`;
  - `verificado` = conferido direto na fonte hoje;
  - `pendente` = ainda não acessado.
- **Uso na pesquisa** e **Uso na apresentação** começam vazios e são preenchidos conforme o trabalho avança. Em 02/12 a apresentação ainda não existe, então a coluna de apresentação traz só o bloco *proposto*.
- As descrições dos vídeos marcados com (†) vêm apenas do título, canal e duração: a transcrição foi capturada, mas ainda não foi lida.

## 1. Vídeos

| ID | Vídeo | Canal | Data | Dur. | Descrição | Import. | Onde está | Situação | Uso na pesquisa | Uso na apresentação (proposto) |
|---|---|---|---|---|---|---|---|---|---|---|
| V01 | [How I use LLMs](https://www.youtube.com/watch?v=EWvNQjAaOHw) | Andrej Karpathy | 27/02/2025 | 131 min | Passeio prático por tudo que um LLM faz: tokens, janela de contexto, modelos de raciocínio, busca, deep research, arquivos, código, artefatos, voz, imagem, memória, GPTs. Cita os dois leaderboards e o "LLM Council". Inclui exemplo de exame de sangue. | Alta | `referencias/transcricoes/V01_karpathy-how-i-use-llms.txt` (do .docx do João) | capturado; lido por busca de termos | Base do briefing de pesquisa | Espinha da parte teórica |
| V02 | [How AI is being used in medical research](https://www.youtube.com/watch?v=WPWZ8tqrd3Y) | Claude | 01/12/2026 | 9 min | Cientistas do Garvan Institute (Sydney) usando Claude para entender causas de doenças e chegar a novos medicamentos. | Alta | `referencias/transcricoes/` | lido | `roteiro/PROPOSTA.md` | Abertura (gancho de saúde) |
| V03 | [What does AI actually know about you?](https://www.youtube.com/watch?v=ANDl5Tkru7g) | Claude | 13/08/2026 | 5 min | O que a IA sabe sobre o usuário; privacidade e dados. | Alta | `referencias/transcricoes/` | lido | `roteiro/PROPOSTA.md` | Bloco "onde fica o contexto" |
| V04 | [Can you trust what AI tells you?](https://www.youtube.com/watch?v=cIMlBw2nqfA) | Claude | 11/08/2026 | 5 min | Confiabilidade: alucinação e tendência a concordar. | Alta | `referencias/transcricoes/` | lido | `roteiro/PROPOSTA.md` | Bloco "alucinação e bajulação" → ponte para o conselho de IAs |
| V05 | [What happens when you talk to AI?](https://www.youtube.com/watch?v=j1Vk6Y-23CY) | Claude | 05/08/2026 | 5 min | Como o modelo produz a resposta. | Alta | `referencias/transcricoes/` | lido | `roteiro/PROPOSTA.md` | Bloco "como funciona" (tokens, próximo token) |
| V06 | [Building verification loops in Claude Code](https://www.youtube.com/watch?v=mQZB0l-rhxE) | Claude | 25/09/2026 | 3 min | Laços de verificação no Claude Code. O João confirmou que é este o vídeo: descreve o ciclo reunir contexto → agir → verificar → responder. | Média | `referencias/transcricoes/` | lido | `roteiro/PROPOSTA.md` | A decidir |
| V07 | [Building the best agentic analytics harness: Powered by Claude, built with Claude Code](https://www.youtube.com/watch?v=K4-flzsPraE) | Claude | 21/05/2026 | 27 min | Palestra do CTO da Omni sobre a arquitetura multiagente de uma plataforma de análise de dados. **Sem legendas no YouTube**: só descrição e capítulos. | Baixa | `referencias/transcricoes/` (só descrição) | sem transcrição | — | Provavelmente fora (técnico demais) |
| V08 | [Making agentic workflows trustworthy and verifiable with a custom DSL](https://www.youtube.com/watch?v=qOjleN2-50c) | Claude | 22/05/2026 | 30 min | (†) Fluxos agênticos verificáveis com uma linguagem própria. | Baixa | `referencias/transcricoes/` | capturado | — | Provavelmente fora; serve ao relatório |
| V09 | [Build a proactive agent workflow with Claude Code](https://www.youtube.com/watch?v=eSP7PLTXNy8) | Claude | 20/05/2026 | 22 min | (†) Montagem de um fluxo de agente proativo no Claude Code. | Média | `referencias/transcricoes/` | capturado | — | Possível demonstração ao vivo |
| V10 | [Mods in Claude Code: change how Claude Code works](https://www.youtube.com/watch?v=yUuFvL1lK4k) | Claude | 05/10/2026 | 3 min | "Mods": personalização do funcionamento do Claude Code. O termo é "mods" mesmo. | Média | `referencias/transcricoes/` | lido | `roteiro/PROPOSTA.md` | Bloco "personalizar o agente" |
| V11 | [Fable 5.2 or Opus? When to use each model in Claude Code](https://www.youtube.com/watch?v=C33hJGt-ySg) | Claude | 11/11/2026 | 3 min | Quando usar cada modelo. | Média | `referencias/transcricoes/` | lido | `roteiro/PROPOSTA.md` | Bloco "como escolher o modelo" |
| V12 | [Meet the Data Agent in ChatGPT](https://www.youtube.com/watch?v=KrlfehIapEA) | OpenAI | 19/11/2026 | 2 min | Agente de dados do ChatGPT. | Média | `referencias/transcricoes/` | lido | `roteiro/PROPOSTA.md` | Equivalência entre provedores |
| V13 | [Introducing the Agents API](https://www.youtube.com/watch?v=2YHa1vhnmK0) | OpenAI | 10/09/2026 | 2 min | Apresentação da Agents API. | Média | `referencias/transcricoes/` | lido | `roteiro/PROPOSTA.md` | Bloco "API × MCP" |
| V14 | [Delegate work to ChatGPT agent](https://www.youtube.com/watch?v=AGr_Xolg0Ps) | OpenAI | 06/08/2025 | 3 min | Delegar tarefas ao ChatGPT agent. | Alta | `referencias/transcricoes/` | lido | `roteiro/PROPOSTA.md` | Exemplo de agente para leigos |
| V15 | [Data agent in ChatGPT Work](https://www.youtube.com/watch?v=MSiAd36bGeQ) | OpenAI | 10/09/2026 | 1 min | Vídeo curto, **sem legendas** (só descrição). | Baixa | `referencias/transcricoes/` (só descrição) | sem transcrição | — | Fora |
| V16 | [Intro to Agent Builder](https://www.youtube.com/watch?v=44eFf-tRiSg) | OpenAI | 06/10/2025 | 5 min | Construtor visual de agentes. | Média | `referencias/transcricoes/` | lido | `roteiro/PROPOSTA.md` | Bloco "construir um agente" |
| V17 | [ChatGPT agent Customization](https://www.youtube.com/watch?v=EKMHiOQPwpc) | OpenAI | 17/07/2025 | 3 min | Personalização do ChatGPT agent. | Média | `referencias/transcricoes/` | lido | `roteiro/PROPOSTA.md` | Equivalência com skills/mods |
| V18 | [Meet the Data Agent in ChatGPT Work](https://www.youtube.com/watch?v=VMgEQ7ym9WU) | OpenAI | 18/09/2026 | 4 min | (†) Agente de dados no ChatGPT Work. | Baixa | `referencias/transcricoes/` | capturado | — | A decidir |
| V19 | [Introducing Agent Plugins](https://www.youtube.com/watch?v=UaeWJK_vv-Y) | OpenAI | 06/08/2026 | 2 min | Plugins de agente. | Média | `referencias/transcricoes/` | lido | `roteiro/PROPOSTA.md` | Bloco "skills e plugins" |
| V20 | [Lessons from building agents on the Claude Platform](https://www.youtube.com/watch?v=8Aoq6mJeAXI) | Claude | 24/11/2026 | 16 min | (†) Lições de quem constrói agentes. | Média | `referencias/transcricoes/` | capturado | — | Relatório; talvez "boas práticas" |
| V21 | [What are skills?](https://www.youtube.com/watch?v=bjdBVZa66oU) | Claude | 26/02/2026 | 3 min | O que são skills. | Alta | `referencias/transcricoes/` | lido | `roteiro/PROPOSTA.md` | Bloco "skills e plugins" |
| V22 | [Ship your first Managed Agent](https://www.youtube.com/watch?v=19HDQ9HppOA) | Claude | 26/05/2026 | 37 min | (†) Passo a passo do primeiro agente gerenciado. | Baixa | `referencias/transcricoes/` | capturado | — | Relatório |

As transcrições de V02 a V22 estão em `referencias/transcricoes/`, um arquivo por vídeo; o JSON original está em `referencias/origem/`.

## 2. Repositórios

| ID | Repositório | Autor | Descrição | Import. | Onde está | Situação | Uso na pesquisa | Uso na apresentação (proposto) |
|---|---|---|---|---|---|---|---|---|
| R01 | [karpathy/llm-council](https://github.com/karpathy/llm-council) | Andrej Karpathy | App web local que manda a mesma pergunta a vários modelos via OpenRouter, faz cada um avaliar as respostas dos outros de forma anônima e deixa um "presidente" redigir a resposta final. Exige chave paga do OpenRouter. | Alta | `notas/llm-council.md` | verificado (README) | Nota escrita | Ponte de "bajulação" para "agentes"; base da atividade do conselho manual |
| R02 | [aiwithremy/claude-skills-llm-council](https://github.com/aiwithremy/claude-skills-llm-council) | Ole Lehmann (repositório de aiwithremy) | Skill para Claude Code e Claude (Cowork): cinco conselheiros com ângulos diferentes, revisão entre pares e veredito de um presidente. Roda tudo dentro do Claude. | Alta | `notas/llm-council.md` | verificado (README); SKILL.md pendente | Nota escrita | Demonstração ao vivo de skill + subagentes |
| R03 | [DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail) | Dietrich Gebert | Plugin (MIT) que obriga o agente de programação a justificar cada linha antes de escrever; mede menos código, custo e tempo contra o mesmo agente sem a skill. Roda em ~20 agentes. | Média | `notas/skills-e-agentes.md` | verificado (README) | Nota escrita | Atividade de engenharia de software |
| R04 | [lucasrosati/claude-code-memory-setup](https://github.com/lucasrosati/claude-code-memory-setup) | Lucas Rosati | Guia que liga o Claude Code a um cofre Obsidian (memória entre sessões) e ao Graphify (mapa do código). O README avisa que os ganhos de token divulgados são do autor e não reproduzíveis. | Média | `notas/skills-e-agentes.md` | verificado (README) | Nota escrita | Vitrine de memória persistente |
| R05 | [Jakeschincariol/founder-skill](https://github.com/Jakeschincariol/founder-skill) | Jake Schincariol | Onze skills (MIT) que testam um negócio antes do lançamento: conselho, CFO, painel de 100 consumidores, preço, concorrentes. Sem API, sem instalar nada. | Média | `notas/skills-e-agentes.md` | verificado (README) | Nota escrita | Atividade opcional de negócio/papéis |
| R06 | [0xSteph/pentest-ai-agents](https://github.com/0xSteph/pentest-ai-agents) | 0xSteph | 50 subagentes de teste de invasão para o Claude Code (MIT), com trava de escopo e aprovação de cada comando. **Sensível**: usar só como conceito, sem executar. | Baixa | `notas/skills-e-agentes.md` | verificado (README) | Nota escrita | Vitrine de segurança (não executar) |
| R07 | [anthropics/healthcare](https://github.com/anthropics/healthcare) | Anthropic | Plugin oficial "Claude for Healthcare": skills (nota clínica, ICD-10-CM, protocolo de ensaio, FHIR) e conectores MCP (PubMed, ICD-10, registro de provedores, ensaios, cobertura Medicare). Conectores são dos EUA. | Alta | `notas/skills-e-agentes.md` | verificado (README) | Nota escrita | Âncora de saúde; MCP do PubMed ao vivo |
| R03 | [lucasrosati/claude-code-memory-setup](https://github.com/lucasrosati/claude-code-memory-setup) | Lucas Rosati | Guia de memória persistente para o Claude Code com Obsidian e Graphify; tem versão em português. O README avisa que os números de economia são do autor e não reproduzíveis. | Média | `notas/skills-e-agentes.md` (B4) | verificado (início do README) | Catálogo | Vitrine ou atividade de memória |
| R04 | [DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail) | Dietrich Gebert | Plugin que faz o agente de programação escrever só o necessário, sem cortar validação nem segurança. | Média | `notas/skills-e-agentes.md` (B5) | verificado (início do README) | Catálogo | Vitrine ou comparação com e sem skill |
| R05 | [Jakeschincariol/founder-skill](https://github.com/Jakeschincariol/founder-skill) | Jake Schincariol | Onze skills que testam um negócio: conselho, painel de 100 compradores simulados, CFO, marketing e outras. Funciona colando o SKILL.md num chat. | Alta | `notas/skills-e-agentes.md` (B3) | verificado (início do README) | Catálogo | Atividade para quem tem projeto |
| R06 | [0xSteph/pentest-ai-agents](https://github.com/0xSteph/pentest-ai-agents) | 0xSteph | 50 subagentes do Claude Code para testes de intrusão, com controle de escopo. Uso na palestra: só defensivo, em material próprio. | Média | `notas/skills-e-agentes.md` (B9) | verificado (início do README) | Catálogo | Vitrine ou mapa de riscos |
| R07 | [anthropics/healthcare](https://github.com/anthropics/healthcare) | Anthropic | Plugin de saúde: skills (notas clínicas, protocolo de ensaio, autorização prévia, ICD-10-CM, FHIR) e conexões MCP (PubMed, Clinical Trials, ICD-10, NPI, CMS). Voltado ao sistema dos EUA. | Alta | `notas/skills-e-agentes.md` (B2) | visto em resultado de busca; README pendente | Catálogo | Demonstração de MCP com PubMed |

## 3. Sites e ferramentas

| ID | Site | Descrição | Import. | Onde está | Situação | Uso na pesquisa | Uso na apresentação (proposto) |
|---|---|---|---|---|---|---|---|
| S01 | [arena.ai/leaderboard/all](https://arena.ai/leaderboard/all) | Rankings por arena: agentes, chat (texto, busca, visão, documento), código, imagem e vídeo. | Alta | `notas/leaderboards.md` | verificado em 02/12 | Retrato do dia salvo | Bloco e atividade "como escolher sua IA" |
| S02 | [labs.scale.com/leaderboard](https://labs.scale.com/leaderboard) | Leaderboards da Scale com conjuntos de teste próprios: agentes, raciocínio, multimodal, código, ciência (inclui descoberta de fármacos) e segurança. | Alta | `notas/leaderboards.md` | verificado em 02/12 | Retrato do dia salvo | Idem; exemplo de saúde com DrugDiscoveryBench |
| S03 | [tiktokenizer.org](https://tiktokenizer.org/) | Tokenizador no navegador com contagem, IDs, espaços visíveis, modo chat e calculadora de custo; modelos de OpenAI, Anthropic, Google e DeepSeek. | Alta | `notas/tokenizadores.md` | verificado em 02/12 | Nota escrita | Demonstração ao vivo de tokens |
| S05 | [Página do evento no Even3](https://www.even3.com.br/semana-de-tecnologia-e-ia-em-saude-812902/) | Semana de Tecnologia e IA em Saúde: datas, local, nome do curso, palestrantes, vagas. Sem ementa. | Alta | `roteiro/PROPOSTA.md` | verificado em 02/12 | Dados do evento | — |
| S04 | [tiktokenizer.vercel.app](https://tiktokenizer.vercel.app/) | Tokenizador mostrado no vídeo do Karpathy; segundo o João, só modelos antigos da OpenAI. | Média | — | pendente | — | Só citação |

## 4. Documentação oficial dos provedores

Lista inicial, localizada em 02/12. Nenhuma foi lida a fundo ainda.

| ID | Provedor | Página | Para que serve na palestra | Situação |
|---|---|---|---|---|
| D01 | Anthropic | [Managed Agents: visão geral](https://platform.claude.com/docs/en/managed-agents/overview) | Definição de agente como modelo + instruções + ferramentas + MCP + skills | pendente |
| D02 | Anthropic | [Agent SDK: visão geral](https://code.claude.com/docs/en/agent-sdk/overview.md) | Diferença entre API direta, SDK de agentes e agentes hospedados | pendente |
| D03 | Anthropic | [Visão geral dos recursos (pt-BR)](https://platform.claude.com/docs/pt-BR/build-with-claude/overview) | Skills, conector MCP, ferramentas; em português | pendente |
| D04 | Anthropic | [O que é MCP, para quem constrói conectores](https://claude.com/docs/connectors/building/mcp) | Explicação curta de MCP | pendente |
| D05 | MCP | [Introdução ao Model Context Protocol](https://modelcontextprotocol.io/docs/getting-started/intro.md) | Definição oficial e a analogia do USB-C | pendente |
| D06 | MCP | [Especificação](https://modelcontextprotocol.io/specification/latest.md) | Hosts, clientes, servidores; ferramentas, recursos, prompts | pendente |
| D07 | OpenAI | [Agentes: visão geral e comparação](https://developers.openai.com/api/docs/guides/agents) | Agents API × Agents SDK × Responses API | pendente |
| D08 | OpenAI | [Agents API](https://developers.openai.com/api/docs/guides/agents-api/overview.md) | Agente hospedado com sandbox e MCP | pendente |
| D09 | OpenAI | [Agent Builder](https://developers.openai.com/api/docs/guides/agent-builder) | Construção visual de agentes | pendente |
| D10 | OpenAI | [Uso de ferramentas](https://developers.openai.com/api/docs/guides/tools) | Ferramentas nativas, funções e MCP | pendente |
| D11 | Google | [Ferramentas na Gemini API](https://ai.google.dev/gemini-api/docs/tools) | Ferramentas nativas e function calling | pendente |
| D12 | Google | [Function calling](https://ai.google.dev/gemini-api/docs/function-calling) | O ciclo pedido → função → resultado → resposta | pendente |
| D13 | Google | [Managed Agents na Gemini API (anúncio de 07/07/2026)](https://blog.google/innovation-and-ai/technology/developers-tools/expanding-managed-agents-gemini-api/) | Agentes gerenciados, MCP remoto | pendente |
| D14 | Google | [Gemini Enterprise Agent Platform](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build) | ADK, Agent Studio, MCP e A2A | pendente |
| D15 | Qwen / Alibaba | [Function calling (pt-BR)](https://www.alibabacloud.com/help/pt-br/model-studio/qwen-function-calling) | Function calling no Model Studio; em português | pendente |
| D16 | Qwen / Alibaba | [Aplicações de agente (pt-BR)](https://www.alibabacloud.com/help/pt-br/model-studio/single-agent-application) | Agentes sem código | pendente |
| D17 | Qwen / Alibaba | [MCP no Model Studio](https://www.alibabacloud.com/help/en/model-studio/mcp) | MCP comparado a function calling | pendente |
| D18 | Qwen | [Qwen-Agent](https://qwenlm.github.io/Qwen-Agent/en/guide/get_started/features) | Framework aberto de agentes | pendente |
| D19 | DeepSeek | [Tool calls](https://api-docs.deepseek.com/guides/tool_calls) | Chamada de ferramentas; o modelo pede, quem executa é o seu código | pendente |
| D20 | DeepSeek | [Ferramentas web](https://api-docs.deepseek.com/guides/web_tools.md) | Busca e leitura de páginas | pendente |

## 5. Arquivos locais

| ID | Arquivo | Descrição | Onde está | Situação |
|---|---|---|---|---|
| A01 | `Transcrição - How I Use AI by Andrej Karpathy.docx` | Transcrição do V01 gerada pelo YouTube e salva pelo João. | PC: `Referências/`; cópia limpa em `referencias/transcricoes/` | capturado |
| A02 | `transcricoes-youtube.json` | Metadados e transcrições de V02 a V22. | `referencias/origem/` | no repositório |
| A03 | Convite do evento (banner) | Recebido em 02/12: curso "IA Generativa na Prática", 19h às 22h, 60 vagas por turma, mesmo conteúdo nos dois dias. | conversa; dados em `roteiro/PROPOSTA.md` | lido |

## 6. Trabalho produzido (o que foi feito e implementado)

| ID | Item | Descrição | Onde está | Situação |
|---|---|---|---|---|
| P01 | Briefing de pesquisa | Pedido completo estruturado em 7 partes. A pesquisa em segundo plano iniciada em 02/12 parou sem entregar relatório. | `CONTEXTO.md` | pesquisa a refazer |
| P02 | Notas de leaderboards | Categorias e líderes de arena.ai e Scale em 02/12; como cada ranking da Scale é medido; guia de 5 passos. | `notas/leaderboards.md` | feito |
| P03 | Notas do LLM Council | Diferença entre o app do Karpathy e a skill; versão manual para sala. | `notas/llm-council.md` | feito |
| P04 | Notas de tokenizadores | O que o tiktokenizer.org oferece; plano offline. | `notas/tokenizadores.md` | feito |
| P05 | Script de separação | Gera um arquivo por vídeo a partir do JSON. | `scripts/separar_transcricoes.py` | feito e executado (20 transcrições) |
| P06 | Notas de skills e agentes | ponytail, memory-setup, founder, pentest e saúde; atividade por categoria. | `notas/skills-e-agentes.md` | feito |
| P07 | Proposta de estrutura | Roteiro teórico, atividades e decisões em aberto. | `roteiro/PROPOSTA.md` | feito (v1, a discutir) |
| P08 | Relatório aprofundado | Para o João conferir o próprio conhecimento. | — | não iniciado |
| P09 | Roteiro pessoal de fala | Guia do João durante a palestra. | — | não iniciado |
| P10 | Apresentação | Slides com demonstração de tokens embutida. | — | não iniciado |
| P11 | Fichas das atividades | Uma ficha por atividade, para quem conduz (dias 3 e 4). | `atividades/` | não iniciado |
| P12 | Tokenizador offline | Demonstração de tokens embutida, codificação real da OpenAI. | — | não iniciado |
