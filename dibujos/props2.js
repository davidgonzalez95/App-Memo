// Objetos para las opciones con dibujo (frutas, bebidas, transporte...) y más escenas.
const X=require('./props');const {t,T,linea}=X;
const O={};
const C=(cx,cy,r,f='#fff',w=3)=>`<circle cx="${cx}" cy="${cy}" r="${r}" fill="${f}" ${t(w)}/>`;
O.manzana=(x,y,s=1)=>`<g transform="translate(${x},${y}) scale(${s})"><path d="M0 -26 C-14 -40 -46 -34 -46 -4 C-46 26 -22 44 -8 38 C-4 36 4 36 8 38 C22 44 46 26 46 -4 C46 -34 14 -40 0 -26 Z" fill="#fff" ${T}/>`+
 `<path d="M0 -26 Q-2 -40 4 -50" fill="none" ${t(3.4)}/><path d="M4 -44 Q20 -56 32 -44 Q18 -34 4 -44 Z" fill="#fff" ${t(2.4)}/><path d="M8 -44 L26 -45" ${t(1.4)}/>`+
 `<path d="M-30 -12 Q-30 -24 -20 -28" fill="none" ${t(2)}/></g>`;
O.platano=(x,y,s=1,r=0)=>`<g transform="translate(${x},${y}) rotate(${r}) scale(${s})"><path d="M-60 -18 Q-20 30 52 -6 L58 -14 Q60 -22 54 -20 Q4 4 -50 -28 Z" fill="#fff" ${T}/>`+
 `<path d="M-52 -22 Q-4 14 54 -16" fill="none" ${t(1.6)}/><path d="M54 -20 L64 -28 L66 -24 L58 -14" fill="#111" ${t(2)}/><path d="M-60 -18 L-64 -14 L-52 -24" fill="#111" ${t(2)}/></g>`;
O.naranja=(x,y,s=1)=>`<g transform="translate(${x},${y}) scale(${s})">`+C(0,0,40)+[[-14,-12],[10,-20],[18,4],[-6,10],[-22,14],[6,24],[24,-6]].map(([a,b])=>`<circle cx="${a}" cy="${b}" r="1.6" fill="#111"/>`).join('')+
 `<path d="M-4 -40 l4 -6 l4 6" fill="none" ${t(2.4)}/><path d="M2 -44 Q18 -58 30 -46 Q16 -36 2 -44 Z" fill="#fff" ${t(2.4)}/><path d="M-26 -18 Q-28 -28 -18 -32" fill="none" ${t(2)}/></g>`;
O.tomate=(x,y,s=1)=>`<g transform="translate(${x},${y}) scale(${s})"><path d="M0 -30 C-30 -34 -48 -16 -46 6 C-44 30 -20 40 0 38 C20 40 44 30 46 6 C48 -16 30 -34 0 -30 Z" fill="#fff" ${T}/>`+
 `<path d="M0 -30 L-18 -40 L-6 -30 L-24 -24 L-4 -26 L0 -14 L4 -26 L24 -24 L6 -30 L18 -40 Z" fill="#111" ${t(2)}/><path d="M0 -32 L2 -44" ${t(3)}/>`+
 `<path d="M-14 -24 Q-24 -2 -18 22 M14 -24 Q24 -2 18 22" fill="none" ${t(1.6)}/><path d="M-32 -6 Q-32 -18 -24 -22" fill="none" ${t(2)}/></g>`;
O.pimiento=(x,y,s=1)=>`<g transform="translate(${x},${y}) scale(${s})"><path d="M-6 -30 C-30 -36 -42 -20 -40 0 C-38 26 -30 44 -14 46 C-6 47 -2 42 0 40 C2 42 8 47 16 46 C32 44 40 26 40 0 C42 -20 30 -36 6 -30 Z" fill="#fff" ${T}/>`+
 `<path d="M0 -30 Q-2 -12 0 40 M-20 -28 Q-26 6 -14 44 M20 -28 Q26 6 14 44" fill="none" ${t(1.6)}/><path d="M-10 -32 Q0 -38 10 -32 L6 -36 Q4 -48 12 -56" fill="none" ${t(3.4)}/><path d="M-10 -32 Q0 -26 10 -32" fill="none" ${t(2.4)}/></g>`;
