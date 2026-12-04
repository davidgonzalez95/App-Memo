// Objetos para las escenas sin personas (en las partes de relacionar, el dibujo no debe dar pistas de quién habla).
const X=require('./props');const {T,t,linea}=X;
const N={};
N.bici=function(x,y,s=1){ // x,y = centro entre ruedas a la altura del suelo
  const r=52*s,a=[x-78*s,y-r],b=[x+78*s,y-r],p=[x-6*s,y-r],sill=[x-28*s,y-r-78*s],man=[x+52*s,y-r-82*s];
  let o='';for(const [cx,cy] of [a,b])o+=`<circle cx="${cx}" cy="${cy}" r="${r}" fill="#fff" ${t(3.4)}/><circle cx="${cx}" cy="${cy}" r="${r-7*s}" fill="none" ${t(1.2)}/><circle cx="${cx}" cy="${cy}" r="3.5" fill="#111"/>`+
    [0,30,60,90,120,150].map(g=>{const k=g*Math.PI/180;return `<path d="M${cx-Math.cos(k)*(r-7*s)} ${cy-Math.sin(k)*(r-7*s)} L${cx+Math.cos(k)*(r-7*s)} ${cy+Math.sin(k)*(r-7*s)}" ${t(.8)}/>`}).join('');
  o+=linea([a,p,[x+40*s,y-r-62*s],[sill[0]+4*s,sill[1]+14*s],p],3.4,3)+linea([a,[sill[0]+4*s,sill[1]+14*s]],3.4,4);
  o+=linea([b,[x+40*s,y-r-62*s],man],3.4,5)+linea([[man[0]-14*s,man[1]-4*s],[man[0]+16*s,man[1]+2*s]],5,6);
  o+=linea([[sill[0]+4*s,sill[1]+14*s],sill],3,7)+`<path d="M${sill[0]-20*s} ${sill[1]} q20 -10 40 0 q-20 6 -40 0 Z" fill="#111" ${t(2)}/>`;
  o+=`<circle cx="${p[0]}" cy="${p[1]}" r="${11*s}" fill="#fff" ${t(2.6)}/>`+linea([[p[0]+8*s,p[1]+16*s],[p[0]-8*s,p[1]-16*s]],3,8)+`<rect x="${p[0]+2*s}" y="${p[1]+14*s}" width="${16*s}" height="${5*s}" rx="2" fill="#111"/>`;
  return o;};
N.cama=function(x,y,w){ // cama de hospital con barandilla y ruedas; y = suelo
  let o=`<rect x="${x}" y="${y-96}" width="${w}" height="22" rx="4" fill="#fff" ${T}/>`;
  o+=`<path d="M${x+10} ${y-96} q0 -18 30 -18 q30 0 30 18 Z" fill="#fff" ${t(2.6)}/>`;
  o+=`<path d="M${x+80} ${y-96} q${(w-90)/2} -26 ${w-90} 0 Z" fill="#fff" ${t(2.6)}/>`+linea([[x+120,y-108],[x+w-30,y-106]],1.6,9);
  o+=linea([[x,y-150],[x,y-20]],4,2)+linea([[x+w,y-120],[x+w,y-20]],4,3)+linea([[x,y-150],[x+30,y-150]],4,4).replace('','');
  o+=linea([[x+70,y-70],[x+w-40,y-70]],3,5)+linea([[x+70,y-58],[x+w-40,y-58]],2,6)+[x+90,x+150,x+210].filter(v=>v<x+w-40).map((v,i)=>linea([[v,y-70],[v,y-58]],2,i+10)).join('');
  o+=linea([[x+4,y-40],[x+w-4,y-40]],3,7);
  for(const wx of [x+10,x+w-10])o+=`<circle cx="${wx}" cy="${y-10}" r="9" fill="#fff" ${T}/>`;
  return o;};
N.gotero=function(x,y){return linea([[x,y],[x,y-190]],3,21)+linea([[x-22,y-190],[x+22,y-190]],3,22)+`<path d="M${x+6} ${y-188} q-2 30 6 40 l0 18 q-14 4 -18 -6 l0 -12 q8 -10 12 -40" fill="#fff" ${t(2.4)}/>`+
  `<path d="M${x-8} ${y-130} q-6 50 30 80" fill="none" ${t(1.4)}/>`+`<path d="M${x-20} ${y} l40 0 M${x} ${y} l-14 -6 M${x} ${y} l14 -6" ${t(3)}/>`;};
