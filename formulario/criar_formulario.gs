/**
 * Cria o formulário "Mostre o seu sistema + avaliação do curso" na sua conta do Google.
 *
 * Como usar:
 *   1. Abra https://script.google.com e crie um projeto novo.
 *   2. Apague o que estiver no editor, cole este arquivo inteiro e salve.
 *   3. Escolha a função criarFormulario e clique em Executar. Autorize quando o Google pedir.
 *   4. Abra "Registros de execução": lá estarão o link para responder, o link para editar
 *      e o link da planilha de respostas (é ela que vai para o telão).
 *
 * Este script ainda não foi executado por nós: rode uma vez, abra o formulário e confira.
 * Dados pessoais: o formulário não pede e-mail nem nome completo. Não ligue a coleta de e-mails.
 */
function criarFormulario() {
  var form = FormApp.create('IA Generativa na Prática — seu sistema e sua opinião');
  form.setDescription(
    'Semana de Tecnologia e IA em Saúde · FMABC · dezembro de 2026.\n' +
    'Leva dois minutos. Não pedimos e-mail nem nome completo. ' +
    'Não escreva dados reais de pacientes em nenhum campo.');
  form.setCollectEmail(false);
  form.setProgressBar(true);

  // ---------- Parte 1: o sistema ----------
  form.addSectionHeaderItem()
      .setTitle('1. O sistema da sua dupla');

  form.addTextItem()
      .setTitle('Nome da dupla (um apelido serve)')
      .setRequired(true);

  form.addMultipleChoiceItem()
      .setTitle('Em que dia vocês fizeram o curso?')
      .setChoiceValues(['03/12', '04/12'])
      .setRequired(true);

  form.addCheckboxItem()
      .setTitle('Qual IA vocês usaram? (marque todas)')
      .setChoiceValues(['ChatGPT', 'Gemini', 'Claude', 'Qwen', 'DeepSeek'])
      .showOtherOption(true)
      .setRequired(true);

  form.addMultipleChoiceItem()
      .setTitle('Até que passo vocês chegaram?')
      .setChoiceValues([
        '1 · Regras', '2 · Planejar', '3 · Construir', '4 · Testar', '5 · Celular',
        '6 · Segunda opinião', '7 · O caminho de volta', '8 · Publicar'])
      .setRequired(true);

  form.addTextItem()
      .setTitle('Link do sistema publicado (se publicaram)')
      .setHelpText('Exemplo: https://seunome.github.io/agenda-clinica/')
      .setValidation(FormApp.createTextValidation()
          .setHelpText('Cole um endereço completo, começando com https://')
          .requireTextIsUrl()
          .build());

  form.addMultipleChoiceItem()
      .setTitle('Podemos abrir o link de vocês no telão?')
      .setChoiceValues(['Sim', 'Prefiro que não']);

  // ---------- Parte 2: avaliação ----------
  form.addPageBreakItem()
      .setTitle('2. Sua opinião sobre o curso');

  var escalas = [
    ['A parte teórica foi clara?', 'Nada clara', 'Muito clara'],
    ['O ritmo foi adequado?', 'Lento ou corrido demais', 'Na medida'],
    ['A prática ajudou a entender a teoria?', 'Não ajudou', 'Ajudou muito'],
    ['Você se sente mais capaz de usar IA no seu dia a dia?', 'Igual a antes', 'Muito mais']
  ];
  escalas.forEach(function (e) {
    form.addScaleItem().setTitle(e[0]).setBounds(1, 5).setLabels(e[1], e[2]).setRequired(true);
  });

  form.addMultipleChoiceItem()
      .setTitle('Antes de hoje, com que frequência você usava IA?')
      .setChoiceValues(['Nunca tinha usado', 'Algumas vezes', 'Toda semana', 'Todo dia']);

  form.addCheckboxItem()
      .setTitle('O que foi mais útil? (marque até três)')
      .setChoiceValues([
        'Como a IA gera texto (tokens, contexto)', 'Quando confiar (alucinação e bajulação)',
        'Como escolher a IA e o modelo', 'Engenharia de prompt', 'O que é um agente',
        'Skills, API e MCP', 'Construir o sistema em dupla', 'As demonstrações ao vivo']);

  form.addParagraphTextItem().setTitle('O que você mudaria no curso?');
  form.addParagraphTextItem().setTitle('O que você vai fazer diferente a partir de amanhã?');

  form.addMultipleChoiceItem()
      .setTitle('Você recomendaria este curso a um colega?')
      .setChoiceValues(['Sim', 'Talvez', 'Não']);

  form.setConfirmationMessage('Obrigado! Se publicou o sistema, mostre o link para alguém hoje.');

  // planilha de respostas (é a "galeria" que vai para o telão)
  var planilha = SpreadsheetApp.create('Respostas — IA Generativa na Prática');
  form.setDestination(FormApp.DestinationType.SPREADSHEET, planilha.getId());

  Logger.log('Responder: ' + form.getPublishedUrl());
  Logger.log('Editar:    ' + form.getEditUrl());
  Logger.log('Planilha:  ' + planilha.getUrl());
}
