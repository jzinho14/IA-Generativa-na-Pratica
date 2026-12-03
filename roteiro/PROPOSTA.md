# Proposta de estrutura

> **Atualização de 02/12, 20h45:** a divisão de tempo e a parte prática foram substituídas pelo que está em [`apresentacao/ROTEIRO-SLIDES.md`](../apresentacao/ROTEIRO-SLIDES.md): 60 a 80 min de teoria e uma prática unificada de 60 a 90 min (construir um sistema do zero). As atividades A1 a A6 abaixo ficam como banco de ideias.

Versão 2, 02/12/2026, 19h50. Base para montar slides, roteiro de fala e atividades.

## O evento, como está no convite

- **Semana de Tecnologia e IA em Saúde**, 3 e 4 de dezembro de 2026. Realização: Centro Universitário FMABC. Apoio: Parque Tecnológico de Santo André (CITE) e Prefeitura.
- **Curso "IA Generativa na Prática"**, gratuito, 19h às 22h, 60 vagas por turma, mesmo conteúdo nos dois dias.
- 03/12: João Henrique Ferreira e Prof. Dr. Jorge de O. Echeimberg. 04/12: Prof. Me. Raphael Prado Ruiz.
- Local: Salas de Qualificação 01A e 01B, Rua Visconde de Taunay, 70, Santo André.
- A página do evento não traz ementa, público-alvo nem pré-requisitos.

## Decisões já tomadas

| Decisão | Resposta do João |
|---|---|
| Recorte: agentes como ponto de chegada de uma aula de IA generativa na prática | Sim |
| O material será usado também pelo prof. Raphael no dia 4 | Sim |
| Demonstrações extras | Propor atividade para todas; escolher depois; o resto vira vitrine |
| Metodologia do arena.ai (a página não explica) | Fica como resposta reserva, se alguém perguntar |
| Tokenizador | Recriar dentro da apresentação, com dados verificados |
| Rankings da Scale | Explicar a métrica de todos |

**Consequência de o material servir aos dois dias:** slides, tokenizador e atividades precisam funcionar sem o João, sem Claude Max e, de preferência, sem internet. Cada demonstração ao vivo ganha uma versão "em qualquer IA" e um plano B gravado ou em captura de tela. O roteiro de fala precisa ser legível por outra pessoa.

## Ideia central

> Uma IA generativa prevê texto. Um agente é essa mesma IA com contexto, ferramentas e um ciclo de trabalho, sob supervisão de uma pessoa.

Tudo o que se mostra na teoria é praticado em seguida, em qualquer IA.

## Parte teórica (45 minutos)

| # | Bloco | Min | Mensagem-chave | Demonstração | Fontes |
|---|---|---|---|---|---|
| 0 | Abertura | 3 | Num instituto de pesquisa médica, cientistas montaram um "laboratório virtual" de subagentes que leem bases de dados e levam achados para pessoas interpretarem. O que separa isso de um chat? | Relato do vídeo | V02 |
| 1 | O que acontece quando você fala com uma IA | 7 | O modelo escreve um pedaço por vez, mas considera tudo o que veio antes. Texto vira tokens; tokens são números. O conhecimento para numa data de corte. | Tokenizador embutido, com frase de saúde | V05, V01, S03 |
| 2 | Onde mora o contexto | 5 | Quatro destinos para o que você digita: a conversa, a memória do produto, os sistemas do provedor, o treino de modelos futuros. Em cada um há um controle. Em saúde: caso fictício, nunca dado de paciente. | Abrir as configurações de memória e de treino de uma IA | V03 |
| 3 | Dá para confiar? | 6 | Dois erros diferentes: inventar algo plausível (alucinação) e dizer o que você quer ouvir (bajulação). Confiança é um botão giratório: quanto maior o risco, mais conferência. | Mesma pergunta feita de dois jeitos: neutra e "puxando" a resposta | V04, MultiChallenge |
| 4 | De chatbot a agente | 10 | Ferramentas dão mãos ao modelo: busca, arquivos, código, navegador. O agente roda um ciclo: reunir contexto, agir, verificar, responder. Tarefas grandes se dividem entre subagentes. A pessoa pode interromper e assumir. | Uma tarefa de pesquisa em saúde delegada ao vivo | V01, V06, V14, V11, HiL-Bench |
| 5 | Como se ensina e se conecta um agente | 7 | Skill: instrução escrita uma vez, carregada só quando o assunto aparece. MCP: tomada padrão para ligar a IA a ferramentas e dados. Plugin: pacote que junta skills e conexões. API: a porta por onde programas falam com o modelo. | Skill do conselho: cinco pareceres, revisão cruzada, veredito | V21, V19, V13, R01, R02, D05 |
| 6 | Como escolher a IA e o modelo | 5 | Modelo maior para trabalho aberto e ambicioso; modelo menor e mais barato para tarefa bem definida e repetitiva. Ranking de preferência (arena) é diferente de prova com gabarito (Scale). O líder muda conforme a tarefa. | arena.ai e o ranking de fármacos da Scale | V11, S01, S02 |
| 7 | Cuidados e passagem para a prática | 2 | Quem responde pelo resultado é a pessoa. | — | V04, V03 |

