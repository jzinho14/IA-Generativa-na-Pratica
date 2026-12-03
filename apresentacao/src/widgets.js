/* ===== widgets do curso "IA Generativa na Prática" ===== */
const fmt=n=>Number(n).toLocaleString('pt-BR');
const tkCount=t=>{try{return TK.encode(t).length;}catch(e){return Math.round(t.length/4);}};

/* ---- genéricos, declarados no HTML ---- */
// .pick: botões .pb[data-k] mostram painéis .pp[data-k]
$$('.pick',stage).forEach(p=>{
  const bs=$$('.pb',p),ps=$$('.pp',p);
  const set=k=>{bs.forEach(b=>b.classList.toggle('on',b.dataset.k===k));ps.forEach(x=>x.classList.toggle('on',x.dataset.k===k));};
  bs.forEach(b=>b.addEventListener('click',()=>set(b.dataset.k)));
  if(bs.length&&!p.hasAttribute('data-none'))set(bs[0].dataset.k);
});
// .flip: cartão que vira ao clicar (menos em botões internos)
$$('.flip',stage).forEach(f=>f.addEventListener('click',e=>{if(e.target.closest('.copy'))return;f.classList.toggle('on');}));
// .copy: copia o texto do <pre> do mesmo cartão
$$('.copy',stage).forEach(b=>b.addEventListener('click',()=>{
  const pre=b.closest('.fb,.box,.panel,.slide').querySelector('pre');if(!pre)return;const txt=pre.innerText;
  const ok=()=>{const o=b.textContent;b.textContent='copiado ✓';setTimeout(()=>b.textContent=o,1400);};
  const old=()=>{const ta=document.createElement('textarea');ta.value=txt;document.body.appendChild(ta);ta.select();try{document.execCommand('copy');ok();}catch(e){}ta.remove();};
  if(navigator.clipboard&&window.isSecureContext)navigator.clipboard.writeText(txt).then(ok,old);else old();
}));
// .dial: deslizante com leituras .dl[data-a][data-b]
$$('.dial',stage).forEach(d=>{
  const r=$('input[type=range]',d),v=$('.dv',d),ls=$$('.dl',d),names=(d.dataset.names||'').split('|');
  const upd=()=>{const x=+r.value;if(v)v.textContent=names[x-(+r.min)]||x;ls.forEach(l=>l.classList.toggle('on',x>=+l.dataset.a&&x<=+l.dataset.b));};
  r.addEventListener('input',upd);upd();
});
// .timer[data-min]
$$('.timer',stage).forEach(t=>{
  let total=(+t.dataset.min||5)*60,left=total,run=null;const out=$('.tv',t);
  const show=()=>{const m=Math.floor(left/60),s=left%60;out.textContent=String(m).padStart(2,'0')+':'+String(s).padStart(2,'0');out.classList.toggle('alert',left===0);};
  const stop=()=>{clearInterval(run);run=null;$('.tgo',t).textContent='▶ iniciar';};
  $('.tgo',t).addEventListener('click',()=>{if(run){stop();return;}if(left===0)left=total;$('.tgo',t).textContent='❚❚ pausar';run=setInterval(()=>{left=Math.max(0,left-1);show();if(!left)stop();},1000);});
  $('.trs',t).addEventListener('click',()=>{stop();left=total;show();});show();
});
// slides com passos animados: data-init único + classe .cycs; nós .cyn[data-i], legendas .cyt[data-i]
$$('.slide.cycs',stage).forEach(s=>{
  const ns=$$('.cyn',s),ts=$$('.cyt',s),n=Math.max(0,...ns.map(e=>+e.dataset.i));
  const st={n,k:0,set(k){st.k=k;ns.forEach(e=>{const i=+e.dataset.i;e.classList.toggle('on',i<=k);e.classList.toggle('cur',i===k);});ts.forEach(e=>e.classList.toggle('on',+e.dataset.i===k||(k===0&&e.dataset.i==='0')));}};
  STEP[s.dataset.init]=st;st.set(0);
});

