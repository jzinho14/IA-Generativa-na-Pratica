"""Passos da prática "do zero ao ar".

Fonte única: os cartões da apresentação e o arquivo kit/PROMPTS.md saem daqui.
Nos prompts, {N|texto} marca a parte da anatomia:
1 papel e contexto · 2 tarefa · 3 restrições · 4 formato de saída · 5 exemplos · 6 critério de pronto
"""
import re

PARTES = ['', 'papel e contexto', 'tarefa', 'restrições', 'formato de saída', 'exemplos', 'critério de pronto']

PASSOS = [
    dict(n=1, titulo='Regras', min=8,
         need='A IA precisa conhecer as regras do projeto e provar que entendeu.',
         pronto=['Ela resumiu o projeto com as próprias palavras', 'Citou as restrições (sem bibliotecas, só dados fictícios)', 'Fez perguntas ou disse que não tem dúvidas'],
         tecnica='Papel e contexto', modelo='Rápido', onde='Projeto, Gem, GPT ou instruções personalizadas; ou cole no chat',
         prompt='''{1|Você vai ser o engenheiro de software da nossa dupla. Somos iniciantes: não programamos e só temos navegador e Bloco de Notas.}
{2|Leia as regras do projeto abaixo e me diga, com as suas palavras: o que vamos construir, quais são as restrições mais importantes e como você vai me responder.}
{4|Responda em até 8 linhas.}
{3|Não escreva código ainda.}
{6|Termine com as dúvidas que você tem antes de começar (no máximo 3).}

<regras>
[cole aqui o conteúdo do REGRAS.md]
</regras>'''),
    dict(n=2, titulo='Planejar', min=10,
         need='Um plano que caiba numa tela: requisitos, tela, arquivos e testes. Sem código.',
         pronto=['Requisitos numerados', 'Descrição da tela', 'Tabela de arquivos igual à das regras', 'Plano de testes', 'A IA perguntou o que dependia de você'],
         tecnica='Formato de saída + perguntar antes', modelo='Forte, com raciocínio', onde='Mesma conversa',
         prompt='''{2|Planeje a Agenda da Clínica antes de programar.}
{4|Entregue, nesta ordem e sem código:
1. Requisitos: lista numerada, uma linha cada.
2. Tela: tópicos descrevendo o que aparece, de cima para baixo.
3. Arquivos: tabela com caminho e responsabilidade de cada um.
4. Plano de testes: tabela com o que conferir e o resultado esperado.}
{3|Siga a estrutura de pastas das regras. No máximo 40 linhas no total.}
{1|Depois, critique o próprio plano em três papéis, uma frase cada: a recepcionista que vai usar, o engenheiro que vai manter, o responsável pela privacidade.}
{6|Se alguma decisão depender de mim, pergunte antes de fechar o plano.}'''),
    dict(n=3, titulo='Construir', min=20,
         need='Os cinco arquivos do sistema, um por vez, salvos na pasta certa. A agenda abre no navegador.',
         pronto=['Pasta agenda-clinica criada com css, js, testes e docs', 'Cada arquivo salvo com o nome e a extensão certos', 'index.html abre e agenda uma consulta', 'Conflito de horário é barrado'],
         tecnica='Delimitadores + dividir em etapas', modelo='Equilibrado', onde='Mesma conversa',
         prompt='''{2|Agora construa o sistema, um arquivo por resposta, nesta ordem:
js/regras.js → js/dados.js → index.html → css/estilo.css → js/app.js}
{4|Em cada resposta: uma linha "Arquivo: caminho", depois o arquivo completo num único bloco de código, depois até 3 linhas dizendo o que ele faz.}
{3|Siga as regras do projeto: JavaScript puro, sem import/export, e todo texto digitado entra na página por textContent.}
{6|Pare ao fim de cada arquivo e espere eu escrever "próximo".}
Comece por js/regras.js.'''),
    dict(n=4, titulo='Testar', min=12,
         need='Uma página de testes que abre no navegador e mostra o placar. Tudo verde.',
         pronto=['testes/testes.html mostra "N de M testes passaram"', 'Há testes de validação, conflito, lista e armazenamento', 'Falhas foram devolvidas à IA e corrigidas', 'Você sabe dizer o que um dos testes confere'],
         tecnica='Exemplos (um caso como modelo)', modelo='Rápido', onde='Mesma conversa',
         prompt='''{2|Crie testes/testes.js e testes/testes.html para conferir as regras da agenda.}
{5|Use este caso como modelo de formato (adapte os nomes às suas funções):
confere('mesmo profissional, horário sobreposto', temConflito(agenda, nova), true);}
{3|Cubra o que a seção 8 das regras pede. Os testes de armazenamento usam um armazenamento de mentira, sem tocar na agenda real.}
{4|A página mostra um placar ("N de M testes passaram", verde ou vermelho) e uma tabela: resultado, grupo, o que foi conferido, detalhe da falha.}
{6|Se um teste falhar, diga primeiro se o erro está no código ou no próprio teste. Só depois corrija.}'''),
    dict(n=5, titulo='Celular', min=8,
         need='A agenda funciona numa tela de celular, sem rolagem para os lados.',
         pronto=['Modo dispositivo do Chrome em 390 px', 'Sem rolagem horizontal', 'Campos e botões fáceis de tocar', 'Formulário em uma coluna'],
         tecnica='Critério de pronto', modelo='Rápido', onde='Mesma conversa',
         prompt='''{1|Abri a agenda no modo dispositivo do Chrome, com 390 px de largura.}
{5|O que vi de errado: [descreva o que quebrou, ou cole uma captura de tela].}
{2|Revise css/estilo.css para o celular.}
{6|Está pronto quando: não há rolagem horizontal; campos e botões têm pelo menos 44 px de altura; o formulário fica em uma coluna; a lista continua legível; o foco do teclado é visível.}
{4|Devolva o arquivo inteiro e diga em uma linha o que mudou.}'''),
    dict(n=6, titulo='Segunda opinião', min=10,
         need='Outra IA (ou outro modelo) revisa o sistema e escreve o relatório.',
         pronto=['Revisão feita por uma IA diferente da que construiu', 'Achados com arquivo e trecho', 'docs/RELATORIO.md salvo', 'Você decidiu o que corrigir e o que aceitar'],
         tecnica='Papel crítico, sem conduzir a resposta', modelo='Outro modelo, com raciocínio', onde='Outra IA ou chat novo',
         prompt='''{1|Você é um revisor independente. Não foi você que escreveu este sistema e não precisa ser gentil com ele.}
{2|Revise os arquivos abaixo em três frentes: segurança e privacidade, erros de lógica e complexidade desnecessária.}
{3|Aponte só problemas reais, com o arquivo e o trecho. Se não achar nada numa frente, escreva "nada encontrado". Não reescreva o sistema.}
{4|Entregue em Markdown, pronto para salvar como docs/RELATORIO.md: o que foi revisado; achados em tabela (gravidade, arquivo, problema, correção sugerida); o que ficou de fora da revisão.}

<arquivos>
[cole aqui regras.js, dados.js, app.js e index.html]
</arquivos>'''),
    dict(n=7, titulo='O caminho de volta', min=8,
         need='O prompt único que recriaria este sistema do zero, numa conversa nova.',
         pronto=['Um prompt com as seis partes da anatomia', 'Inclui as decisões e os erros corrigidos no caminho', 'Você comparou com o prompt-mestre do cartão'],
         tecnica='Prompt reverso', modelo='Forte', onde='A conversa em que você construiu',
         prompt='''{2|Escreva o prompt único que faria uma IA recriar este sistema do zero, numa conversa nova, sem eu precisar corrigir nada.}
{1|Use o que aprendemos nesta conversa: inclua as decisões que tomamos e os erros que tivemos de corrigir, para que não se repitam.}
{4|Organize em seções: papel e contexto, tarefa, restrições, formato de saída, exemplos, critério de pronto.}
{3|No máximo 60 linhas. Não inclua o código.}'''),
    dict(n=8, titulo='Publicar (opcional)', min=10,
         need='Um endereço na internet para abrir a agenda no celular e mostrar em casa.',
         pronto=['Repositório público criado', 'Arquivos enviados com as pastas', 'GitHub Pages ligado', 'O endereço abre no celular'],
         tecnica='Passo a passo, um de cada vez', modelo='Rápido', onde='Qualquer IA',
         prompt='''{1|Tenho a pasta agenda-clinica pronta no meu computador e uma conta no GitHub. Nunca publiquei um site.}
{2|Guie-me para publicar pelo GitHub Pages, usando só o site do GitHub, sem instalar nada.}
{4|Um passo por mensagem: diga onde clicar e o que devo ver na tela. Espere eu responder "feito" antes do próximo.}
{3|Lembre-me de conferir que não há dado real nem chave no que vou publicar.}
{6|Termine quando o endereço do site estiver abrindo no meu celular.}'''),
]

