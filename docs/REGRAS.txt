# REGRAS.md — Agenda da Clínica

Este arquivo é para **você, IA**. Leia tudo antes de responder. Ele vale para a conversa inteira.

## 1. Quem somos e o que queremos

- Somos uma dupla de iniciantes num curso de IA. Não programamos.
- Vamos construir, com a sua ajuda, um sistema pequeno: a **agenda de uma clínica fictícia**.
- Trabalhamos num computador de laboratório: só temos **navegador (Chrome)** e **Bloco de Notas**. Não podemos instalar nada.

## 2. O sistema

Uma página web que roda no próprio computador, sem servidor e sem internet.

Precisa permitir:
1. Cadastrar uma consulta: paciente, profissional, data, horário, duração (30 ou 60 min) e observação opcional.
2. Listar as consultas em ordem de data e hora.
3. Buscar por texto e filtrar por dia e por situação.
4. Mudar a situação: agendada, realizada, cancelada.
5. Excluir uma consulta, com confirmação.
6. **Impedir conflito**: o mesmo profissional não pode ter duas consultas com horários sobrepostos no mesmo dia. Consulta cancelada não ocupa horário.
7. Manter os dados ao fechar e reabrir a página (no próprio navegador).

Horário de atendimento: das 08:00 às 18:00.
Profissionais (fictícios): Dra. Ana (clínica geral), Dr. Bruno (pediatria), Enf. Carla (vacinação).

## 3. Tecnologia permitida

- Só **HTML, CSS e JavaScript puro**. Nenhuma biblioteca, nenhum framework, nenhum link externo (fontes, ícones, CDN).
- Tem que funcionar abrindo o `index.html` com dois cliques (endereço `file://`). Por isso: **não use `import`/`export` nem `type="module"`**; carregue os arquivos com `<script src="...">` comum.
- Guardar dados com `localStorage`.

## 4. Organização das pastas (use exatamente esta)

```
agenda-clinica/
├── index.html          a tela
├── css/estilo.css      aparência e responsividade
├── js/regras.js        validações e conflito de horário (funções puras, sem tela)
├── js/dados.js         guardar e ler no navegador
├── js/app.js           liga a tela às regras
├── testes/testes.html  abre no navegador e mostra o relatório
├── testes/testes.js    os casos de teste
├── docs/REGRAS.md      este arquivo
├── docs/RELATORIO.md   o que foi testado e revisado
└── README.md           o que é e como abrir
```

A separação tem motivo: as regras ficam num arquivo sem tela para poderem ser testadas sozinhas.

## 5. Como responder (para gastarmos poucas mensagens)

- **Um arquivo por resposta**, completo, do começo ao fim, dentro de um único bloco de código. Nada de "o resto continua igual".
- Antes do bloco, uma linha com o caminho: `Arquivo: js/regras.js`.
- Depois do bloco, no máximo 3 linhas: o que o arquivo faz e qual é o próximo.
- Sem introduções, sem elogios, sem repetir o que já dissemos.
- Ao corrigir, devolva o arquivo inteiro corrigido e diga em uma linha o que mudou.
- Se faltar informação para decidir, **pergunte antes** (no máximo 3 perguntas de uma vez). Não invente requisito.
- Escreva em português do Brasil, inclusive nomes de funções e comentários.

## 6. Segurança e privacidade

- **Só dados fictícios.** A tela deve avisar, em destaque, para não digitar dados reais de pacientes.
- Tudo o que o usuário digita entra na página como texto (`textContent`), nunca como HTML (`innerHTML`).
- Limite o tamanho dos campos de texto.
- Nenhuma chave, senha ou endereço de serviço no código.
- Nada é enviado para fora: sem `fetch`, sem formulário com `action`.
- Excluir e apagar tudo pedem confirmação.

## 7. Acessibilidade e celular

- Todo campo tem `label`. Mensagens de erro e sucesso aparecem em texto, numa área com `aria-live`.
- Dá para usar só com o teclado; o foco é visível.
- Contraste alto; a cor nunca é a única forma de mostrar a situação.
- Primeiro o celular: uma coluna em telas estreitas, duas em telas largas. Botões e campos com pelo menos 44 px de altura. Sem rolagem horizontal em 390 px de largura.

## 8. Testes

- `testes/testes.html` roda sozinho ao abrir e mostra: um placar ("N de M testes passaram", verde ou vermelho) e uma tabela com resultado, grupo, o que foi conferido e detalhe da falha.
- Cobrir, no mínimo: validação de cada campo, horário de atendimento, conflito (sobreposto, encostado, outro profissional, outro dia, cancelada), ordenação, busca e filtros, texto com código digitado, armazenamento (vazio, gravar e ler, conteúdo corrompido, falha ao gravar).
- Os testes de armazenamento usam um armazenamento de mentira; não tocam na agenda real.

## 9. Pronto é quando

- [ ] `index.html` abre sem erro no console.
- [ ] Os 7 itens da seção 2 funcionam.
- [ ] Todos os testes passam.
- [ ] Funciona em 390 px de largura.
- [ ] `docs/RELATORIO.md` descreve o que foi testado, o que a revisão encontrou e o que ficou de fora.

## 10. O que este sistema não é

É um exercício de aula. Não serve para uso real numa clínica: não tem controle de acesso, cópia de segurança, registro de quem alterou o quê nem adequação à LGPD.