/* ---- tokenizador (dados reais: codificação o200k_base) ---- */
const TKPAL=['#CFE8EF','#FCE3B6','#D9E4F5','#DDEFD3','#EBD9F5','#F9D6DF'];
$$('.tkz',stage).forEach(z=>{
  const ta=$('textarea',z),out=$('.tkout',z),ids=z.hasAttribute('data-ids');
  const esc=t=>t.replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;');
  function upd(){let toks=[];try{toks=TK.tokens(ta.value);}catch(e){out.textContent='Tokenizador indisponível.';return;}
    const ch=[...ta.value].length;$('.tkn',z).textContent=fmt(toks.length);$('.tkc',z).textContent=fmt(ch);
    $('.tkr',z).textContent=toks.length?(ch/toks.length).toLocaleString('pt-BR',{maximumFractionDigits:1}):'0';
    out.innerHTML=toks.map((t,i)=>`<span class="tk1" style="background:${TKPAL[i%6]}">${esc(t.text).replace(/ /g,ids?'<u>·</u>':' ').replace(/\n/g,'⏎')}${ids?`<small>${t.id}</small>`:''}</span>`).join('');}
  ta.addEventListener('input',upd);$$('.tkex',z).forEach(b=>b.addEventListener('click',()=>{ta.value=b.dataset.t;upd();}));upd();
});

/* ---- próxima palavra e temperatura (conta real, palavras ilustrativas) ---- */
$$('.ntk',stage).forEach(w=>{
  const CAND=[['febre',2.4],['dor no peito',2.1],['tosse',1.5],['falta de ar',1.3],['tontura',0.6],['um guarda-chuva',-1.6]];
  const r=$('input[type=range]',w),bars=$('.ntb',w),log=$('.ntl',w),tv=$('.ntv',w);
  function probs(){const T=+r.value/10,e=CAND.map(c=>Math.exp(c[1]/T)),s=e.reduce((a,b)=>a+b,0);return e.map(x=>x/s);}
  function draw(){const p=probs();if(tv)tv.textContent=(+r.value/10).toLocaleString('pt-BR',{minimumFractionDigits:1});
    bars.innerHTML=CAND.map((c,i)=>`<div class="hrow"><span style="width:300px;text-align:right">${c[0]}</span><div class="hbar"><div style="width:${(p[i]*100).toFixed(1)}%;background:${i===5?'#E8930C':'var(--orange)'}"></div></div><span class="mono" style="width:110px">${(p[i]*100).toLocaleString('pt-BR',{maximumFractionDigits:1})} %</span></div>`).join('');}
  function sample(){const p=probs();let x=Math.random(),i=0;while(i<p.length-1&&x>p[i]){x-=p[i];i++;}return i;}
  $('.nt1',w).addEventListener('click',()=>{log.innerHTML='Sorteada: <b>'+CAND[sample()][0]+'</b>';});
  $('.nt20',w).addEventListener('click',()=>{const c=CAND.map(()=>0);for(let k=0;k<20;k++)c[sample()]++;log.innerHTML='Em 20 sorteios: '+CAND.map((x,i)=>c[i]?`<b>${x[0]}</b> ×${c[i]}`:'').filter(Boolean).join(' · ');});
  const rs=$('.ntr',w);if(rs)rs.addEventListener('click',()=>{r.value=10;log.textContent='';draw();});
  r.addEventListener('input',draw);draw();
});

/* ---- janela de contexto (ilustrativo) ---- */
$$('.ctx',stage).forEach(w=>{
  const KIND={m:['mensagem',3,'#087F98'],r:['resposta',5,'#0B2545'],p:['PDF de 20 páginas',34,'#E8930C'],b:['resultado de busca',16,'#6A3FA0']};
  let items=[];const bar=$('.ctxbar',w),out=$('.ctxout',w);
  function draw(){const tot=items.reduce((a,k)=>a+KIND[k][1],0);
    bar.innerHTML=items.map(k=>`<i style="width:${KIND[k][1]}%;background:${KIND[k][2]}" title="${KIND[k][0]}"></i>`).join('');
    out.innerHTML=tot===0?'Janela vazia: a IA começa do zero.':tot<=100?`<b>${tot} %</b> da janela em uso. Tudo isso é relido a cada nova mensagem.`:`<b class="alert">Transbordou (${tot} %).</b> O começo da conversa sai da janela: a IA resume, esquece ou recusa.`;}
  $$('[data-add]',w).forEach(b=>b.addEventListener('click',()=>{items.push(b.dataset.add);draw();}));
  $('.ctxnew',w).addEventListener('click',()=>{items=[];draw();});draw();
});

