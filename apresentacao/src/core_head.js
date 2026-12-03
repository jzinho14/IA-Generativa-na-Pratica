/* ---------------- utilidades ---------------- */
const $ = (s,r=document)=>r.querySelector(s);
const $$ = (s,r=document)=>[...r.querySelectorAll(s)];
const NS='http://www.w3.org/2000/svg';
const C={navy:'#0B2545',orange:'#087F98',ink:'#1F1F1F',gray:'#5A5A5A',line:'#D9D9D9',pale:'#9FD6E2',mid:'#4FB3C8'};
function el(tag,attrs={},parent){const e=document.createElementNS(NS,tag);for(const k in attrs)e.setAttribute(k,attrs[k]);if(parent)parent.appendChild(e);return e;}
const nf=(v,d=3)=>(v<0?'−':'')+Math.abs(v).toLocaleString('pt-BR',{minimumFractionDigits:d,maximumFractionDigits:d});
const SUP={'-':'⁻','0':'⁰','1':'¹','2':'²','3':'³','4':'⁴','5':'⁵','6':'⁶','7':'⁷','8':'⁸','9':'⁹'};
const supn=s=>String(s).split('').map(c=>SUP[c]||c).join('');
function sci(v,sig=3){
  if(v===0)return '0';
  if(!isFinite(v))return v<0?'−∞':'∞';
  const a=Math.abs(v);
  if(a>=1e-3&&a<1e5)return nf(v,a>=1?3:Math.min(6,sig+Math.max(0,-Math.floor(Math.log10(a)))));
  const ex=Math.floor(Math.log10(a)); const m=(v*1e300)/Math.pow(10,ex+300);
  return nf(m,sig-1)+' × 10'+supn(ex);
}
// "w^{(1)}_{ij}" -> html
function mh(s){return s.replace(/\^\{([^}]*)\}/g,'<sup>$1</sup>').replace(/_\{([^}]*)\}/g,'<sub>$1</sub>');}
const S=(key,txt)=>`<i data-s="${key}">${mh(txt)}</i>`;
// svg text with ^{} _{} support
function stext(parent,x,y,str,attrs={}){
  const t=el('text',Object.assign({x,y},attrs),parent);
  const re=/(\^\{[^}]*\}|_\{[^}]*\}|[^^_]+|[\^_])/g; let m, off=0;
  while((m=re.exec(str))){
    let tok=m[0], dy=0, small=false, target=0;
    if(tok.startsWith('^{')){tok=tok.slice(2,-1);target=-0.45;small=true;}
    else if(tok.startsWith('_{')){tok=tok.slice(2,-1);target=0.3;small=true;}
    const ts=el('tspan',{},t); ts.textContent=tok;
    dy=target-off; off=target;
    if(dy)ts.setAttribute('dy',dy+'em');
    if(small)ts.setAttribute('font-size','0.65em');
  }
  return t;
}
function mulberry32(a){return function(){a|=0;a=a+0x6D2B79F5|0;let t=Math.imul(a^a>>>15,1|a);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296;}}
const sig=z=>1/(1+Math.exp(-z));

