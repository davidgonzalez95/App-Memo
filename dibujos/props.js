// Objetos dibujados a mano alzada, con el mismo trazo que las personas (tinta #111, puntas redondas).
const T='stroke="#111" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"';
const t=(w)=>`stroke="#111" stroke-width="${w}" stroke-linecap="round" stroke-linejoin="round"`;
// Pequeño temblor de mano: desplaza los puntos de una polilínea de forma determinista.
function rnd(seed){let s=seed%2147483647;if(s<=0)s+=2147483646;return()=>(s=s*16807%2147483647)/2147483647;}
function mano(pts,seed=1,amp=0.8){const r=rnd(seed);return pts.map(([x,y])=>[x+(r()-.5)*amp*2,y+(r()-.5)*amp*2]);}
function linea(pts,w=3,seed=1,fill='none'){const p=mano(pts,seed);let d='M'+p[0].join(' ');
  for(let i=1;i<p.length;i++){const [x0,y0]=p[i-1],[x1,y1]=p[i];d+=` Q${(x0+x1)/2+(rnd(seed+i)()-.5)*1.2} ${(y0+y1)/2+(rnd(seed+i*7)()-.5)*1.2} ${x1} ${y1}`;}
  return `<path d="${d}" fill="${fill}" ${t(w)}/>`;}
function suelo(y=282,x0=20,x1=380){return linea([[x0,y],[x0+90,y+1],[x0+200,y-1],[x1,y]],2.4,7);}
function mesa(x,y,w,h){ // tablero con canto y patas
  return `<rect x="${x}" y="${y}" width="${w}" height="12" rx="3" fill="#fff" ${T}/>`+
  linea([[x+14,y+12],[x+14,y+h]],3,3)+linea([[x+w-14,y+12],[x+w-14,y+h]],3,4);}
function tarta(cx,y){ // tarta de dos pisos con velas
  let s=`<path d="M${cx-48} ${y} L${cx-48} ${y-34} Q${cx} ${y-44} ${cx+48} ${y-34} L${cx+48} ${y} Z" fill="#fff" ${T}/>`;
  s+=`<path d="M${cx-48} ${y-34} Q${cx-40} ${y-22} ${cx-30} ${y-32} Q${cx-20} ${y-20} ${cx-10} ${y-31} Q${cx} ${y-19} ${cx+10} ${y-31} Q${cx+20} ${y-20} ${cx+30} ${y-32} Q${cx+40} ${y-22} ${cx+48} ${y-34}" fill="none" ${t(2.2)}/>`;
  s+=`<path d="M${cx-30} ${y-40} L${cx-30} ${y-62} Q${cx} ${y-68} ${cx+30} ${y-62} L${cx+30} ${y-40}" fill="#fff" ${T}/>`;
  for(const dx of [-16,0,16]){s+=`<rect x="${cx+dx-2.5}" y="${y-86}" width="5" height="20" fill="#fff" ${t(2)}/>`+
   `<path d="M${cx+dx} ${y-88} q-5 -7 0 -14 q5 7 0 14 Z" fill="#111"/>`;}
  s+=`<ellipse cx="${cx}" cy="${y+2}" rx="60" ry="6" fill="#fff" ${t(2.4)}/>`;
  return s;}
function guirnalda(x0,x1,y){let s=linea([[x0,y],[(x0+x1)/2,y+26],[x1,y]],2,5);
  for(let i=1;i<8;i++){const x=x0+(x1-x0)*i/8,yy=y+26*(1-Math.pow(2*i/8-1,2));s+=`<path d="M${x-8} ${yy} L${x+8} ${yy} L${x} ${yy+16} Z" fill="${i%2?'#111':'#fff'}" ${t(2)}/>`;}return s;}
