# Skills e agentes — catálogo de demonstrações e atividades

Versão 2, 02/12/2026. Ponytail, founder-skill e pentest-ai-agents têm licença MIT. Para cada item: o que é, que conceito ilustra, a demonstração do apresentador e uma atividade que a sala consegue fazer em qualquer IA gratuita.

Fontes lidas em 02/12: READMEs dos repositórios (só o início de cada um) e resultados de busca. Nenhum `SKILL.md` foi lido por inteiro e nada foi instalado nem testado. Tudo o que depende de instalação está marcado **testar antes**.

## Visão geral

| # | Item | Conceito que ilustra | Demo do apresentador | Atividade da sala | Encaixe no público | Esforço |
|---|---|---|---|---|---|---|
| B1 | Conselho de IAs (skill) | Skill + subagentes + combate à bajulação | Skill rodando no Claude | Conselho manual (já é a A3) | Alto | Baixo |
| B2 | Skills de saúde (Claude for Healthcare) | Skill de domínio + MCP com bases conhecidas | Busca no PubMed por conector, com citações | Pesquisa com fontes restrita a uma base | **Muito alto** | Médio |
| B3 | Founder skill | Muitos agentes simulando pessoas; cadeia de skills | Conselho + painel de consumidores para uma ideia de healthtech | Colar um `SKILL.md` no chat e testar uma ideia | Alto (há projetos incubados na plateia) | Médio |
| B4 | Memória (Obsidian + Graphify) | Contexto e memória persistente | Sessão nova que "lembra" do projeto | Escrever o arquivo de memória da dupla | Médio | Alto |
| B5 | Ponytail | Skill que muda o comportamento do agente; engenharia de software | Mesmo pedido com e sem a skill | "Faça o mais simples que funciona" no mini-app | Médio | Médio |
| B6 | Revisão e verificação | Ciclo agir → verificar; segunda IA como revisora | Revisão do mini-app e correção | Uma IA revisa o que a outra fez | Alto | Baixo |
| B7 | Playwright / navegador | Agente que age numa interface | Agente preenche um formulário de teste | Só para quem tem modo agente; os demais observam | Médio | Alto |
| B8 | Design | Skill de padrão visual | Cartaz de campanha de saúde | Infográfico ou cartaz em HTML | Alto | Baixo |
| B9 | Segurança (pentest-ai-agents) | Subagentes especialistas; limites e autorização | Modelagem de ameaças do mini-app | Mapa de riscos de um app de clínica fictício | Médio | Médio |
| B10 | MCP com ferramentas do dia a dia | Conectar a IA a agenda, arquivos, e-mail | Uma tarefa que cruza duas ferramentas | Quem tem conectores no plano; os demais observam | Alto | Médio |

## B1 — Conselho de IAs

Detalhes em [`llm-council.md`](llm-council.md).

- **Demo:** pergunta de decisão em saúde, por exemplo "uma UBS deve adotar triagem por chatbot antes da recepção?". Mostrar os cinco pareceres, a revisão cruzada e o veredito.
- **Sala:** é a atividade A3.
- **Dizer em voz alta:** cinco papéis no mesmo modelo não são cinco modelos diferentes.

## B2 — Skills de saúde

