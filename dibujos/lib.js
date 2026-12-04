const React=require('react');const {renderToStaticMarkup:R}=require('react-dom/server');
const P=require('react-peeps');
const GRIS='#d9d9d9';
let n=0;
function peep(o){ // o: body, hair, face, facial, acc, x,y,w,h (caja destino), flip, anchor
  const svg=R(React.createElement(P.default,{viewBox:{x:-600,y:-300,width:2800,height:2800},body:o.body,face:o.face||'Calm',hair:o.hair||'Short',facialHair:o.facial||'None',accessory:o.acc||'None',strokeColor:'#111',backgroundColor:'#fff'}))
    .replace(/#8FA7DF/gi,'#9a9a9a').replace(/#9FD8E5/gi,GRIS);
  const id='p'+(n++);
  return `<g class="peep" data-box="${o.x},${o.y},${o.w},${o.h}" data-flip="${o.flip?1:0}" data-al="${o.al||'bottom'}">${svg.replace('<svg','<svg id="'+id+'"')}</g>`;
}
function escena(capas,letra){
  return `<div class="f"><svg class="e" viewBox="0 0 400 300" width="400" height="300"><defs><pattern id="r" width="6" height="6" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><line x1="0" y1="0" x2="0" y2="6" stroke="#111" stroke-width="1.3"/></pattern><pattern id="r2" width="4" height="4" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><line x1="0" y1="0" x2="0" y2="4" stroke="#111" stroke-width="1.6"/></pattern><pattern id="rv" width="5" height="5" patternUnits="userSpaceOnUse"><line x1="0" y1="0" x2="0" y2="5" stroke="#111" stroke-width="1"/></pattern></defs><rect x="0" y="0" width="400" height="300" fill="#fff"/>${capas.join('')}</svg><div class="l">${letra||''}</div></div>`;
}
const AJUSTE=`<script>
for(const g of document.querySelectorAll('g.peep')){
  const s=g.querySelector('svg');const b=s.getBBox();
  const [x,y,w,h]=g.dataset.box.split(',').map(Number);
  const k=Math.min(w/b.width,h/b.height);
  const W=b.width*k,H=b.height*k;
  const ox=x+(w-W)/2, oy=g.dataset.al=='top'?y:y+h-H;
  s.setAttribute('viewBox',[b.x,b.y,b.width,b.height].join(' '));
  s.setAttribute('width',W);s.setAttribute('height',H);s.setAttribute('x',0);s.setAttribute('y',0);
  if(g.dataset.flip=='1') g.setAttribute('transform','translate('+(ox+W)+','+oy+') scale(-1,1)');
  else g.setAttribute('transform','translate('+ox+','+oy+')');
}
</script>`;
function pagina(escenas,cols){
 return `<html><head><style>body{margin:0;padding:20px;background:#fff;font-family:Arial,sans-serif}
 .g{display:grid;grid-template-columns:repeat(${cols||3},400px);gap:26px 22px}
 .e{border:2px solid #111;display:block}.l{text-align:center;font-size:22px;margin-top:6px}</style></head>
 <body><div class="g">${escenas.join('')}</div>${AJUSTE}</body></html>`;
}
module.exports={peep,escena,pagina,GRIS};
