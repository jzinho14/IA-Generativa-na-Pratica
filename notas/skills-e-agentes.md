# Skills e agentes para demonstrar — notas

Fontes: READMEs lidos em 02/12/2026. Ideia: na sala, cada item vira uma pequena atividade ou demonstração; depois escolhemos as melhores e o resto vira "vitrine" de um slide.

Aviso para todos: são projetos da comunidade (exceto o plugin de saúde da própria Anthropic). Mostrar como exemplos do que existe, não como recomendação. Vários rodam no Claude Code (terminal), que o público iniciante não terá aberto; então, para a sala, a versão demonstrável é quase sempre **colar o conteúdo do SKILL.md no início de uma conversa** e usar como "modo", que funciona em qualquer IA.

## Os que você indicou

| Item | Autor | O que é | Licença | Na sala |
|---|---|---|---|---|
| **LLM Council (skill)** | Ole Lehmann (aiwithremy) | Cinco conselheiros no próprio Claude, revisão cruzada e veredito | — | Já é a atividade A3; ótima para "segunda opinião" |
| **ponytail** | Dietrich Gebert | Plugin que obriga o agente de código a justificar cada linha antes de escrever; gera código mínimo. Mede, no próprio repositório, menos código, menos custo e menos tempo contra o mesmo agente sem a skill. MIT, roda em ~20 agentes | MIT | Demonstra "skill que muda o comportamento"; mais para quem programa |
| **claude-code-memory-setup** | Lucas Rosati | Guia que liga o Claude Code a um cofre Obsidian (memória entre sessões) e ao Graphify (mapa do código). O próprio README avisa que os ganhos de token divulgados são do autor e não reproduzíveis | — | Ilustra "memória persistente"; pesado para iniciante. Melhor como vitrine |
| **founder-skill** | Jake Schincariol | Onze skills que testam um negócio antes do lançamento: conselho, CFO, painel de 100 consumidores, preço, concorrentes. Rodam sem API e sem instalar nada | MIT | Boa para "conjunto de agentes com papéis"; dá uma atividade de empreendedorismo, fácil de adaptar para uma clínica/startup de saúde |
| **pentest-ai-agents** | 0xSteph | 50 subagentes de teste de invasão para o Claude Code, cada um especialista (recon, web, nuvem, etc.). Tem trava de escopo: os agentes que executam exigem alvo autorizado declarado e cada comando passa por aprovação | MIT | **Sensível.** Em sala, só como conceito: "um agente pode ter dezenas de especialistas e travas de segurança". Não executar nada; não é tema de saúde |

## Saúde (o que achei)

| Item | Autor | O que é | Na sala |
|---|---|---|---|
| **Claude for Healthcare** (plugin) | Anthropic | Plugin oficial com skills para extrair dados de nota clínica, códigos ICD-10-CM, protocolo de ensaio clínico e desenvolvimento FHIR, com conectores (MCP) para PubMed, ICD-10, registro de provedores, ensaios clínicos e base de cobertura do Medicare dos EUA. Anunciado como "HIPAA-ready" | Melhor âncora de saúde: mostra skill + MCP juntos num caso real. O conector do PubMed é um bom exemplo ao vivo de MCP |
| **clinical-skills** (aizech) | comunidade | Biblioteca de skills para imagem médica e fluxos clínicos | Vitrine |
| **PyHealth skill** | comunidade | Modelos de previsão clínica, dados MIMIC/OMOP, tradução entre ICD/RxNorm | Vitrine; técnico |
| **HealthSim** | comunidade | Gera dados de saúde sintéticos (pacientes, sinistros, receitas) em FHIR/HL7 | Útil para as atividades: dados fictícios sem tocar em paciente real |

Cuidado ao citar o Claude for Healthcare: os conectores (Medicare, ICD-10, registro de provedores) são **dos EUA**. Para a sala, o valor é o conceito; no Brasil valem as regras da LGPD e dos conselhos.

## Proposta de atividade por categoria (para depois escolhermos)

Você pediu para propor uma de cada e decidir depois quais ficam.

| Categoria | Atividade (em qualquer IA gratuita) | Vira demonstração sua? |
|---|---|---|
| Engenharia de software | A dupla pede um pequeno programa e depois cola o "modo ponytail" (poucas linhas, justifique cada uma) e pede de novo; compara os dois resultados | Sim: ponytail no Claude Code, lado a lado |
| MCP | Você liga o conector do PubMed ao vivo e pede uma mini-revisão de literatura de um tema de saúde, com links; a dupla faz o equivalente pedindo busca com fontes na IA dela | Sim: PubMed via MCP é o exemplo mais limpo |
| Revisão / contexto / confiança | A dupla roda o conselho de IAs (A3) sobre uma decisão | Já previsto |
| Memória | Você mostra memória e projetos numa IA; a dupla cria um "projeto" com instruções fixas de um caso de saúde | Sim, leve |
| Construção | A dupla pede um mini-app no navegador (A6) | Já previsto |
| Negócio / papéis | A dupla roda uma das founder-skills sobre uma ideia de startup de saúde | Opcional |
| Segurança | Só conceito, com pentest-ai-agents na tela: agentes especialistas + trava de escopo + aprovação de cada comando | Vitrine, não executar |

## A confirmar

- Qual "memory-setup" específico você usa no dia a dia (há vários homônimos; você indicou o do Lucas Rosati, que é o guia Obsidian + Graphify).
- Se o conector do PubMed estará disponível na sua conta no dia, para a demonstração de MCP.