O.taza=(x,y,s=1,bolsita=false)=>`<g transform="translate(${x},${y}) scale(${s})"><ellipse cx="0" cy="46" rx="70" ry="12" fill="#fff" ${t(2.6)}/>`+
 `<path d="M44 -6 C76 -8 76 34 40 30" fill="none" stroke="#111" stroke-width="13"/><path d="M44 -6 C76 -8 76 34 40 30" fill="none" stroke="#fff" stroke-width="7"/>`+
 `<path d="M-48 -18 L-42 30 Q-40 44 -22 44 L22 44 Q40 44 42 30 L48 -18 Z" fill="#fff" ${T}/><ellipse cx="0" cy="-18" rx="48" ry="10" fill="${bolsita?'#fff':'#111'}" ${t(3)}/>`+
 (bolsita?`<path d="M30 -20 Q44 -30 46 -14 L48 10" fill="none" ${t(1.6)}/><rect x="40" y="10" width="16" height="18" fill="#fff" ${t(2)}/><path d="M43 16 h10 M43 21 h8" ${t(1.2)}/>`:
 `<path d="M-14 -36 q-8 -12 0 -22 q8 -10 0 -22 M12 -36 q-8 -12 0 -22 q8 -10 0 -22" fill="none" ${t(2.2)}/>`)+
 `<path d="M-34 -2 Q-32 18 -26 30" fill="none" ${t(1.8)}/></g>`;
O.leche=(x,y,s=1)=>`<g transform="translate(${x},${y}) scale(${s})"><path d="M-62 -40 L-62 50 L-6 50 L-6 -40 L-20 -64 L-48 -64 Z" fill="#fff" ${T}/><path d="M-48 -64 L-48 -76 L-20 -76 L-20 -64" fill="#fff" ${T}/><path d="M-62 -40 L-6 -40" ${t(2.4)}/>`+
 `<path d="M-56 -6 q8 -8 16 0 t16 0 t14 0" fill="none" ${t(2)}/><text x="-34" y="26" text-anchor="middle" font-family="Arial" font-weight="bold" font-size="15" fill="#111">MILCH</text>`+
 `<path d="M12 -30 L18 50 L54 50 L60 -30 Z" fill="#fff" ${T}/><path d="M14 -6 L58 -6" ${t(2)}/><path d="M16 -6 L20 48 L52 48 L56 -6 Z" fill="#e6e6e6"/><path d="M14 -6 L58 -6" ${t(2)}/><path d="M24 4 L26 40" ${t(1.6)} stroke="#fff"/></g>`;
O.ensalada=(x,y,s=1)=>`<g transform="translate(${x},${y}) scale(${s})">`+
 `<path d="M-56 -10 q-6 -22 14 -26 q4 -18 24 -12 q10 -16 28 -4 q18 -10 26 8 q20 0 14 24 Z" fill="#fff" ${t(2.6)}/><path d="M-40 -14 q8 -6 14 2 M-8 -20 q8 -8 16 0 M20 -14 q8 -8 16 2" fill="none" ${t(1.8)}/>`+
 C(-20,-16,8,'#111',2)+C(14,-24,7,'#fff',2)+C(34,-18,6,'#111',2)+
 `<path d="M-74 -10 L74 -10 Q70 40 0 44 Q-70 40 -74 -10 Z" fill="#fff" ${T}/><path d="M-40 44 L40 44" ${t(3)}/><path d="M-50 4 Q-30 26 0 30" fill="none" ${t(1.6)}/>`+
 `<path d="M54 -40 L70 -84 M66 -38 L80 -80" ${t(3)}/></g>`;