MESTRE = '''{1|Você é engenheiro de software e vai construir, para uma dupla de iniciantes que só tem navegador e Bloco de Notas, a agenda de uma clínica fictícia.}

{2|Construa uma página web que roda abrindo o index.html, sem servidor: cadastrar consulta (paciente, profissional, data, horário, duração de 30 ou 60 min, observação), listar por data e hora, buscar e filtrar por dia e situação, mudar a situação (agendada, realizada, cancelada), excluir com confirmação, impedir conflito de horário do mesmo profissional e manter os dados no navegador.}

{3|HTML, CSS e JavaScript puro, sem bibliotecas e sem links externos. Sem import/export (precisa funcionar em file://). Todo texto digitado entra por textContent. Só dados fictícios, com aviso na tela. Atendimento das 08:00 às 18:00. Consulta cancelada não ocupa horário. Primeiro o celular: sem rolagem horizontal em 390 px.
Pastas: index.html, css/estilo.css, js/regras.js (funções puras), js/dados.js (localStorage), js/app.js, testes/testes.html, testes/testes.js.}

{4|Um arquivo por resposta: linha "Arquivo: caminho", o arquivo completo num bloco de código e até 3 linhas de explicação. Espere eu escrever "próximo".}

{5|Formato dos testes: confere('horário que encosta no fim não conflita', temConflito(agenda, nova), false);
Cuidado visto na prática: um teste de busca por "ana" falhava porque o nome da profissional também contém "Ana". Diante de uma falha, diga se o erro está no código ou no teste.}

{6|Está pronto quando: o index.html abre sem erro no console; todos os testes passam; a página de testes mostra o placar e a tabela; funciona em 390 px; e você me entregou um RELATORIO.md com o que foi testado e o que ficou de fora.
Antes de começar, faça até 3 perguntas se algo não estiver claro.}'''


