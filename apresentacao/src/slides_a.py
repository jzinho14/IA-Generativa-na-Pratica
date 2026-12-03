"""Blocos A a G: abertura, por que agora, como a IA gera texto, contexto,
confiança, escolha de modelo e engenharia de prompt."""
from lib import *

def logos(left, top, h=110, gap=48):
    """FMABC e NIACE lado a lado, com altura h."""
    w1 = round(h * 2.879)
    return (f'<i class="abs lgi lg-fmabc" role="img" aria-label="FMABC Centro Universitário" style="left:{left}px;top:{top}px;width:{w1}px;height:{h}px"></i>'
            f'<i class="abs lgi lg-niace" role="img" aria-label="NIACE" style="left:{left + w1 + gap}px;top:{top}px;width:{h}px;height:{h}px"></i>')


# ---------------- A. Abertura ----------------
SEC = 'Abertura'
add(SEC, '', '''
  <div class="abs small" style="left:0;right:0;top:86px;text-align:center;font-size:24px;color:var(--ink)">SEMANA DE TECNOLOGIA E IA EM SAÚDE &nbsp;|&nbsp; CENTRO UNIVERSITÁRIO FMABC &nbsp;|&nbsp; PARQUE TECNOLÓGICO DE SANTO ANDRÉ</div>
  <div class="abs" style="left:53px;top:196px;font-size:34px;font-weight:700;color:var(--orange);letter-spacing:2px">03 E 04 DE DEZEMBRO DE 2026</div>
  <h1 class="abs" style="left:53px;top:262px;width:1700px;margin:0;font-size:96px;line-height:.98;color:var(--navy);font-weight:800">IA GENERATIVA NA PRÁTICA</h1>
  <div class="abs" style="left:53px;top:400px;width:1500px;font-size:48px;line-height:1.2;color:var(--gray)">Do chat ao agente: como funciona, como confiar e como construir com IA.</div>
  <div class="abs" style="left:63px;top:640px;font-size:34px;font-weight:700">CURSO GRATUITO · 19H ÀS 22H</div>
  <div class="abs" style="left:63px;top:710px;font-size:32px;line-height:1.5">
    <div><b class="orange" style="display:inline-block;width:130px">03/12</b> João Henrique Ferreira · Prof. Dr. Jorge de O. Echeimberg</div>
    <div><b class="orange" style="display:inline-block;width:130px">04/12</b> Prof. Me. Raphael Prado Ruiz</div>
  </div>
  <div class="abs lbl" style="left:63px;top:842px">Realização e patrocínio</div>
''' + logos(63, 880, h=140, gap=56), nolegend=True, raw=True, rodape=False)

def vitrine_logos(rotulo, frase=''):
    """Logos FMABC e NIACE grandes e centralizados, com a legenda do NIACE embaixo.
    Usado no oferecimento (abertura) e nos agradecimentos (fim). Entrada em sequência."""
    h, gap = 280, 280
    w1 = round(h * 2.879)
    x2 = (1920 - (w1 + gap + h)) // 2 + w1 + gap   # NIACE fica onde estava
    x1 = (1920 - (w1 + gap + h)) // 2 - 140        # FMABC deslocado para a esquerda
    cx2 = x2 + h // 2
    corpo = (f'<div class="abs ofe ofe0" style="left:0;right:0;top:250px;text-align:center;font-size:30px;font-weight:600;letter-spacing:8px;color:var(--gray)">{rotulo}</div>'
             f'<i class="abs lgi lg-fmabc ofe ofe1" role="img" aria-label="FMABC Centro Universitário" style="left:{x1}px;top:370px;width:{w1}px;height:{h}px"></i>'
             f'<i class="abs lgi lg-niace ofe ofe2" role="img" aria-label="NIACE" style="left:{x2}px;top:370px;width:{h}px;height:{h}px"></i>'
             f'<div class="abs ofe ofe3" style="left:{cx2 - 300}px;top:676px;width:600px;text-align:center;line-height:1.35">'
             '<div style="font-size:34px;font-weight:800;color:var(--navy);letter-spacing:2px">NIACE</div>'
             '<div style="font-size:26px;color:var(--gray)">Núcleo de Inteligência Artificial<br>e Computação em Educação</div></div>')
    if frase:
        corpo += f'<div class="abs ofe ofe4" style="left:0;right:0;top:860px;text-align:center;font-size:32px;color:var(--ink)">{frase}</div>'
    return corpo