O.vino=(x,y,s=1)=>`<g transform="translate(${x},${y}) scale(${s})"><path d="M-46 50 L-46 -20 Q-46 -36 -34 -44 L-34 -84 L-18 -84 L-18 -44 Q-6 -36 -6 -20 L-6 50 Z" fill="#fff" ${T}/><rect x="-36" y="-92" width="20" height="12" fill="#111"/>`+
 `<rect x="-42" y="-6" width="32" height="34" fill="#fff" ${t(2)}/><path d="M-36 4 h20 M-36 12 h16" ${t(1.4)}/><path d="M-46 50 L-6 50" ${t(3)}/>`+
 `<path d="M14 -40 L54 -40 Q56 -4 34 0 Q12 -4 14 -40 Z" fill="#fff" ${T}/><path d="M16 -22 Q34 -18 52 -22 Q50 -2 34 0 Q18 -2 16 -22 Z" fill="#111"/><path d="M34 0 L34 44 M18 48 Q34 40 50 48" fill="none" ${t(3)}/></g>`;
O.tarta=(x,y,s=1)=>`<g transform="translate(${x},${y}) scale(${s})">`+X.tarta(0,40)+`</g>`;
O.coche=(x,y,s=1)=>`<g transform="translate(${x},${y}) scale(${s})"><path d="M-130 20 L-130 -10 Q-128 -22 -110 -26 L-70 -32 L-40 -64 Q-34 -70 -20 -70 L50 -70 Q66 -70 76 -60 L104 -30 L124 -24 Q136 -20 136 -6 L136 20 Z" fill="#fff" ${T}/>`+
 `<path d="M-60 -34 L-34 -60 L0 -60 L0 -34 Z M10 -34 L10 -60 L50 -60 Q60 -60 66 -52 L86 -34 Z" fill="#e6e6e6" ${t(2.4)}/><path d="M4 -32 L4 16 M-20 -10 h14 M30 -10 h14" ${t(2)}/>`+
 `<path d="M-130 -2 h16 M118 -10 q10 0 16 4" ${t(2.4)}/>`+[-80,84].map(cx=>C(cx,22,26,'#111')+C(cx,22,11,'#fff',2)).join('')+`</g>`;
O.bus=(x,y,s=1)=>{let w=`<g transform="translate(${x},${y}) scale(${s})"><path d="M-160 30 L-160 -92 Q-160 -104 -148 -104 L150 -104 Q162 -104 164 -90 L170 -30 L170 30 Z" fill="#fff" ${T}/>`;
 for(let i=0;i<5;i++)w+=`<rect x="${-148+i*56}" y="-90" width="46" height="46" rx="3" fill="#e6e6e6" ${t(2.2)}/>`;
 w+=`<path d="M136 -90 L156 -90 L162 -40 L136 -40 Z" fill="#e6e6e6" ${t(2.2)}/><rect x="-60" y="-34" width="38" height="62" fill="#fff" ${t(2.2)}/><path d="M-41 -34 V28" ${t(1.6)}/>`+
 `<path d="M-160 -12 H170" ${t(2)}/><rect x="-140" y="-120" width="70" height="16" fill="#111"/><text x="-105" y="-107" text-anchor="middle" font-family="Arial" font-weight="bold" font-size="12" fill="#fff">23</text>`+
 [-110,110].map(cx=>C(cx,32,22,'#111')+C(cx,32,9,'#fff',2)).join('')+`</g>`;return w;};
O.chaqueta=(x,y,s=1)=>`<g transform="translate(${x},${y}) scale(${s})"><path d="M-30 -80 L-70 -62 Q-86 -56 -88 -36 L-96 60 L-74 64 L-64 -14 L-62 80 L62 80 L64 -14 L74 64 L96 60 L88 -36 Q86 -56 70 -62 L30 -80 L0 -60 Z" fill="#fff" ${T}/>`+
 `<path d="M-30 -80 L-18 -30 L0 -60 L18 -30 L30 -80" fill="none" ${t(2.4)}/><path d="M0 -60 L0 80" ${t(2.4)}/>`+[-30,0,30].map(v=>C(8,v,3,'#111',1.4)).join('')+
 `<path d="M-50 20 L-22 20 L-22 46 L-50 46 Z M26 20 L52 20 L52 46 L26 46 Z" fill="none" ${t(2)}/><path d="M-50 26 h28 M26 26 h26" ${t(1.4)}/><path d="M-0 -82 Q-10 -100 0 -108 Q10 -116 14 -104" fill="none" ${t(2.6)}/></g>`;
