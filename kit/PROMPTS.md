# PROMPTS — prática "do zero ao ar"

Gerado por `apresentacao/src/pratica.py`. Não edite à mão: mude lá e rode `python3 apresentacao/build.py`.

Na aula, a dupla vê primeiro a **necessidade** e escreve o próprio prompt. Só depois o cartão vira e mostra o nosso.
Estes prompts foram destilados do sistema-gabarito e do `REGRAS.md`. **Ainda não foram testados em cada IA com conta gratuita**: esse teste é o próximo passo.

## Anatomia usada nas marcações

| Parte | Para que serve |
|---|---|
| papel e contexto | Quem a IA deve ser e em que situação estamos |
| tarefa | O que precisa ser feito, com verbo no imperativo |
| restrições | O que não pode, limites de tamanho, regras a seguir |
| formato de saída | Como a resposta deve vir organizada |
| exemplos | Um caso que serve de modelo |
| critério de pronto | Como saber que terminou; quando perguntar |

## Passo 1 · Regras (8 min)

**Necessidade:** A IA precisa conhecer as regras do projeto e provar que entendeu.

**Técnica em foco:** Papel e contexto  
**Modelo e esforço sugeridos:** Rápido  
**Onde:** Projeto, Gem, GPT ou instruções personalizadas; ou cole no chat

**Está pronto quando:**

- [ ] Ela resumiu o projeto com as próprias palavras
- [ ] Citou as restrições (sem bibliotecas, só dados fictícios)
- [ ] Fez perguntas ou disse que não tem dúvidas

**Nosso prompt (para copiar):**

```
Você vai ser o engenheiro de software da nossa dupla. Somos iniciantes: não programamos e só temos navegador e Bloco de Notas.
Leia as regras do projeto abaixo e me diga, com as suas palavras: o que vamos construir, quais são as restrições mais importantes e como você vai me responder.
Responda em até 8 linhas.
Não escreva código ainda.
Termine com as dúvidas que você tem antes de começar (no máximo 3).

<regras>
[cole aqui o conteúdo do REGRAS.md]
</regras>
```

<details><summary>O mesmo prompt, com as partes marcadas</summary>

```
[papel e contexto] Você vai ser o engenheiro de software da nossa dupla. Somos iniciantes: não programamos e só temos navegador e Bloco de Notas.
[tarefa] Leia as regras do projeto abaixo e me diga, com as suas palavras: o que vamos construir, quais são as restrições mais importantes e como você vai me responder.
[formato de saída] Responda em até 8 linhas.
[restrições] Não escreva código ainda.
[critério de pronto] Termine com as dúvidas que você tem antes de começar (no máximo 3).

<regras>
[cole aqui o conteúdo do REGRAS.md]
</regras>
```

</details>

## Passo 2 · Planejar (10 min)

**Necessidade:** Um plano que caiba numa tela: requisitos, tela, arquivos e testes. Sem código.

**Técnica em foco:** Formato de saída + perguntar antes  
**Modelo e esforço sugeridos:** Forte, com raciocínio  
**Onde:** Mesma conversa

**Está pronto quando:**

- [ ] Requisitos numerados
- [ ] Descrição da tela
- [ ] Tabela de arquivos igual à das regras
- [ ] Plano de testes
- [ ] A IA perguntou o que dependia de você

**Nosso prompt (para copiar):**

```
Planeje a Agenda da Clínica antes de programar.
Entregue, nesta ordem e sem código:
1. Requisitos: lista numerada, uma linha cada.
2. Tela: tópicos descrevendo o que aparece, de cima para baixo.
3. Arquivos: tabela com caminho e responsabilidade de cada um.
4. Plano de testes: tabela com o que conferir e o resultado esperado.
Siga a estrutura de pastas das regras. No máximo 40 linhas no total.
Depois, critique o próprio plano em três papéis, uma frase cada: a recepcionista que vai usar, o engenheiro que vai manter, o responsável pela privacidade.
Se alguma decisão depender de mim, pergunte antes de fechar o plano.
```

<details><summary>O mesmo prompt, com as partes marcadas</summary>