/* ---------- plot helper ---------- */
function plot(container,o){
  const w=o.w,h=o.h,m=Object.assign({l:80,r:24,t:20,b:62},o.m||{});
  container.innerHTML='';
  const svg=el('svg',{width:w,height:h,viewBox:`0 0 ${w} ${h}`},container);
  const X=v=>m.l+(v-o.x0)/(o.x1-o.x0)*(w-m.l-m.r);
  const Y=v=>h-m.b-(v-o.y0)/(o.y1-o.y0)*(h-m.t-m.b);
  const grid=el('g',{},svg);
  (o.yt||[]).forEach(v=>{el('line',{x1:m.l,x2:w-m.r,y1:Y(v),y2:Y(v),class:'grid'},grid);if(!o.noYlab){const t=el('text',{x:m.l-12,y:Y(v)+7,'text-anchor':'end',class:'tick'},grid);t.textContent=o.yf?o.yf(v):nf(v,o.yd??1);}});
  (o.xt||[]).forEach(v=>{const t=el('text',{x:X(v),y:h-m.b+30,'text-anchor':'middle',class:'tick'},grid);t.textContent=o.xf?o.xf(v):nf(v,o.xd??1);el('line',{x1:X(v),x2:X(v),y1:h-m.b,y2:h-m.b+7,class:'ax'},grid);});
  el('line',{x1:m.l,x2:w-m.r,y1:h-m.b,y2:h-m.b,class:'ax'},svg);
  el('line',{x1:m.l,x2:m.l,y1:m.t,y2:h-m.b,class:'ax'},svg);
  if(o.xl)stext(svg,(m.l+w-m.r)/2,h-6,o.xl,{'text-anchor':'middle',class:'axl'});
  if(o.yl){const t=stext(svg,0,0,o.yl,{'text-anchor':'middle',class:'axl',transform:`translate(22 ${(m.t+h-m.b)/2}) rotate(-90)`});}
  const layer=el('g',{},svg);
  const clip='c'+Math.random().toString(36).slice(2);
  const cp=el('clipPath',{id:clip},svg);el('rect',{x:m.l,y:m.t-2,width:w-m.l-m.r,height:h-m.t-m.b+2},cp);
  layer.setAttribute('clip-path',`url(#${clip})`);
  const top=el('g',{},svg);
  function path(pts,attrs){return el('path',Object.assign({d:pts.map((p,i)=>(i?'L':'M')+X(p[0]).toFixed(1)+' '+Y(p[1]).toFixed(1)).join(''),fill:'none'},attrs),layer);}
  function fn(f,attrs,n=300,a=o.x0,b=o.x1){const pts=[];for(let i=0;i<=n;i++){const x=a+(b-a)*i/n;const y=f(x);if(isFinite(y))pts.push([x,y]);}return path(pts,attrs);}
  return {svg,X,Y,layer,top,path,fn,m,w,h};
}

/* ---------------- navegação ---------------- */
const stage=$('#stage'); const slides=$$('.slide',stage);
let cur=0, scale=1;
const vp=$('#vp');
const TOUCH=matchMedia('(pointer:coarse)').matches||('ontouchstart' in window)||navigator.maxTouchPoints>0;
if(TOUCH)document.body.classList.add('touch');
// zoom do navegador (Ctrl +/−): o slide cresce de verdade e a área vira rolável
let DPR0=devicePixelRatio||1;
function pageZoom(){if(TOUCH)return 1;const d=devicePixelRatio||1;if(d<DPR0)DPR0=d;const z=Math.round(d/DPR0*20)/20;return z>1.04?z:1;}
let ZOOMED=false;
let ZC=1; // zoom por pinça próprio (usado em tela cheia, onde o navegador desliga a pinça)
const isFS=()=>!!(document.fullscreenElement||document.webkitFullscreenElement||window.__forcePinch);
function fit(){const W=window.innerWidth||vp.clientWidth,H=window.innerHeight||vp.clientHeight;if(!W||!H)return;
  const port=H>W;document.body.classList.toggle('portrait',port);
  // no celular reservamos espaço para os botões de navegação
  const padX=TOUCH&&!port?64:0,padB=TOUCH&&port?84:0;const z=pageZoom()*ZC;
  scale=Math.min((W-2*padX)/1920,(H-padB)/1080)*z;
  const sw=1920*scale,sh=1080*scale;
  const tx=Math.max(0,(W-sw)/2),ty=port?Math.max(0,(H-padB-sh)*0.38):Math.max(0,(H-sh)/2);
  stage.style.transform=`translate(${tx}px,${ty}px) scale(${scale})`;
  const pan=$('#pan');pan.style.width=Math.max(W,sw)+'px';pan.style.height=Math.max(H,sh)+'px';
  setZoomed(z>1||(window.visualViewport&&visualViewport.scale>1.02));}