N.mando=function(x,y,s=1){return `<g transform="translate(${x},${y}) scale(${s})"><path d="M-58 -18 Q-60 -34 -40 -34 L40 -34 Q60 -34 58 -18 L66 24 Q70 44 52 46 Q38 46 30 28 L-30 28 Q-38 46 -52 46 Q-70 44 -66 24 Z" fill="#fff" ${T}/>`+
  `<path d="M-38 -8 h18 M-29 -17 v18" ${t(5)}/>`+[[30,-16],[44,-4],[30,8],[16,-4]].map(([a,b],i)=>`<circle cx="${a}" cy="${b}" r="5.5" fill="${i%2?'#111':'#fff'}" ${t(2)}/>`).join('')+
  `<circle cx="-14" cy="14" r="8" fill="#fff" ${t(2)}/><circle cx="14" cy="14" r="8" fill="#fff" ${t(2)}/></g>`;};
N.escalerilla=function(x,y){ // escalera de piscina que baja al agua en y
  return `<path d="M${x} ${y+40} L${x} ${y-50} Q${x} ${y-76} ${x-26} ${y-76} L${x-40} ${y-76}" fill="none" ${t(4)}/><path d="M${x+44} ${y+40} L${x+44} ${y-50} Q${x+44} ${y-76} ${x+18} ${y-76} L${x+4} ${y-76}" fill="none" ${t(4)}/>`+
  [y-30,y-4,y+22].map((v,i)=>linea([[x,v],[x+44,v]],3.4,30+i)).join('');};
N.gafasNado=function(x,y,s=1){return `<g transform="translate(${x},${y}) scale(${s})"><path d="M-70 0 q-30 6 -44 24 M70 0 q30 6 44 24" fill="none" ${t(3)}/>`+
  `<ellipse cx="-36" cy="0" rx="34" ry="22" fill="#fff" ${T}/><ellipse cx="36" cy="0" rx="34" ry="22" fill="#fff" ${T}/><ellipse cx="-36" cy="0" rx="24" ry="14" fill="#111"/><ellipse cx="36" cy="0" rx="24" ry="14" fill="#111"/>`+
  `<path d="M-44 -6 q6 -4 12 -2 M28 -6 q6 -4 12 -2" stroke="#fff" stroke-width="2.4" stroke-linecap="round" fill="none"/><path d="M-2 0 q2 -6 4 0" ${t(3)} fill="none"/></g>`;};
N.toalla=function(x,y){return `<path d="M${x} ${y} L${x+10} ${y-40} L${x+110} ${y-40} L${x+100} ${y} Z" fill="#fff" ${T}/>`+[14,28,72,86].map((d,i)=>linea([[x+d+8,y-40],[x+d,y]],1.6,40+i)).join('');};
N.regalo=function(x,y,w=70){const h=w*.8;return `<rect x="${x}" y="${y-h}" width="${w}" height="${h}" fill="#fff" ${T}/><rect x="${x+w/2-6}" y="${y-h}" width="12" height="${h}" fill="#111"/>`+
  `<rect x="${x-5}" y="${y-h-16}" width="${w+10}" height="16" fill="#fff" ${T}/><rect x="${x+w/2-6}" y="${y-h-16}" width="12" height="16" fill="#111"/>`+
  `<path d="M${x+w/2} ${y-h-16} q-30 -26 -32 -6 q4 10 32 6 q30 -26 32 -6 q-4 10 -32 6" fill="#fff" ${t(2.6)}/>`;};
N.munecoNieve=function(x,y){return `<circle cx="${x}" cy="${y-48}" r="50" fill="#fff" ${T}/><circle cx="${x}" cy="${y-128}" r="36" fill="#fff" ${T}/><circle cx="${x}" cy="${y-190}" r="28" fill="#fff" ${T}/>`+
  `<circle cx="${x-10}" cy="${y-196}" r="3.5" fill="#111"/><circle cx="${x+10}" cy="${y-196}" r="3.5" fill="#111"/><path d="M${x} ${y-188} l24 6 l-24 2 Z" fill="#111"/>`+
  [y-140,y-122,y-60,y-36].map(v=>`<circle cx="${x}" cy="${v}" r="4" fill="#111"/>`).join('')+
  `<rect x="${x-22}" y="${y-240}" width="44" height="30" fill="#111"/><rect x="${x-32}" y="${y-214}" width="64" height="7" fill="#111"/>`+
  linea([[x-34,y-132],[x-80,y-160],[x-92,y-176]],3,50)+linea([[x+34,y-132],[x+82,y-156],[x+94,y-170]],3,51)+
  `<path d="M${x-30} ${y-162} q30 14 60 0 l-4 12 q-26 10 -52 0 Z" fill="#fff" ${t(2.4)}/><path d="M${x+14} ${y-154} l6 40 l10 -2 l-6 -38" fill="#fff" ${t(2.4)}/>`;};