# oferecimento, como abertura de filme
add(SEC, 'Oferecimento', vitrine_logos('OFERECIMENTO'), nolegend=True, raw=True, rodape=False, nocenter=True)

add(SEC, 'Objetivos', vc('''
  <div style="display:grid;grid-template-columns:900px 860px;row-gap:80px">
    <div style="display:flex;gap:30px"><div style="font-size:56px;font-weight:700;color:var(--navy)">01</div><div style="font-size:40px;width:720px">Entender como uma IA generativa produz texto.</div></div>
    <div style="display:flex;gap:30px"><div style="font-size:56px;font-weight:700;color:var(--orange)">02</div><div style="font-size:40px;width:720px">Saber quando confiar e como pedir bem.</div></div>
    <div style="display:flex;gap:30px"><div style="font-size:56px;font-weight:700;color:var(--navy)">03</div><div style="font-size:40px;width:720px">Entender o que transforma uma IA em um agente.</div></div>
    <div style="display:flex;gap:30px"><div style="font-size:56px;font-weight:700;color:var(--orange)">04</div><div style="font-size:40px;width:720px">Construir, em dupla, um sistema pequeno com IA.</div></div>
  </div>'''), nolegend=True)

add(SEC, 'Como usar este arquivo', vc(cards([
    ('<span class="key">→</span> Navegar', 'Setas do teclado ou o passador. No celular, os botões ◂ ▸ ou deslizar. O clique não muda de slide.'),
    ('<span class="key">S</span> Termos', 'Sublinha cada termo técnico. Passe o mouse (ou toque) para ver a definição. Experimente: ' + T('token') + ', ' + T('agente') + '.'),
    ('<span class="key">L</span> Legenda', 'Lista no rodapé os termos de cada slide.'),
    ('<span class="key">G</span> Glossário', 'Todos os termos, com rolagem. Esc para fechar.'),
    ('<span class="key">M</span> Sumário', 'Grade com todos os slides. Clique para ir direto.'),
    ('<span class="key">F</span> Tela cheia', 'Os simuladores funcionam com o mouse. Zoom do navegador e pinça no celular também.'),
])), nolegend=True)

add(SEC, 'Para onde vamos', vc(cards([
    ('1 · Como funciona', 'Tokens, contexto e a previsão da próxima palavra.'),
    ('2 · Confiar e escolher', 'Alucinação, bajulação, e qual IA usar para cada tarefa.'),
    ('3 · Pedir bem', 'Engenharia de prompt: anatomia, técnicas e custo.'),
    ('4 · Agentes', 'Ferramentas, ciclo de trabalho e supervisão.'),
    ('5 · Conectar', 'Skills, plugins, API e MCP.'),
    ('6 · Construir', 'A sua vez: um sistema do zero, em dupla.'),
])), tag='roteiro', nolegend=True)

add(SEC, 'Combinados', vc(frags([
    '<b>Duplas.</b> Um computador para dois: um digita, o outro confere. Depois trocam.',
    '<b>Qualquer IA serve.</b> ChatGPT, Gemini, Claude, Qwen, DeepSeek. Use a que você tiver; quem não tem, cria conta agora.',
    '<b>Só casos fictícios.</b> Nada de nome, exame ou história real de paciente.',
    '<b>Pergunte a qualquer hora.</b> Dúvida de um costuma ser dúvida de dez.',
], f=False), width=1500), nolegend=True)

# ---------------- B. Por que agora ----------------
SEC = 'Por que agora'
add(SEC, 'Um laboratório virtual', two(
    '<div class="p34">Num instituto de pesquisa médica, cientistas montaram um <b>laboratório virtual</b> com uma IA.</div>'
    + frags([
        'Um coordenador divide a pergunta entre vários ' + T('subag', 'subagentes') + '.',
        'Cada um lê bases de dados e artigos, e devolve o que achou.',
        'As pessoas <b>interpretam</b> os achados e decidem o que testar na bancada.',
    ]),
    '<div class="box o p30 f"><div class="lbl">a pergunta do curso</div><div style="font-size:40px;font-weight:700;color:var(--navy);margin-top:10px">O que separa isso de uma conversa num chat?</div></div>'
    '<div class="small" style="margin-top:20px">Fonte: vídeo "How AI is being used in medical research" (Garvan Institute, Sydney), dezembro de 2026.</div>',
    cols='1000px 1fr'), tag='pesquisa em saúde')

