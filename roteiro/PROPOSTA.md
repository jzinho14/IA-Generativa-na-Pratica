# Proposta de estrutura — para discutir

Versão 1, 02/12/2026. Nada aqui está fechado: é a base da conversa antes de montar slides e roteiro de fala.

## O evento, como está no convite

- **Semana de Tecnologia e IA em Saúde**, 3 e 4 de dezembro de 2026. Realização: Centro Universitário FMABC. Apoio: Parque Tecnológico de Santo André (CITE) e Prefeitura.
- **Curso "IA Generativa na Prática"**, gratuito, 19h às 22h, 60 vagas por turma, "mesmo conteúdo nos dois dias".
- 03/12: Prof. Dr. Jorge de O. Echeimberg e João Henrique Teixeira. 04/12: Prof. Me. Raphael Prado Ruiz.
- Local: Salas de Qualificação 01A e 01B, Rua Visconde de Taunay, 70, Santo André.
- A página do evento não traz ementa, público-alvo nem pré-requisitos.

**Dois pontos definidos com você:**
1. O curso se chama "IA Generativa na Prática". Recorte adotado: tratar agentes como o ponto de chegada de uma aula de IA generativa na prática.
2. O material do dia 4 (prof. Raphael) usa a mesma base: slides e atividades precisam funcionar **sem você**, com instruções escritas para quem conduz.

## Ideia central

> Uma IA generativa prevê texto. Um agente é essa mesma IA com contexto, ferramentas e um ciclo de trabalho, sob supervisão de uma pessoa.

Tudo o que se mostra na teoria é praticado em seguida, em qualquer IA.

## Parte teórica (45 minutos)

| # | Bloco | Min | Mensagem-chave | Demonstração | Fontes |
|---|---|---|---|---|---|
| 0 | Abertura | 3 | Num instituto de pesquisa médica, cientistas montaram um "laboratório virtual" de subagentes que leem bases de dados e levam achados para pessoas interpretarem. O que separa isso de um chat? | Trecho curto ou relato do vídeo | V02 |
| 1 | O que acontece quando você fala com uma IA | 7 | O modelo escreve um pedaço por vez, mas considera tudo o que veio antes. Texto vira tokens; tokens são números. O conhecimento para numa data de corte. | Tokenizador embutido no slide, com frase de saúde | V05, V01, S03 |
| 2 | Onde mora o contexto | 5 | Quatro destinos para o que você digita: a conversa, a memória do produto, os sistemas do provedor, o treino de modelos futuros. Em cada um há um controle. Em saúde: caso fictício, nunca dado de paciente. | Abrir as configurações de memória e de treino de uma IA | V03 |
| 3 | Dá para confiar? | 6 | Dois erros diferentes: inventar algo plausível (alucinação) e dizer o que você quer ouvir (bajulação). Confiança é um botão giratório: quanto maior o risco, mais conferência. | Mesma pergunta feita de dois jeitos: neutra e "puxando" a resposta | V04, MultiChallenge |
| 4 | De chatbot a agente | 10 | Ferramentas dão mãos ao modelo: busca, arquivos, código, navegador. O agente roda um ciclo: reunir contexto, agir, verificar, responder. Tarefas grandes se dividem entre subagentes. A pessoa pode interromper e assumir. | Uma tarefa de pesquisa em saúde delegada ao vivo | V01, V06, V14, V11, HiL-Bench |
| 5 | Como se ensina e se conecta um agente | 7 | Skill: instrução escrita uma vez, carregada só quando o assunto aparece. MCP: tomada padrão para ligar a IA a ferramentas e dados. Plugin: pacote que junta skills e conexões. API: a porta por onde programas falam com o modelo. | Skill do conselho rodando; conector do PubMed via MCP | V21, V19, V13, R01, R02, D05, plugin de saúde |
| 6 | Como escolher a IA e o modelo | 5 | Modelo maior para trabalho aberto e ambicioso; modelo menor e mais barato para tarefa bem definida e repetitiva. Ranking de preferência (arena) é diferente de prova com gabarito (Scale). O líder muda conforme a tarefa. | arena.ai e o ranking de fármacos da Scale | V11, S01, S02 |
| 7 | Cuidados e passagem para a prática | 2 | Quem responde pelo resultado é a pessoa. | — | V04, V03 |

**O que fica de fora da fala e vai só para o relatório:** mods, Agents API, Managed Agents, DSL de fluxos verificáveis, detalhes de harness (V07 a V10, V13, V20, V22).

