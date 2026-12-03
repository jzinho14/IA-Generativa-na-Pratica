/* Liga a tela às regras (regras.js) e ao armazenamento (dados.js).
   Todo texto digitado entra na página por textContent, nunca por innerHTML,
   para que nada digitado seja executado como código. */
(function () {
  'use strict';

  var $ = function (id) { return document.getElementById(id); };
  var lista = Dados.carregar();
  var aConfirmar = null;   // id da consulta aguardando confirmação de exclusão

  var EXEMPLOS = [
    { paciente: 'Maria Exemplo',  profissional: Regras.PROFISSIONAIS[0], hora: '09:00', duracao: 30, observacao: 'Retorno' },
    { paciente: 'João Fictício',  profissional: Regras.PROFISSIONAIS[1], hora: '10:00', duracao: 60, observacao: 'Primeira consulta' },
    { paciente: 'Ana Teste',      profissional: Regras.PROFISSIONAIS[2], hora: '14:30', duracao: 30, observacao: 'Vacina' }
  ];

  function hoje() {
    var d = new Date();
    var mes = String(d.getMonth() + 1).padStart(2, '0');
    var dia = String(d.getDate()).padStart(2, '0');
    return d.getFullYear() + '-' + mes + '-' + dia;
  }

  function avisar(texto, tipo) {
    var caixa = $('aviso');
    caixa.textContent = texto;
    caixa.className = 'aviso ' + (tipo || 'info');
  }

  function criar(tag, classe, texto) {
    var e = document.createElement(tag);
    if (classe) e.className = classe;
    if (texto !== undefined) e.textContent = texto;
    return e;
  }

  function preencherProfissionais() {
    Regras.PROFISSIONAIS.forEach(function (nome) {
      var op = criar('option', '', nome);
      op.value = nome;
      $('profissional').appendChild(op);
    });
  }

  function desenhar() {
    var filtro = { termo: $('busca').value, data: $('filtroData').value, status: $('filtroStatus').value };
    var visiveis = Regras.ordenar(Regras.filtrar(lista, filtro));
    var ul = $('lista');
    ul.textContent = '';

    visiveis.forEach(function (c) {
      var li = criar('li', 'consulta ' + c.status);
      var quando = criar('div', 'quando');
      quando.appendChild(criar('strong', '', c.hora));
      quando.appendChild(criar('span', '', Regras.formatarData(c.data)));
      li.appendChild(quando);

      var quem = criar('div', 'quem');
      quem.appendChild(criar('strong', '', c.paciente));
      quem.appendChild(criar('span', '', c.profissional + ' · ' + c.duracao + ' min'));
      if (c.observacao) quem.appendChild(criar('em', '', c.observacao));
      li.appendChild(quem);

      var acoes = criar('div', 'acoes');
      var sel = criar('select');
      sel.setAttribute('aria-label', 'Situação da consulta de ' + c.paciente);
      Regras.STATUS.forEach(function (s) {
        var op = criar('option', '', s);
        op.value = s;
        if (s === c.status) op.selected = true;
        sel.appendChild(op);
      });
      sel.addEventListener('change', function () { mudarStatus(c.id, sel.value); });
      acoes.appendChild(sel);

      var botao = criar('button', 'excluir', aConfirmar === c.id ? 'Confirmar exclusão' : 'Excluir');
      botao.type = 'button';
      botao.addEventListener('click', function () { excluir(c.id); });
      acoes.appendChild(botao);
      li.appendChild(acoes);
      ul.appendChild(li);
    });

    $('vazio').hidden = visiveis.length > 0;
    var r = Regras.resumo(lista);
    $('contagem').textContent = r.total + ' no total · ' + r.agendada + ' agendadas · ' +
      r.realizada + ' realizadas · ' + r.cancelada + ' canceladas';
  }

  function guardar() {
    if (!Dados.salvar(lista)) {
      avisar('Não foi possível gravar no navegador. Os dados ficam só até fechar a página.', 'erro');
    }
  }

  function adicionar(evento) {
    evento.preventDefault();
    var nova = Regras.novaConsulta({
      paciente: $('paciente').value, profissional: $('profissional').value,
      data: $('data').value, hora: $('hora').value,
      duracao: $('duracao').value, observacao: $('observacao').value
    }, Dados.proximoId(lista));

    var erros = Regras.validarConsulta(nova);
    if (erros.length) { avisar(erros.join(' '), 'erro'); return; }

    var conflito = Regras.temConflito(lista, nova);
    if (conflito) {
      avisar('Conflito de horário: ' + conflito.profissional + ' já atende ' +
        conflito.paciente + ' às ' + conflito.hora + '.', 'erro');
      return;
    }

    lista.push(nova);
    guardar();
    $('formulario').reset();
    $('data').value = nova.data;
    avisar('Consulta de ' + nova.paciente + ' agendada.', 'ok');
    desenhar();
    $('paciente').focus();
  }

  function mudarStatus(id, status) {
    var alvo = lista.filter(function (c) { return c.id === id; })[0];
    if (!alvo) return;
    var teste = Object.assign({}, alvo, { status: status });
    if (status !== 'cancelada' && Regras.temConflito(lista, teste)) {
      avisar('Não dá para reativar: o horário já foi ocupado.', 'erro');
      desenhar();
      return;
    }
    alvo.status = status;
    guardar();
    desenhar();
  }

  function excluir(id) {
    if (aConfirmar !== id) {          // primeiro clique: pede confirmação
      aConfirmar = id;
      desenhar();
      return;
    }
    lista = lista.filter(function (c) { return c.id !== id; });
    aConfirmar = null;
    guardar();
    avisar('Consulta excluída.', 'info');
    desenhar();
  }

  function carregarExemplos() {
    var dia = $('data').value || hoje();
    var incluidas = 0;
    EXEMPLOS.forEach(function (ex) {
      var c = Regras.novaConsulta(Object.assign({ data: dia }, ex), Dados.proximoId(lista));
      if (!Regras.validarConsulta(c).length && !Regras.temConflito(lista, c)) {
        lista.push(c);
        incluidas++;
      }
    });
    guardar();
    avisar(incluidas + ' consultas de exemplo incluídas em ' + Regras.formatarData(dia) + '.', 'info');
    desenhar();
  }

  function apagarTudo() {
    if ($('apagar').dataset.certeza !== 'sim') {
      $('apagar').dataset.certeza = 'sim';
      $('apagar').textContent = 'Clique de novo para apagar tudo';
      return;
    }
    lista = [];
    Dados.limpar();
    $('apagar').dataset.certeza = '';
    $('apagar').textContent = 'Apagar tudo';
    avisar('Agenda apagada.', 'info');
    desenhar();
  }

  document.addEventListener('DOMContentLoaded', function () {
    preencherProfissionais();
    $('data').value = hoje();
    $('formulario').addEventListener('submit', adicionar);
    ['busca', 'filtroData', 'filtroStatus'].forEach(function (id) {
      $(id).addEventListener('input', function () { aConfirmar = null; desenhar(); });
    });
    $('exemplos').addEventListener('click', carregarExemplos);
    $('apagar').addEventListener('click', apagarTudo);
    desenhar();
  });
})();