def html(prompt):
    """Converte as marcas {N|texto} em trechos coloridos."""
    import html as h
    out, pos = [], 0
    for m in re.finditer(r'\{(\d)\|(.*?)\}(?=\n|$)', prompt, flags=re.S):
        out.append(h.escape(prompt[pos:m.start()]))
        out.append(f'<span class="pp{m.group(1)}">{h.escape(m.group(2))}</span>')
        pos = m.end()
    out.append(h.escape(prompt[pos:]))
    return ''.join(out)


def limpo(prompt):
    return re.sub(r'\{\d\|(.*?)\}(?=\n|$)', r'\1', prompt, flags=re.S)


def anotado(prompt):
    return re.sub(r'\{(\d)\|(.*?)\}(?=\n|$)', lambda m: f'[{PARTES[int(m.group(1))]}] {m.group(2)}', prompt, flags=re.S)


def markdown():
    L = ['# PROMPTS — prática "do zero ao ar"', '',
         'Gerado por `apresentacao/src/pratica.py`. Não edite à mão: mude lá e rode `python3 apresentacao/build.py`.', '',
         'Na aula, a dupla vê primeiro a **necessidade** e escreve o próprio prompt. Só depois o cartão vira e mostra o nosso.',
         'Estes prompts foram destilados do sistema-gabarito e do `REGRAS.md`. **Ainda não foram testados em cada IA com conta gratuita**: esse teste é o próximo passo.', '',
         '## Anatomia usada nas marcações', '',
         '| Parte | Para que serve |', '|---|---|',
         '| papel e contexto | Quem a IA deve ser e em que situação estamos |',
         '| tarefa | O que precisa ser feito, com verbo no imperativo |',
         '| restrições | O que não pode, limites de tamanho, regras a seguir |',
         '| formato de saída | Como a resposta deve vir organizada |',
         '| exemplos | Um caso que serve de modelo |',
         '| critério de pronto | Como saber que terminou; quando perguntar |', '']
    for p in PASSOS:
        L += [f'## Passo {p["n"]} · {p["titulo"]} ({p["min"]} min)', '',
              f'**Necessidade:** {p["need"]}', '',
              f'**Técnica em foco:** {p["tecnica"]}  ', f'**Modelo e esforço sugeridos:** {p["modelo"]}  ', f'**Onde:** {p["onde"]}', '',
              '**Está pronto quando:**', ''] + [f'- [ ] {x}' for x in p['pronto']] + ['',
              '**Nosso prompt (para copiar):**', '', '```', limpo(p['prompt']), '```', '',
              '<details><summary>O mesmo prompt, com as partes marcadas</summary>', '', '```', anotado(p['prompt']), '```', '', '</details>', '']
    L += ['## Prompt-mestre (resultado do passo 7)', '',
          'O conjunto destilado num pedido só. Serve para comparar com o que a IA de cada dupla escrever.', '',
          '```', limpo(MESTRE), '```', '']
    return '\n'.join(L)