**Fora da fala, só no relatório:** mods, Agents API, Managed Agents, DSL de fluxos verificáveis, detalhes de harness (V07 a V10, V13, V20, V22).

## Parte prática (cerca de 2 horas, em duplas)

Regras: casos fictícios; funciona em ChatGPT, Gemini, Claude, Qwen ou DeepSeek no plano gratuito; cada atividade termina com 2 minutos de comparação entre duplas que usaram IAs diferentes.

| # | Atividade | Min | O que a dupla faz | O que observar | Se a IA não tiver o recurso |
|---|---|---|---|---|---|
| A1 | Tokens e contexto | 10 | Cola uma frase de saúde no tokenizador; depois pede à IA para contar as letras de uma palavra longa e confere | Palavra rara vira vários tokens; o modelo não "vê" letras | Tokenizador da apresentação (funciona sem internet) |
| A2 | Inventou ou pesquisou? | 15 | Pergunta algo recente ou muito específico sem busca; repete pedindo busca e fontes; abre duas fontes e confere | Tom confiante nos dois casos; só a segunda resposta é verificável | Sem busca: pedir "diga o que você não sabe" e conferir manualmente |
| A3 | Bajulação e conselho de IAs | 20 | Faz a mesma pergunta de decisão de dois jeitos (neutra e puxando); depois roda o conselho manual com 2 ou 3 IAs e síntese | A resposta muda com a forma da pergunta; o conselho expõe divergências | Uma IA só: pedir cinco conselheiros com ângulos diferentes |
| A4 | Qual IA para a minha tarefa? | 15 | Escreve a tarefa mais comum da dupla, acha a arena correspondente, aplica o guia de 5 passos | O líder muda conforme a arena; empates técnicos | Sem internet: tabela do retrato do dia |
| A5 | Meu primeiro "agente" | 30 | Escreve uma instrução reutilizável para uma tarefa de saúde e a salva como instrução personalizada, projeto, Gem, GPT ou skill, conforme a IA | Papel, passos, formato de saída, o que nunca fazer, quando perguntar antes de agir | Colar a instrução no início de cada conversa |
| A6 | Mini-aplicativo | 20 | Pede à IA um pequeno app que rode no navegador (cartões de estudo ou checklist interativo de um tema de saúde) e pede uma melhoria | A IA escreve e conserta código; é preciso testar | Pedir o HTML e abrir no navegador |
| — | Fechamento | 10 | Cada dupla diz uma coisa que vai mudar no jeito de usar IA | — | — |

Intervalo de 10 minutos depois da A3.

Cada atividade terá uma ficha em `atividades/`, com o passo a passo de quem conduz (serve aos dias 3 e 4).

As atividades opcionais ligadas a cada skill ou agente (B1 a B10) estão em [`notas/skills-e-agentes.md`](../notas/skills-e-agentes.md). As escolhidas entram no lugar de A5 ou A6, ou como demonstração do bloco 5.

## Perguntas ainda abertas

1. Os 30 computadores têm conta logada em alguma IA, ou cada pessoa entra com a própria?
2. Formato dos slides: página HTML única com tudo embutido (funciona sem internet e serve ao prof. Raphael) ou apresentação no Claude?
3. Quais atividades B entram.
4. O conector do PubMed estará disponível na conta do João no dia (demonstração B2)?

## A verificar antes de fechar

- Recursos de cada plano gratuito hoje (busca, memória, projetos, instruções personalizadas, artefatos, agentes).
- Nomes atuais dos equivalentes em cada provedor.
- Regras brasileiras sobre dados de saúde em ferramentas de IA (LGPD e orientações de conselhos).
- Modelos atuais e planos de OpenAI, Google, Qwen e DeepSeek.