```
[tarefa] Planeje a Agenda da Clínica antes de programar.
[formato de saída] Entregue, nesta ordem e sem código:
1. Requisitos: lista numerada, uma linha cada.
2. Tela: tópicos descrevendo o que aparece, de cima para baixo.
3. Arquivos: tabela com caminho e responsabilidade de cada um.
4. Plano de testes: tabela com o que conferir e o resultado esperado.
[restrições] Siga a estrutura de pastas das regras. No máximo 40 linhas no total.
[papel e contexto] Depois, critique o próprio plano em três papéis, uma frase cada: a recepcionista que vai usar, o engenheiro que vai manter, o responsável pela privacidade.
[critério de pronto] Se alguma decisão depender de mim, pergunte antes de fechar o plano.
```

</details>

## Passo 3 · Construir (20 min)

**Necessidade:** Os cinco arquivos do sistema, um por vez, salvos na pasta certa. A agenda abre no navegador.

**Técnica em foco:** Delimitadores + dividir em etapas  
**Modelo e esforço sugeridos:** Equilibrado  
**Onde:** Mesma conversa

**Está pronto quando:**

- [ ] Pasta agenda-clinica criada com css, js, testes e docs
- [ ] Cada arquivo salvo com o nome e a extensão certos
- [ ] index.html abre e agenda uma consulta
- [ ] Conflito de horário é barrado

**Nosso prompt (para copiar):**

```
Agora construa o sistema, um arquivo por resposta, nesta ordem:
js/regras.js → js/dados.js → index.html → css/estilo.css → js/app.js
Em cada resposta: uma linha "Arquivo: caminho", depois o arquivo completo num único bloco de código, depois até 3 linhas dizendo o que ele faz.
Siga as regras do projeto: JavaScript puro, sem import/export, e todo texto digitado entra na página por textContent.
Pare ao fim de cada arquivo e espere eu escrever "próximo".
Comece por js/regras.js.
```

<details><summary>O mesmo prompt, com as partes marcadas</summary>

```
[tarefa] Agora construa o sistema, um arquivo por resposta, nesta ordem:
js/regras.js → js/dados.js → index.html → css/estilo.css → js/app.js
[formato de saída] Em cada resposta: uma linha "Arquivo: caminho", depois o arquivo completo num único bloco de código, depois até 3 linhas dizendo o que ele faz.
[restrições] Siga as regras do projeto: JavaScript puro, sem import/export, e todo texto digitado entra na página por textContent.
[critério de pronto] Pare ao fim de cada arquivo e espere eu escrever "próximo".
Comece por js/regras.js.
```

</details>

## Passo 4 · Testar (12 min)

**Necessidade:** Uma página de testes que abre no navegador e mostra o placar. Tudo verde.

**Técnica em foco:** Exemplos (um caso como modelo)  
**Modelo e esforço sugeridos:** Rápido  
**Onde:** Mesma conversa

**Está pronto quando:**

- [ ] testes/testes.html mostra "N de M testes passaram"
- [ ] Há testes de validação, conflito, lista e armazenamento
- [ ] Falhas foram devolvidas à IA e corrigidas
- [ ] Você sabe dizer o que um dos testes confere

**Nosso prompt (para copiar):**

```
Crie testes/testes.js e testes/testes.html para conferir as regras da agenda.
Use este caso como modelo de formato (adapte os nomes às suas funções):
confere('mesmo profissional, horário sobreposto', temConflito(agenda, nova), true);
Cubra o que a seção 8 das regras pede. Os testes de armazenamento usam um armazenamento de mentira, sem tocar na agenda real.
A página mostra um placar ("N de M testes passaram", verde ou vermelho) e uma tabela: resultado, grupo, o que foi conferido, detalhe da falha.
Se um teste falhar, diga primeiro se o erro está no código ou no próprio teste. Só depois corrija.
```

<details><summary>O mesmo prompt, com as partes marcadas</summary>

```
[tarefa] Crie testes/testes.js e testes/testes.html para conferir as regras da agenda.
[exemplos] Use este caso como modelo de formato (adapte os nomes às suas funções):
confere('mesmo profissional, horário sobreposto', temConflito(agenda, nova), true);
[restrições] Cubra o que a seção 8 das regras pede. Os testes de armazenamento usam um armazenamento de mentira, sem tocar na agenda real.
[formato de saída] A página mostra um placar ("N de M testes passaram", verde ou vermelho) e uma tabela: resultado, grupo, o que foi conferido, detalhe da falha.
[critério de pronto] Se um teste falhar, diga primeiro se o erro está no código ou no próprio teste. Só depois corrija.
```

</details>

## Passo 5 · Celular (8 min)