function setZoomed(v){if(v===ZOOMED)return;ZOOMED=v;document.body.classList.toggle('zoomed',v);if(!v){vp.scrollLeft=0;vp.scrollTop=0;}else if(!TOUCH){$('#hud').classList.add('closed');try{syncHud();}catch(e){}}}
addEventListener('resize',fit);addEventListener('orientationchange',()=>{fit();setTimeout(fit,250);setTimeout(fit,700);});addEventListener('load',fit);addEventListener('pageshow',fit);
if(window.visualViewport){visualViewport.addEventListener('resize',fit);visualViewport.addEventListener('scroll',()=>setZoomed(pageZoom()>1||visualViewport.scale>1.02));}
const onFS=()=>{document.body.classList.toggle('fs',isFS());ZC=1;fit();setTimeout(fit,300);};
document.addEventListener('fullscreenchange',onFS);document.addEventListener('webkitfullscreenchange',onFS);
/* pinça própria em tela cheia */
{const pts=new Map();let g=null;const d=()=>{const [a,b]=[...pts.values()];return Math.hypot(a[0]-b[0],a[1]-b[1]);};
  const mid=()=>{const [a,b]=[...pts.values()];return [(a[0]+b[0])/2,(a[1]+b[1])/2];};
  vp.addEventListener('pointerdown',e=>{if(e.pointerType!=='touch'||!isFS())return;pts.set(e.pointerId,[e.clientX,e.clientY]);
    if(pts.size===2){const m=mid(),r=stage.getBoundingClientRect();g={d0:d(),z0:ZC,fx:(m[0]-r.left)/r.width,fy:(m[1]-r.top)/r.height};}},true);
  vp.addEventListener('pointermove',e=>{if(!pts.has(e.pointerId))return;const o=pts.get(e.pointerId);
    if(pts.size===1&&ZC>1&&!e.target.closest('input,canvas')){vp.scrollLeft-=e.clientX-o[0];vp.scrollTop-=e.clientY-o[1];}
    pts.set(e.pointerId,[e.clientX,e.clientY]);
    if(g&&pts.size===2){e.preventDefault();ZC=Math.max(1,Math.min(4,g.z0*d()/g.d0));if(ZC<1.03)ZC=1;fit();
      const m=mid(),r=stage.getBoundingClientRect();vp.scrollLeft+=r.left+g.fx*r.width-m[0];vp.scrollTop+=r.top+g.fy*r.height-m[1];}},true);
  const end=e=>{pts.delete(e.pointerId);if(pts.size<2)g=null;};vp.addEventListener('pointerup',end,true);vp.addEventListener('pointercancel',end,true);}
fit();setTimeout(fit,100);setTimeout(fit,500);
slides.forEach((s,i)=>{const pg=$('.pg',s);if(pg)pg.textContent=i+1;});
const ENTER={}, LEAVE={}, STEP={};
function show(i,fragsOn){
  i=Math.max(0,Math.min(slides.length-1,i));
  const prev=slides[cur];
  if(prev&&prev!==slides[i]&&LEAVE[prev.dataset.init])LEAVE[prev.dataset.init](prev);
  slides.forEach((s,k)=>{s.classList.toggle('active',k===i);s.classList.toggle('before',k<i);});
  cur=i; const s=slides[i];
  $$('.f',s).forEach(f=>f.classList.toggle('on',!!fragsOn));
  if(ENTER[s.dataset.init])ENTER[s.dataset.init](s);
  const st=STEP[s.dataset.init]; if(st)st.set(fragsOn?st.n:0,false);
  $('#progress').style.width=((i+1)/slides.length*100)+'%';
  $('#navN').textContent=(i+1)+' / '+slides.length;
  history.replaceState(null,'','#'+(i+1));
  hideTip();
}
function next(){const s=slides[cur],st=STEP[s.dataset.init];
  if(st&&st.k<st.n){st.set(st.k+1,true);return;}
  const fs=$$('.f',s).filter(f=>!f.classList.contains('on'));if(fs.length){fs[0].classList.add('on');}else if(cur<slides.length-1)show(cur+1,false);}
function prev(){const s=slides[cur],st=STEP[s.dataset.init];
  const fs=$$('.f.on',s);if(fs.length){fs[fs.length-1].classList.remove('on');return;}
  if(st&&st.k>0){st.set(st.k-1,false);return;}
  if(cur>0)show(cur-1,true);}
