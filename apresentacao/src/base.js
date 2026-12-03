/* ---------- laço de animação global (só o slide ativo roda) ---------- */
const LOOPS=[];let lastT=performance.now();
(function tick(t){const dt=Math.min(0.05,(t-lastT)/1000);lastT=t;LOOPS.forEach(L=>{if(L.slide.classList.contains('active'))L.fn(dt);});requestAnimationFrame(tick);})(lastT);
function addLoop(slide,fn){LOOPS.push({slide,fn});}