function globo(x,y,f){return `<ellipse cx="${x}" cy="${y}" rx="17" ry="21" fill="${f||'#fff'}" ${T}/>`+linea([[x,y+21],[x-4,y+40],[x+3,y+60]],2,x);}
function carro(x,y){ // carrito de la compra, rueda a la altura y
  let s=linea([[x,y-110],[x+14,y-110],[x+30,y-40],[x+130,y-40],[x+142,y-100],[x+24,y-100]],3,11);
  for(let i=1;i<6;i++) s+=linea([[x+24+i*20,y-100],[x+30+i*17,y-40]],1.8,20+i);
  s+=linea([[x+19,y-80],[x+138,y-80]],1.8,31)+linea([[x+24,y-60],[x+134,y-60]],1.8,32);
  s+=linea([[x+30,y-40],[x+26,y-18],[x+136,y-18],[x+130,y-40]],3,12);
  for(const wx of [x+38,x+122]) s+=`<circle cx="${wx}" cy="${y-8}" r="8" fill="#fff" ${T}/><circle cx="${wx}" cy="${y-8}" r="2" fill="#111"/>`;
  // compra asomando
  s+=`<rect x="${x+40}" y="${y-132}" width="30" height="36" rx="3" fill="#fff" ${T}/>`+linea([[x+46,y-120],[x+64,y-120]],2,40);
  s+=`<path d="M${x+80} ${y-100} L${x+84} ${y-138} L${x+96} ${y-138} L${x+100} ${y-100} Z" fill="#fff" ${T}/><rect x="${x+85}" y="${y-150}" width="10" height="12" fill="#111"/>`;
  s+=`<path d="M${x+108} ${y-100} Q${x+112} ${y-130} ${x+128} ${y-126} Q${x+124} ${y-108} ${x+108} ${y-100} Z" fill="#fff" ${T}/>`;
  return s;}
function estanteria(x,y,w,h,seed){ // estantería con productos
  let s=`<rect x="${x}" y="${y}" width="${w}" height="${h}" fill="#fff" ${t(2.4)}/>`;const r=rnd(seed||9);
  const filas=4;for(let f=1;f<=filas;f++){const yy=y+h*f/filas;s+=linea([[x,yy],[x+w,yy]],2.4,f+seed);
    let xx=x+6;while(xx<x+w-14){const bw=8+r()*12,bh=14+r()*(h/filas-22);const tipo=r();
      if(tipo<.4)s+=`<rect x="${xx}" y="${yy-bh}" width="${bw}" height="${bh}" fill="${r()<.3?'#111':'#fff'}" ${t(1.6)}/>`;
      else if(tipo<.75)s+=`<path d="M${xx} ${yy} L${xx} ${yy-bh*.7} Q${xx} ${yy-bh} ${xx+bw/2} ${yy-bh} Q${xx+bw} ${yy-bh} ${xx+bw} ${yy-bh*.7} L${xx+bw} ${yy} Z" fill="#fff" ${t(1.6)}/>`;
      else s+=`<ellipse cx="${xx+bw/2}" cy="${yy-bh/3}" rx="${bw/2}" ry="${bh/3}" fill="#fff" ${t(1.6)}/>`;
      xx+=bw+3+r()*4;}}
  return s;}
function libro(x,y,w){ // libro abierto visto de frente
  const h=w*0.32;return `<path d="M${x} ${y} Q${x+w/4} ${y-h*.5} ${x+w/2} ${y-h*.15} Q${x+w*3/4} ${y-h*.5} ${x+w} ${y} L${x+w} ${y-h} Q${x+w*3/4} ${y-h*1.4} ${x+w/2} ${y-h*1.1} Q${x+w/4} ${y-h*1.4} ${x} ${y-h} Z" fill="#fff" ${T}/>`+
  linea([[x+w/2,y-h*.15],[x+w/2,y-h*1.1]],2,3)+[.25,.45,.65].map((k,i)=>linea([[x+8,y-h*(1-k)-4],[x+w/2-8,y-h*(1-k)+2]],1.4,i+8)+linea([[x+w/2+8,y-h*(1-k)+2],[x+w-8,y-h*(1-k)-4]],1.4,i+18)).join('');}