O.planta=(x,y,s=1)=>{let w=`<g transform="translate(${x},${y}) scale(${s})">`;const H=[[-70,-90],[-40,-130],[0,-150],[40,-128],[74,-96],[-90,-40],[92,-50]];
 for(const [a,b] of H) w+=`<path d="M0 0 Q${a*.3} ${b*.5} ${a} ${b} Q${a*.7+(a>0?-20:20)} ${b*.6} 0 0 Z" fill="#fff" ${t(2.6)}/><path d="M0 0 Q${a*.4} ${b*.55} ${a*.9} ${b*.92}" fill="none" ${t(1.4)}/>`;
 w+=`<path d="M-50 0 L-40 80 L40 80 L50 0 Z" fill="#fff" ${T}/><rect x="-56" y="-8" width="112" height="16" rx="3" fill="#fff" ${T}/><path d="M-44 30 L44 30" ${t(1.6)}/></g>`;return w;};
O.botas=(x,y,s=1)=>{const b=(dx,fl)=>`<g transform="translate(${dx},0) scale(${fl},1)"><path d="M-40 -90 L10 -90 L14 -30 Q20 -16 50 -10 Q74 -4 74 16 L74 26 L-46 26 L-46 -40 Z" fill="#fff" ${T}/>`+
 `<path d="M-46 26 L74 26 L74 36 L-46 36 Z" fill="#111" ${t(2)}/>`+[-76,-62,-48].map(v=>`<path d="M-4 ${v} L16 ${v+2}" ${t(2)}/>`).join('')+`<circle cx="-6" cy="-76" r="2.4" fill="#111"/><path d="M-40 -90 Q-50 -96 -40 -100 L12 -100 Q20 -96 10 -90" fill="#fff" ${t(2.4)}/><path d="M-46 -4 Q10 -2 30 -12" fill="none" ${t(1.6)}/></g>`;
 return `<g transform="translate(${x},${y}) scale(${s})">${b(-62,1)}${b(70,1)}</g>`;};
O.museo=(x,y,s=1)=>{let w=`<g transform="translate(${x},${y}) scale(${s})"><path d="M-150 -60 L0 -120 L150 -60 Z" fill="#fff" ${T}/><path d="M-30 -78 L30 -78" ${t(1.6)}/><rect x="-150" y="-60" width="300" height="16" fill="#fff" ${T}/>`;
 for(let i=0;i<6;i++){const cx=-120+i*48;w+=`<rect x="${cx-12}" y="-44" width="24" height="104" fill="#fff" ${t(2.6)}/><path d="M${cx-4} -40 V56 M${cx+4} -40 V56" ${t(1.2)}/>`;}
 w+=`<rect x="-160" y="60" width="320" height="12" fill="#fff" ${T}/><rect x="-172" y="72" width="344" height="12" fill="#fff" ${T}/><text x="0" y="-48" text-anchor="middle" font-family="Georgia" font-size="11" letter-spacing="3" fill="#111">MUSEUM</text></g>`;return w;};
O.camara=(x,y,s=1)=>`<g transform="translate(${x},${y}) scale(${s})"><path d="M-90 -40 L-40 -40 L-28 -62 L28 -62 L40 -40 L90 -40 Q100 -40 100 -30 L100 50 Q100 60 90 60 L-90 60 Q-100 60 -100 50 L-100 -30 Q-100 -40 -90 -40 Z" fill="#fff" ${T}/>`+
 C(0,10,40)+C(0,10,28,'#111')+C(-8,2,8,'#fff',0)+`<rect x="-84" y="-30" width="24" height="12" rx="2" fill="#fff" ${t(2)}/><rect x="64" y="-54" width="22" height="12" rx="2" fill="#111"/><path d="M-100 0 H-40 M40 0 H100" ${t(1.6)}/></g>`;
