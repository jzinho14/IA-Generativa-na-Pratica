# LLM Council — notas

Fontes: READMEs de [karpathy/llm-council](https://github.com/karpathy/llm-council) e [aiwithremy/claude-skills-llm-council](https://github.com/aiwithremy/claude-skills-llm-council), lidos em 02/12/2026. O `SKILL.md` da skill ainda não foi lido.

## Origem da ideia

No vídeo "How I use LLMs" (V01), Karpathy conta que assina vários serviços, faz a mesma pergunta a todos e chama o conjunto de seu "LLM Council". O repositório transforma esse hábito em aplicativo.

## Os dois projetos lado a lado

| | App do Karpathy (R01) | Skill para Claude (R02) |
|---|---|---|
| O que é | App web local com cara de chat | Arquivo de instruções (`SKILL.md`) instalado no Claude |
| Quem opina | **Modelos diferentes** de empresas diferentes, via OpenRouter | **Cinco conselheiros dentro do próprio Claude**, cada um com um ângulo |
| Etapa 1 | Cada modelo responde sozinho | Cada conselheiro responde sozinho |
| Etapa 2 | Cada modelo recebe as respostas dos outros **sem saber de quem são** e as ordena por precisão e profundidade | Revisão entre pares |
| Etapa 3 | Um modelo "presidente" redige a resposta final | Um presidente sintetiza: onde concordam, onde divergem, o que fazer |
| Custo | Chave de API do OpenRouter com créditos pagos | O plano do Claude que a pessoa já tem |
| Instalação | Python (uv) + Node; dois terminais | Pedir ao Claude para instalar, ou baixar o arquivo |
| Como aciona | Digita a pergunta no app | Frases como "council this" ou "pressure-test this" |
| Manutenção | O autor avisa que foi um projeto de fim de semana, sem suporte | — |

## O que isso resolve, e o que não resolve

- O alvo declarado da skill é a **resposta única sem contraponto**: uma IA, uma opinião, nenhuma forma de saber se era boa. O README diz que, se a pessoa só quer validação, o conselho tende a dizer o que ela não quer ouvir. É um remédio para **concordância**, mais do que para alucinação.
- O anonimato da etapa 2 no app do Karpathy existe para o avaliador não favorecer ninguém.
- **Cuidado ao apresentar:** os READMEs não trazem medição de redução de alucinação. Vários modelos podem errar juntos. Tratar como "segunda opinião estruturada", e não como garantia.
- A skill usa um modelo só com cinco papéis; o app usa modelos realmente diferentes. Diversidade de papéis não é o mesmo que diversidade de modelos. Vale dizer isso em sala.
- A própria skill delimita o uso: decisões com incerteza real e custo alto de errar. Pergunta com resposta única ou tarefa de criação não precisam de conselho.

## Por que é uma boa ponte para "agentes"

Um conselho tem tudo o que define um sistema agêntico simples: papéis, etapas, um orquestrador e um critério de parada. E a skill mostra o que é uma **skill**: um conjunto pequeno de instruções que ensina a IA a executar um procedimento sempre do mesmo jeito.

## Versão manual para a sala (qualquer IA gratuita)

1. A dupla escolhe uma decisão com incerteza (caso fictício de saúde).
2. Faz a mesma pergunta em 2 ou 3 IAs diferentes, **sem revelar a própria opinião**.
3. Cola as respostas em uma delas, rotuladas como A, B e C, sem dizer de quem são, e pede: "ordene por precisão e aponte erros de cada uma".
4. Pede a síntese: onde concordam, onde divergem, o que precisa ser conferido em fonte.
5. Variação com uma IA só: pedir cinco conselheiros com ângulos diferentes na mesma conversa.

Comparar com a resposta da pergunta feita "puxando" para um lado ("eu acho que X, concorda?") deixa a bajulação visível.