N.gafasSol=function(x,y,s=1){return `<g transform="translate(${x},${y}) scale(${s})"><path d="M-62 -8 L-90 -14 M62 -8 L90 -14" ${t(3)}/>`+
  `<path d="M-62 -10 L-8 -10 Q-6 26 -34 26 Q-62 26 -62 -10 Z" fill="#111" ${t(3)}/><path d="M62 -10 L8 -10 Q6 26 34 26 Q62 26 62 -10 Z" fill="#111" ${t(3)}/><path d="M-8 -6 q8 -6 16 0" fill="none" ${t(3)}/></g>`;};
N.sombrilla=function(x,y){return linea([[x,y],[x+16,y-170]],3.4,60)+`<path d="M${x-80} ${y-150} Q${x+10} ${y-230} ${x+112} ${y-170} Q${x+84} ${y-160} ${x+58} ${y-164} Q${x+32} ${y-170} ${x+14} ${y-162} Q${x-12} ${y-160} ${x-34} ${y-152} Q${x-58} ${y-146} ${x-80} ${y-150} Z" fill="#fff" ${T}/>`+
  `<path d="M${x+14} ${y-162} Q${x+6} ${y-200} ${x+16} ${y-204} M${x+58} ${y-164} Q${x+54} ${y-196} ${x+16} ${y-204} M${x-34} ${y-152} Q${x-20} ${y-190} ${x+16} ${y-204}" fill="none" ${t(2)}/>`;};
N.charco=function(x,y,w){return `<ellipse cx="${x}" cy="${y}" rx="${w}" ry="${w/7}" fill="#fff" ${t(2)}/><path d="M${x-w/3} ${y} q${w/6} -4 ${w/3} 0" fill="none" ${t(1.4)}/>`;};
N.bufanda=function(x,y){return `<path d="M${x} ${y} q60 -20 120 0 l-6 18 q-54 -16 -108 0 Z" fill="#111" ${t(2.4)}/><path d="M${x+86} ${y+10} l-10 74 l22 4 l8 -74" fill="#fff" ${t(2.6)}/>`+[0,1,2].map(i=>linea([[x+78+i*8,y+84],[x+76+i*8,y+96]],2,70+i)).join('');};
N.correa=function(x1,y1,x2,y2){return linea([[x1,y1],[(x1+x2)/2,y2+30],[x2,y2]],2.4,80)+`<path d="M${x2-10} ${y2} q10 -22 20 0 q-10 8 -20 0 Z" fill="none" ${t(3)}/>`;};
N.cuenco=function(x,y){return `<path d="M${x-30} ${y-24} L${x+30} ${y-24} Q${x+28} ${y} ${x} ${y} Q${x-28} ${y} ${x-30} ${y-24} Z" fill="#fff" ${T}/><path d="M${x-14} ${y-14} h28" ${t(2)}/>`;};
N.atril=function(x,y){return `<rect x="${x}" y="${y}" width="80" height="54" fill="#fff" ${t(2.4)}/>`+[12,24,36].map((d,i)=>linea([[x+8,y+d],[x+72,y+d]],1.2,90+i)).join('')+
  [[22,12],[40,24],[58,36]].map(([a,b])=>`<ellipse cx="${x+a}" cy="${y+b}" rx="4" ry="3" fill="#111"/>`).join('');};
N.notas=function(x,y){return `<path d="M${x} ${y} l0 -40 l26 -8 l0 40" fill="none" ${t(2.6)}/><ellipse cx="${x-6}" cy="${y}" rx="8" ry="6" fill="#111"/><ellipse cx="${x+20}" cy="${y-8}" rx="8" ry="6" fill="#111"/>`+
  `<path d="M${x+60} ${y-20} l0 -36 q10 8 16 18" fill="none" ${t(2.6)}/><ellipse cx="${x+54}" cy="${y-20}" rx="8" ry="6" fill="#111"/>`;};
module.exports=N;