module.exports=O;
const O2=module.exports;
O2.racimo=(x,y,s=1)=>`<g transform="translate(${x},${y}) scale(${s})">`+[-16,0,16].map(r=>`<g transform="rotate(${r}) translate(60,18)">${O2.platano(0,0,1,0)}</g>`).join('')+`<path d="M-6 -4 L4 4" ${t(6)}/></g>`;
O2.perro=(x,y,s=1)=>`<g transform="translate(${x},${y}) scale(${s})">`+ // perro de perfil mirando a la derecha, patas en y=0
 `<path d="M-58 -46 Q-80 -60 -84 -82" fill="none" ${t(7)}/><path d="M-58 -46 Q-80 -60 -84 -82" fill="none" stroke="#fff" stroke-width="2"/>`+
 `<path d="M-62 -48 Q-64 -70 -40 -72 L28 -72 Q40 -72 44 -80 L52 -100 Q56 -112 70 -112 L82 -112 Q90 -110 96 -100 L110 -92 Q116 -86 110 -80 L92 -76 Q80 -74 76 -62 L70 -40 Q66 -30 56 -30 L52 0 L40 0 L40 -30 L-30 -30 L-36 0 L-48 0 L-50 -30 Q-62 -34 -62 -48 Z" fill="#fff" ${T}/>`+
 `<path d="M60 -110 Q48 -112 46 -96 Q46 -80 56 -76 Q62 -90 64 -106 Z" fill="#111" ${t(2)}/><circle cx="84" cy="-100" r="3" fill="#111"/><circle cx="112" cy="-88" r="4" fill="#111"/>`+
 `<path d="M98 -82 Q102 -78 108 -80" fill="none" ${t(1.8)}/><path d="M44 -72 Q50 -66 58 -70" fill="none" ${t(3)}/>`+
 `<path d="M-20 -30 L-16 0 L-6 0 L-8 -30 M20 -30 L24 0 L34 0 L30 -30" fill="#fff" ${T}/>`+
 `<path d="M-30 -60 Q-10 -54 10 -60" fill="none" ${t(1.6)}/><path d="M-44 0 h10 M44 0 h10 M-18 0 h10 M22 0 h10" ${t(3)}/></g>`;
O2.cinta=(x,y)=>`<path d="M${x} ${y} L${x+190} ${y-26} L${x+200} ${y-6} L${x+14} ${y+20} Z" fill="#fff" ${T}/>`+C(x+12,y+8,8)+C(x+192,y-16,8)+
 `<path d="M${x+190} ${y-26} L${x+160} ${y-150} M${x+150} ${y-150} L${x+196} ${y-156}" ${t(4)}/><rect x="${x+146}" y="${y-176}" width="38" height="22" rx="3" fill="#fff" ${T}/><path d="M${x+20} ${y+20} L${x+24} ${y+40} M${x+196} ${y-6} L${x+200} ${y+16}" ${t(3)}/>`+
 [0,1,2,3,4,5,6].map(i=>`<path d="M${x+30+i*24} ${y+2-i*3.2} l2 10" ${t(1.4)}/>`).join('');
O2.pesa=(x,y)=>`<g transform="translate(${x},${y})"><rect x="-30" y="-4" width="60" height="8" fill="#111"/><rect x="-44" y="-16" width="16" height="32" rx="3" fill="#111"/><rect x="28" y="-16" width="16" height="32" rx="3" fill="#111"/></g>`;
O2.piano=(x,y)=>`<g transform="translate(${x},${y})"><rect x="0" y="-150" width="120" height="150" fill="#fff" ${T}/><path d="M-30 -80 L0 -80 L0 -60 L-30 -60 Z" fill="#fff" ${T}/>`+
 `<path d="M-30 -80 L-30 -60" ${t(3)}/>`+[0,1,2,3].map(i=>`<path d="M${-26+i*7} -80 v10" ${t(2.4)}/>`).join('')+
 `<rect x="12" y="-138" width="96" height="40" fill="#fff" ${t(2)}/><path d="M30 -128 h20 M30 -118 h40 M30 -108 h30" ${t(1.6)}/><path d="M60 -98 L60 -150" ${t(1)}/><path d="M-24 -60 L-24 0 M110 0 h20" ${t(3)}/>`+
 `<path d="M20 -30 h80 M20 -14 h80" ${t(1.6)}/></g>`;