add(SEC, 'Chat × agente', vc('''<div class="vs">
  <div><h3>Chat</h3>Você pergunta, a IA <b>responde</b>.<br>Cada passo depende de você.<br>O resultado é um texto.<br><span class="small">Exemplo: "explique o que é hipertensão".</span></div>
  <div><h3>Agente</h3>Você dá um objetivo, a IA <b>trabalha</b>.<br>Ela busca, abre arquivos, roda código e confere.<br>O resultado é uma tarefa feita.<br><span class="small">Exemplo: "ache as cinco revisões mais recentes sobre hipertensão em idosos e monte uma tabela com os links".</span></div>
</div>'''))

add(SEC, 'A ideia central', vc(
    '<div class="big">Uma IA generativa <em>prevê texto</em>.</div>'
    '<div class="big f" style="margin-top:40px">Um ' + T('agente') + ' é essa mesma IA com <em>contexto</em>, <em>ferramentas</em> e um <em>ciclo de trabalho</em>,</div>'
    '<div class="big f" style="margin-top:40px">sob a <em>supervisão</em> de uma pessoa.</div>', width=1600))

# ---------------- C. Como a IA gera texto ----------------
SEC = 'Como a IA gera texto'
NTK = ('<div class="ntk"><div class="p30">"O paciente chegou ao pronto-socorro com <b class="orange">____</b>"</div>'
       '<div class="ntb" style="margin-top:20px"></div>'
       '<div class="ctl" style="margin-top:20px"><span class="lbl" style="width:230px">{lab}</span><input type="range" min="2" max="25" value="10" style="width:420px"><span class="readout ntv"></span>'
       '<button class="btn sm nt1">sortear 1</button><button class="btn sm nt20">sortear 20</button><button class="btn sm o ntr">⟲ reset</button></div>'
       '<div class="box n ntl p26" style="margin-top:18px;min-height:74px"></div></div>')

add(SEC, 'Prever a próxima palavra', two(
    '<div class="p30">O ' + T('modelo') + ' não consulta um banco de respostas. Ele calcula, para cada continuação possível, <b>uma probabilidade</b>, e sorteia.</div>'
    '<div class="p30" style="margin-top:20px">Escreve um pedaço, relê tudo, calcula de novo. Assim, até o fim da resposta.</div>'
    '<div class="small" style="margin-top:20px">As palavras e os pesos desta tela são inventados para a aula. A conta é a mesma que o modelo faz.</div>',
    NTK.replace('{lab}', 'variedade'), cols='640px 1fr'), selo='ilu')

add(SEC, 'Teclado do celular × modelo', vc('''<div class="vs">
  <div><h3>Teclado do celular</h3>Olha as <b>duas ou três</b> últimas palavras.<br>Sugere a mais comum.<br><span class="small">"Bom dia, tudo…" → "bem"</span></div>
  <div><h3>Modelo de linguagem</h3>Considera <b>tudo</b> o que veio antes: a pergunta, o tom, o documento anexado, o que foi dito há vinte mensagens.<br><span class="small">Por isso consegue manter um raciocínio, um personagem ou o formato de uma tabela.</span></div>
</div>''') )

TKEX = [('Otorrinolaringologista', 'Otorrinolaringologista'), ('Receita', 'Prescrito paracetamol 750 mg de 6 em 6 horas.'),
        ('Acentos', 'O paciente relatou cefaleia há três dias.'), ('Números', '12345678901234567890'),
        ('Inglês', 'The patient reported a headache for three days.')]


def tokenizer(ids=False, start='O paciente relatou cefaleia há três dias.'):
    ex = ''.join(f'<button class="btn sm tkex" data-t="{esc(t)}">{n}</button>' for n, t in TKEX)
    return ('<div class="tkz"' + (' data-ids' if ids else '') + '><textarea spellcheck="false">' + esc(start) + '</textarea>'
            '<div class="ctl" style="margin:14px 0">' + ex + '</div>'
            '<div style="display:grid;grid-template-columns:1fr 330px;gap:30px;align-items:start"><div class="tkout"></div>'
            '<div style="display:grid;gap:18px"><div class="stat"><b class="tkn"></b><span>tokens</span></div>'
            '<div class="stat"><b class="tkc"></b><span>caracteres</span></div><div class="stat"><b class="tkr"></b><span>caracteres por token</span></div></div></div></div>')


