/* Regras da agenda.
   Funções puras: não mexem na tela nem no armazenamento.
   Por isso dá para testar cada uma sozinha (veja testes/testes.html). */
(function (global) {
  'use strict';

  var PROFISSIONAIS = [
    'Dra. Ana (clínica geral)',
    'Dr. Bruno (pediatria)',
    'Enf. Carla (vacinação)'
  ];
  var STATUS = ['agendada', 'realizada', 'cancelada'];
  var DURACOES = [30, 60];
  var ABRE = 8 * 60;    // 08:00, em minutos
  var FECHA = 18 * 60;  // 18:00

  /* Tira espaços sobrando e corta textos longos demais. */
  function limparTexto(texto, limite) {
    var limpo = String(texto == null ? '' : texto).replace(/\s+/g, ' ').trim();
    return limpo.slice(0, limite || 80);
  }

  /* '09:30' -> 570. Devolve NaN se a hora for inválida. */
  function minutos(hora) {
    var m = /^(\d{2}):(\d{2})$/.exec(String(hora));
    if (!m) return NaN;
    var h = Number(m[1]), min = Number(m[2]);
    if (h > 23 || min > 59) return NaN;
    return h * 60 + min;
  }

  /* Aceita só datas reais no formato AAAA-MM-DD. */
  function dataValida(data) {
    var m = /^(\d{4})-(\d{2})-(\d{2})$/.exec(String(data));
    if (!m) return false;
    var d = new Date(Date.UTC(Number(m[1]), Number(m[2]) - 1, Number(m[3])));
    return d.getUTCFullYear() === Number(m[1]) &&
           d.getUTCMonth() === Number(m[2]) - 1 &&
           d.getUTCDate() === Number(m[3]);
  }

  /* '2026-12-03' -> '03/12/2026' */
  function formatarData(data) {
    if (!dataValida(data)) return '';
    var p = data.split('-');
    return p[2] + '/' + p[1] + '/' + p[0];
  }

  /* Monta uma consulta com os campos já limpos. */
  function novaConsulta(dados, id) {
    return {
      id: id,
      paciente: limparTexto(dados.paciente, 60),
      profissional: String(dados.profissional || ''),
      data: String(dados.data || ''),
      hora: String(dados.hora || ''),
      duracao: Number(dados.duracao),
      observacao: limparTexto(dados.observacao, 120),
      status: dados.status || 'agendada'
    };
  }

  /* Devolve a lista de problemas. Lista vazia = consulta válida. */
  function validarConsulta(c) {
    var erros = [];
    if (limparTexto(c.paciente).length < 3) {
      erros.push('Informe o nome do paciente (mínimo de 3 letras).');
    }
    if (PROFISSIONAIS.indexOf(c.profissional) === -1) {
      erros.push('Escolha um profissional da lista.');
    }
    if (!dataValida(c.data)) {
      erros.push('Informe uma data válida.');
    }
    var inicio = minutos(c.hora);
    if (isNaN(inicio)) {
      erros.push('Informe um horário válido.');
    }
    if (DURACOES.indexOf(Number(c.duracao)) === -1) {
      erros.push('A duração deve ser de 30 ou 60 minutos.');
    }
    if (!isNaN(inicio) && DURACOES.indexOf(Number(c.duracao)) !== -1) {
      if (inicio < ABRE || inicio + Number(c.duracao) > FECHA) {
        erros.push('A clínica atende das 08:00 às 18:00.');
      }
    }
    if (STATUS.indexOf(c.status) === -1) {
      erros.push('Situação desconhecida.');
    }
    return erros;
  }

  /* Procura outra consulta do mesmo profissional, no mesmo dia,
     com horário sobreposto. Canceladas não ocupam horário.
     Devolve a consulta em conflito ou null. */
  function temConflito(lista, nova) {
    var ini = minutos(nova.hora), fim = ini + Number(nova.duracao);
    for (var i = 0; i < lista.length; i++) {
      var c = lista[i];
      if (c.id === nova.id) continue;
      if (c.status === 'cancelada') continue;
      if (c.profissional !== nova.profissional || c.data !== nova.data) continue;
      var cIni = minutos(c.hora), cFim = cIni + Number(c.duracao);
      if (ini < cFim && cIni < fim) return c;
    }
    return null;
  }

  /* Cópia ordenada por data e hora (não altera a lista original). */
  function ordenar(lista) {
    return lista.slice().sort(function (a, b) {
      return (a.data + a.hora).localeCompare(b.data + b.hora);
    });
  }

  /* filtro: { termo, data, status } — todos opcionais. */
  function filtrar(lista, filtro) {
    filtro = filtro || {};
    var termo = limparTexto(filtro.termo).toLowerCase();
    return lista.filter(function (c) {
      if (filtro.data && c.data !== filtro.data) return false;
      if (filtro.status && c.status !== filtro.status) return false;
      if (termo) {
        var onde = (c.paciente + ' ' + c.profissional + ' ' + c.observacao).toLowerCase();
        if (onde.indexOf(termo) === -1) return false;
      }
      return true;
    });
  }

  function resumo(lista) {
    var r = { total: lista.length, agendada: 0, realizada: 0, cancelada: 0 };
    lista.forEach(function (c) { if (r[c.status] !== undefined) r[c.status]++; });
    return r;
  }

  var Regras = {
    PROFISSIONAIS: PROFISSIONAIS, STATUS: STATUS, DURACOES: DURACOES,
    limparTexto: limparTexto, minutos: minutos, dataValida: dataValida,
    formatarData: formatarData, novaConsulta: novaConsulta,
    validarConsulta: validarConsulta, temConflito: temConflito,
    ordenar: ordenar, filtrar: filtrar, resumo: resumo
  };

  global.Regras = Regras;
  if (typeof module !== 'undefined' && module.exports) module.exports = Regras;
})(typeof window !== 'undefined' ? window : globalThis);