**Necessidade:** A agenda funciona numa tela de celular, sem rolagem para os lados.

**Técnica em foco:** Critério de pronto  
**Modelo e esforço sugeridos:** Rápido  
**Onde:** Mesma conversa

**Está pronto quando:**

- [ ] Modo dispositivo do Chrome em 390 px
- [ ] Sem rolagem horizontal
- [ ] Campos e botões fáceis de tocar
- [ ] Formulário em uma coluna

**Nosso prompt (para copiar):**

```
Abri a agenda no modo dispositivo do Chrome, com 390 px de largura.
O que vi de errado: [descreva o que quebrou, ou cole uma captura de tela].
Revise css/estilo.css para o celular.
Está pronto quando: não há rolagem horizontal; campos e botões têm pelo menos 44 px de altura; o formulário fica em uma coluna; a lista continua legível; o foco do teclado é visível.
Devolva o arquivo inteiro e diga em uma linha o que mudou.
```

<details><summary>O mesmo prompt, com as partes marcadas</summary>

```
[papel e contexto] Abri a agenda no modo dispositivo do Chrome, com 390 px de largura.
[exemplos] O que vi de errado: [descreva o que quebrou, ou cole uma captura de tela].
[tarefa] Revise css/estilo.css para o celular.
[critério de pronto] Está pronto quando: não há rolagem horizontal; campos e botões têm pelo menos 44 px de altura; o formulário fica em uma coluna; a lista continua legível; o foco do teclado é visível.
[formato de saída] Devolva o arquivo inteiro e diga em uma linha o que mudou.
```

</details>

## Passo 6 · Segunda opinião (10 min)

**Necessidade:** Outra IA (ou outro modelo) revisa o sistema e escreve o relatório.

**Técnica em foco:** Papel crítico, sem conduzir a resposta  
**Modelo e esforço sugeridos:** Outro modelo, com raciocínio  
**Onde:** Outra IA ou chat novo

**Está pronto quando:**

- [ ] Revisão feita por uma IA diferente da que construiu
- [ ] Achados com arquivo e trecho
- [ ] docs/RELATORIO.md salvo
- [ ] Você decidiu o que corrigir e o que aceitar

**Nosso prompt (para copiar):**

```
Você é um revisor independente. Não foi você que escreveu este sistema e não precisa ser gentil com ele.
Revise os arquivos abaixo em três frentes: segurança e privacidade, erros de lógica e complexidade desnecessária.
Aponte só problemas reais, com o arquivo e o trecho. Se não achar nada numa frente, escreva "nada encontrado". Não reescreva o sistema.
Entregue em Markdown, pronto para salvar como docs/RELATORIO.md: o que foi revisado; achados em tabela (gravidade, arquivo, problema, correção sugerida); o que ficou de fora da revisão.

<arquivos>
[cole aqui regras.js, dados.js, app.js e index.html]
</arquivos>
```

<details><summary>O mesmo prompt, com as partes marcadas</summary>

```
[papel e contexto] Você é um revisor independente. Não foi você que escreveu este sistema e não precisa ser gentil com ele.
[tarefa] Revise os arquivos abaixo em três frentes: segurança e privacidade, erros de lógica e complexidade desnecessária.
[restrições] Aponte só problemas reais, com o arquivo e o trecho. Se não achar nada numa frente, escreva "nada encontrado". Não reescreva o sistema.
[formato de saída] Entregue em Markdown, pronto para salvar como docs/RELATORIO.md: o que foi revisado; achados em tabela (gravidade, arquivo, problema, correção sugerida); o que ficou de fora da revisão.

<arquivos>
[cole aqui regras.js, dados.js, app.js e index.html]
</arquivos>
```

</details>

## Passo 7 · O caminho de volta (8 min)

**Necessidade:** O prompt único que recriaria este sistema do zero, numa conversa nova.

**Técnica em foco:** Prompt reverso  
**Modelo e esforço sugeridos:** Forte  
**Onde:** A conversa em que você construiu

**Está pronto quando:**

- [ ] Um prompt com as seis partes da anatomia
- [ ] Inclui as decisões e os erros corrigidos no caminho
- [ ] Você comparou com o prompt-mestre do cartão

**Nosso prompt (para copiar):**