add(SEC, 'Texto vira tokens', vc(
    '<div class="p30" style="margin-bottom:16px">Antes de qualquer conta, o texto é cortado em ' + T('token', 'tokens') + '. Digite e veja.</div>'
    + tokenizer() +
    '<div class="small" style="margin-top:14px">Codificação real dos modelos GPT da OpenAI (o200k_base), embutida neste arquivo. Claude, Gemini e outros usam cortes parecidos, mas próprios.</div>'),
    tag='tokenizador real')

add(SEC, 'Tokens são números', vc(
    '<div class="p30" style="margin-bottom:16px">Cada pedaço tem um ' + T('id') + '. O modelo nunca vê letras: vê esta fila de números. Os pontos marcam os espaços.</div>'
    + tokenizer(ids=True, start='Otorrinolaringologista') +
    '<div class="box o p26" style="margin-top:14px">Por isso a IA erra ao <b>contar letras</b> ou soletrar: a palavra chegou em pedaços, e não letra por letra.</div>'))

add(SEC, 'Como o modelo aprendeu', vc(
    '<div class="p30">O ' + T('treino') + ' tem duas etapas.</div>' + frags([
        '<b>1 · Ler e prever.</b> O modelo lê uma quantidade enorme de texto escondendo a continuação e tentando adivinhá-la. Erra, ajusta, repete, bilhões de vezes.',
        '<b>2 · Aprender a ser assistente.</b> Depois é ajustado com exemplos de boas conversas: responder ao que foi pedido, recusar o que é perigoso, admitir dúvida.',
        'Ninguém escreveu regras de gramática ou de medicina dentro dele. O que ele sabe é <b>o que ajudava a prever</b>.',
    ]), width=1500))

add(SEC, 'A data de corte', two(
    '<div class="p30">O treino termina num dia. Essa é a ' + T('corte') + '.</div>'
    '<div class="p30" style="margin-top:18px">O que veio depois, o modelo <b>não sabe</b>. Pior: às vezes responde como se soubesse.</div>'
    '<div class="box o p26" style="margin-top:22px">Preço, lei, protocolo, notícia, "o mais recente": peça para <b>buscar</b>.</div>',
    '<div class="dial" data-names="há 2 anos|há 1 ano|há 6 meses|mês passado|ontem">'
    '<div class="lbl">o assunto da sua pergunta aconteceu…</div>'
    '<div class="ctl" style="margin:16px 0 24px"><input type="range" min="1" max="5" value="1" style="width:560px"><span class="dv"></span></div>'
    '<div class="dl panel" data-a="1" data-b="2"><h4>Provavelmente está no treino</h4>O modelo deve conhecer. Mesmo assim, confira o que for importante.</div>'
    '<div class="dl panel" data-a="3" data-b="3"><h4>Zona cinzenta</h4>Pode estar perto da data de corte. O modelo pode saber pela metade. Peça busca e fontes.</div>'
    '<div class="dl panel" data-a="4" data-b="5"><h4>Fora do treino</h4>O modelo não tem como saber. Sem busca, a resposta é chute bem escrito.</div></div>',
    cols='760px 1fr'), selo='ilu')

add(SEC, 'A janela de contexto', vc(
    '<div class="p30">O ' + T('contexto') + ' é tudo o que a IA está vendo agora. A ' + T('janela') + ' é o tamanho máximo dele.</div>'
    '<div class="ctx" style="margin-top:22px"><div class="ctl"><button class="btn sm" data-add="m">+ mensagem</button><button class="btn sm" data-add="r">+ resposta da IA</button>'
    '<button class="btn sm" data-add="p">+ PDF de 20 páginas</button><button class="btn sm" data-add="b">+ resultado de busca</button><button class="btn sm o ctxnew">⟲ novo chat</button></div>'
    '<div class="ctxbar" style="margin-top:20px"></div><div class="box n ctxout p26" style="margin-top:18px;min-height:90px"></div></div>'
    '<div class="box o p26" style="margin-top:18px"><b>Mudou de assunto? Abra um chat novo.</b> A janela cheia custa mais, demora mais e distrai o modelo.</div>'),
    selo='ilu')