/* ---- nível de modelo ---- */
$$('.mlv',stage).forEach(w=>{
  const [a,c,v]=$$('input[type=range]',w),out=$('.mlvout',w),rd=$$('.readout',w);
  function upd(){const A=+a.value,C=+c.value,V=+v.value;[A,C,V].forEach((x,i)=>rd[i].textContent=x);
    let n,why;if(A>=4||C<=2){n='Modelo forte, com raciocínio ligado';why='Tarefa aberta ou mal definida: vale pagar por mais capacidade.';}
    else if(V>=4&&A<=2){n='Modelo rápido e barato';why='Tarefa clara e repetida muitas vezes: velocidade e custo mandam.';}
    else{n='Modelo equilibrado';why='Tarefa do dia a dia: comece aqui e só suba se o resultado decepcionar.';}
    if(V>=4&&A>=4)why+=' Com volume alto, teste antes se o equilibrado já resolve.';
    out.innerHTML=`<div class="lbl">sugestão</div><div class="big" style="font-size:44px;margin:8px 0">${n}</div><div>${why}</div>`;}
  [a,c,v].forEach(x=>x.addEventListener('input',upd));$('.mlvr',w).addEventListener('click',()=>{a.value=3;c.value=3;v.value=2;upd();});upd();
});

/* ---- margem de erro ---- */
$$('.moe',stage).forEach(w=>{
  const [a,b,m]=$$('input[type=range]',w),rd=$$('.readout',w),pl=$('.moep',w),out=$('.moeout',w);
  function upd(){const A=+a.value,B=+b.value,M=+m.value;rd[0].textContent=A;rd[1].textContent=B;rd[2].textContent='± '+M;
    const X=v=>40+(v-40)/60*720;pl.innerHTML='';const svg=el('svg',{width:800,height:230,viewBox:'0 0 800 230'},pl);
    for(let v=40;v<=100;v+=10){el('line',{x1:X(v),x2:X(v),y1:20,y2:180,class:'grid'},svg);const t=el('text',{x:X(v),y:210,'text-anchor':'middle',class:'tick'},svg);t.textContent=v;}
    [[A,70,'#0B2545','Modelo A',''],[B,130,'#087F98','Modelo B','8 6']].forEach(([v,y,col,nm,da])=>{
      el('line',{x1:X(Math.max(40,v-M)),x2:X(Math.min(100,v+M)),y1:y,y2:y,stroke:col,'stroke-width':8,'stroke-linecap':'round','stroke-dasharray':da},svg);
      el('circle',{cx:X(v),cy:y,r:12,fill:col},svg);const t=el('text',{x:X(v),y:y-22,'text-anchor':'middle','font-size':22,'font-weight':700,fill:col},svg);t.textContent=nm+' '+v;});
    const emp=Math.abs(A-B)<=2*M;
    out.innerHTML=emp?'<b>Empate técnico.</b> As margens se sobrepõem: não dá para dizer quem é melhor. Decida por preço, limite e conveniência.':'<b>Diferença real.</b> As margens não se encostam: aqui o ranking está dizendo alguma coisa.';}
  [a,b,m].forEach(x=>x.addEventListener('input',upd));$('.moer',w).addEventListener('click',()=>{a.value=75;b.value=72;m.value=4;upd();});upd();
});

/* ---- tamanho e custo em tokens ---- */
$$('.cst',stage).forEach(w=>{
  const [q,r,n]=$$('input[type=range]',w),rd=$$('.readout',w),out=$('.cstout',w),bar=$('.cstbar',w);
  function upd(){const Q=+q.value,R=+r.value,N=+n.value;rd[0].textContent=fmt(Q);rd[1].textContent=fmt(R);rd[2].textContent=N;
    let lido=0;for(let i=1;i<=N;i++)lido+=(i-1)*(Q+R)+Q;const ger=N*R,simples=N*Q;
    bar.innerHTML=`<span style="width:${Math.max(4,lido/(lido+ger)*100)}%;background:#0B2545">lidos pela IA</span><span style="width:${Math.max(4,ger/(lido+ger)*100)}%;background:#087F98">escritos</span>`;
    out.innerHTML=`A IA <b>leu ${fmt(lido)} tokens</b> e <b>escreveu ${fmt(ger)}</b>.<br>Você digitou só ${fmt(simples)}: a cada mensagem, a conversa inteira é enviada de novo. `+(N>=15?'<b>Hora de abrir um chat novo.</b>':'');}
  [q,r,n].forEach(x=>x.addEventListener('input',upd));$('.cstr',w).addEventListener('click',()=>{q.value=150;r.value=400;n.value=10;upd();});upd();
});

