# Tokenizadores — notas

Fonte: [tiktokenizer.org](https://tiktokenizer.org/), lido em 02/12/2026.

## tiktokenizer.org

- Roda no navegador: o texto digitado não é enviado a nenhum provedor.
- Mostra contagem de tokens, caracteres e palavras, e quanto da janela de contexto o texto ocupa.
- Visualização colorida dos tokens, com opção de mostrar IDs e espaços em branco. Os IDs nem sempre estão disponíveis.
- Dois modos de entrada: texto puro e mensagens de chat.
- Calculadora de custo: tokens de entrada, de entrada em cache e de saída, requisições por dia e dias por mês.
- Modelos listados: OpenAI (famílias GPT-6 e GPT-5.x), Anthropic (Claude Fable, Opus, Sonnet, Haiku), Google (Gemini 3.x e 2.5 Flash) e DeepSeek (V4).
- **Limite importante:** só a contagem dos modelos GPT usa a codificação compatível real (o200k_base). Para Claude, Gemini e DeepSeek os números são **estimativas**.
- O site se declara independente: sem vínculo com os provedores nem com o projeto Tiktokenizer original. Não informa quem mantém.

## tiktokenizer.vercel.app

Pendente de leitura. É o que aparece no vídeo do Karpathy.

## O que mostrar ao vivo (2 a 3 minutos)

1. Uma frase curta em português: palavras comuns viram 1 token; palavras longas ou raras são quebradas.
2. Um nome de medicamento ou termo técnico de saúde: costuma virar vários pedaços.
3. Mostrar os IDs: para o modelo, o texto é uma fila de números.
4. Espaços e acentos contam.
5. Trocar para o modo chat: a conversa inteira, com as falas dos dois lados, é uma única fila de tokens. Essa fila é a janela de contexto.

Frases candidatas (testar antes):
- "O paciente relatou cefaleia há três dias."
- "Prescrito paracetamol 750 mg de 6 em 6 horas."
- "Otorrinolaringologista"

## Plano sem internet

Embutir um tokenizador na própria apresentação. A codificação o200k_base é aberta e há bibliotecas JavaScript que rodam offline.
**A confirmar antes de implementar:** qual biblioteca, tamanho do vocabulário embutido e licença.
