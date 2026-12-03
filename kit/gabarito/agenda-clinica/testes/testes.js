/* Testes das regras e do armazenamento.
   Rodam no navegador (testes.html) e também no terminal: node testes/testes.js */
(function (global) {
  'use strict';

  function rodar(Regras, Dados) {
    var casos = [];
    var grupoAtual = '';

    function grupo(nome) { grupoAtual = nome; }

    function confere(nome, obtido, esperado) {
      var a = JSON.stringify(obtido), b = JSON.stringify(esperado);
      casos.push({
        grupo: grupoAtual, nome: nome, passou: a === b,
        detalhe: a === b ? '' : 'esperado ' + b + ', veio ' + a
      });
    }

    var P = Regras.PROFISSIONAIS;
    function consulta(extra) {
      var base = { id: 1, paciente: 'Maria Exemplo', profissional: P[0], data: '2026-12-03',
                   hora: '09:00', duracao: 30, observacao: '', status: 'agendada' };
      for (var k in extra) base[k] = extra[k];
      return base;
    }

    grupo('Validação');
    confere('consulta completa não tem erros', Regras.validarConsulta(consulta()).length, 0);
    confere('nome com menos de 3 letras é recusado', Regras.validarConsulta(consulta({ paciente: 'Jo' })).length, 1);
    confere('nome só com espaços é recusado', Regras.validarConsulta(consulta({ paciente: '     ' })).length, 1);
    confere('profissional fora da lista é recusado', Regras.validarConsulta(consulta({ profissional: 'Dr. Ninguém' })).length, 1);
    confere('30 de fevereiro não existe', Regras.validarConsulta(consulta({ data: '2026-02-30' })).length, 1);
    confere('hora 25:00 é recusada', Regras.validarConsulta(consulta({ hora: '25:00' })).length, 1);
    confere('duração de 45 minutos é recusada', Regras.validarConsulta(consulta({ duracao: 45 })).length, 1);
    confere('antes das 08:00 é recusado', Regras.validarConsulta(consulta({ hora: '07:30' })).length, 1);
    confere('consulta que passaria das 18:00 é recusada', Regras.validarConsulta(consulta({ hora: '17:30', duracao: 60 })).length, 1);
    confere('17:30 com 30 minutos é aceita', Regras.validarConsulta(consulta({ hora: '17:30' })).length, 0);

    grupo('Conflito de horário');
    var agenda = [consulta({ id: 1, hora: '09:00', duracao: 60 })];
    confere('mesmo profissional, horário sobreposto', !!Regras.temConflito(agenda, consulta({ id: 2, hora: '09:30' })), true);
    confere('horário que encosta no fim não conflita', !!Regras.temConflito(agenda, consulta({ id: 2, hora: '10:00' })), false);
    confere('outro profissional no mesmo horário pode', !!Regras.temConflito(agenda, consulta({ id: 2, profissional: P[1] })), false);
    confere('outro dia no mesmo horário pode', !!Regras.temConflito(agenda, consulta({ id: 2, data: '2026-12-04' })), false);
    confere('consulta cancelada não ocupa horário',
      !!Regras.temConflito([consulta({ id: 1, status: 'cancelada' })], consulta({ id: 2 })), false);
    confere('a consulta não conflita com ela mesma', !!Regras.temConflito(agenda, agenda[0]), false);

    grupo('Lista');
    var tres = [consulta({ id: 1, hora: '14:00' }), consulta({ id: 2, hora: '08:30' }),
                consulta({ id: 3, data: '2026-12-02', hora: '16:00', paciente: 'Ana Teste', status: 'realizada' })];
    confere('ordena por data e depois por hora',
      Regras.ordenar(tres).map(function (c) { return c.id; }), [3, 2, 1]);
    confere('ordenar não altera a lista original', tres[0].id, 1);
    confere('busca ignora maiúsculas', Regras.filtrar(tres, { termo: 'TESTE' }).length, 1);
    confere('busca também olha o nome do profissional', Regras.filtrar(tres, { termo: 'dra. ana' }).length, 3);
    confere('filtro por dia', Regras.filtrar(tres, { data: '2026-12-03' }).length, 2);
    confere('filtro por situação', Regras.filtrar(tres, { status: 'realizada' }).length, 1);
    confere('resumo conta por situação', Regras.resumo(tres),
      { total: 3, agendada: 2, realizada: 1, cancelada: 0 });

    grupo('Texto e datas');
    confere('data no formato brasileiro', Regras.formatarData('2026-12-03'), '03/12/2026');
    confere('espaços sobrando são removidos', Regras.limparTexto('  Maria   Exemplo  '), 'Maria Exemplo');
    confere('texto longo é cortado no limite', Regras.limparTexto('abcdefghij', 5), 'abcde');
    confere('código digitado continua sendo só texto',
      Regras.novaConsulta({ paciente: '<script>alert(1)</script>' }, 9).paciente, '<script>alert(1)</script>');

    grupo('Armazenamento');
    var caixa = {};
    var falso = {
      getItem: function (k) { return k in caixa ? caixa[k] : null; },
      setItem: function (k, v) { caixa[k] = String(v); },
      removeItem: function (k) { delete caixa[k]; }
    };
    var d = Dados.criar(falso);
    confere('agenda nova começa vazia', d.carregar(), []);
    d.salvar([consulta({ id: 7 })]);
    confere('o que foi salvo volta igual', d.carregar()[0].id, 7);
    confere('próximo id é o maior mais um', d.proximoId(d.carregar()), 8);
    caixa[Dados.CHAVE] = '{isto não é JSON';
    confere('conteúdo corrompido não quebra a página', Array.isArray(d.carregar()), true);
    d.limpar();
    confere('limpar esvazia a agenda', d.carregar(), []);
    var cheio = Dados.criar({ getItem: function () { return null; },
      setItem: function () { throw new Error('cheio'); }, removeItem: function () {} });
    confere('falha ao gravar é avisada', cheio.salvar([consulta()]), false);

    var passaram = casos.filter(function (c) { return c.passou; }).length;
    return { casos: casos, total: casos.length, passaram: passaram, falharam: casos.length - passaram };
  }

  var Testes = { rodar: rodar };
  global.Testes = Testes;

  if (typeof module !== 'undefined' && module.exports) {
    module.exports = Testes;
    if (require.main === module) {
      var r = rodar(require('../js/regras.js'), require('../js/dados.js'));
      r.casos.forEach(function (c) {
        console.log((c.passou ? 'passou ' : 'FALHOU ') + '[' + c.grupo + '] ' + c.nome + (c.detalhe ? ' — ' + c.detalhe : ''));
      });
      console.log('\n' + r.passaram + ' de ' + r.total + ' testes passaram');
      process.exit(r.falharam ? 1 : 0);
    }
  }
})(typeof window !== 'undefined' ? window : globalThis);
