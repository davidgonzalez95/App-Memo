// Fondos y contexto para que los dibujos se parezcan a los del examen: mesa con mantel, ventana, calle, sombras rayadas.
const X=require('./props');const {T,t,linea,rnd}=X;
const F={};
F.sombra=(cx,cy,rx,ry)=>`<ellipse cx="${cx}" cy="${cy}" rx="${rx}" ry="${ry}" fill="url(#r)"/>`;
F.luna=(cx,cy,r,k=.55)=>`<path d="M${cx} ${cy-r} A${r} ${r} 0 0 1 ${cx} ${cy+r} A${r*k} ${r} 0 0 0 ${cx} ${cy-r} Z" fill="url(#r)"/>`; // sombra en el lado derecho de algo redondo
F.mesa=function(y){ // mesa con mantel de cuadros visto de frente; tablero en y
  let s=`<path d="M-4 ${y} L404 ${y} L404 304 L-4 304 Z" fill="#fff"/>`+linea([[-4,y],[404,y]],3,1);
  s+=`<path d="M-4 ${y} L404 ${y} L404 ${y+44} `+Array.from({length:11},(_,i)=>`Q${400-i*40-20} ${y+52} ${400-(i+1)*40} ${y+44}`).join(' ')+` L-4 ${y+44} Z" fill="#fff" ${t(2.6)}/>`;
  for(let i=0;i<10;i++)if(i%2==0)s+=`<rect x="${i*40+2}" y="${y+4}" width="36" height="${36}" fill="url(#r)"/>`;
  s+=linea([[40,y+48],[38,300]],3,2)+linea([[360,y+48],[362,300]],3,3);
  return s;};
F.pared=function(y){return `<path d="M0 ${y} L400 ${y}" ${t(2)}/>`;};
F.ventana=function(x,y,w,h){let s=`<rect x="${x}" y="${y}" width="${w}" height="${h}" fill="#fff" ${t(3)}/><rect x="${x+8}" y="${y+8}" width="${w-16}" height="${h-16}" fill="#fff" ${t(2)}/>`+
  linea([[x+w/2,y+8],[x+w/2,y+h-8]],2.4,4)+linea([[x+8,y+h/2],[x+w-8,y+h/2]],2.4,5);
  s+=`<path d="M${x+14} ${y+h/2-14} l18 -18 M${x+w/2+10} ${y+h-24} l16 -16" ${t(1.4)}/>`;
  s+=`<path d="M${x-14} ${y-10} Q${x+10} ${y+h/2} ${x-6} ${y+h+12} L${x-24} ${y+h+12} L${x-24} ${y-10} Z" fill="url(#rv)" ${t(2)}/><path d="M${x+w+14} ${y-10} Q${x+w-10} ${y+h/2} ${x+w+6} ${y+h+12} L${x+w+24} ${y+h+12} L${x+w+24} ${y-10} Z" fill="url(#rv)" ${t(2)}/>`+linea([[x-30,y-12],[x+w+30,y-12]],3,6);
  return s;};
F.casas=function(y){ // fila de casas al fondo; y = acera
  let s='';const r=rnd(3);let x=-10;let i=0;
  while(x<410){const w=70+r()*30,h=90+r()*50;s+=`<path d="M${x} ${y} L${x} ${y-h} L${x+w/2} ${y-h-26} L${x+w} ${y-h} L${x+w} ${y} Z" fill="#fff" ${t(2.2)}/>`;
    for(let f=0;f<2;f++)for(let c=0;c<2;c++)s+=`<rect x="${x+12+c*(w/2-4)}" y="${y-h+14+f*34}" width="${w/2-20}" height="22" fill="${(i+f+c)%3?'#fff':'url(#r)'}" ${t(1.6)}/>`;
    x+=w;i++;}
  return s;};
F.calle=function(y){return `<rect x="-4" y="${y}" width="408" height="${304-y}" fill="#fff"/>`+linea([[-4,y],[404,y]],2.4,9)+linea([[-4,y+12],[404,y+12]],2.4,10)+
  [0,1,2,3,4,5].map(i=>linea([[i*80+10,y],[i*80+6,y+12]],1.4,20+i)).join('')+[0,1,2,3].map(i=>`<rect x="${i*110+10}" y="${y+40}" width="60" height="6" fill="#111"/>`).join('');};