function libros(x,y,n){let s='',xx=x;const r=rnd(5);for(let i=0;i<n;i++){const w=10+r()*8,h=40+r()*22;
  s+=`<rect x="${xx}" y="${y-h}" width="${w}" height="${h}" rx="1.5" fill="${r()<.35?'#111':'#fff'}" ${t(2)}/>`;xx+=w+1;}return s;}
module.exports={T,t,linea,suelo,mesa,tarta,guirnalda,globo,carro,estanteria,libro,libros,rnd};
const P2=module.exports;
P2.agua=function(y){let s=`<rect x="0" y="${y}" width="400" height="${300-y}" fill="#fff"/>`;
  for(let k=0;k<4;k++){const yy=y+k*22;let d=`M-10 ${yy}`;for(let x=-10;x<410;x+=40)d+=` q10 -8 20 0 t20 0`;s+=`<path d="${d}" fill="none" ${P2.t(k?1.8:3)} opacity="${1-k*.2}"/>`;}
  return s;};
P2.corchera=function(y){let s=P2.linea([[0,y],[400,y]],1.6,3);for(let x=8;x<400;x+=22)s+=`<ellipse cx="${x}" cy="${y}" rx="9" ry="5" fill="${(x/22|0)%2?'#111':'#fff'}" ${P2.t(1.6)}/>`;return s;};
P2.brazoNado=function(x,y){ // crol: el brazo sale del agua detrás de la cabeza y pasa por encima hacia delante
  const d=`M${x} ${y} C${x+4} ${y-92} ${x-70} ${y-104} ${x-118} ${y-62}`;
  return `<path d="${d}" fill="none" stroke="#111" stroke-width="21" stroke-linecap="round"/><path d="${d}" fill="none" stroke="#fff" stroke-width="15" stroke-linecap="round"/>`+
  `<g transform="translate(${x-120},${y-60}) rotate(150)"><path d="M-4 -9 q14 -4 24 2 q6 6 -2 10 q-10 4 -22 3 Z" fill="#fff" ${P2.t(2.6)}/></g>`;};
P2.salpicon=function(x,y){return `<path d="M${x-14} ${y+2} q-8 -8 -4 -16 M${x+18} ${y} q8 -8 6 -16 M${x-150} ${y-30} q-6 6 -4 14 M${x-160} ${y-26} q-4 4 -2 10" fill="none" ${P2.t(2)}/>`+
  [[x-24,y-14],[x+28,y-20],[x-170,y-12]].map(([a,b])=>`<circle cx="${a}" cy="${b}" r="2.4" fill="#111"/>`).join('');};
P2.pantalla=function(){return `<path d="M30 18 L370 18 L364 128 L36 128 Z" fill="#fff" ${P2.T}/>`+
  P2.linea([[70,40],[150,95]],1.4,2)+P2.linea([[110,34],[210,108]],1.4,3)+P2.linea([[240,30],[330,100]],1.4,4)+
  `<path d="M80 120 l40 -50 l30 30 l40 -60 l50 80" fill="none" ${P2.t(2.2)}/>`;};
P2.butacas=function(y){let s='';for(let i=0;i<5;i++){const x=-20+i*90;s+=`<path d="M${x} 300 L${x} ${y+12} Q${x} ${y} ${x+14} ${y} L${x+70} ${y} Q${x+84} ${y} ${x+84} ${y+12} L${x+84} 300 Z" fill="#111" ${P2.T}/>`+
  P2.linea([[x+12,y+10],[x+72,y+10]],1.6,i).replace('#111','#fff');}return s;};