```
Escreva o prompt único que faria uma IA recriar este sistema do zero, numa conversa nova, sem eu precisar corrigir nada.
Use o que aprendemos nesta conversa: inclua as decisões que tomamos e os erros que tivemos de corrigir, para que não se repitam.
Organize em seções: papel e contexto, tarefa, restrições, formato de saída, exemplos, critério de pronto.
No máximo 60 linhas. Não inclua o código.
```

<details><summary>O mesmo prompt, com as partes marcadas</summary>

```
[tarefa] Escreva o prompt único que faria uma IA recriar este sistema do zero, numa conversa nova, sem eu precisar corrigir nada.
[papel e contexto] Use o que aprendemos nesta conversa: inclua as decisões que tomamos e os erros que tivemos de corrigir, para que não se repitam.
[formato de saída] Organize em seções: papel e contexto, tarefa, restrições, formato de saída, exemplos, critério de pronto.
[restrições] No máximo 60 linhas. Não inclua o código.
```

</details>

## Passo 8 · Publicar (opcional) (10 min)

**Necessidade:** Um endereço na internet para abrir a agenda no celular e mostrar em casa.

**Técnica em foco:** Passo a passo, um de cada vez  
**Modelo e esforço sugeridos:** Rápido  
**Onde:** Qualquer IA

**Está pronto quando:**

- [ ] Repositório público criado
- [ ] Arquivos enviados com as pastas
- [ ] GitHub Pages ligado
- [ ] O endereço abre no celular

**Nosso prompt (para copiar):**

```
Tenho a pasta agenda-clinica pronta no meu computador e uma conta no GitHub. Nunca publiquei um site.
Guie-me para publicar pelo GitHub Pages, usando só o site do GitHub, sem instalar nada.
Um passo por mensagem: diga onde clicar e o que devo ver na tela. Espere eu responder "feito" antes do próximo.
Lembre-me de conferir que não há dado real nem chave no que vou publicar.
Termine quando o endereço do site estiver abrindo no meu celular.
```

<details><summary>O mesmo prompt, com as partes marcadas</summary>

```
[papel e contexto] Tenho a pasta agenda-clinica pronta no meu computador e uma conta no GitHub. Nunca publiquei um site.
[tarefa] Guie-me para publicar pelo GitHub Pages, usando só o site do GitHub, sem instalar nada.
[formato de saída] Um passo por mensagem: diga onde clicar e o que devo ver na tela. Espere eu responder "feito" antes do próximo.
[restrições] Lembre-me de conferir que não há dado real nem chave no que vou publicar.
[critério de pronto] Termine quando o endereço do site estiver abrindo no meu celular.
```

</details>

## Prompt-mestre (resultado do passo 7)

O conjunto destilado num pedido só. Serve para comparar com o que a IA de cada dupla escrever.

```
Você é engenheiro de software e vai construir, para uma dupla de iniciantes que só tem navegador e Bloco de Notas, a agenda de uma clínica fictícia.

Construa uma página web que roda abrindo o index.html, sem servidor: cadastrar consulta (paciente, profissional, data, horário, duração de 30 ou 60 min, observação), listar por data e hora, buscar e filtrar por dia e situação, mudar a situação (agendada, realizada, cancelada), excluir com confirmação, impedir conflito de horário do mesmo profissional e manter os dados no navegador.

HTML, CSS e JavaScript puro, sem bibliotecas e sem links externos. Sem import/export (precisa funcionar em file://). Todo texto digitado entra por textContent. Só dados fictícios, com aviso na tela. Atendimento das 08:00 às 18:00. Consulta cancelada não ocupa horário. Primeiro o celular: sem rolagem horizontal em 390 px.
Pastas: index.html, css/estilo.css, js/regras.js (funções puras), js/dados.js (localStorage), js/app.js, testes/testes.html, testes/testes.js.

Um arquivo por resposta: linha "Arquivo: caminho", o arquivo completo num bloco de código e até 3 linhas de explicação. Espere eu escrever "próximo".

Formato dos testes: confere('horário que encosta no fim não conflita', temConflito(agenda, nova), false);
Cuidado visto na prática: um teste de busca por "ana" falhava porque o nome da profissional também contém "Ana". Diante de uma falha, diga se o erro está no código ou no teste.

Está pronto quando: o index.html abre sem erro no console; todos os testes passam; a página de testes mostra o placar e a tabela; funciona em 390 px; e você me entregou um RELATORIO.md com o que foi testado e o que ficou de fora.
Antes de começar, faça até 3 perguntas se algo não estiver claro.
```