## Parte prática (cerca de 2 horas, em duplas)

Regra geral: casos fictícios; funciona em ChatGPT, Gemini, Claude, Qwen ou DeepSeek no plano gratuito; cada atividade termina com 2 minutos de comparação entre duplas que usaram IAs diferentes.

Numeração das atividades em `atividades/` (uma ficha por atividade, com o passo a passo de quem conduz).

| # | Atividade | Min | O que a dupla faz | O que observar | Se a IA não tiver o recurso |
|---|---|---|---|---|---|
| A1 | Tokens e contexto | 10 | Cola uma frase de saúde no tokenizador; depois pede à IA para contar as letras de uma palavra longa e confere | Palavra rara vira vários tokens; o modelo não "vê" letras | Usar o tokenizador do slide (funciona sem internet) |
| A2 | Inventou ou pesquisou? | 15 | Pergunta algo recente ou muito específico sem busca; repete pedindo busca e fontes; abre duas fontes e confere | Tom confiante nos dois casos; só a segunda resposta é verificável | Sem busca: pedir "diga o que você não sabe" e conferir manualmente |
| A3 | Bajulação e conselho de IAs | 20 | Faz a mesma pergunta de decisão de dois jeitos (neutra e puxando); depois roda o conselho manual com 2 ou 3 IAs e síntese | A resposta muda com a forma da pergunta; o conselho expõe divergências | Uma IA só: pedir cinco conselheiros com ângulos diferentes |
| A4 | Qual IA para a minha tarefa? | 15 | Escreve a tarefa mais comum da dupla, acha a arena correspondente, aplica o guia de 5 passos | O líder muda conforme a arena; empates técnicos | Sem internet: tabela impressa do retrato do dia |
| A5 | Meu primeiro "agente" | 30 | Escreve uma instrução reutilizável para uma tarefa de saúde (ex.: transformar um texto técnico em orientação para paciente, com checagem de fontes e aviso de limites) e a salva como instrução personalizada, projeto, Gem, GPT ou skill, conforme a IA | Papel, passos, formato de saída, o que nunca fazer, quando perguntar antes de agir | Colar a instrução no início de cada conversa |
| A6 | Mini-aplicativo | 20 | Pede à IA um pequeno app que rode no navegador (cartões de estudo de um tema de saúde, ou um checklist interativo) e pede uma melhoria | A IA escreve e conserta código; é preciso testar | Pedir o HTML e abrir no navegador |
| — | Fechamento | 10 | Cada dupla diz uma coisa que vai mudar no jeito de usar IA | — | — |

Intervalo de 10 minutos depois da A3.

### Atividades extras por categoria (propor todas, escolher depois)

Você pediu para propor uma de cada categoria e decidirmos as melhores; o resto vira vitrine. Detalhe em `notas/skills-e-agentes.md`.

| Categoria | Atividade | Vira demonstração sua? |
|---|---|---|
| Engenharia de software | "Modo ponytail": pedir um programa, depois colar o modo (poucas linhas, justifique cada uma) e comparar | Sim, ponytail no Claude Code |
| MCP | Conector do PubMed ao vivo para uma mini-revisão de literatura; a dupla pede busca com fontes na IA dela | Sim, o mais limpo |
| Memória | Criar um "projeto" com instruções fixas de um caso de saúde | Leve |
| Negócio / papéis | Rodar uma founder-skill sobre uma ideia de startup de saúde | Opcional |
| Segurança | pentest-ai-agents só na tela: especialistas + trava de escopo + aprovação de cada comando. Não executar | Vitrine |

## Decisões que ainda preciso de você

1. Quais atividades extras entram de fato (sugestão: engenharia de software e MCP) e quais viram vitrine.
2. Os 30 computadores têm conta logada em alguma IA, ou cada um entra com a própria?
3. Formato dos slides: apresentação no Claude (com o tokenizador numa página à parte) ou uma página HTML única com tudo embutido, que funciona sem internet?
4. O conector do PubMed estará disponível na sua conta no dia?

## A verificar antes de fechar

- Quais recursos cada plano gratuito tem hoje (busca, memória, projetos, instruções personalizadas, artefatos, agentes).
- Nomes atuais dos equivalentes em cada provedor.
- Regras brasileiras sobre dados de saúde em ferramentas de IA (LGPD e orientações de conselhos).
- Modelos atuais e planos de OpenAI, Google, Qwen e DeepSeek.