P2.palomitas=function(x,y){return `<path d="M${x} ${y} L${x-6} ${y-44} L${x+38} ${y-44} L${x+32} ${y} Z" fill="#fff" ${P2.T}/>`+
  [8,20].map(d=>P2.linea([[x+d-3,y-44],[x+d,y]],2,d)).join('')+
  [[0,-50],[10,-56],[22,-54],[32,-50],[16,-62],[4,-60],[28,-60]].map(([a,b])=>`<circle cx="${x+a}" cy="${y+b}" r="7" fill="#fff" ${P2.t(2)}/>`).join('');};
P2.cocina=function(y){ // encimera con fogón, sartén con huevo y vapor; campana arriba
  let s=`<rect x="20" y="${y}" width="360" height="${300-y}" fill="#fff" ${P2.T}/>`+P2.linea([[20,y+16],[380,y+16]],2,4);
  for(const x of [60,160,260,340]) s+=`<rect x="${x-16}" y="${y+44}" width="32" height="5" rx="2" fill="#111"/>`;
  s+=`<path d="M70 ${y-2} Q80 ${y-20} 150 ${y-20} Q220 ${y-20} 230 ${y-2} Z" fill="#fff" ${P2.T}/><path d="M228 ${y-10} L300 ${y-26}" ${P2.t(7)}/>`;
  s+=`<path d="M122 ${y-14} q-16 -6 -6 -12 q8 -10 22 -4 q16 -2 16 8 q2 10 -14 10 Z" fill="#fff" ${P2.t(2)}/><circle cx="138" cy="${y-17}" r="6" fill="#111"/>`;
  s+=`<path d="M110 ${y-34} q-8 -12 0 -22 q8 -10 0 -22 M150 ${y-34} q-8 -12 0 -22 q8 -10 0 -22 M190 ${y-34} q-8 -12 0 -22 q8 -10 0 -22" fill="none" ${P2.t(2)}/>`;
  s+=`<path d="M310 ${y} L310 ${y-50} Q310 ${y-60} 330 ${y-60} L350 ${y-60} Q370 ${y-60} 370 ${y-50} L370 ${y} Z" fill="#fff" ${P2.T}/><path d="M304 ${y-58} L376 ${y-58}" ${P2.t(3)}/>`;
  return s;};
P2.cruz=function(x,y){return `<rect x="${x}" y="${y}" width="56" height="56" rx="6" fill="#fff" ${P2.T}/><path d="M${x+21} ${y+10} h14 v12 h12 v14 h-12 v12 h-14 v-12 h-12 v-14 h12 Z" fill="#111"/>`;};
P2.guitarra=function(x,y,ang){ // centro del cuerpo en x,y
  return `<g transform="translate(${x},${y}) rotate(${ang})">`+
  `<rect x="-6" y="-170" width="12" height="130" fill="#fff" ${P2.t(2.6)}/>`+[-150,-130,-110,-90,-70].map(v=>`<path d="M-6 ${v} h12" ${P2.t(1.4)}/>`).join('')+
  `<path d="M-9 -170 L-11 -200 L11 -200 L9 -170 Z" fill="#111" ${P2.t(2)}/>`+
  `<path d="M0 -62 C-34 -62 -36 -34 -24 -22 C-50 -10 -54 40 0 46 C54 40 50 -10 24 -22 C36 -34 34 -62 0 -62 Z" fill="#fff" ${P2.T}/>`+
  `<circle cx="0" cy="-16" r="11" fill="#111"/><rect x="-14" y="16" width="28" height="6" rx="2" fill="#111"/>`+
  [-3,0,3].map(v=>`<path d="M${v} -175 L${v} 18" stroke="#111" stroke-width=".8"/>`).join('')+`</g>`;};
P2.mano=function(x,y,ang){return `<g transform="translate(${x},${y}) rotate(${ang})"><path d="M-10 -8 q10 -6 22 -2 q8 2 6 8 q-2 8 -14 9 q-12 1 -16 -6 Z" fill="#fff" ${P2.t(2.6)}/><path d="M2 -6 q4 4 2 10 M8 -5 q4 4 2 9" fill="none" ${P2.t(1.6)}/></g>`;};