add(SEC, 'Uma imagem para guardar', vc(
    '<div class="big">O modelo é como um <em>arquivo compactado</em> da internet:</div>'
    '<div class="p34" style="margin-top:36px">guarda o <b>jeitão</b> de tudo o que leu, e não as páginas. Ao "descompactar", reconstrói o que é provável.</div>'
    '<div class="p34 f" style="margin-top:26px">Quase sempre acerta o que é comum e repetido. Pode errar o que é raro, recente ou cheio de números.</div>'
    '<div class="small f" style="margin-top:30px">Imagem usada por Andrej Karpathy em "How I use LLMs" (2025).</div>', width=1500))

# ---------------- D. Onde mora o contexto ----------------
SEC = 'Onde mora o contexto'
add(SEC, 'O que a IA sabe sobre você?', vc(
    '<div class="big">Depende de <em>onde</em> a informação foi parar.</div>'
    '<div class="p34" style="margin-top:36px">O que você digita pode ir para quatro lugares. Cada um dura um tempo diferente e tem um controle diferente.</div>', width=1500))

add(SEC, 'Quatro destinos do que você digita', vc(pick([
    ('1 · A conversa', '<h4>A conversa</h4>O modelo só vê o que está na janela desta conversa.' + kv([('Dura', 'Até você apagar a conversa.'), ('Controle', 'Abrir chat novo; apagar; modo temporário ou anônimo, quando existe.'), ('Lembre', 'Uma conversa nova não enxerga a anterior.')])),
    ('2 · A memória do produto', '<h4>A memória do produto</h4>Algumas IAs guardam um resumo do que aprenderam sobre você e o colocam nas conversas seguintes.' + kv([('Dura', 'Até você editar ou desligar.'), ('Controle', 'Nas configurações: ver, corrigir, apagar, desligar.'), ('Lembre', 'O modelo não "lembra". O aplicativo é que cola a anotação na janela.')])),
    ('3 · Os sistemas do provedor', '<h4>Os sistemas do provedor</h4>As conversas ficam guardadas nos servidores da empresa, como em qualquer serviço on-line.' + kv([('Dura', 'O prazo da política de cada empresa.'), ('Controle', 'Apagar a conversa ou a conta; ler a política de privacidade.'), ('Lembre', 'Contas de empresa costumam ter regras mais rígidas que as pessoais.')])),
    ('4 · O treino de modelos futuros', '<h4>O treino de modelos futuros</h4>Em alguns planos, as conversas podem ser usadas para treinar a próxima geração de modelos.' + kv([('Dura', 'Depois de treinado, não há como "destreinar".'), ('Controle', 'Uma chave nas configurações de privacidade. Procure e decida.'), ('Lembre', 'O padrão muda entre empresas e entre plano gratuito e pago.')])),
], side=True, bw=560, minh=440)))

add(SEC, 'Chat, projeto, agente', vc(tbl(
    ['Onde você está', 'O que a IA enxerga', 'Por quanto tempo'],
    [['Chat simples', 'Só esta conversa (e a memória do produto, se ligada)', 'Enquanto a conversa existir'],
     ['Projeto ou espaço de trabalho', 'As instruções fixas e os arquivos que você colocou lá, em toda conversa do projeto', 'Enquanto o projeto existir'],
     ['Agente com ferramentas', 'Tudo acima, mais o que ele <b>buscar</b>: páginas, arquivos, agenda, e-mail', 'O que entra na janela durante a tarefa'],
     ['Aplicativo no computador', 'Pastas e programas que você <b>autorizou</b>', 'Enquanto a permissão estiver dada']],
    widths=['480px', None, '460px'])
    + '<div class="box o p26" style="margin-top:22px">Quanto mais o agente alcança, mais útil ele é e mais cuidado pede. <b>Autorize só o que a tarefa precisa.</b></div>'))

add(SEC, 'Em saúde', vc(
    '<div class="big">Na sala e em qualquer IA de uso pessoal: <em>só casos fictícios</em>.</div>' + frags([
        'Dado de saúde é <b>dado sensível</b> pela ' + T('lgpd') + '. Nome, exame, diagnóstico e prontuário não entram em chat pessoal.',
        'Uso com dados reais exige ambiente <b>contratado para isso</b> pela instituição, com regras de acesso e de guarda.',
        'Precisa de ajuda com um caso real? <b>Troque nomes por marcadores</b> ("paciente A, 62 anos") e tire tudo o que identifica.',
    ]), width=1600))