O repositório [anthropics/healthcare](https://github.com/anthropics/healthcare) reúne num plugin skills para operadoras, prestadores, indústria farmacêutica e engenharia, com servidores MCP hospedados.

- **Skills listadas:** extração de dados estruturados de notas clínicas com indicação do trecho de origem; geração de protocolo de ensaio clínico; autorização prévia; codificação ICD-10-CM; desenvolvimento FHIR; perguntas sobre um conjunto de contratos com citações verificadas.
- **Conexões MCP listadas:** PubMed, Clinical Trials, ICD-10, NPI Registry, CMS Coverage, FHIR.
- **Outros achados:** `pyhealth` (coleção k-dense-ai/scientific-agent-skills) para modelos preditivos com dados clínicos; `health-skillz` (jmandel) para a pessoa analisar os próprios prontuários; `HealthSim`, que gera dados de saúde sintéticos (pacientes, contas, receitas) e pode servir para criar os casos fictícios das atividades; `clinical-skills` (aizech), para imagem médica e fluxos clínicos. Só vistos em catálogo; não lidos.

**Cuidados para a fala:**
- É material feito para o sistema de saúde dos Estados Unidos: CMS, NPI e ICD-10-CM não são o SUS, o CNES nem a CID-10 usada no Brasil. PubMed e ClinicalTrials.gov servem em qualquer país.
- Skill de saúde não transforma a IA em profissional de saúde. Serve para organizar, extrair e buscar, com conferência humana.
- Dados reais de pacientes só em ambiente contratado para isso. Na sala, só casos fictícios.

- **Demo:** "quais revisões sistemáticas dos últimos dois anos tratam de X?" via conector PubMed, abrindo duas referências para conferir. **Testar antes** se o conector está disponível na conta.
- **Sala:** a mesma pergunta em qualquer IA com busca, pedindo "use apenas o PubMed e me dê os links"; abrir dois links e checar se o artigo existe e diz o que a IA afirmou. É uma variação da A2.
- **Extra:** extração estruturada de uma nota clínica **fictícia** (colar o texto, pedir tabela com campo, valor e trecho de origem; campo sem informação fica vazio, nunca inventado).

## B3 — Founder skill

[Jakeschincariol/founder-skill](https://github.com/Jakeschincariol/founder-skill): onze skills que testam um negócio antes do lançamento. Licença MIT, sem cadastro nem chave de API.

- Um "conselho de administração" com três membros (cada um um subagente aplicando um método publicado), um painel que cria por padrão 100 compradores simulados a partir do cliente-alvo, CFO, marketing, preço, oferta, concorrentes, marca, operações, lançamento e plano.
- As skills rodam em cadeia e cada uma lê o que as outras escreveram numa pasta do projeto.
- **Funciona fora do Claude Code:** o README diz que colar um `SKILL.md` no começo de um chat faz a IA operar naquele modo, sem os subagentes nem as ferramentas em Python.

- **Demo:** ideia de healthtech fictícia (por exemplo, telemonitoramento de pressão para idosos por assinatura) passando pelo conselho e pelo painel.
- **Sala:** cada dupla cola o texto de uma das skills (versão traduzida e encurtada, a preparar) e testa uma ideia própria. Conversa bem com os projetos incubados no CITE.
- **Dizer em voz alta:** 100 compradores simulados são 100 saídas do mesmo modelo, não pesquisa de mercado. Serve para levantar objeções, não para prever vendas.

## B4 — Memória persistente

[lucasrosati/claude-code-memory-setup](https://github.com/lucasrosati/claude-code-memory-setup): guia para dar memória de longo prazo ao Claude Code com um cofre do Obsidian (notas atômicas interligadas) e um grafo do código (Graphify). Tem versão em português.

- Resolve dois problemas: a amnésia entre sessões e a releitura repetida do código.
- Usa comandos de salvar e retomar e um gancho de salvamento automático.
- **O próprio README avisa** que os números históricos de economia de tokens são relatados pelo autor e não reproduzíveis com os dados publicados. Não citar esses números como fato.

- **Demo:** abrir sessão nova e pedir "onde paramos?". **Testar antes**; exige Obsidian instalado e configurado.
- **Sala:** escrever o "arquivo de memória" da dupla em texto simples (quem somos, no que trabalhamos, como queremos as respostas, o que nunca fazer) e usá-lo como instrução personalizada, projeto ou primeira mensagem. Comparar a resposta com e sem ele.
- **Liga com:** bloco 2 da teoria (memória do produto × contexto da conversa).

## B5 — Ponytail

[DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail): plugin que faz o agente de programação escrever só o que a tarefa precisa, sem cortar validação, tratamento de erro, segurança nem acessibilidade.

- Exemplo do README: pedido de um seletor de data. Sem a skill, o agente monta um calendário inteiro; com ela, reaproveita o que o navegador já oferece.
- É um único prompt (`SKILL.md`), carregado em vários agentes (Claude Code, Codex, Copilot CLI, Gemini CLI e outros).
- Traz comandos de revisão e de auditoria do repositório.
- Os números de redução de código e custo são medições do autor em tarefas dele. Citar como "o autor relata".

- **Demo:** mesmo pedido com e sem a skill, lado a lado. **Testar antes.**
- **Sala:** no mini-app (A6), pedir uma função duas vezes: livre e com a instrução "faça a solução mais simples que funcione, usando o que o navegador já oferece; não corte validação". Comparar o tamanho e testar as duas.
- **Conceito:** uma skill pode mudar *como* o agente trabalha, e não só *o que* ele sabe.

## B6 — Revisão e verificação

- **Base:** o vídeo V06 descreve o ciclo do agente (reunir contexto, agir, verificar, responder) e a ideia de escrever os passos de conferência para o próprio agente executar.
- **Demo:** pedir a revisão do mini-app, corrigir e mostrar a prova (captura de tela ou teste).
- **Sala:** a dupla pede a uma segunda IA que revise o que a primeira produziu, com a lista "erros, riscos, o que falta testar". Funciona em qualquer plataforma.
- **Liga com:** HiL-Bench e "humano no circuito".

## B7 — Playwright e agentes de navegador

Playwright é uma ferramenta de automação de navegador; ligada à IA por MCP, permite que o agente abra páginas, clique e preencha campos. **Fonte ainda não lida: verificar antes de afirmar detalhes.**

- **Demo:** agente preenchendo um formulário de teste (página própria, sem dados reais) e conferindo o resultado.
- **Sala:** quem tem modo agente ou navegador na sua IA tenta uma tarefa simples de navegação; os demais acompanham no telão.
- **Risco:** depende de rede e de permissões. Ter gravação como plano B.

## B8 — Design

- **Demo:** cartaz ou infográfico de uma campanha de saúde (vacinação, hidratação no verão) com uma skill de design, mostrando antes e depois da skill.
- **Sala:** pedir um infográfico em HTML de uma página, depois pedir uma melhoria com critérios (hierarquia, contraste, texto curto). Funciona em qualquer IA que mostre ou entregue HTML.
- **Conceito:** skill como padrão de qualidade, e não só como procedimento.

## B9 — Segurança

[0xSteph/pentest-ai-agents](https://github.com/0xSteph/pentest-ai-agents): 50 subagentes do Claude Code para testes de intrusão, cada um com conhecimento de uma área. O Claude encaminha a tarefa ao especialista certo.

- O repositório descreve um bloco obrigatório de controle de escopo nos agentes que executam comandos, uma lista de recusas (por exemplo, negação de serviço e sistemas críticos para a vida) e uma seção legal.
- Cada agente ofensivo é pareado com a detecção correspondente; há agentes de planejamento, modelagem de ameaças, auditoria de código, conformidade e relatório.

**Como usar nesta palestra:** só o lado defensivo e só em material próprio. Teste de intrusão sem autorização por escrito é crime; em sala, nada de alvos reais.

- **Demo:** modelagem de ameaças e auditoria do mini-app criado na A6.
- **Sala:** em qualquer IA, mapa de riscos de um app fictício de agendamento de clínica: que dados guarda, quem poderia abusar, três proteções prioritárias. Liga direto com LGPD e dados de saúde.
- **Conceito:** subagentes especialistas com roteamento automático, e por que agentes com poder de ação precisam de limites explícitos.

## B10 — MCP com ferramentas do dia a dia

- **Base:** a documentação do MCP o compara a uma porta USB-C para aplicações de IA; a mesma conexão serve a vários aplicativos.
- **Demo:** tarefa que cruza duas ferramentas conectadas (por exemplo, achar um documento e marcar uma reunião sobre ele).
- **Sala:** quem tem conectores no plano faz uma leitura simples de agenda ou arquivo; os demais observam e discutem "o que eu deixaria a IA acessar".
- **Liga com:** MCP Atlas (até o uso de MCP tem prova própria) e com a conversa sobre permissões.

## Sugestão de escolha

Para o público e o tempo disponíveis:

- **Demonstrações na teoria:** B1 (conselho) no bloco 5 e B2 (PubMed) no bloco 4.
- **Atividades na prática:** B6 (uma IA revisa a outra) acoplada à A6; B3 (founder skill colada no chat) como alternativa à A5 para quem tem projeto.
- **Vitrine em um slide:** B4, B5, B7, B8, B9 e B10, com uma frase e um link cada.

## Pendências

- Ler os `SKILL.md` de B1, B3 e B5 antes de traduzir ou adaptar trechos.
- Testar B2, B4, B5 e B7 na conta do João.
- Confirmar a fonte oficial do Playwright MCP.
- Preparar a versão curta em português de uma skill do B3 para colar no chat.
