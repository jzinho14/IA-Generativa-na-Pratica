/* Guarda e lê a agenda no próprio navegador (localStorage).
   Nada sai deste computador: não há servidor nem internet envolvidos. */
(function (global) {
  'use strict';

  var CHAVE = 'agendaClinica.v1';

  /* criar(armazenamento) permite trocar o localStorage por um
     armazenamento de mentira nos testes. */
  function criar(armazenamento) {
    var memoria = [];   // reserva, caso o navegador bloqueie o localStorage

    function carregar() {
      try {
        var texto = armazenamento.getItem(CHAVE);
        if (!texto) return [];
        var lista = JSON.parse(texto);
        return Array.isArray(lista) ? lista : [];
      } catch (erro) {
        return memoria.slice();
      }
    }

    function salvar(lista) {
      memoria = lista.slice();
      try {
        armazenamento.setItem(CHAVE, JSON.stringify(lista));
        return true;
      } catch (erro) {
        return false;   // sem espaço ou sem permissão: fica só na memória
      }
    }

    function limpar() {
      memoria = [];
      try { armazenamento.removeItem(CHAVE); } catch (erro) { /* nada a fazer */ }
    }

    function proximoId(lista) {
      var maior = 0;
      lista.forEach(function (c) { if (Number(c.id) > maior) maior = Number(c.id); });
      return maior + 1;
    }

    return { carregar: carregar, salvar: salvar, limpar: limpar, proximoId: proximoId };
  }

  var padrao = null;
  try { padrao = global.localStorage; } catch (erro) { padrao = null; }
  if (!padrao) {
    padrao = { getItem: function () { return null; }, setItem: function () { throw new Error('sem armazenamento'); }, removeItem: function () {} };
  }

  var Dados = criar(padrao);
  Dados.criar = criar;
  Dados.CHAVE = CHAVE;

  global.Dados = Dados;
  if (typeof module !== 'undefined' && module.exports) module.exports = Dados;
})(typeof window !== 'undefined' ? window : globalThis);