O2.taburete=(x,y)=>`<rect x="${x-30}" y="${y-56}" width="60" height="12" rx="4" fill="#fff" ${T}/>`+linea([[x-24,y-44],[x-28,y]],3,1)+linea([[x+24,y-44],[x+28,y]],3,2);
O2.bol=(x,y)=>`<path d="M${x-44} ${y-30} L${x+44} ${y-30} Q${x+40} ${y} ${x} ${y} Q${x-40} ${y} ${x-44} ${y-30} Z" fill="#fff" ${T}/><path d="M${x+10} ${y-30} L${x+40} ${y-80}" ${t(3)}/><path d="M${x+34} ${y-74} q10 -20 20 -14 q4 14 -14 20 Z M${x+40} ${y-80} q2 -18 14 -12" fill="none" ${t(2)}/>`+
 `<path d="M${x-36} ${y-30} q12 -10 24 0 q12 -10 24 0 q10 -8 20 0" fill="none" ${t(1.8)}/>`;
O2.harina=(x,y)=>`<path d="M${x} ${y} L${x} ${y-60} L${x+8} ${y-70} L${x+40} ${y-70} L${x+48} ${y-60} L${x+48} ${y} Z" fill="#fff" ${T}/><text x="${x+24}" y="${y-28}" text-anchor="middle" font-family="Arial" font-weight="bold" font-size="10" fill="#111">MEHL</text>`;
O2.movil=(x,y,r)=>`<g transform="translate(${x},${y}) rotate(${r})"><rect x="-10" y="-22" width="20" height="40" rx="4" fill="#111" ${t(2)}/><path d="M-8 -12 Q-18 -6 -16 6 Q-14 20 -2 22 L10 22 Q18 18 16 8 L12 -6" fill="#fff" ${t(2.6)}/></g>`;
O2.escoba=(x1,y1,x2,y2)=>`<path d="M${x1} ${y1} L${x2} ${y2}" stroke="#111" stroke-width="9" stroke-linecap="round"/><path d="M${x1} ${y1} L${x2} ${y2}" stroke="#fff" stroke-width="4" stroke-linecap="round"/>`+
 `<g transform="translate(${x2},${y2}) rotate(${Math.atan2(y2-y1,x2-x1)*180/Math.PI-90})"><path d="M-10 0 L10 0 L30 40 L-30 40 Z" fill="#fff" ${T}/>`+[-20,-10,0,10,20].map(v=>`<path d="M${v*.5} 6 L${v} 40" ${t(1.4)}/>`).join('')+`</g>`;
O2.cubo=(x,y)=>`<path d="M${x-26} ${y-50} L${x+26} ${y-50} L${x+20} ${y} L${x-20} ${y} Z" fill="#fff" ${T}/><path d="M${x-26} ${y-50} Q${x} ${y-90} ${x+26} ${y-50}" fill="none" ${t(2.4)}/><path d="M${x-22} ${y-36} q8 -6 16 0 t16 0 t12 0" fill="none" ${t(1.6)}/>`;
O2.sofa=(x,y,w)=>`<path d="M${x} ${y} L${x} ${y-70} Q${x} ${y-86} ${x+16} ${y-86} L${x+w-16} ${y-86} Q${x+w} ${y-86} ${x+w} ${y-70} L${x+w} ${y} Z" fill="#fff" ${T}/>`+
 `<path d="M${x+w/2} ${y-86} L${x+w/2} ${y-30}" ${t(2)}/><path d="M${x-14} ${y-50} L${x+20} ${y-50} L${x+20} ${y} L${x-14} ${y} Z M${x+w-20} ${y-50} L${x+w+14} ${y-50} L${x+w+14} ${y} L${x+w-20} ${y} Z" fill="#fff" ${T}/>`;
