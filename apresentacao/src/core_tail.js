/* glossário */
INIT.glossSlide=()=>{$('#glossSlide').innerHTML=Object.values(G).map(g=>`<div style="break-inside:avoid;margin-bottom:14px"><b style="color:var(--navy);font-size:26px">${g[0]}</b> — ${g[2]}</div>`).join('');};
$('#glossary').innerHTML=`<div class="ghead"><div class="t" style="position:static">Termos do curso</div><button class="btn gclose">✕ fechar (Esc)</button></div><div class="grid2">${Object.values(G).map(g=>`<div><b>${g[0]}</b> ${g[2]}</div>`).join('')}</div>`;

/* inicializa tudo e monta legendas por slide */
slides.forEach(s=>{const n=s.dataset.init;if(n&&INIT[n])INIT[n](s);});
slides.forEach(s=>{
  if(s.hasAttribute('data-nolegend'))return;
  const keys=[...new Set($$('[data-s]',s).map(e=>e.dataset.s))].filter(k=>G[k]);
  if(!keys.length)return;
  const lg=document.createElement('div');lg.className='legend';
  lg.innerHTML=keys.map(k=>`<span><b>${G[k][0]}</b>${G[k][1]}</span>`).join('');
  s.appendChild(lg);
});

/* centraliza verticalmente o conteúdo de cada slide */
{const sr=stage.getBoundingClientRect();slides.forEach(s=>{const B0=s.querySelector('.legend')?955:1000;
  s.querySelectorAll(':scope>.vc').forEach(e=>{const r=e.getBoundingClientRect(),h=r.height/scale;e.style.top=Math.max(175,Math.round(185+((B0-185)-h)/2))+'px';});
  if(s.querySelector(':scope>.vc'))return;if(!s.querySelector('.t')||s.hasAttribute('data-nocenter'))return;
  const els=[...s.children].filter(e=>e.classList.contains('abs')&&!e.classList.contains('t')&&!e.classList.contains('legend'));if(!els.length)return;
  let top=1e9,bot=0;const info=els.map(e=>{const r=e.getBoundingClientRect();const t=(r.top-sr.top)/scale,h=r.height/scale;top=Math.min(top,t);bot=Math.max(bot,t+h);return [e,parseFloat(getComputedStyle(e).top)];});
  const A=185,B=s.querySelector('.legend')?955:1000;const dy=Math.round(((B-A)-(bot-top))/2+A-top);
  if(dy>20)info.forEach(([e,t0])=>{if(isFinite(t0))e.style.top=(t0+dy)+'px';});});}
window.deckShow=show;syncHud();
const start=parseInt(location.hash.slice(1))||1;
show(start-1,false);