F.parada=function(x,y){return linea([[x,y],[x,y-180]],4,30)+`<circle cx="${x}" cy="${y-196}" r="22" fill="#fff" ${T}/><text x="${x}" y="${y-188}" text-anchor="middle" font-family="Arial" font-weight="bold" font-size="24" fill="#111">H</text>`+
  `<rect x="${x-26}" y="${y-160}" width="52" height="40" fill="#fff" ${t(2)}/>`+[0,1,2,3].map(i=>linea([[x-20,y-152+i*9],[x+16-(i%2)*10,y-152+i*9]],1.2,40+i)).join('');};
F.frutero=function(cx,y,w){return `<path d="M${cx-w/2} ${y-30} Q${cx-w/2+6} ${y} ${cx} ${y} Q${cx+w/2-6} ${y} ${cx+w/2} ${y-30} Z" fill="#fff" ${T}/><ellipse cx="${cx}" cy="${y-30}" rx="${w/2}" ry="8" fill="#fff" ${t(2.4)}/>`+
  `<path d="M${cx+w/2-24} ${y-24} Q${cx+w/2-20} ${y-10} ${cx+w/2-34} ${y-4} L${cx+w/2-10} ${y-26} Z" fill="url(#r)"/>`;};
F.fruteroDelante=function(cx,y,w){return `<path d="M${cx-w/2} ${y-30} Q${cx-w/2+6} ${y} ${cx} ${y} Q${cx+w/2-6} ${y} ${cx+w/2} ${y-30} Q${cx} ${y-18} ${cx-w/2} ${y-30} Z" fill="#fff" ${T}/><path d="M${cx+w/2-30} ${y-20} Q${cx+w/2-16} ${y-14} ${cx+w/2-26} ${y-4} Q${cx+w/2-8} ${y-14} ${cx+w/2-6} ${y-26} Z" fill="url(#r)"/>`;};
F.cesta=function(cx,y,w){let s=`<path d="M${cx-w/2} ${y-50} L${cx-w/2+14} ${y} L${cx+w/2-14} ${y} L${cx+w/2} ${y-50} Z" fill="#fff" ${T}/>`;
  for(let i=1;i<4;i++)s+=linea([[cx-w/2+i*4,y-50+i*12.5],[cx+w/2-i*4,y-50+i*12.5]],1.6,50+i);
  for(let i=1;i<8;i++)s+=linea([[cx-w/2+i*w/8,y-50],[cx-w/2+14+i*(w-28)/8,y]],1.4,60+i);
  return s;};