O2.tele=(x,y)=>`<rect x="${x}" y="${y}" width="110" height="74" rx="4" fill="#111" ${T}/><rect x="${x+8}" y="${y+8}" width="94" height="58" fill="#fff" ${t(1.6)}/><path d="M${x+20} ${y+56} l14 -18 l10 10 l10 -16 l12 24 M${x+70} ${y+20} l8 0 l0 8" fill="none" ${t(2)}/><path d="M${x+40} ${y+74} L${x+30} ${y+90} M${x+70} ${y+74} L${x+80} ${y+90}" ${t(3)}/>`;
O2.paraguas=(x,y)=>`<path d="M${x-80} ${y} Q${x} ${y-90} ${x+80} ${y} Q${x+66} ${y-12} ${x+53} ${y} Q${x+40} ${y-12} ${x+27} ${y} Q${x+14} ${y-12} ${x} ${y} Q${x-14} ${y-12} ${x-27} ${y} Q${x-40} ${y-12} ${x-53} ${y} Q${x-66} ${y-12} ${x-80} ${y} Z" fill="#111" ${T}/><path d="M${x} ${y-62} L${x} ${y+70}" ${t(3)}/><path d="M${x} ${y-62} L${x} ${y-72}" ${t(3)}/>`;
O2.lluvia=()=>{let s='';const r=X.rnd(4);for(let i=0;i<46;i++){const a=r()*400,b=r()*250;s+=`<path d="M${a} ${b} l-5 14" ${t(1.6)} opacity=".7"/>`;}return s;};
O2.nieve=()=>{let s='';const r=X.rnd(8);for(let i=0;i<40;i++){const a=r()*400,b=r()*240,z=2+r()*3;s+=`<circle cx="${a}" cy="${b}" r="${z}" fill="#fff" ${t(1.4)}/>`;}return s;};
O2.sol=(x,y)=>C(x,y,30,'#fff')+[0,1,2,3,4,5,6,7].map(i=>{const a=i*Math.PI/4;return `<path d="M${x+Math.cos(a)*40} ${y+Math.sin(a)*40} L${x+Math.cos(a)*56} ${y+Math.sin(a)*56}" ${t(3)}/>`}).join('');
O2.nube=(x,y,s=1)=>`<path transform="translate(${x},${y}) scale(${s})" d="M-60 20 Q-80 20 -78 2 Q-76 -16 -56 -14 Q-52 -40 -24 -38 Q-6 -58 18 -42 Q44 -48 50 -22 Q76 -20 74 2 Q72 20 52 20 Z" fill="#fff" ${T}/>`;
O2.arbol=(x,y,s=1)=>`<g transform="translate(${x},${y}) scale(${s})"><path d="M-6 0 L-4 -60 L4 -60 L6 0 Z" fill="#fff" ${T}/><path d="M0 -50 C-50 -50 -56 -100 -30 -110 C-36 -146 10 -154 18 -128 C52 -134 56 -88 30 -76 C34 -54 10 -48 0 -50 Z" fill="#fff" ${T}/><path d="M-20 -90 q6 -6 14 0 M8 -112 q6 -6 12 0 M12 -84 q6 -6 12 0" fill="none" ${t(1.6)}/></g>`;
O2.escenario=()=>`<path d="M0 230 L400 230" ${t(3)}/>`+[60,100,300,340].map((a,i)=>`<g transform="translate(${a},${i%2?60:40})"><path d="M0 0 L-10 22 L10 22 Z" fill="#111"/><path d="M0 0 L0 -30" ${t(2)}/></g>`).join('');
O2.cinta=(x,y)=>`<rect x="${x}" y="${y-14}" width="210" height="18" rx="9" fill="#fff" ${T}/>`+C(x+9,y-5,6)+C(x+201,y-5,6)+
 `<path d="M${x+196} ${y-14} L${x+176} ${y-140} M${x+160} ${y-136} L${x+204} ${y-142}" ${t(4)}/><rect x="${x+160}" y="${y-166}" width="40" height="24" rx="3" fill="#fff" ${T}/><path d="M${x+168} ${y-156} h24" ${t(1.6)}/>`+
 `<path d="M${x+20} ${y+4} L${x+16} ${y+30} M${x+190} ${y+4} L${x+194} ${y+30}" ${t(3)}/>`+[0,1,2,3,4,5,6].map(i=>`<path d="M${x+30+i*24} ${y-12} v14" ${t(1.2)}/>`).join('');
