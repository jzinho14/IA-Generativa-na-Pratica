"""Funções de montagem dos slides e lista de termos (glossário)."""
import html as _h
import json

# chave: [como aparece, nome curto, definição de uma frase]
G = {
    'modelo':   ['modelo', 'o "cérebro" da IA', 'O programa treinado que gera o texto. Cada IA oferece vários, mais rápidos ou mais capazes.'],
    'token':    ['token', 'pedaço de texto', 'Pedaço de palavra que o modelo lê e escreve. Em média, cerca de quatro letras.'],
    'id':       ['ID', 'número do token', 'O número que representa cada token. O modelo só enxerga esses números.'],
    'contexto': ['contexto', 'o que a IA está vendo agora', 'Tudo o que está na conversa neste momento: mensagens, arquivos, resultados de busca e instruções.'],
    'janela':   ['janela de contexto', 'tamanho máximo do contexto', 'O limite de tokens que o modelo consegue considerar de uma vez. É a memória de trabalho dele.'],
    'corte':    ['data de corte', 'até quando o modelo "leu"', 'O ponto em que o treino terminou. O que aconteceu depois, o modelo só sabe se buscar.'],
    'treino':   ['treino', 'como o modelo aprendeu', 'O processo de ler muito texto prevendo a continuação, até ficar bom nisso.'],
    'prompt':   ['prompt', 'o seu pedido', 'O texto que você entrega à IA: a pergunta, as instruções e o material de apoio.'],
    'aluc':     ['alucinação', 'invenção plausível', 'Quando a IA afirma, com segurança, algo que não é verdade.'],
    'baju':     ['bajulação', 'dizer o que você quer ouvir', 'Tendência de concordar com quem pergunta, mesmo quando a pessoa está errada.'],
    'temp':     ['temperatura', 'grau de sorteio', 'Controle que deixa a escolha da próxima palavra mais previsível (baixa) ou mais variada (alta).'],
    'racio':    ['raciocínio', 'o modo "pensar"', 'Modo em que o modelo trabalha o problema passo a passo antes de responder. Custa tempo e tokens.'],
    'ferr':     ['ferramenta', 'ação que a IA pode pedir', 'Recurso externo que o modelo aciona: busca, leitura de arquivo, execução de código, navegador.'],
    'agente':   ['agente', 'IA que trabalha em ciclo', 'Um modelo com contexto, ferramentas e um ciclo de trabalho: reúne informação, age, verifica e responde.'],
    'subag':    ['subagente', 'ajudante com tarefa própria', 'Uma cópia do modelo que recebe um pedaço do trabalho e devolve só o resultado.'],
    'skill':    ['skill', 'instrução reutilizável', 'Um arquivo que ensina a IA a fazer uma tarefa do seu jeito. Só é carregado quando o assunto aparece.'],
    'plugin':   ['plugin', 'pacote de skills e conexões', 'Uma pasta que junta skills, conexões e outras peças para instalar de uma vez.'],
    'api':      ['API', 'porta para programas', 'O caminho pelo qual um programa, e não uma pessoa, envia pedidos ao modelo e recebe respostas.'],
    'mcp':      ['MCP', 'tomada padrão', 'Protocolo aberto que liga aplicativos de IA a ferramentas e dados, como uma porta USB-C.'],
    'conector': ['conector', 'ligação pronta com um serviço', 'Uma conexão já configurada entre a IA e um serviço, como agenda, arquivos ou uma base científica.'],
    'bench':    ['benchmark', 'prova para modelos', 'Conjunto fixo de tarefas usado para comparar modelos com a mesma régua.'],
    'margem':   ['±', 'margem de erro', 'A faixa em que a nota verdadeira provavelmente está. Margens que se sobrepõem indicam empate.'],
    'lgpd':     ['LGPD', 'lei de proteção de dados', 'A lei brasileira que regula o uso de dados pessoais. Dados de saúde são tratados como sensíveis.'],
    'injecao':  ['injeção de prompt', 'ordem escondida', 'Texto plantado numa página ou arquivo para fazer a IA obedecer a quem o escreveu.'],
    'local':    ['localStorage', 'gaveta do navegador', 'Espaço em que uma página guarda dados no próprio navegador, sem servidor.'],
    'pages':    ['GitHub Pages', 'hospedagem de páginas', 'Serviço do GitHub que publica na internet os arquivos de um repositório.'],
}

SELOS = {'demo': 'Demonstração', 'vez': 'Sua vez', 'ilu': 'Ilustrativo',
         'dado': 'Dados de 02/12/2026', 'ver': 'Muda com frequência'}
SLIDES = []


