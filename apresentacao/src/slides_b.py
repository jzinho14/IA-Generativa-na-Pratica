"""Fim do bloco F e blocos G a L: rankings, engenharia de prompt, agentes,
conexões, cuidados, prática e fechamento."""
import pathlib
import re

from lib import *
import pratica
from slides_a import logos

RAIZ = pathlib.Path(__file__).resolve().parents[2]


def tabelas_md(texto, titulo):
    """Linhas (listas de células) da primeira tabela depois de um título."""
    bloco = texto.split(titulo, 1)[1]
    linhas = []
    for l in bloco.split('\n'):
        if l.startswith('|'):
            c = [x.strip() for x in l.strip().strip('|').split('|')]
            if not set(''.join(c)) <= set('-: '):
                linhas.append(c)
        elif linhas:
            break
    return linhas[1:]


def md(s):
    return re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', s).replace('`', '')


NOTAS = (RAIZ / 'notas' / 'leaderboards.md').read_text(encoding='utf-8')

# ---------------- F (continuação): rankings com dados reais ----------------
SEC = 'Como escolher'
arena = tabelas_md(NOTAS, '## arena.ai')
grupos = []
for g, nome, a, b, c in arena:
    if not grupos or grupos[-1][0] != g:
        grupos.append((g, []))
    grupos[-1][1].append([nome, a, b, c])
add(SEC, 'Arena', vc(
    '<div class="p26" style="margin-bottom:14px">Quem lidera em cada arena. Repare como o primeiro lugar <b>muda de dono</b> conforme a tarefa.</div>'
    + pick([(g, tbl(['Arena', '1º', '2º', '3º'], linhas, cls='sm', widths=['330px', None, None, None])) for g, linhas in grupos], minh=470)
    + '<div class="small" style="margin-top:12px">Fonte: arena.ai/leaderboard/all. A página não informa número de votos nem como a pontuação das arenas de agentes é calculada.</div>'),
    tag='quem as pessoas preferem', selo='dado')

met = tabelas_md(NOTAS, '## Como cada ranking da Scale é medido')
lid = {l[1].replace('*', ''): l for l in tabelas_md(NOTAS, '## Scale Labs (SEAL)')}
itens = []
for nome, prova, nota, quem, limite in met:
    limpo = nome.replace('*', '')
    top = lid.get(limpo)
    pares = [('A prova', md(prova)), ('A nota', md(nota)), ('Quem corrige', md(quem)), ('Limite', md(limite))]
    if top:
        pares.append(('Líderes', ' · '.join(x for x in top[3:6] if x and x != '—')))
    itens.append((limpo, f'<h4>{limpo}</h4>' + kv(pares)))
add(SEC, 'Scale', vc(pick(itens, col=False, minh=470)
    + '<div class="small" style="margin-top:12px">Fonte: labs.scale.com/leaderboard e a página de cada ranking. "Juiz de IA" = outro modelo corrige seguindo gabarito de especialistas.</div>'),
    tag='prova com gabarito', selo='dado')

add(SEC, 'Margem de erro e cinco passos', two(
    '<div class="moe">' + slider('nota do modelo A', 40, 100, 75, lw=260, w=380) + slider('nota do modelo B', 40, 100, 72, lw=260, w=380) + slider('margem (' + T('margem') + ')', 0, 10, 4, lw=260, w=380)
    + '<div class="ctl" style="margin-top:14px"><button class="btn sm o moer">⟲ reset</button></div>'
    '<div class="moep" style="margin-top:10px"></div><div class="box n moeout p26" style="min-height:120px"></div></div>',
    '<div class="lbl" style="margin-bottom:10px">como escolher usando rankings</div>' + ''.join(
        f'<div class="step" style="margin-bottom:16px"><div class="sn">{i}</div><div>{t}</div></div>' for i, t in enumerate([
            'Escreva em uma frase a tarefa que você mais faz.',
            'Ache a arena ou a prova mais parecida com ela. Ignore o resto.',
            'Olhe os três a cinco primeiros; diferença pequena é empate.',
            'Entre os empatados, decida por preço, limite e conveniência.',
            '<b>Teste a sua tarefa</b> em duas opções antes de assinar.'], 1)),
    cols='860px 1fr', align='start'))

# ---------------- G. Engenharia de prompt ----------------
SEC = 'Engenharia de prompt'
add(SEC, 'Prompt é uma especificação', vc(pick([
    ('Pedido vago', '<h4>"Faz um texto sobre vacina."</h4>A IA precisa adivinhar: para quem? de que tamanho? com que tom? sobre qual vacina?'
     + kv([('O que volta', 'Um texto genérico, longo, que serve para ninguém em particular.'), ('O problema', 'Quem decidiu tudo foi o sorteio.')])),
    ('Pedido especificado', '<h4>"Você é agente de saúde. Escreva um aviso de até 80 palavras para o mural da UBS, convidando pessoas com mais de 60 anos para a vacinação contra a gripe no sábado, das 8h às 17h. Tom acolhedor, frases curtas, sem termos técnicos. Termine com o que levar."</h4>'
     + kv([('O que volta', 'Um aviso pronto para imprimir.'), ('A diferença', 'Você decidiu; a IA executou.')])),
], minh=400)
    + '<div class="small" style="margin-top:14px">O ' + T('prompt') + ' é o único jeito de dizer à IA o que você quer. Tudo o que você não disser, ela preenche com o mais provável.</div>'),
    selo='ilu')

ANAT = [
    ('1', 'Papel e contexto', 'Quem a IA deve ser e em que situação estamos.', '"Você é agente de saúde numa UBS. O aviso vai para o mural."'),
    ('2', 'Tarefa', 'O que fazer, com verbo no imperativo.', '"Escreva um aviso convidando para a vacinação de sábado."'),
    ('3', 'Restrições', 'O que não pode, limites, regras.', '"Até 80 palavras. Sem termos técnicos. Não prometa o que não foi informado."'),
    ('4', 'Formato de saída', 'Como a resposta deve vir organizada.', '"Título em uma linha, três frases, e a lista do que levar."'),
    ('5', 'Exemplos', 'Um ou mais modelos do que você quer.', '"Siga o tom deste aviso antigo: [cole aqui]."'),
    ('6', 'Critério de pronto', 'Como saber que terminou, e quando perguntar.', '"Se faltar alguma informação, pergunte antes de escrever."'),
]
add(SEC, 'Anatomia de um bom prompt', vc(pick(
    [(f'<span class="c{n}">{n} · {nome}</span>', f'<h4 class="c{n}" style="border:none">{nome}</h4>{desc}' + kv([('Exemplo', f'<span class="pp{n}">{ex}</span>')])) for n, nome, desc, ex in ANAT],
    side=True, bw=520, minh=330)
    + '<div class="small" style="margin-top:14px">As mesmas seis cores voltam nos prompts da prática. Nem todo pedido precisa das seis partes: comece pela tarefa e acrescente o que fizer falta.</div>'))

PB = [('1', 'Papel e contexto', 'Você é agente de saúde numa UBS. O texto vai para o mural da unidade.'),
      ('2', 'Tarefa', 'Escreva um aviso convidando pessoas com mais de 60 anos para a vacinação contra a gripe no sábado, das 8h às 17h.'),
      ('3', 'Restrições', 'Até 80 palavras. Tom acolhedor, frases curtas, sem termos técnicos.'),
      ('4', 'Formato de saída', 'Título em uma linha, três frases e, no fim, a lista do que levar.'),
      ('5', 'Exemplos', 'Siga o tom deste aviso: "Sábado tem café e conversa na UBS. Venha como estiver, a porta está aberta."'),
      ('6', 'Critério de pronto', 'Se faltar alguma informação para o aviso, pergunte antes de escrever.')]
add(SEC, 'Monte o seu', two(
    '<div class="pbd"><div class="pbs" style="flex-direction:column">'
    + ''.join(f'<button class="pb col pbt{" on" if n == "2" else ""}" data-p="{n}" data-t="{esc(t)}"><span class="c{n}">{n} · {nome}</span></button>' for n, nome, t in PB)
    + '</div><div class="ctl" style="margin-top:16px"><button class="btn sm o pbdr">⟲ reset</button><span class="readout pbdst" style="font-size:24px"></span></div></div>',
    '<pre class="pr lg pbdout box n" style="min-height:560px"></pre>',
    cols='520px 1fr', align='start'), tag='ligue as partes')

TEC = [('Dar exemplos', 'Mostre um modelo do que você quer. Um bom exemplo vale mais que um parágrafo de explicação.', 'Sem: "escreva formal".<br>Com: "escreva como este trecho: […]".'),
       ('Separar com delimitadores', 'Marque onde começa e termina cada material: aspas triplas, títulos, etiquetas.', '"Resuma o texto entre &lt;artigo&gt; e &lt;/artigo&gt;."'),
       ('Pedir o formato', 'Tabela, lista, número de linhas, ordem das seções.', '"Responda numa tabela: achado, fonte, grau de certeza."'),
       ('Dividir em etapas', 'Tarefa grande vira uma sequência de pedidos pequenos; a saída de um alimenta o próximo.', '"Primeiro só o plano. Espere meu ok. Depois, um arquivo por vez."'),
       ('Mandar perguntar antes', 'Autorize a IA a tirar dúvidas em vez de inventar.', '"Se algo não estiver claro, faça até 3 perguntas antes de começar."')]
add(SEC, 'Cinco técnicas', vc(
    '<div style="display:grid;grid-template-columns:repeat(5,1fr);gap:22px">' + ''.join(
        f'<div class="flipw" style="height:470px"><div class="flip"><div class="ff"><div class="lbl">técnica {i}</div><div class="need" style="font-size:34px">{n}</div><div class="p26" style="font-size:24px">{d}</div><div class="hint">clique para virar ↻</div></div>'
        f'<div class="fb"><div class="lbl">na prática</div><div class="p26" style="margin-top:14px">{e}</div></div></div></div>'
        for i, (n, d, e) in enumerate(TEC, 1)) + '</div>'
    '<div class="small" style="margin-top:16px">As cinco aparecem nos guias oficiais de prompt da Anthropic, da OpenAI e do Google (lidos em 03/12/2026).</div>'))

NTK2 = ('<div class="ntk"><div class="p30">"O paciente chegou ao pronto-socorro com <b class="orange">____</b>"</div><div class="ntb" style="margin-top:16px"></div>'
        '<div class="ctl" style="margin-top:18px"><span class="lbl" style="width:200px">' + T('temp') + '</span><input type="range" min="2" max="25" value="10" style="width:420px"><span class="readout ntv"></span>'
        '<button class="btn sm nt1">sortear 1</button><button class="btn sm nt20">sortear 20</button><button class="btn sm o ntr">⟲ reset</button></div>'
        '<div class="box n ntl p26" style="margin-top:16px;min-height:74px"></div></div>')
add(SEC, 'Temperatura', two(
    '<div class="p30">A ' + T('temp') + ' mexe no sorteio da próxima palavra.</div>'
    + frags(['<b>Baixa:</b> quase sempre a mais provável. Respostas parecidas a cada vez.', '<b>Alta:</b> as improváveis ganham chance. Mais variedade, mais risco de bobagem.'], f=False)
    + '<div class="box o p26" style="margin-top:6px">Extrair dados, classificar, seguir formato: baixa. Brainstorm, nomes, variações de texto: mais alta.</div>'
    '<div class="small" style="margin-top:14px">Atenção: em alguns modelos novos, o fabricante recomenda <b>não mexer</b> no valor padrão. Leia a documentação do modelo.</div>',
    NTK2, cols='700px 1fr'), selo='ilu')

add(SEC, 'Tamanho da resposta e custo', two(
    '<div class="cst">' + slider('tokens por pergunta', 20, 2000, 150, step=10, lw=320) + slider('tokens por resposta', 50, 3000, 400, step=50, lw=320) + slider('mensagens na conversa', 1, 40, 10, lw=320)
    + '<div class="ctl" style="margin-top:14px"><button class="btn sm o cstr">⟲ reset</button></div>'
    '<div class="pbar2 cstbar" style="margin-top:22px"></div><div class="box n cstout p26" style="margin-top:18px;min-height:150px"></div></div>',
    '<div class="p30">Paga-se (em dinheiro ou em limite de uso) pelos ' + T('token', 'tokens') + ' que a IA <b>lê</b> e pelos que ela <b>escreve</b>.</div>'
    + frags(['Resposta longa custa mais e demora mais. Peça o tamanho: "em até 10 linhas".', 'Conversa longa relê tudo a cada mensagem. A conta cresce depressa.', 'Na API existe um <b>teto de resposta</b>: passou dele, o texto é cortado.'], f=False),
    cols='940px 1fr', align='start'))

add(SEC, 'Onde ficam esses botões', vc(tbl(
    ['Controle', 'No chat (site ou aplicativo)', 'Na API e nos estúdios de teste'],
    [['Modelo', 'Seletor de modelo, quando o plano permite', 'Você escolhe em cada pedido'],
     ['Raciocínio', 'Botão "pensar" ou equivalente, quando existe', 'Nível de esforço configurável'],
     ['Temperatura', 'Em geral não aparece: peça pelo texto ("dê 3 variações bem diferentes")', 'Parâmetro numérico'],
     ['Tamanho da resposta', 'Peça pelo texto ("em até 10 linhas")', 'Teto de tokens de saída'],
     ['Instruções fixas', 'Instruções personalizadas, projetos, Gems, GPTs', 'Mensagem de sistema']],
    widths=['330px', None, '560px'])
    + '<div class="box o p26" style="margin-top:22px">Hoje, na prática, vocês controlam tudo <b>pelo texto do pedido</b>. Os controles numéricos aparecem na demonstração da ' + T('api') + '.</div>'
    '<div class="small" style="margin-top:12px">O que cada aplicativo e cada plano mostram varia e muda com frequência.</div>'), selo='ver')

add(SEC, 'Gastar menos tokens', vc(frags([
    '<b>Chat novo ao mudar de assunto.</b> A conversa velha é relida inteira a cada mensagem.',
    '<b>Peça o tamanho.</b> "Em até 10 linhas", "só a tabela", "sem introdução".',
    '<b>Um arquivo por vez.</b> E, ao corrigir, só o arquivo que mudou.',
    '<b>Cole só o trecho que importa.</b> Não o documento de 40 páginas.',
    '<b>Modelo menor para tarefa simples.</b> Guarde o forte para o que é difícil.',
]), width=1500))

add(SEC, 'Iterar', two(
    '<div class="p30">Prompt bom raramente sai de primeira. Sai do <b>ciclo</b>.</div>'
    '<div style="margin-top:20px;min-height:250px">'
    '<div class="cyt on p26" data-i="0">Avance com → para percorrer o ciclo.</div>'
    '<div class="cyt box n p26" data-i="1"><b>Pedir.</b> Comece simples: a tarefa e o essencial.</div>'
    '<div class="cyt box n p26" data-i="2"><b>Ler o resultado.</b> O que veio errado, sobrando ou faltando?</div>'
    '<div class="cyt box n p26" data-i="3"><b>Criticar.</b> O erro foi da IA ou do pedido? Quase sempre faltou uma parte da anatomia.</div>'
    '<div class="cyt box o p26" data-i="4"><b>Refazer o pedido.</b> Acrescente a parte que faltou. Vale pedir à própria IA: "melhore este prompt para que o erro não se repita".</div></div>',
    '<div style="display:grid;grid-template-columns:1fr 80px 1fr;gap:16px;align-items:center">'
    '<div class="node cyn" data-i="1">1 · Pedir</div><div class="arr">→</div><div class="node cyn" data-i="2">2 · Ler o resultado</div>'
    '<div class="arr">↑</div><div></div><div class="arr">↓</div>'
    '<div class="node o cyn" data-i="4">4 · Refazer o pedido</div><div class="arr">←</div><div class="node cyn" data-i="3">3 · Criticar</div></div>',
    cols='820px 1fr'), init='iterar', cls='cycs')

add(SEC, 'O caminho de volta', vc(
    '<div class="big">Chegou ao resultado depois de dez ajustes? <em>Peça o prompt que chegaria lá de primeira.</em></div>' + frags([
        '"Escreva o prompt único que recriaria este resultado numa conversa nova, incluindo as correções que fizemos."',
        'Guarde esse prompt. Ele é a sua receita: vira instrução fixa, projeto ou ' + T('skill') + '.',
        'É assim que os prompts da prática de hoje foram feitos.',
    ]), width=1600), tag='prompt reverso')

# ---------------- H. De chatbot a agente ----------------
SEC = 'De chatbot a agente'
add(SEC, 'O modelo sozinho não tem mãos', vc(
    '<div class="big">Sozinho, o modelo só faz uma coisa: <em>recebe texto e devolve texto</em>.</div>'
    '<div class="p34 f" style="margin-top:36px">Não abre site, não lê a sua planilha, não faz conta de verdade, não sabe que dia é hoje.</div>'
    '<div class="p34 f" style="margin-top:20px">Para fazer qualquer uma dessas coisas, ele precisa de uma ' + T('ferr') + '.</div>', width=1500))

add(SEC, 'Ferramentas', vc(pick([
    ('Busca na web', '<h4>Busca na web</h4>A IA pesquisa, abre páginas e responde citando as fontes.' + kv([('Em saúde', '"Qual é o calendário de vacinação vigente para idosos? Traga o link oficial."'), ('Cuidado', 'Abra os links. A IA pode resumir errado uma página certa.')])),
    ('Arquivos', '<h4>Arquivos</h4>Você anexa um PDF, uma planilha ou uma foto, e o conteúdo entra no contexto.' + kv([('Em saúde', 'Ler um artigo científico junto com a IA, seção por seção.'), ('Cuidado', 'Documento com dado de paciente não entra em conta pessoal.')])),
    ('Código', '<h4>Execução de código</h4>A IA escreve um programa, roda e usa o resultado: contas, gráficos, análise de dados.' + kv([('Em saúde', 'Calcular médias e montar um gráfico a partir de uma planilha fictícia.'), ('Cuidado', 'Trate como analista júnior: confira o que foi calculado.')])),
    ('Navegador', '<h4>Navegador e computador</h4>A IA clica, digita e navega num site como uma pessoa faria.' + kv([('Em saúde', 'Preencher um formulário de teste; conferir se uma página funciona no celular.'), ('Cuidado', 'Fique olhando. Compra, envio e exclusão pedem a sua confirmação.')])),
    ('Conectores', '<h4>Conectores</h4>Ligações prontas com serviços: agenda, e-mail, arquivos, bases científicas.' + kv([('Em saúde', 'Pesquisar no PubMed de dentro da conversa.'), ('Cuidado', 'Cada ' + T('conector') + ' é uma permissão. Dê só as necessárias.')])),
], side=True, bw=420, minh=400)))

add(SEC, 'Busca: o resultado entra no contexto', two(
    '<div class="p30">A IA não "sabe" o que achou. Ela <b>lê</b> o que achou.</div>'
    '<div style="margin-top:20px;min-height:220px">'
    '<div class="cyt on p26" data-i="0">Avance com →.</div>'
    '<div class="cyt box n p26" data-i="1"><b>1.</b> Você pergunta algo recente. O modelo percebe que precisa buscar e <b>pede</b> a busca.</div>'
    '<div class="cyt box n p26" data-i="2"><b>2.</b> O aplicativo faz a busca e abre as páginas.</div>'
    '<div class="cyt box n p26" data-i="3"><b>3.</b> O texto das páginas é colado na ' + T('janela') + '.</div>'
    '<div class="cyt box o p26" data-i="4"><b>4.</b> O modelo responde com base no que acabou de ler, e indica de onde tirou.</div></div>',
    '<div style="display:grid;gap:14px">'
    '<div class="node cyn" data-i="1">Sua pergunta<small>"O que mudou no calendário de vacinação este ano?"</small></div><div class="arr">↓</div>'
    '<div class="node o cyn" data-i="2">Busca e leitura das páginas</div><div class="arr">↓</div>'
    '<div class="node cyn" data-i="3">Texto das páginas dentro do contexto</div><div class="arr">↓</div>'
    '<div class="node cyn" data-i="4" style="background:var(--navy);color:#fff">Resposta com fontes</div></div>',
    cols='820px 1fr'), init='busca', cls='cycs')

add(SEC, 'Contas: use a calculadora', vc('''<div class="vs">
  <div><h3>"De cabeça"</h3>O modelo <b>prevê</b> os dígitos do resultado, como prevê palavras.<br>Em conta pequena, acerta. Em conta grande, pode errar um dígito no meio, com toda a confiança.</div>
  <div><h3>Com ferramenta</h3>O modelo <b>escreve</b> a conta como código, o computador calcula, e ele usa o resultado.<br>É como uma pessoa pegando a calculadora.</div>
</div>''' + '<div class="box o p30" style="margin-top:26px">Dose, percentual, total, média: escreva <b>"calcule usando código"</b> e confira o resultado.</div>'), selo='demo')

add(SEC, 'O ciclo do agente', two(
    '<div class="p30">Um ' + T('agente') + ' repete quatro passos até terminar.</div>'
    '<div style="margin-top:20px;min-height:250px">'
    '<div class="cyt on p26" data-i="0">Avance com → para percorrer o ciclo.</div>'
    '<div class="cyt box n p26" data-i="1"><b>Reunir contexto.</b> Ler os arquivos, buscar, entender o que foi pedido.</div>'
    '<div class="cyt box n p26" data-i="2"><b>Agir.</b> Usar uma ferramenta: escrever, calcular, editar, clicar.</div>'
    '<div class="cyt box n p26" data-i="3"><b>Verificar.</b> Funcionou? Rodar o teste, abrir a página, conferir o número.</div>'
    '<div class="cyt box o p26" data-i="4"><b>Responder ou repetir.</b> Se passou, entrega. Se não, volta ao começo com o que aprendeu.</div></div>'
    '<div class="small" style="margin-top:10px">A verificação é o que separa um agente útil de um que só diz "pronto".</div>',
    '<div style="display:grid;grid-template-columns:1fr 80px 1fr;gap:16px;align-items:center">'
    '<div class="node cyn" data-i="1">1 · Reunir contexto</div><div class="arr">→</div><div class="node cyn" data-i="2">2 · Agir</div>'
    '<div class="arr">↑</div><div></div><div class="arr">↓</div>'
    '<div class="node o cyn" data-i="4">4 · Responder ou repetir</div><div class="arr">←</div><div class="node cyn" data-i="3">3 · Verificar</div></div>',
    cols='820px 1fr'), init='ciclo', cls='cycs')

add(SEC, 'Subagentes', vc(pick([
    ('Coordenador', '<h4>Coordenador</h4>Recebe o objetivo, divide em partes e distribui. Depois junta os resultados.' + kv([('Vê', 'O pedido inteiro e os resumos que voltam.'), ('Ganho', 'A janela dele não entope com os detalhes de cada parte.')])),
    ('Pesquisador', '<h4>Subagente pesquisador</h4>Recebe uma pergunta fechada, busca e lê dezenas de páginas.' + kv([('Devolve', 'Só a conclusão e as fontes.'), ('Exemplo', '"O que há de publicado sobre a proteína X em tecido cardíaco?"')])),
    ('Analista', '<h4>Subagente analista</h4>Recebe uma tabela ou base de dados e uma pergunta.' + kv([('Devolve', 'O número, o gráfico e como chegou lá.'), ('Exemplo', '"Em quais amostras o gene Y aparece alterado?"')])),
    ('Revisor', '<h4>Subagente revisor</h4>Recebe o trabalho pronto de outro e procura erros.' + kv([('Devolve', 'Uma lista de problemas, ou "nada encontrado".'), ('Por quê', 'Quem não escreveu enxerga o que o autor não vê.')])),
], side=True, bw=420, minh=360)
    + '<div class="small" style="margin-top:14px">É o desenho do "laboratório virtual" da abertura. Cada ' + T('subag') + ' trabalha numa janela própria.</div>'))

add(SEC, 'Humano no circuito', vc(frags([
    '<b>O bom agente pergunta.</b> Faltou informação? Ele para e pede, em vez de inventar.',
    '<b>Você pode interromper.</b> Viu que foi para o lado errado? Pare e redirecione.',
    '<b>Você pode assumir.</b> Senha, pagamento e decisão sensível: a mão é sua.',
    '<b>Ações sem volta pedem confirmação:</b> enviar, publicar, apagar, comprar.',
]) + '<div class="small f" style="margin-top:10px">Já existe até prova para isso: um dos rankings mede se o agente percebe que falta dado e pergunta antes de agir.</div>', width=1500))

add(SEC, 'Quanta autonomia?', two(
    '<div class="p30">Autonomia é uma escolha sua, tarefa por tarefa.</div>'
    '<div class="small" style="margin-top:18px">Quanto maior o estrago possível de um erro, mais para a esquerda.</div>',
    '<div class="dial" data-names="sugere|faz e pede ok|faz e avisa|faz sozinho">'
    '<div class="lbl">nível de autonomia</div>'
    '<div class="ctl" style="margin:16px 0 24px"><input type="range" min="1" max="4" value="1" style="width:560px"><span class="dv"></span></div>'
    '<div class="dl panel" data-a="1" data-b="1"><h4>Sugere</h4>A IA propõe e você executa. É o chat comum.' + kv([('Serve para', 'Decisões de saúde, textos que saem no seu nome.')]) + '</div>'
    '<div class="dl panel" data-a="2" data-b="2"><h4>Faz e pede ok a cada passo</h4>A IA prepara a ação e espera a sua aprovação.' + kv([('Serve para', 'Editar arquivos, preencher formulários, a prática de hoje.')]) + '</div>'
    '<div class="dl panel" data-a="3" data-b="3"><h4>Faz e avisa</h4>A IA executa e relata o que fez. Você revisa depois.' + kv([('Serve para', 'Pesquisa, organização de arquivos, rascunhos.')]) + '</div>'
    '<div class="dl panel" data-a="4" data-b="4"><h4>Faz sozinho</h4>Tarefas agendadas, sem ninguém olhando.' + kv([('Serve para', 'Só o que é reversível e de baixo risco: um resumo diário, um relatório.')]) + '</div></div>',
    cols='600px 1fr'))

add(SEC, 'Ao vivo: pesquisa em saúde', vc(
    '<div class="p34"><b>Tarefa:</b> encontrar revisões recentes sobre um tema de saúde, direto numa base científica, e montar uma tabela com os links.</div>' + frags([
        'Ligar o ' + T('conector') + ' do PubMed na conversa.',
        'Pedir a busca e acompanhar o agente trabalhando: o que ele procura, o que lê.',
        '<b>Abrir duas fontes</b> e conferir se dizem o que a IA afirmou.',
    ], f=False) + '<div class="box o p26" style="margin-top:8px"><b>Sem o conector?</b> Em qualquer IA com busca: "pesquise apenas no PubMed e me dê os links". O hábito de abrir as fontes é o mesmo.</div>'), selo='demo')

# ---------------- I. Ensinar e conectar um agente ----------------
SEC = 'Ensinar e conectar'
add(SEC, 'Instruções fixas', two(
    '<div class="p30">Cansou de repetir quem você é e como quer a resposta? Escreva <b>uma vez</b>.</div>' + frags([
        'Quem somos e o que estamos fazendo.', 'Como queremos as respostas.', 'O que nunca fazer.', 'Quando perguntar antes de agir.'], f=False),
    tbl(['Onde', 'Como se chama'], [['ChatGPT', 'Instruções personalizadas, projetos, GPTs'], ['Gemini', 'Gems'], ['Claude', 'Projetos, estilos, skills'], ['Qualquer IA', 'Um arquivo de texto colado no começo da conversa']], cls='sm')
    + '<div class="small" style="margin-top:14px">Na prática de hoje, esse papel é do arquivo <b>REGRAS.md</b>.</div>',
    cols='860px 1fr'), selo='ver')

SK = [('Conselho de IAs', 'Decisão difícil: cinco pareceres, revisão cruzada, veredito.', 'devo,decis,vale a pena,dúvida entre,conselho'),
      ('Literatura científica', 'Busca artigos numa base científica e monta tabela com fontes.', 'artigo,estudo,revis,evid,pubmed'),
      ('Cartaz e material visual', 'Aplica o padrão visual da instituição a cartazes e slides.', 'cartaz,slide,layout,folder,banner'),
      ('Revisão de código', 'Procura erros, riscos e complexidade desnecessária num programa.', 'código,bug,erro no programa,script,html')]
add(SEC, 'Skill', two(
    '<div class="p30">Uma ' + T('skill') + ' é um arquivo que <b>ensina um procedimento</b>. Tem nome, uma descrição curta e os passos.</div>'
    '<div class="p30" style="margin-top:16px">A IA só lê as <b>descrições</b>. O conteúdo completo entra no contexto <b>quando o pedido combina</b>.</div>'
    '<div class="small" style="margin-top:16px">Por isso dá para ter dezenas instaladas sem entupir a janela.</div>',
    '<div class="skm"><input class="txt" type="text" placeholder="digite um pedido…">'
    '<div class="ctl" style="margin:12px 0">' + ''.join(f'<button class="btn sm skex" data-t="{esc(t)}">{n}</button>' for n, t in [
        ('exemplo 1', 'Devo trocar de emprego agora ou esperar o fim do ano?'), ('exemplo 2', 'Ache estudos recentes sobre sono e memória'), ('exemplo 3', 'Que horas são em Lisboa?')]) + '</div>'
    '<div style="display:grid;grid-template-columns:1fr 1fr;gap:14px">' + ''.join(f'<div class="skc" data-n="{n}" data-kw="{kw}"><b>{n}</b>{d}</div>' for n, d, kw in SK) + '</div>'
    '<div class="box n skmout p26" style="margin-top:16px;min-height:120px"></div></div>',
    cols='700px 1fr'), selo='ilu')

add(SEC, 'Plugin', vc(
    '<div class="p34">Um ' + T('plugin') + ' é uma <b>pasta</b> que empacota várias peças para instalar de uma vez.</div>'
    + cards([('Skills', 'Os procedimentos: como fazer cada tarefa.'), ('Conexões', 'As ligações com ferramentas e dados (MCP).'), ('Extras', 'Comandos, automações e ajudantes especializados.')], f=True)
    + '<div class="box o p26 f" style="margin-top:30px"><b>Exemplo de saúde:</b> um plugin que traz skills para extrair dados de notas clínicas e montar protocolo de estudo, já ligado ao PubMed e ao registro de ensaios clínicos. Feito para o sistema dos Estados Unidos: aqui vale como conceito.</div>'))

add(SEC, 'API', two(
    '<div class="p30">A ' + T('api') + ' é a porta por onde um <b>programa</b> conversa com o modelo. Sem tela de chat: vai um pedido, volta uma resposta.</div>'
    '<div class="apib" style="margin-top:18px"><div class="ctl"><span class="lbl" style="width:220px">modelo</span><select class="sel"><option>rápido</option><option selected>equilibrado</option><option>forte</option></select></div>'
    '<div class="ctl" style="margin-top:10px"><span class="lbl" style="width:220px">teto da resposta</span><select class="sel"><option value="40">40 tokens</option><option value="300" selected>300 tokens</option><option value="2000">2.000 tokens</option></select></div>'
    '<div class="ctl" style="margin-top:10px"><span class="lbl" style="width:220px">instrução do sistema</span><select class="sel"><option value="1" selected>com</option><option value="0">sem</option></select></div>'
    '<div style="margin-top:12px"><input class="txt" type="text" value="Explique o que é hipertensão para um paciente."></div>'
    '<div class="box n apiout p26" style="margin-top:14px;min-height:110px"></div></div>',
    '<div class="lbl" style="margin-bottom:8px">o pedido que o programa envia (esquema simplificado)</div><pre class="code apireq" style="font-size:22px;padding:24px 28px;min-height:420px"></pre>',
    cols='900px 1fr', align='start'), selo='ilu')

add(SEC, 'Ao vivo: um app que chama a API', vc(
    '<div class="p34"><b>Tarefa:</b> a agenda da clínica ganha um botão "explicar em linguagem simples", que envia a observação da consulta ao modelo e mostra a resposta.</div>' + frags([
        'Ver o pedido saindo e a resposta chegando.', 'Mudar a temperatura e o teto de resposta e comparar.', 'Olhar o contador de tokens: quanto custou cada clique.'], f=False)
    + '<div class="box o p26" style="margin-top:8px"><b>Por que só o apresentador faz:</b> a chave da API é como a senha de um cartão. Numa página web, quem abre o código vê a chave. Chave nunca vai para o código que se publica.</div>'), selo='demo')

add(SEC, 'MCP', vc(pick([
    ('O aplicativo de IA', '<h4>O aplicativo de IA</h4>O programa em que você conversa: o chat, o aplicativo do computador, o editor de código.' + kv([('Papel', 'Decide a quais servidores se ligar e pede a sua permissão.')])),
    ('O protocolo', '<h4>O protocolo (' + T('mcp') + ')</h4>O padrão aberto que define como aplicativo e ferramenta conversam.' + kv([('Analogia', 'Uma porta USB-C: o mesmo encaixe serve para aparelhos de fabricantes diferentes.'), ('Ganho', 'Quem cria uma ferramenta faz uma vez; ela funciona em vários aplicativos de IA.')])),
    ('Os servidores', '<h4>Os servidores</h4>Cada um expõe um serviço: agenda, arquivos, uma base científica, um programa de modelagem 3D.' + kv([('Oferecem', 'Ferramentas (ações), dados para consulta e modelos de pedido.'), ('Cuidado', 'Cada servidor é uma porta aberta. Instale só de quem você confia.')])),
], minh=330)
    + '<div class="small" style="margin-top:14px">Criado pela Anthropic e hoje adotado também por outros fabricantes de IA.</div>'), tag='a tomada padrão')

add(SEC, 'API × MCP', vc(tbl(
    ['', 'API', 'MCP'],
    [['Quem usa', 'Um programa que <b>você</b> escreve', 'A <b>IA</b>, de dentro da conversa'],
     ['Sentido', 'Seu programa → modelo', 'Modelo → ferramentas e dados'],
     ['Serve para', 'Colocar IA dentro de um sistema seu', 'Dar mãos e olhos a uma IA que você já usa'],
     ['Exemplo', 'A agenda com o botão "explicar"', 'O chat pesquisando no PubMed ou modelando no Fusion'],
     ['Precisa programar?', 'Sim, um pouco', 'Não: é ligar o conector']],
    widths=['330px', None, None])
    + '<div class="small" style="margin-top:16px">Os dois convivem: por baixo, um servidor MCP costuma chamar a API do serviço que ele representa.</div>'))

add(SEC, 'Ao vivo: modelagem 3D por conversa', vc(
    '<div class="p34"><b>Tarefa:</b> pedir em português uma peça simples e ver o programa de modelagem desenhá-la.</div>' + frags([
        'O Fusion aberto no computador, ligado à IA por um servidor ' + T('mcp') + '.',
        'O pedido: "um suporte de celular com base de 80 × 60 mm e inclinação de 60 graus".',
        'O agente chama as ferramentas do Fusion, uma a uma, e confere o resultado.',
    ], f=False) + '<div class="box o p26" style="margin-top:8px">O mesmo desenho serve para qualquer programa: se existe um servidor MCP, a IA consegue operar.</div>'), selo='demo')

VIT = [('Conselho de IAs', 'Cinco pareceres, revisão cruzada e veredito para decisões difíceis.', 'github.com/aiwithremy/claude-skills-llm-council'),
       ('Saúde', 'Skills e conexões para notas clínicas, protocolos e literatura (sistema dos EUA).', 'github.com/anthropics/healthcare'),
       ('Negócio', 'Onze skills que testam uma ideia: conselho, painel de compradores simulados, finanças.', 'github.com/Jakeschincariol/founder-skill'),
       ('Memória', 'Guia para dar memória entre sessões a um agente de programação, com notas interligadas.', 'github.com/lucasrosati/claude-code-memory-setup'),
       ('Código enxuto', 'Faz o agente escrever só o necessário, sem cortar validação nem segurança.', 'github.com/DietrichGebert/ponytail'),
       ('Segurança', 'Dezenas de subagentes especialistas, com controle de escopo. Só em sistema próprio e autorizado.', 'github.com/0xSteph/pentest-ai-agents')]
add(SEC, 'Vitrine', vc(
    '<div class="gc" style="grid-template-columns:repeat(3,1fr);gap:26px 40px">' + ''.join(
        f'<div class="card{" o" if i % 2 else ""}"><div class="rule{" o" if i % 2 else ""}"></div><h3 style="font-size:34px">{n}</h3><p style="font-size:25px">{d}</p><p class="mono" style="font-size:19px;margin-top:8px;color:var(--navy)">{u}</p></div>'
        for i, (n, d, u) in enumerate(VIT)) + '</div>'
    '<div class="small" style="margin-top:20px">Projetos da comunidade (o de saúde é da Anthropic), lidos pelo README em 02/12/2026 e não testados por nós. Exemplos do que existe, e não recomendações.</div>'),
    tag='skills e agentes para explorar')

# ---------------- J. Cuidados ----------------
SEC = 'Cuidados'
add(SEC, 'Agentes também são enganados', vc(
    '<div class="p34">Um agente lê páginas, e-mails e arquivos. E pode haver uma <b>ordem escondida</b> ali dentro: é a ' + T('injecao') + '.</div>' + frags([
        '<b>Texto lido é dado, e não ordem.</b> Quem manda é você, pelo chat.',
        '<b>Permissão mínima.</b> O agente só alcança o que a tarefa precisa.',
        '<b>Confirmação antes do irreversível:</b> enviar, pagar, publicar, apagar.',
        '<b>Senha, cartão e documento:</b> você digita. A IA não.',
    ]), width=1600))

add(SEC, 'Em saúde, a IA não assina', vc(
    '<div class="big">A IA <em>apoia</em>: organiza, resume, busca, prepara perguntas.</div>'
    '<div class="big f" style="margin-top:36px">Quem <em>decide e responde</em> é o profissional, com a fonte na mão.</div>'
    '<div class="p30 f" style="margin-top:36px">Para o paciente: a IA ajuda a entender um exame e a chegar à consulta com boas perguntas. Não substitui a consulta.</div>', width=1600))

add(SEC, 'Resumo da teoria', vc(frags([
    'A IA <b>prevê texto</b>, pedaço por pedaço, olhando tudo o que está na janela.',
    'Ela pode <b>inventar</b> e pode <b>bajular</b>. Confira conforme o risco.',
    'Não existe a melhor IA: existe a <b>melhor para a tarefa</b>.',
    'Um bom pedido tem <b>papel, tarefa, restrições, formato, exemplos e critério de pronto</b>.',
    'Com <b>ferramentas e um ciclo</b> de trabalho, a IA vira agente. Skills ensinam; MCP conecta.',
    'A <b>responsabilidade</b> pelo resultado continua sendo de uma pessoa.',
], f=False), width=1600), nolegend=True)

# ---------------- K. Prática ----------------
SEC = 'Prática: do zero ao ar'
add(SEC, 'Sua vez', vc(
    '<div class="big">Em dupla, vocês vão construir um <em>sistema de verdade</em>, do zero.</div>' + frags([
        'No fim: uma agenda funcionando, testada e conferida no celular.',
        'A IA escreve o código. <b>Vocês</b> decidem, pedem, conferem e corrigem.',
        'Em cada passo: primeiro vocês escrevem o pedido. Depois eu mostro o nosso.',
    ], f=False), width=1600), selo='vez', nolegend=True)

GAB = '''<div style="border:3px solid var(--navy);border-radius:14px;overflow:hidden;background:#F4F7FA">
<div style="background:var(--navy);color:#fff;padding:14px 22px;font-size:28px;font-weight:700">Agenda da Clínica <span style="font-weight:400;font-size:20px;opacity:.85">· exemplo de aula, só nomes fictícios</span></div>
<div style="display:grid;grid-template-columns:330px 1fr;gap:16px;padding:16px">
<div style="background:#fff;border:1px solid var(--line);border-radius:10px;padding:14px;font-size:20px;color:var(--gray)"><b style="color:var(--navy);font-size:23px">Nova consulta</b><br>Paciente · Profissional<br>Data · Horário · Duração<br>Observação
<div style="background:var(--orange);color:#fff;text-align:center;border-radius:8px;padding:8px;margin-top:10px;font-weight:700">Agendar</div>
<div style="border-left:5px solid #B3261E;color:#B3261E;padding:6px 10px;margin-top:10px;font-size:19px">Conflito de horário: Dra. Ana já atende Maria Exemplo às 09:00.</div></div>
<div style="background:#fff;border:1px solid var(--line);border-radius:10px;padding:14px;font-size:21px"><b style="color:var(--navy);font-size:23px">Consultas</b> <span style="color:var(--gray);font-size:19px">· buscar · dia · situação</span>
<div style="border:1px solid var(--line);border-left:6px solid var(--orange);border-radius:8px;padding:8px 12px;margin-top:8px"><b>09:00</b> Maria Exemplo <span style="color:var(--gray)">· Dra. Ana · 30 min</span></div>
<div style="border:1px solid var(--line);border-left:6px solid #2E7D32;border-radius:8px;padding:8px 12px;margin-top:8px"><b>10:00</b> João Fictício <span style="color:var(--gray)">· Dr. Bruno · 60 min · realizada</span></div>
<div style="border:1px solid var(--line);border-left:6px solid var(--orange);border-radius:8px;padding:8px 12px;margin-top:8px"><b>14:30</b> Ana Teste <span style="color:var(--gray)">· Enf. Carla · 30 min</span></div></div></div></div>'''
add(SEC, 'O sistema', two(
    '<div class="p30"><b>Agenda de uma clínica fictícia.</b> Uma página web que roda no próprio computador.</div>'
    '<ul class="ck" style="margin-top:16px"><li>Cadastrar, listar, buscar e filtrar consultas</li><li>Mudar a situação e excluir com confirmação</li><li><b>Impedir conflito</b> de horário do mesmo profissional</li><li>Guardar os dados no navegador (' + T('local') + ')</li><li>Funcionar no celular</li><li>Ter uma página de testes com relatório</li></ul>'
    '<div class="small" style="margin-top:14px">Só HTML, CSS e JavaScript. Nada para instalar.</div>',
    GAB + '<div class="small" style="margin-top:10px">Esboço da tela do gabarito. O de vocês pode ficar diferente: o que vale é cumprir as regras.</div>', cols='760px 1fr'))

TEMPOS = [('0', '<b>Preparar.</b> Duplas, conta numa IA e as pastas criadas.', 8)] + [(str(p['n']), '<b>' + p['titulo'] + '.</b> ' + p['need'], p['min']) for p in pratica.PASSOS] + [('9', '<b>Mostrar.</b> Enviar o link e avaliar o curso.', 6)]
add(SEC, 'Cronograma', vc(
    '<div class="tl">' + ''.join(f'<div><span class="n">{n}</span><span>{t}</span><span class="m">{m} min</span></div>' for n, t, m in TEMPOS) + '</div>'
    f'<div class="small" style="margin-top:12px">Total: {sum(m for _, _, m in TEMPOS)} minutos. Com o relógio apertado, os passos 6 e 8 viram demonstração.</div>'),
    nolegend=True, nocenter=False)

ARV = '''agenda-clinica/
├── index.html
├── css/
│   └── estilo.css
├── js/
│   ├── regras.js
│   ├── dados.js
│   └── app.js
├── testes/
│   ├── testes.html
│   └── testes.js
└── docs/
    ├── REGRAS.md
    └── RELATORIO.md'''
add(SEC, 'O kit', two(
    '<div class="p30">Vocês recebem um arquivo: o <b>REGRAS.md</b>. É a "skill" do projeto, escrita para a IA ler.</div>'
    '<ul class="ck" style="margin-top:14px"><li>O que o sistema precisa fazer</li><li>Tecnologias permitidas</li><li>A organização das pastas</li><li>Como a IA deve responder (para gastar poucas mensagens)</li><li>Segurança, privacidade e celular</li><li>O que testar e quando está pronto</li></ul>'
    '<div style="display:flex;gap:24px;align-items:center;margin-top:18px"><div class="qr">código QR<br>do kit<br>(a inserir)</div><div><div class="lbl">baixe em</div><div class="url">[endereço do kit]</div></div></div>',
    '<div class="lbl" style="margin-bottom:8px">as pastas que vocês vão criar à mão</div><pre class="code" style="font-size:25px;padding:26px 34px">' + ARV + '</pre>',
    cols='900px 1fr'), nolegend=True)

add(SEC, 'Passo 0 · Preparar', two(
    '<ul class="ck"><li>Formem <b>duplas</b>: um digita, o outro confere</li><li>Abram uma IA no navegador e <b>entrem na conta</b> (ou criem uma agora)</li><li>Criem na Área de Trabalho a pasta <b>agenda-clinica</b>, com as subpastas <b>css</b>, <b>js</b>, <b>testes</b> e <b>docs</b></li><li>Salvem o <b>REGRAS.md</b> dentro de <b>docs</b></li></ul>'
    '<div class="box o p26" style="margin-top:20px"><b>Qualquer IA serve:</b> chatgpt.com · gemini.google.com · claude.ai · chat.qwen.ai · chat.deepseek.com</div>',
    '<div class="lbl">tempo deste passo</div>' + timer(8) +
    '<div class="box n p26" style="margin-top:24px"><b>Para salvar um arquivo de código pelo Bloco de Notas:</b><br>1. Arquivo → Salvar como<br>2. Tipo: <b>Todos os arquivos</b><br>3. Nome com a extensão: <span class="mono">regras.js</span><br>4. Codificação: <b>UTF-8</b><br>5. Confira a pasta antes de salvar</div>'
    '<div class="small" style="margin-top:10px">Se a sua IA tiver botão de baixar o arquivo, melhor ainda: baixe e mova para a pasta certa.</div>',
    cols='900px 1fr', align='start'), selo='vez', nolegend=True)


def cartao(p):
    chips = f'<div class="chips"><span class="chip">técnica: {p["tecnica"]}</span><span class="chip o">modelo: {p["modelo"]}</span><span class="chip a">onde: {p["onde"]}</span></div>'
    frente = (f'<div class="lbl">necessidade do passo {p["n"]}</div><div class="need">{p["need"]}</div>'
              '<div class="lbl" style="margin-top:6px">está pronto quando</div><ul class="ck">' + ''.join(f'<li>{x}</li>' for x in p['pronto']) + '</ul>'
              + chips + '<div class="hint">escrevam o seu prompt · depois clique para virar ↻</div>')
    leg = '<div class="leg6">' + ''.join(f'<span class="c{i}">{pratica.PARTES[i]}</span>' for i in range(1, 7)) + '</div>'
    verso = (f'<div class="lbl">o prompt que nós usamos</div><button class="btn sm copy">copiar</button>'
             f'<pre class="pr" style="margin-top:14px">{pratica.html(p["prompt"])}</pre><div style="position:absolute;left:36px;right:36px;bottom:18px">{leg}</div>')
    return (f'<div class="abs flipw" style="left:64px;top:190px;width:1400px;height:800px"><div class="flip"><div class="ff">{frente}</div><div class="fb">{verso}</div></div></div>'
            f'<div class="abs" style="left:1500px;top:190px;width:356px"><div class="lbl">tempo</div>{timer(p["min"]).replace("font-size:54px", "")}'
            '<div class="box n p26" style="margin-top:22px;font-size:23px"><b>Antes de virar o cartão:</b><br>1. Leiam a necessidade<br>2. Escrevam o pedido de vocês<br>3. Enviem e vejam o que volta<br>4. Só então comparem com o nosso</div></div>')


for p in pratica.PASSOS:
    add(SEC, f'Passo {p["n"]} · {p["titulo"]}', cartao(p), selo='vez', nolegend=True, nocenter=True)
    if p['n'] == 7:
        add(SEC, 'O prompt-mestre', vc(
            '<div style="display:grid;grid-template-columns:1fr 330px;gap:30px;align-items:start"><div class="box n" style="position:relative"><button class="btn sm copy">copiar</button>'
            f'<pre class="pr" style="font-size:19.5px;line-height:1.36">{pratica.html(pratica.MESTRE)}</pre></div>'
            '<div><div class="lbl" style="margin-bottom:10px">as seis partes</div><div class="leg6" style="flex-direction:column;gap:10px;font-size:23px">' + ''.join(f'<span class="c{i}">{pratica.PARTES[i]}</span>' for i in range(1, 7)) + '</div>'
            '<div class="box o p26" style="margin-top:22px;font-size:23px">Comparem com o que a IA de vocês escreveu no passo 7. O que o de vocês tem a mais? E a menos?</div></div></div>'),
            tag='o conjunto num pedido só', nolegend=True)

add(SEC, 'Passo 9 · Mostrar', two(
    '<ul class="ck"><li>Abram o formulário pelo código ou pelo endereço</li><li>Colem o <b>link</b> do sistema de vocês (quem publicou) ou escrevam o nome da dupla</li><li>Respondam à <b>avaliação</b> do curso: leva dois minutos</li></ul>'
    '<div class="box o p26" style="margin-top:20px">Quem quiser, mostra na frente: abrimos o link no telão.</div>',
    '<div style="display:flex;gap:30px;align-items:center"><div class="qr">código QR<br>do formulário<br>(a inserir)</div><div><div class="lbl">formulário</div><div class="url">[endereço do formulário]</div></div></div>',
    cols='900px 1fr'), selo='vez', nolegend=True)

add(SEC, 'Ao vivo: a IA dirigindo o navegador', vc(
    '<div class="p34"><b>Tarefa:</b> a IA abre a agenda no Chrome, cadastra consultas, tenta criar um conflito e confere o modo celular, sozinha.</div>' + frags([
        'É o mesmo ciclo: reunir contexto, agir, verificar, responder.', 'A verificação deixa de ser "confie em mim" e vira captura de tela.', 'Depende de extensão instalada e do plano: por isso é demonstração.'], f=False)), selo='demo', nolegend=True)

add(SEC, 'Plano B', vc(tbl(['Se acontecer', 'Faça'], [
    ['Não consigo criar conta', 'Junte-se a uma dupla que já entrou, ou tente outra IA da lista'],
    ['A IA diz que atingi o limite', 'Abra outra IA, cole o REGRAS.md e diga em que arquivo parou'],
    ['A página abre em branco', 'Aperte F12, veja a aba Console e cole a mensagem de erro para a IA'],
    ['Os acentos saíram trocados', 'Salve de novo com codificação UTF-8'],
    ['O arquivo virou regras.js.txt', 'Em "Salvar como", escolha o tipo "Todos os arquivos"'],
    ['Caiu a internet', 'Abra o gabarito do kit, leia o código em dupla e rode os testes'],
], widths=['560px', None])), nolegend=True)

# ---------------- L. Fechamento ----------------
SEC = 'Fechamento'
add(SEC, 'Recapitulação', vc(cards([
    ('1', 'A IA prevê texto. Confira conforme o risco.'), ('2', 'Escolha o modelo pela tarefa. Peça com as seis partes.'),
    ('3', 'Agente = modelo + contexto + ferramentas + ciclo + supervisão.'), ('4', 'Vocês construíram, testaram e revisaram um sistema com IA.')], cols=4)), nolegend=True)

add(SEC, 'Para continuar', vc(tbl(['O quê', 'Onde'], [
    ['Como a IA funciona, em vídeos de 5 minutos', 'Canal Claude no YouTube: "What happens when you talk to AI?", "Can you trust what AI tells you?"'],
    ['Um passeio completo por tudo o que um chat de IA faz', 'Andrej Karpathy, "How I use LLMs" (YouTube)'],
    ['Rankings', 'arena.ai/leaderboard · labs.scale.com/leaderboard'],
    ['Ver tokens', 'tiktokenizer.org'],
    ['Guias oficiais de prompt', 'Documentação da Anthropic, da OpenAI e do Google (busque "prompt engineering" + o nome)'],
    ['O material deste curso', '[endereço do repositório ou do kit]'],
], cls='sm', widths=['620px', None])), nolegend=True)

add(SEC, 'Agradecimentos', '''
  <div class="abs p34" style="left:64px;top:230px;width:1790px">Obrigado a quem veio, a quem organizou e a quem apoia a Semana de Tecnologia e IA em Saúde.</div>
  <div class="abs lbl" style="left:64px;top:360px">Realização</div>''' + ''.join(
    f'<div class="abs logo" style="left:{64 + i * 440}px;top:{y}px;width:400px;height:190px;font-size:28px">{n}</div>'
    for (y, nomes) in [(400, ['FMABC'])] for i, n in enumerate(nomes)) + '''
  <div class="abs lbl" style="left:64px;top:630px">Apoio e patrocínio</div>''' + ''.join(
    f'<div class="abs logo" style="left:{64 + i * 440}px;top:670px;width:400px;height:190px;font-size:28px">{n}</div>'
    for i, n in enumerate(['Parque Tecnológico<br>de Santo André (CITE)', 'Prefeitura de<br>Santo André', 'NIACE · FMABC', '[outros apoiadores]'])),
    nolegend=True, nocenter=True)

add(SEC, 'Glossário', '<div class="abs" id="glossSlide" style="left:64px;top:200px;width:1790px;columns:3;column-gap:50px;font-size:22px;line-height:1.35"></div>',
    init='glossSlide', nolegend=True, nocenter=True)

add(SEC, 'Contato', vc(
    '<div class="big">Dúvidas depois da aula?</div>'
    '<div class="p34" style="margin-top:40px"><b class="orange" style="display:inline-block;width:140px">03/12</b> Prof. Dr. Jorge de O. Echeimberg · [e-mail]<br>'
    '<span style="display:inline-block;width:140px"></span> João Henrique Teixeira · [e-mail]</div>'
    '<div class="p34" style="margin-top:24px"><b class="orange" style="display:inline-block;width:140px">04/12</b> Prof. Me. Raphael Prado Ruiz · [e-mail]</div>', width=1500), nolegend=True)

# kit/PROMPTS.md sai da mesma fonte dos cartões
(RAIZ / 'kit' / 'PROMPTS.md').write_text(pratica.markdown(), encoding='utf-8')