O2.cola=(x,y,w)=>{ // piano de cola visto de frente: tapa abierta, teclado delante
  let s=
  `<path d="M${x-6} ${y-60} L${x+w+6} ${y-60} L${x+w+6} ${y-30} L${x-6} ${y-30} Z" fill="#111" ${T}/>`+
  `<rect x="${x+4}" y="${y-30}" width="${w-8}" height="22" fill="#fff" ${t(2.4)}/>`;
  const n=22;for(let i=1;i<n;i++)s+=`<path d="M${x+4+(w-8)*i/n} ${y-30} v22" ${t(1.2)}/>`;
  for(let i=0;i<n;i++)if([0,1,3,4,5].includes(i%7))s+=`<rect x="${x+4+(w-8)*(i+.65)/n}" y="${y-30}" width="${(w-8)/n*.7}" height="13" fill="#111"/>`;
  s+=`<path d="M${x+10} ${y-8} L${x+10} ${y+60} M${x+w-10} ${y-8} L${x+w-10} ${y+60}" ${t(4)}/>`;return s;};
O2.pantallaJuego=(x,y)=>`<rect x="${x}" y="${y}" width="110" height="74" rx="4" fill="#111" ${T}/><rect x="${x+8}" y="${y+8}" width="94" height="58" fill="#fff" ${t(1.6)}/>`+
 `<path d="M${x+8} ${y+56} h30 M${x+50} ${y+44} h24 M${x+80} ${y+30} h22" ${t(2.4)}/><circle cx="${x+26}" cy="${y+46}" r="5" fill="#111"/><path d="M${x+26} ${y+51} v4" ${t(2)}/>`+
 `<path d="M${x+62} ${y+36} l3 -6 l3 6 Z M${x+90} ${y+20} l3 -6 l3 6 Z" fill="#111"/><path d="M${x+40} ${y+74} L${x+30} ${y+90} M${x+70} ${y+74} L${x+80} ${y+90}" ${t(3)}/>`;
O2.perro=(x,y,s=1)=>`<g transform="translate(${x},${y}) scale(${s})">`+
 `<path d="M-60 -50 Q-78 -64 -80 -86" fill="none" ${t(8)}/><path d="M-60 -50 Q-78 -64 -80 -86" fill="none" stroke="#fff" stroke-width="2.4"/>`+
 `<path d="M-24 -32 L-26 0 L-14 0 L-12 -30 M18 -30 L20 0 L32 0 L32 -34" fill="#fff" ${T}/>`+
 `<path d="M-64 -50 Q-66 -76 -36 -76 Q0 -70 30 -74 Q40 -76 46 -86 L54 -104 Q60 -116 74 -114 L84 -112 Q92 -108 96 -100 L112 -92 Q118 -84 110 -78 L94 -76 Q82 -74 78 -62 Q72 -40 56 -34 L54 0 L42 0 L40 -30 Q10 -24 -18 -30 L-40 -28 L-44 0 L-56 0 L-56 -32 Q-64 -38 -64 -50 Z" fill="#fff" ${T}/>`+
 `<path d="M62 -112 Q48 -114 46 -98 Q46 -80 58 -74 Q64 -90 66 -108 Z" fill="#111" ${t(2)}/><circle cx="84" cy="-100" r="3" fill="#111"/><circle cx="112" cy="-88" r="4" fill="#111"/>`+
 `<path d="M98 -82 Q102 -78 108 -80" fill="none" ${t(1.8)}/><path d="M42 -76 Q50 -68 60 -72" fill="none" ${t(3.4)}/><path d="M-36 -64 Q-6 -58 22 -64" fill="none" ${t(1.4)}/><path d="M-6 -34 Q10 -30 26 -36" fill="none" ${t(1.4)}/></g>`;
