# Relatório — Agenda da Clínica (gabarito)

Data: 03/12/2026.

## O que foi testado

| Tipo | Como | Resultado |
|---|---|---|
| Regras e armazenamento | 33 casos em `testes/testes.js`, rodados no navegador e no terminal | 33 de 33 passaram |
| Uso real no navegador | Chrome automatizado: agendar, provocar conflito, validar campo vazio, carregar exemplos, recarregar a página | Tudo se comportou como esperado; nenhum erro no console |
| Texto com código | Paciente cadastrado como `<img src=x onerror=alert(1)>` | Apareceu como texto; nada foi executado |
| Celular | Janela de 390 px de largura | Sem rolagem horizontal |

## O que a revisão encontrou

| Gravidade | Arquivo | Problema | O que foi feito |
|---|---|---|---|
| Baixa | `testes/testes.js` | Um teste de busca procurava "ANA" esperando 1 resultado, mas o nome da profissional "Dra. Ana" também casa. O erro era do teste, e não do código. | Teste corrigido e outro acrescentado para deixar a regra explícita |
| Baixa | `css/estilo.css` | Data, horário e duração ficavam espremidos na coluna estreita do formulário | A linha passou a quebrar sozinha conforme a largura |

## O que ficou de fora

- Revisão por uma segunda IA (é o passo 6 da prática).
- Teste com leitor de tela.
- Teste em outros navegadores além do Chrome.
- Tudo o que um sistema real exigiria: controle de acesso, cópia de segurança, registro de alterações e adequação à LGPD.