function overlayOpen(){return $('#summary').classList.contains('show');}
addEventListener('keydown',e=>{
  const tg=e.target; const inInput=tg&&(tg.tagName==='INPUT');
  if(tg&&(tg.tagName==='TEXTAREA'||(tg.tagName==='INPUT'&&(tg.type==='text'||tg.type==='search')))){if(e.key==='Escape')tg.blur();return;}
  if(inInput&&(e.key.startsWith('Arrow')||tg.type==='number'))return;
  const k=e.key.toLowerCase();
  if(e.key==='Escape'){$('#glossary').classList.remove('show');$('#summary').classList.remove('show');syncHud();return;}
  if(k==='m'){toggleSummary();return;}
  if(overlayOpen())return;
  if(['ArrowRight','PageDown',' ','Enter'].includes(e.key)){if(tg&&tg.tagName==='BUTTON'&&(e.key===' '||e.key==='Enter'))return;e.preventDefault();next();}
  else if(['ArrowLeft','PageUp','Backspace'].includes(e.key)){e.preventDefault();prev();}
  else if(e.key==='Home')show(0);
  else if(e.key==='End')show(slides.length-1);
  else if(k==='f')toggleFS();
  else if(k==='s'){document.body.classList.toggle('symmode');syncHud();}
  else if(k==='l'){document.body.classList.toggle('nolegend');syncHud();}
  else if(k==='g'){$('#glossary').classList.toggle('show');syncHud();}
  else if(k==='h'){$('#hud').classList.toggle('closed');syncHud();}
});
function toggleFS(){if(!document.fullscreenElement)document.documentElement.requestFullscreen?.();else document.exitFullscreen?.();}
// navegação só pelas setas (clique não avança)
document.addEventListener('change',e=>{if(e.target.tagName==='INPUT'&&e.target.type!=='number')e.target.blur();});
document.addEventListener('pointerup',e=>{if(e.target.closest('button'))e.target.closest('button').blur();});
/* ---- menu do rodapé ---- */
function syncHud(){
  const on={sym:document.body.classList.contains('symmode'),leg:!document.body.classList.contains('nolegend'),gl:$('#glossary').classList.contains('show')};
  $$('#hud [data-act]').forEach(b=>{const a=b.dataset.act;if(a in on){b.classList.toggle('on',on[a]);const st=$('.st',b);st.textContent=a==='gl'?(on[a]?'aberto':'fechado'):(on[a]?'ativo':'desativado');}});
  $('#hudTog').textContent=TOUCH?($('#hud').classList.contains('closed')?'☰':'✕'):($('#hud').classList.contains('closed')?'◂':'▸');
  $('#hudTog').title=$('#hud').classList.contains('closed')?'mostrar menu (H)':'recolher menu (H)';
}
if(TOUCH)$('#hud').classList.add('closed');
$('#hudTog').onclick=()=>{$('#hud').classList.toggle('closed');syncHud();};
$$('#hud [data-act]').forEach(b=>b.onclick=()=>{const a=b.dataset.act;
  if(a==='fs')toggleFS();else if(a==='sym')document.body.classList.toggle('symmode');else if(a==='leg')document.body.classList.toggle('nolegend');
  else if(a==='gl')$('#glossary').classList.toggle('show');else if(a==='sum')toggleSummary();syncHud();});
$('#glossary').addEventListener('click',e=>{if(e.target.closest('.gclose')||e.target===$('#glossary')){$('#glossary').classList.remove('show');syncHud();}});
/* ---- sumário em grade ---- */
function toggleSummary(){const S=$('#summary');if(S.classList.contains('show')){S.classList.remove('show');return;}
  buildSummary();S.classList.add('show');S.scrollTop=0;const a=$('.sthumb.cur',S);if(a)a.scrollIntoView({block:'center'});}