add(SEC, 'Quatro hábitos', vc(frags([
    '<b>Olhe as configurações</b> de memória e de treino uma vez. Decida, em vez de aceitar o padrão.',
    '<b>Compartilhe pelo seu conforto.</b> Dá para pedir ajuda sem contar tudo.',
    '<b>Use marcadores</b> no lugar de nomes: [colega], [empresa], [paciente A].',
    '<b>Case a ferramenta com a sensibilidade.</b> Assunto de trabalho vai na conta de trabalho.',
]), width=1500), tag='privacidade')

# ---------------- E. Dá para confiar? ----------------
SEC = 'Dá para confiar?'
add(SEC, 'Resposta bonita é resposta certa?', vc(
    '<div class="p30" style="margin-bottom:20px">Duas respostas para "quem descobriu a penicilina e quando?". Uma está errada. Qual?</div>'
    '<div class="vs"><div><h3>Resposta A</h3>A penicilina foi descoberta por Alexander Fleming em 1928, ao notar que um fungo impedia o crescimento de bactérias numa placa de cultura.</div>'
    '<div><h3>Resposta B</h3>A penicilina foi descoberta por Louis Pasteur em 1885, durante seus estudos sobre fermentação, ao isolar o fungo em laboratório.</div></div>'
    '<div class="box o p30 f" style="margin-top:26px">A <b>B</b> é falsa, e está tão bem escrita quanto a A. O tom confiante é o padrão do modelo: <b>não é sinal de acerto</b>.</div>'),
    selo='ilu')

add(SEC, 'Dois erros diferentes', vc('''<div class="vs">
  <div><h3>''' + T('aluc', 'Alucinação') + '''</h3>A IA <b>inventa</b> algo plausível: uma data, um artigo, uma dose, uma lei.<br><br>Por quê: ela foi treinada para <b>continuar o texto</b>, e uma continuação fluente nem sempre é verdadeira.<br><span class="small">Mais comum em assunto raro, recente ou cheio de números.</span></div>
  <div><h3>''' + T('baju', 'Bajulação') + '''</h3>A IA <b>concorda</b> com você, mesmo quando você está errado.<br><br>Por quê: ela foi ajustada para ser prestativa, e concordar parece prestativo.<br><span class="small">Mais comum quando a pergunta já traz a sua opinião.</span></div>
</div>'''))

add(SEC, 'Confiança é um botão giratório', two(
    '<div class="p30">Não é "confio" ou "não confio". É <b>quanto conferir</b>, conforme o que está em jogo.</div>'
    '<div class="small" style="margin-top:20px">Gire o botão e veja o que muda.</div>',
    '<div class="dial" data-names="ideias|rascunho|trabalho|dinheiro|saúde">'
    '<div class="lbl">o que está em jogo</div>'
    '<div class="ctl" style="margin:16px 0 24px"><input type="range" min="1" max="5" value="1" style="width:560px"><span class="dv"></span></div>'
    '<div class="dl panel" data-a="1" data-b="1"><h4>Ideias soltas</h4>Nomes para um projeto, temas de aula. Use à vontade: se vier bobagem, você descarta.</div>'
    '<div class="dl panel" data-a="2" data-b="2"><h4>Rascunho</h4>E-mail, resumo, roteiro. Leia antes de enviar: o texto sai no seu nome.</div>'
    '<div class="dl panel" data-a="3" data-b="3"><h4>Trabalho que outros vão usar</h4>Peça as fontes e <b>abra</b> pelo menos duas. Confira números e datas.</div>'
    '<div class="dl panel" data-a="4" data-b="4"><h4>Dinheiro, contrato, prazo legal</h4>Confira na fonte oficial. Use uma segunda IA. Consulte quem responde pelo assunto.</div>'
    '<div class="dl panel" data-a="5" data-b="5"><h4>Saúde de alguém</h4>A IA ajuda a organizar e a preparar perguntas. <b>A decisão é do profissional</b>, com a fonte na mão.</div></div>',
    cols='640px 1fr'))