/* ---- montador de prompt ---- */
$$('.pbd',stage).forEach(w=>{
  const bs=$$('.pbt',w),out=$('.pbdout',w.closest('.slide')),st=$('.pbdst',w);
  function upd(){const on=bs.filter(b=>b.classList.contains('on'));
    out.innerHTML=on.length?on.map(b=>`<span class="pp${b.dataset.p}">${b.dataset.t}</span>`).join('\n\n'):'<span style="color:var(--gray)">Ligue as partes ao lado.</span>';
    const txt=on.map(b=>b.dataset.t).join('\n\n');st.innerHTML=`<b>${fmt(tkCount(txt))}</b> tokens · ${on.length} de 6 partes`;}
  bs.forEach(b=>b.addEventListener('click',()=>{b.classList.toggle('on');upd();}));
  $('.pbdr',w).addEventListener('click',()=>{bs.forEach((b,i)=>b.classList.toggle('on',i===1));upd();});upd();
});

/* ---- qual skill acorda? (ilustrativo) ---- */
$$('.skm',stage).forEach(w=>{
  const inp=$('input',w),cs=$$('.skc',w),out=$('.skmout',w);
  function upd(){const t=inp.value.toLowerCase();let hit=null;cs.forEach(c=>{const ok=!hit&&c.dataset.kw.split(',').some(k=>t.includes(k));c.classList.toggle('on',ok);if(ok)hit=c;});
    out.innerHTML=!t.trim()?'Digite um pedido e veja qual descrição combina.':hit?`A descrição de <b>${hit.dataset.n}</b> combina com o pedido: só agora as instruções completas dela entram no contexto.`:'Nenhuma descrição combinou: a IA responde do jeito comum, sem carregar nada.';}
  inp.addEventListener('input',upd);$$('.skex',w).forEach(b=>b.addEventListener('click',()=>{inp.value=b.dataset.t;upd();}));upd();
});

/* ---- pedido de API (ilustrativo; contagem de tokens real) ---- */
$$('.apib',stage).forEach(w=>{
  const [mod,max,sys]=$$('select',w),msg=$('input[type=text]',w),req=$('.apireq',w.closest('.slide')),out=$('.apiout',w);
  const SYS='Você explica orientações de saúde em linguagem simples, em até 3 frases.';
  function upd(){const m=msg.value||'';const body={modelo:mod.value,max_tokens_resposta:+max.value};if(sys.value==='1')body.instrucao_do_sistema=SYS;body.mensagens=[{papel:'usuário',texto:m}];
    req.textContent=JSON.stringify(body,null,2);const tin=tkCount(m)+(sys.value==='1'?tkCount(SYS):0);
    out.innerHTML=`Entrada: <b>${fmt(tin)} tokens</b>. Resposta: no máximo <b>${fmt(+max.value)}</b>.<br>${+max.value<=60?'Limite baixo: a resposta pode ser cortada no meio da frase.':'O limite é um teto: você paga só pelo que for escrito.'}`;}
  [mod,max,sys].forEach(x=>x.addEventListener('change',upd));msg.addEventListener('input',upd);upd();
});

/* ---- endereços que o condutor digita no próprio slide (ficam salvos neste navegador) e código QR ----
   Também dá para abrir o arquivo já com eles: IA-Generativa-na-Pratica.html?kit=ENDERECO&form=ENDERECO */
(function(){
  const mem={};
  const get=k=>{try{const v=localStorage.getItem('igp.addr.'+k);if(v!==null)return v;}catch(e){}return mem[k]||'';};
  const set=(k,v)=>{mem[k]=v;try{localStorage.setItem('igp.addr.'+k,v);}catch(e){}};
  const url=v=>/^[a-z]+:\/\//i.test(v)?v:'https://'+v;
  function sync(k,from){const v=get(k).trim();
    $$('.adrin[data-k="'+k+'"]',stage).forEach(i=>{if(i!==from)i.value=v;});
    $$('.adrtx[data-k="'+k+'"]',stage).forEach(t=>{t.textContent=v||t.dataset.vazio||'';});
    $$('.adrqr[data-k="'+k+'"]',stage).forEach(b=>{b.classList.remove('has');
      if(!v||typeof qrcode==='undefined'){b.textContent=v?'':'o código aparece quando houver endereço';return;}
      try{const q=qrcode(0,'M');q.addData(url(v));q.make();b.innerHTML=q.createSvgTag({cellSize:8,margin:2,scalable:true});b.classList.add('has');}
      catch(e){b.textContent='endereço longo demais para o código';}});}
  try{const ps=new URLSearchParams(location.search);['kit','form'].forEach(k=>{if(ps.get(k))set(k,ps.get(k));});}catch(e){}
  $$('.adrin',stage).forEach(i=>{
    i.addEventListener('input',()=>{set(i.dataset.k,i.value);sync(i.dataset.k,i);});
    i.addEventListener('keydown',e=>{if(e.key==='Enter'){e.preventDefault();i.blur();}});});
  ['kit','form'].forEach(k=>sync(k));
})();