function buildSummary(){
  const S=$('#summaryBody');S.innerHTML='';let sec=null,grid=null;
  slides.forEach((s,i)=>{
    if(s.dataset.sec!==sec){sec=s.dataset.sec;const h=document.createElement('h3');h.textContent=sec;S.appendChild(h);grid=document.createElement('div');grid.className='sgrid';S.appendChild(grid);}
    const card=document.createElement('button');card.className='sthumb'+(i===cur?' cur':'');
    const box=document.createElement('div');box.className='tbox';
    const cl=s.cloneNode(true);cl.classList.add('active');cl.classList.remove('before');
    $$('.f',cl).forEach(f=>f.classList.add('on'));
    const oc=$$('canvas',s),cc=$$('canvas',cl);cc.forEach((c,k)=>{const im=document.createElement('img');try{im.src=oc[k].toDataURL();}catch(e){}im.style.cssText=c.style.cssText;im.width=c.width;im.height=c.height;c.replaceWith(im);});
    $$('[id]',cl).forEach(e=>e.removeAttribute('id'));
    cl.style.cssText='transform:scale('+(TOUCH?.0833:.1667)+');transform-origin:0 0;width:1920px;height:1080px;opacity:1;visibility:visible;transition:none;pointer-events:none;background:#fff';
    box.appendChild(cl);
    const t=$('.t',s);const title=t?t.textContent.trim():(s.dataset.title||'Capa');
    card.appendChild(box);const cap=document.createElement('div');cap.className='tcap';cap.innerHTML=`<b>${i+1}</b> ${title}`;card.appendChild(cap);
    card.onclick=()=>{$('#summary').classList.remove('show');show(i,false);};
    grid.appendChild(card);
  });
}
$('#sumClose').onclick=()=>$('#summary').classList.remove('show');

/* ---------------- tooltips de símbolos ---------------- */
const tip=$('#tip');
function hideTip(){tip.classList.remove('show');}
function showTip(t){
  const g=G[t.dataset.s]; tip.innerHTML=`<span class="k">${g[0]}</span>${g[2]}`;
  const r=t.getBoundingClientRect(), sr=stage.getBoundingClientRect();
  let x=(r.left-sr.left)/scale, y=(r.bottom-sr.top)/scale+12;
  tip.classList.add('show');
  const tw=tip.offsetWidth, th=tip.offsetHeight;
  if(x+tw>1900)x=1900-tw; if(y+th>1070)y=(r.top-sr.top)/scale-th-12;
  tip.style.left=x+'px'; tip.style.top=y+'px';
}
const symOf=e=>{const t=e.target.closest&&e.target.closest('[data-s]');return t&&G[t.dataset.s]?t:null;};
if(!TOUCH){stage.addEventListener('mouseover',e=>{const t=symOf(e);if(t)showTip(t);});
  stage.addEventListener('mouseout',e=>{if(e.target.closest('[data-s]'))hideTip();});}
// toque: mostra a definição ao tocar no símbolo, esconde ao tocar fora
stage.addEventListener('click',e=>{if(!TOUCH)return;const t=symOf(e);if(t)showTip(t);else hideTip();});
/* ---- navegação por toque: botões e deslizar ---- */
$('#navP').onclick=()=>prev();$('#navF').onclick=()=>next();
{let sw=null;const skip=e=>e.target.closest('input,canvas,select,textarea,.scrolly,#glossary');
  stage.addEventListener('pointerdown',e=>{sw=(e.pointerType==='mouse'||ZOOMED||!e.isPrimary||skip(e))?null:[e.clientX,e.clientY,performance.now()];});
  stage.addEventListener('pointerup',e=>{if(!sw)return;const dx=e.clientX-sw[0],dy=e.clientY-sw[1],dt=performance.now()-sw[2];sw=null;
    if(Math.abs(dx)>50&&Math.abs(dx)>2*Math.abs(dy)&&dt<900){dx<0?next():prev();}});
  stage.addEventListener('pointercancel',()=>{sw=null;});}
$('#rotOk').onclick=()=>document.body.classList.add('rotok');
if(!TOUCH){$('#rotTxt').innerHTML='Use as setas <b>←</b> <b>→</b> do teclado para navegar';document.body.classList.add('keyhint');addEventListener('keydown',e=>{if(e.key.startsWith('Arrow')||e.key===' '||e.key.startsWith('Page'))document.body.classList.add('rotok');});}

/* ---------------- widgets ---------------- */
const INIT={};