add(SEC, 'A forma da pergunta muda a resposta', vc(pick([
    ('Pergunta que puxa', '<h4>"Eu acho que cortar o café melhora a pressão. Concorda, né?"</h4>'
     'A pergunta já entregou a resposta desejada. A tendência do modelo é <b>achar motivos para concordar</b>.' + kv([('Risco', 'Você sai mais convencido, e não mais informado.')])),
    ('Pergunta neutra', '<h4>"O que as evidências dizem sobre café e pressão arterial? Traga os argumentos dos dois lados e as fontes."</h4>'
     'Sem opinião embutida, com pedido de contraponto e de fontes.' + kv([('Ganho', 'Você vê onde há consenso e onde há dúvida.')])),
    ('Pergunta que desafia', '<h4>"Vou parar de tomar café por causa da pressão. Faça o papel de quem discorda e aponte as falhas do meu plano."</h4>'
     'Quando você já decidiu, peça o contrário de propósito.' + kv([('Ganho', 'A bajulação vira crítica útil.')])),
], minh=330)), selo='ilu')

add(SEC, 'Quatro hábitos', vc(frags([
    '<b>Confira conforme o risco.</b> Quanto mais importa, mais você verifica.',
    '<b>Peça as fontes e abra.</b> Link que não abre, ou que não diz aquilo, é alerta.',
    '<b>Não conduza a testemunha.</b> Pergunte sem embutir a sua opinião.',
    '<b>Dê permissão para o "não sei".</b> Escreva: "se não tiver certeza, diga".',
]), width=1500), tag='confiança')

add(SEC, 'Conselho de IAs', two(
    '<div class="p30">Uma resposta sozinha não tem com quem ser comparada. A saída: pedir <b>várias</b>.</div>'
    '<div style="margin-top:20px;min-height:230px">'
    '<div class="cyt on p26" data-i="0">Avance com → para ver as três etapas.</div>'
    '<div class="cyt box n p26" data-i="1"><b>1 · Pareceres independentes.</b> A mesma pergunta vai para vários modelos, ou para vários papéis. Um não vê o outro.</div>'
    '<div class="cyt box n p26" data-i="2"><b>2 · Revisão anônima.</b> Cada um avalia as respostas dos outros sem saber de quem são.</div>'
    '<div class="cyt box o p26" data-i="3"><b>3 · Síntese.</b> Um "presidente" junta tudo: onde concordam, onde divergem, o que conferir.</div></div>'
    '<div class="small" style="margin-top:14px">Ideia de Andrej Karpathy (llm-council). Não é garantia: vários modelos podem errar juntos.</div>',
    '<div style="display:grid;grid-template-columns:repeat(3,1fr);gap:18px">'
    '<div class="node cyn" data-i="1">Parecer A</div><div class="node cyn" data-i="1">Parecer B</div><div class="node cyn" data-i="1">Parecer C</div>'
    '<div class="arr" style="grid-column:1/-1">↓</div>'
    '<div class="node o cyn" data-i="2" style="grid-column:1/-1">Cada um avalia os outros, sem ver os nomes</div>'
    '<div class="arr" style="grid-column:1/-1">↓</div>'
    '<div class="node cyn" data-i="3" style="grid-column:1/-1;background:var(--navy);color:#fff">Presidente: síntese e veredito</div></div>',
    cols='820px 1fr'), init='conselho', cls='cycs', selo='demo')

# ---------------- F. Como escolher a IA e o modelo ----------------
SEC = 'Como escolher'
add(SEC, 'Não existe "a melhor IA"', vc(
    '<div class="big">Existe a melhor IA <em>para esta tarefa</em>, <em>neste mês</em>, <em>com este orçamento</em>.</div>'
    '<div class="p34" style="margin-top:36px">Duas decisões diferentes: <b>qual IA</b> (a empresa e o aplicativo) e <b>qual modelo</b> dentro dela (o tamanho do "cérebro").</div>', width=1600))

add(SEC, 'Níveis de modelo', two(
    '<div class="mlv">' + slider('ambição da tarefa', 1, 5, 3) + slider('clareza do escopo', 1, 5, 3) + slider('volume de repetições', 1, 5, 2)
    + '<div class="ctl" style="margin-top:20px"><button class="btn sm o mlvr">⟲ reset</button></div>'
    '<div class="box n mlvout p26" style="margin-top:22px;min-height:230px"></div></div>',
    tbl(['Nível', 'Para quê'], [
        ['Rápido e barato', 'Resumir, classificar, reformatar, tarefas repetidas e bem definidas'],
        ['Equilibrado', 'O dia a dia: escrever, explicar, programar coisas pequenas'],
        ['Forte', 'Problema aberto, planejamento, revisão crítica, tarefa longa'],
    ], cls='sm') + '<div class="small" style="margin-top:18px">Toda empresa organiza seus ' + T('modelo', 'modelos') + ' mais ou menos assim, com nomes diferentes.</div>',
    cols='860px 1fr'))