def T(k, txt=None):
    """Marca um termo do glossário."""
    return f'<i data-s="{k}">{txt or G[k][0]}</i>'


RODAPE = '<div class="rod" aria-hidden="true"><i class="lgi lg-fmabc"></i><i class="lgi lg-niace"></i></div>'


def add(sec, title, body, tag='', init='', cls='', nolegend=False, selo=None, nocenter=False, raw=False, rodape=True):
    attrs = f' data-sec="{sec}" class="slide{" " + cls if cls else ""}"'
    if init:
        attrs += f' data-init="{init}"'
    if nolegend:
        attrs += ' data-nolegend'
    if nocenter:
        attrs += ' data-nocenter'
    if raw and title:
        attrs += f' data-title="{title}"'
    selos = selo if isinstance(selo, (list, tuple)) else ([selo] if selo else [])
    sel = ''.join(f'<div class="selo {s}" style="right:{64 + i * 300}px">{SELOS[s]}</div>' for i, s in enumerate(selos))
    head = '' if raw else f'<h2 class="t">{title}{(" <span class=tag>· " + tag + "</span>") if tag else ""}</h2>'
    rod = RODAPE if rodape else ''
    SLIDES.append(f'<section{attrs}>\n{head}{sel}\n{body}\n{rod}<div class="pg"></div>\n</section>')


def vc(inner, left=64, width=1790, style=''):
    return f'<div class="abs vc" style="left:{left}px;width:{width}px;{style}">{inner}</div>'


def two(left, right, cols='820px 1fr', gap=60, align='center'):
    return vc(f'<div class="g2" style="grid-template-columns:{cols};gap:{gap}px;align-items:{align}"><div>{left}</div><div>{right}</div></div>')


def cards(items, cols=3, f=False):
    out = []
    for i, (h, p) in enumerate(items):
        o = ' o' if i % 2 else ''
        out.append(f'<div class="card{o}{" f" if f else ""}"><div class="rule{o}"></div><h3>{h}</h3><p>{p}</p></div>')
    return f'<div class="gc" style="grid-template-columns:repeat({cols},1fr)">{"".join(out)}</div>'


CORES = ['#0B2545', '#087F98', '#E8930C', '#6A3FA0', '#4D7C0F', '#B0256B']


def frags(items, f=True, start=0):
    return ''.join(f'<div class="{"f " if f else ""}mbox" style="border-color:{CORES[(i + start) % 6]}">{t}</div>' for i, t in enumerate(items))


def tbl(head, rows, cls='', widths=None):
    cg = ''
    if widths:
        cg = '<colgroup>' + ''.join(f'<col style="width:{w}">' for w in widths) + '</colgroup>'
    th = ''.join(f'<th>{h}</th>' for h in head)
    trs = ''.join('<tr>' + ''.join(f'<td>{c}</td>' for c in r) + '</tr>' for r in rows)
    return f'<table class="tbl {cls}">{cg}<tr>{th}</tr>{trs}</table>'


def pick(items, side=False, bw=520, col=True, none=False, minh=360):
    """items: [(rótulo, html do painel)]. side=True põe os botões à esquerda."""
    bs = ''.join(f'<button class="pb{" col" if col and side else ""}" data-k="{i}">{lab}</button>' for i, (lab, _) in enumerate(items))
    ps = ''.join(f'<div class="pp panel" data-k="{i}" style="min-height:{minh}px">{p}</div>' for i, (_, p) in enumerate(items))
    nn = ' data-none' if none else ''
    if side:
        return f'<div class="pick g2"{nn} style="grid-template-columns:{bw}px 1fr;gap:40px;align-items:start"><div class="pbs" style="flex-direction:column">{bs}</div><div>{ps}</div></div>'
    return f'<div class="pick"{nn}><div class="pbs" style="margin-bottom:24px">{bs}</div>{ps}</div>'


def kv(pairs):
    return '<div class="kv">' + ''.join(f'<b>{k}</b><div>{v}</div>' for k, v in pairs) + '</div>'


def slider(label, mn, mx, val, step=1, w=420, lw=300):
    return (f'<div class="ctl" style="margin-top:16px"><span class="lbl" style="width:{lw}px">{label}</span>'
            f'<input type="range" min="{mn}" max="{mx}" step="{step}" value="{val}" style="width:{w}px"><span class="readout"></span></div>')


def esc(s):
    return _h.escape(s, quote=True)


def attr_json(obj):
    return esc(json.dumps(obj, ensure_ascii=False))


def timer(minutes):
    return (f'<div class="timer" data-min="{minutes}"><span class="tv"></span>'
            f'<button class="btn sm tgo">▶ iniciar</button><button class="btn sm o trs">⟲</button></div>')