F.cestaAsa=function(cx,y,w){return `<path d="M${cx-w/2+6} ${y-50} Q${cx} ${y-150} ${cx+w/2-6} ${y-50}" fill="none" stroke="#111" stroke-width="10"/><path d="M${cx-w/2+6} ${y-50} Q${cx} ${y-150} ${cx+w/2-6} ${y-50}" fill="none" stroke="#fff" stroke-width="5"/>`;};
F.etiqueta=function(x,y,txt){return `<path d="M${x} ${y} L${x+60} ${y} L${x+60} ${y+28} L${x} ${y+28} Z" fill="#fff" ${t(2)}/>`+linea([[x+30,y],[x+30,y+40]],2,70)+`<text x="${x+30}" y="${y+20}" text-anchor="middle" font-family="Arial" font-weight="bold" font-size="14" fill="#111">${txt}</text>`;};
F.bandeja=function(cx,y,w){return `<ellipse cx="${cx}" cy="${y}" rx="${w/2}" ry="14" fill="#fff" ${T}/><ellipse cx="${cx}" cy="${y-3}" rx="${w/2-10}" ry="9" fill="none" ${t(1.4)}/>`;};
F.plato=function(cx,y,w){return `<ellipse cx="${cx}" cy="${y}" rx="${w/2}" ry="${w/9}" fill="#fff" ${T}/><ellipse cx="${cx}" cy="${y-2}" rx="${w/2-16}" ry="${w/9-5}" fill="none" ${t(1.6)}/>`;};
F.cubiertos=function(x,y){return `<path d="M${x} ${y} L${x+4} ${y-70} M${x-6} ${y-70} L${x-5} ${y-90} M${x+4} ${y-70} L${x+4} ${y-92} M${x+14} ${y-70} L${x+13} ${y-90} M${x-6} ${y-70} Q${x+4} ${y-60} ${x+14} ${y-70}" fill="none" ${t(2.6)}/>`;};
F.servilleta=function(x,y){return `<path d="M${x} ${y} L${x+50} ${y-6} L${x+60} ${y+10} L${x+8} ${y+16} Z" fill="url(#rv)" ${t(2)}/>`;};
F.perchero=function(cx,y){return linea([[cx-150,y],[cx+150,y]],5,80)+[-110,0,110].map((d,i)=>`<path d="M${cx+d} ${y} q0 16 10 18 q8 2 6 -8" fill="none" ${t(3)}/>`).join('');};
F.percha=function(cx,y){return `<path d="M${cx} ${y} q-10 -14 2 -20 q12 -4 10 8 M${cx} ${y} L${cx-80} ${y+38} L${cx+80} ${y+38} Z" fill="none" ${t(3)}/>`;};
F.felpudo=function(cx,y,w){return `<path d="M${cx-w/2} ${y} L${cx-w/2+20} ${y-30} L${cx+w/2-20} ${y-30} L${cx+w/2} ${y} Z" fill="url(#r2)" ${t(2.6)}/>`;};
F.puerta=function(x,y,w,h){return `<rect x="${x}" y="${y-h}" width="${w}" height="${h}" fill="#fff" ${T}/><rect x="${x+14}" y="${y-h+16}" width="${w-28}" height="${h/2-24}" fill="#fff" ${t(2)}/><rect x="${x+14}" y="${y-h/2+8}" width="${w-28}" height="${h/2-24}" fill="#fff" ${t(2)}/><circle cx="${x+w-16}" cy="${y-h/2}" r="5" fill="#111"/>`;};
F.arbusto=function(cx,y,s=1){return `<g transform="translate(${cx},${y}) scale(${s})"><path d="M-50 0 Q-66 -20 -46 -36 Q-50 -64 -18 -62 Q-6 -84 20 -70 Q48 -76 50 -46 Q70 -30 54 0 Z" fill="#fff" ${T}/><path d="M-30 -30 q6 -6 12 0 M6 -48 q6 -6 12 0 M20 -20 q6 -6 12 0" fill="none" ${t(1.6)}/><path d="M30 -60 Q60 -40 48 -4 L40 -6 Q46 -36 28 -54 Z" fill="url(#r)"/></g>`;};
F.nubes=function(){return `<path d="M40 60 q0 -20 22 -18 q8 -16 28 -8 q20 -4 20 14 q14 4 6 14 Z M290 44 q0 -16 18 -14 q8 -14 24 -6 q16 -2 16 12 q12 4 4 12 Z" fill="#fff" ${t(2)}/>`;};
F.estrellasHielo=function(){return '';};
F.libroCerrado=function(x,y,w,h,ang=0){return `<g transform="translate(${x},${y}) rotate(${ang})"><rect x="0" y="${-h}" width="${w}" height="${h}" rx="3" fill="#fff" ${T}/><path d="M${w} ${-h+4} L${w+8} ${-h+10} L${w+8} 6 L4 6 L0 0" fill="url(#rv)" ${t(2)}/><path d="M10 ${-h+14} h${w-20} M10 ${-h+24} h${w-34}" ${t(2)}/></g>`;};
F.lampara=function(x,y){return `<ellipse cx="${x}" cy="${y}" rx="32" ry="7" fill="#fff" ${T}/>`+linea([[x,y],[x-10,y-70],[x+30,y-110]],4,90)+`<path d="M${x+10} ${y-120} L${x+60} ${y-96} L${x+44} ${y-72} Z" fill="#fff" ${T}/><path d="M${x+44} ${y-72} L${x+70} ${y-30} M${x+52} ${y-84} L${x+92} ${y-50}" stroke="#111" stroke-width="1.2" stroke-dasharray="4 5"/>`;};
module.exports=F;
F.abeto=function(cx,y,s=1){let o=`<g transform="translate(${cx},${y}) scale(${s})"><rect x="-8" y="-24" width="16" height="24" fill="#111"/>`;
  [[0,-24,70],[0,-70,56],[0,-112,42]].forEach(([a,b,w],i)=>{o+=`<path d="M${-w} ${b} Q0 ${b-14} ${w} ${b} L${w*.4} ${b-48} Q0 ${b-40} ${-w*.4} ${b-48} Z" fill="#fff" ${T}/><path d="M${w*.2} ${b-6} Q${w*.6} ${b-10} ${w*.9} ${b-2} L${w*.4} ${b-44} Z" fill="url(#r)"/>`;});
  o+=`<path d="M-24 -156 L0 -190 L24 -156 Q0 -162 -24 -156 Z" fill="#fff" ${T}/>`;
  return o+'</g>';};
module.exports=F;