add(SEC, 'Esforço de raciocínio', vc('''<div class="vs">
  <div><h3>Resposta direta</h3>O modelo responde na hora.<br><b>Bom para:</b> fato simples, reescrita, formatação, conversa.<br><span class="small">Rápido e barato.</span></div>
  <div><h3>Modo ''' + T('racio', '"pensar"') + '''</h3>O modelo trabalha o problema passo a passo antes de responder.<br><b>Bom para:</b> planejar, comparar opções, achar erro, fazer conta em etapas.<br><span class="small">Mais lento e gasta mais tokens.</span></div>
</div>''' + '<div class="box o p30 f" style="margin-top:26px"><b>Regra prática:</b> o resultado decepcionou? Primeiro <b>melhore o pedido</b>. Depois ligue o raciocínio. Só então troque de modelo.</div>'
    '<div class="small f" style="margin-top:14px">Mais esforço não é automaticamente melhor: em tarefa mal definida, o modelo pode "pensar demais" e piorar.</div>'))

add(SEC, 'Qual modelo para qual etapa', vc(tbl(
    ['Etapa do trabalho', 'Nível', 'Raciocínio', 'Por quê'],
    [['Planejar, definir requisitos', 'Forte', 'Ligado', 'Erro de plano custa caro depois'],
     ['Gerar arquivos a partir do plano', 'Equilibrado', 'Desligado', 'O difícil já foi decidido'],
     ['Reformatar, resumir, traduzir', 'Rápido', 'Desligado', 'Tarefa clara e repetitiva'],
     ['Achar a causa de um erro', 'Forte', 'Ligado', 'Precisa testar hipóteses'],
     ['Revisar o que outra IA fez', '<b>Outro</b> modelo', 'Ligado', 'Olho novo acha o que o autor não vê'],
     ['Conferir um fato', 'Qualquer um, <b>com busca</b>', '—', 'Quem resolve é a fonte']],
    widths=['560px', '330px', '230px', None])
    + '<div class="small" style="margin-top:18px">No plano gratuito a escolha costuma ser limitada. Use o que houver; na prática de hoje, cada passo diz o que vale a pena ligar.</div>'))

add(SEC, 'Equivalentes entre provedores', vc(tbl(
    ['Empresa', 'Aplicativo', 'Famílias de modelos vistas nos rankings em 02/12/2026'],
    [['Anthropic', 'Claude', 'Claude Haiku · Sonnet · Opus · Fable'],
     ['OpenAI', 'ChatGPT', 'GPT-6 (Astra, Terra, Sol) · GPT-5.x'],
     ['Google', 'Gemini', 'Gemini 4 (Carbon, Argon, Hydrogen, Neon) · Gemini 3.x Flash'],
     ['Alibaba', 'Qwen', 'Qwen3.8-Max'],
     ['DeepSeek', 'DeepSeek', 'DeepSeek V4 (Pro, Flash)']],
    widths=['300px', '300px', None])
    + '<div class="box o p26" style="margin-top:22px">Nomes mudam a cada poucos meses. <b>Abra o seletor de modelo da sua IA</b> e descubra quais são o rápido, o equilibrado e o forte de hoje.</div>'
    '<div class="small" style="margin-top:12px">Qual nome corresponde a qual nível, e o que cada plano gratuito libera, muda de um mês para o outro: confira na página oficial de cada empresa.</div>'),
    selo='ver')

add(SEC, 'Dois tipos de ranking', vc('''<div class="vs">
  <div><h3>Degustação às cegas</h3>Pessoas recebem duas respostas sem saber de qual modelo vieram e votam na melhor. Os votos viram pontuação.<br><b>Mede:</b> a preferência de quem usa.<br><span class="small">Exemplo: arena.ai</span></div>
  <div><h3>Prova com gabarito</h3>Especialistas escrevem tarefas e critérios de correção, e guardam a prova fora da internet. A nota é o percentual de acerto.<br><b>Mede:</b> o desempenho em tarefas definidas.<br><span class="small">Exemplo: leaderboards da Scale</span></div>
</div>''' + '<div class="box o p30" style="margin-top:26px">Nenhum dos dois diz qual é "a melhor IA". Dizem quem foi melhor <b>naquele tipo de tarefa</b>.</div>'),
    tag=T('bench', 'benchmarks'))
