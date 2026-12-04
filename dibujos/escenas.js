// Dibujos de examen: una clave emoji por dibujo. Sin personas (en las partes de relacionar personas con dibujos
// la cara o el género darían pistas); cada escena se reconoce por objetos y lugar, con sombra rayada como en el examen.
const {escena,pagina}=require('./lib');const X=require('./props');const O=require('./props2');const N=require('./props3');const F=require('./props4');const fs=require('fs');
const {t,T,linea}=X;
const S={};
// ---------- escenas (actividades, lugares, tiempo) ----------
S['1f3ca']=[`<rect x="0" y="0" width="400" height="70" fill="#fff"/>`+Array.from({length:14},(_,i)=>`<path d="M${i*30} 0 V70" ${t(1)}/>`).join('')+`<path d="M0 22 H400 M0 46 H400" ${t(1)}/>`,
  `<rect x="0" y="70" width="400" height="14" fill="#fff" ${t(2.6)}/>`+Array.from({length:10},(_,i)=>`<path d="M${i*44} 70 v14" ${t(1.4)}/>`).join(''),
  X.agua(90),`<path d="M0 180 q20 -6 40 0 t40 0 t40 0 t40 0 t40 0 t40 0 t40 0 t40 0 t40 0 t40 0 M0 228 q20 -6 40 0 t40 0 t40 0 t40 0 t40 0 t40 0 t40 0 t40 0 t40 0 t40 0" fill="none" ${t(1.4)}/>`,
  X.corchera(130),X.corchera(206),N.escalerilla(318,108),
  `<rect x="0" y="258" width="400" height="44" fill="#fff" ${T}/>`+Array.from({length:8},(_,i)=>`<path d="M${i*56} 258 v44" ${t(1.4)}/>`).join(''),
  N.gafasNado(110,240,.6),N.toalla(220,282),
  `<rect x="150" y="18" width="100" height="30" fill="#fff" ${t(2)}/><path d="M162 33 q8 -8 16 0 t16 0 t16 0 t16 0 t16 0" fill="none" ${t(2)}/>`];
S['1f973']=[F.ventana(260,30,100,90),X.guirnalda(0,400,10),X.globo(46,82),X.globo(84,100,'url(#r)'),X.globo(200,70,'#111'),
  F.mesa(196),X.tarta(140,196),N.regalo(250,196,64),N.regalo(320,196,44),
  `<path d="M60 196 l14 -36 l14 36 Z" fill="url(#r)" ${t(2.4)}/><circle cx="74" cy="156" r="5" fill="#111"/>`,
  F.plato(210,212,60).replace(/212/g,'212')];
S['1f6d2']=[X.estanteria(8,14,384,200,3),`<path d="M0 214 H400" ${t(3)}/>`,X.suelo(282,0,400),
  `<g transform="translate(-20,0)">${X.carro(128,282)}</g>`,F.sombra(190,286,90,6),
  `<path d="M300 282 L300 230 Q300 222 310 222 L360 222 Q370 222 370 230 L370 282 Z" fill="#fff" ${T}/><path d="M310 222 Q314 196 335 196 Q356 196 360 222" fill="none" ${t(3)}/><rect x="316" y="214" width="12" height="20" fill="#111"/><path d="M338 208 l4 -18 l10 0 l2 18" fill="#fff" ${t(2)}/>`,
  F.etiqueta(40,60,'1,99€')];
S['1f3ac']=[X.pantalla(),`<path d="M0 0 L30 18 L36 128 L0 150 Z M400 0 L370 18 L364 128 L400 150 Z" fill="url(#rv)" ${t(2)}/>`,
  X.butacas(160),`<rect x="-4" y="236" width="408" height="70" fill="#fff"/>`,X.butacas(244).replace(/#111/g,'url(#r)'),
  X.palomitas(176,250),`<path d="M240 250 L234 196 L262 196 L256 250 Z" fill="#fff" ${T}/><path d="M248 196 L254 172 L262 170" fill="none" ${t(2.4)}/><path d="M236 214 h24" ${t(1.6)}/>`];
S['1f6b2']=[F.casas(200),F.calle(200),N.bici(200,268,1),F.sombra(200,272,140,7),
  linea([[24,200],[24,110]],3,5)+`<rect x="2" y="88" width="44" height="26" fill="#fff" ${t(2)}/><circle cx="24" cy="101" r="9" fill="#fff" ${t(2)}/><path d="M18 104 l6 -6 l6 6" fill="none" ${t(1.6)}/>`];
S['1f4da']=[`<rect x="230" y="10" width="160" height="186" fill="#fff" ${T}/>`+[76,136].map(y=>`<path d="M230 ${y} H390" ${t(2.6)}/>`).join('')+X.libros(236,76,9)+X.libros(238,136,9)+X.libros(236,194,5),
  F.ventana(40,30,120,100),`<rect x="-4" y="196" width="408" height="110" fill="#fff"/>`+`<rect x="-4" y="196" width="408" height="14" fill="#fff" ${T}/>`,
  X.libro(90,196,150),F.libroCerrado(300,196,70,22,-3),F.libroCerrado(306,174,60,18,2),
  `<path d="M262 186 L298 176" ${t(3.4)}/><path d="M298 176 l8 -2 l-6 6 Z" fill="#111"/>`];
S['1f373']=[`<path d="M90 0 L90 30 L60 60 L240 60 L210 30 L210 0" fill="#fff" ${X.T}/><path d="M70 52 H230" ${t(1.4)}/>`,
  `<rect x="260" y="20" width="120" height="90" fill="#fff" ${t(2.4)}/><path d="M320 20 V110" ${t(2)}/><circle cx="312" cy="66" r="4" fill="#111"/><circle cx="328" cy="66" r="4" fill="#111"/>`,
  Array.from({length:6},(_,i)=>`<rect x="${20+i*36}" y="${110}" width="36" height="24" fill="none" ${t(1)}/><rect x="${20+i*36}" y="134" width="36" height="24" fill="none" ${t(1)}/>`).join(''),
  X.cocina(206),`<path d="M24 222 H376" ${t(1)}/>`+[80,200,320].map(x=>`<rect x="${x-50}" y="236" width="100" height="56" fill="#fff" ${t(2)}/><path d="M${x-12} 246 h24" ${t(3)}/>`).join(''),
  `<path d="M10 200 L10 170 L30 140 L44 140 L64 170 L64 206" fill="none" ${t(0)}/>`];
S['1f3e5']=[`<rect x="20" y="20" width="160" height="110" fill="#fff" ${t(2)}/>`+X.cruz(72,40).replace('<rect','<rect '),
  F.ventana(240,24,120,100),X.suelo(284,0,400),N.cama(60,284,260),N.gotero(354,284),F.sombra(190,288,140,6),
  `<path d="M20 190 h22 v-30 h-22" fill="none" ${t(0)}/>`];
S['1f3b8']=[`<path d="M0 230 L400 230 L400 300 L0 300 Z" fill="#fff"/>`+`<path d="M0 230 Q60 222 120 228 T260 226 T400 230" fill="none" ${t(2.4)}/>`,
  O.arbol(60,234,1.2),F.nubes(),
  `<rect x="130" y="214" width="150" height="16" rx="3" fill="#fff" ${T}/>`+linea([[144,230],[144,272]],3,3)+linea([[266,230],[266,272]],3,4)+`<path d="M130 250 H280" ${t(2)}/>`,
  `<g transform="translate(286,232) scale(.85)">${X.guitarra(0,0,-14)}</g>`,F.sombra(290,274,40,5),N.notas(340,110)];
// telc A2 Teil 3
S['1f3cb']=[F.ventana(40,24,110,90),`<rect x="200" y="20" width="180" height="130" fill="#fff" ${t(2.4)}/><rect x="210" y="30" width="160" height="110" fill="url(#rv)" opacity=".35"/>`,
  X.suelo(284,0,400),O.cinta(20,258),O.pesa(300,276),O.pesa(338,258),
  `<rect x="250" y="236" width="140" height="10" rx="5" fill="#fff" ${t(2.6)}/>`+[256,384].map(x=>`<rect x="${x-6}" y="218" width="12" height="46" rx="4" fill="#111"/>`).join(''),
  F.sombra(200,288,190,5),`<path d="M360 140 L360 184 L376 184" fill="none" ${t(0)}/>`];
S['1f3b9']=[`<rect x="0" y="0" width="400" height="20" fill="url(#r)"/>`,F.ventana(260,40,100,110),X.suelo(284,0,400),
  O.cola(40,236,260),O.taburete ? O.taburete(150,284) : '',N.notas(300,210),F.sombra(180,288,150,6)];
S['1f370']=[F.ventana(250,20,110,90),F.mesa(196),O.harina(60,196),O.bol(190,196),X.tarta(310,196),
  `<path d="M120 196 L150 186 L156 192 L126 202 Z" fill="#fff" ${t(2.4)}/>`+`<circle cx="104" cy="194" r="9" fill="#fff" ${t(2.4)}/><circle cx="126" cy="186" r="8" fill="#fff" ${t(2.4)}/>`];
S['1f4de']=[F.ventana(40,20,110,90),F.mesa(230),F.sombra(214,236,80,6),
  `<g transform="rotate(-8 210 150)"><rect x="160" y="50" width="100" height="180" rx="16" fill="#111" ${T}/><rect x="168" y="66" width="84" height="146" rx="6" fill="#fff" ${t(2)}/>`+
  `<circle cx="210" cy="104" r="20" fill="#fff" ${t(2.4)}/><path d="M202 98 q8 -8 16 0 q2 8 -8 14 q-10 -4 -8 -14 Z" fill="#111"/><path d="M190 140 h40 M196 150 h28" ${t(2)}/>`+
  `<circle cx="186" cy="188" r="11" fill="#111"/><circle cx="234" cy="188" r="11" fill="#fff" ${t(2)}/><path d="M228 186 l12 4 M180 186 l12 4" stroke="#fff" stroke-width="2.4"/><rect x="196" y="56" width="28" height="4" rx="2" fill="#fff"/></g>`,
  `<path d="M286 90 q16 18 0 40 M302 76 q30 32 0 68 M318 62 q44 46 0 96" fill="none" ${t(3)}/><path d="M136 100 q-16 18 0 40 M120 86 q-30 32 0 68" fill="none" ${t(3)}/>`];
S['1f9f9']=[F.ventana(40,24,110,90),F.puerta(280,284,90,200),X.suelo(284,0,400),
  `<g transform="translate(-60,0)">${O.escoba(232,64,136,250)}</g>`.replace('translate(-60,0)','translate(-10,0)'),O.cubo(270,284),
  `<path d="M60 276 q8 -6 14 0 M80 280 q10 -4 18 0 M200 278 q8 -6 14 0" fill="none" ${t(1.6)}/>`+[[70,268],[92,272],[210,270],[226,276]].map(([a,b])=>`<circle cx="${a}" cy="${b}" r="1.8" fill="#111"/>`).join(''),
  `<path d="M150 284 L196 266 L236 284 Z" fill="url(#r)" ${t(2)}/>`];
S['1f415']=[F.casas(180),`<rect x="-4" y="180" width="408" height="124" fill="#fff"/>`+linea([[-4,180],[404,180]],2.4,3),
  F.arbusto(60,236,.9),X.suelo(284,0,400),O.perro(220,284,1.05),F.sombra(220,288,90,5),
  `<circle cx="350" cy="270" r="14" fill="#fff" ${T}/><path d="M338 264 q12 8 24 0" fill="none" ${t(2)}/>`];
S['1f3ae']=[F.ventana(30,20,100,90),O.pantallaJuego(250,20),O.sofa(30,290,240),N.mando(200,240,.9),F.sombra(200,290,190,5)];
S['2600']=[O.sol(300,70),F.nubes().replace(/M290 44.*?Z/,''),`<path d="M0 220 Q100 200 200 214 T400 206 L400 300 L0 300 Z" fill="#fff" ${t(2.4)}/>`,
  `<path d="M0 260 Q120 248 260 262 T400 256" fill="none" ${t(1.4)}/>`,N.sombrilla(110,272),N.toalla(170,276),N.gafasSol(300,252,.6),F.sombra(126,276,80,6)];
S['1f327']=[O.nube(110,40),O.nube(300,50,.9),O.lluvia(),F.casas(250).replace(/url\(#r\)/g,'#fff'),
  `<rect x="-4" y="250" width="408" height="54" fill="#fff"/>`+linea([[-4,250],[404,250]],2.4,4),O.paraguas(250,186)+`<path d="M250 256 q0 14 -12 12" fill="none" ${t(3)}/>`,
  N.charco(110,276,60),N.charco(300,284,46),`<path d="M180 270 q6 -10 12 0 M196 266 q6 -10 12 0" fill="none" ${t(1.6)}/>`];
S['2744']=[O.nieve(),`<path d="M0 250 Q100 236 200 246 T400 242 L400 300 L0 300 Z" fill="#fff" ${X.T}/>`,
  F.abeto(80,252,1),F.abeto(340,250,.8),F.abeto(390,256,.6),N.munecoNieve(210,262),`<path d="M150 266 q20 -8 40 0 M250 268 q16 -6 30 0" fill="none" ${t(1.6)}/>`];
// ---------- objetos (opciones a, b, c) ----------
const enMesa=(capas,y=230)=>[F.pared(0),F.mesa(y),...capas];
S['1f34e']=enMesa([F.frutero(200,236,220),O.manzana(140,190)+F.luna(140,186,40),O.manzana(260,190)+F.luna(260,186,40),O.manzana(200,150,.95)+F.luna(200,146,38),F.fruteroDelante(200,236,220)],230);
S['1f34e_1f34c']=enMesa([F.plato(110,234,170),O.racimo(110,212,.75),F.sombra(300,236,56,6),O.manzana(300,196)+F.luna(300,192,40)],230);
S['1f34c']=enMesa([F.sombra(200,236,130,8),O.racimo(200,180,1.15)],230);
S['1f34a']=enMesa([F.cesta(200,236,230),O.naranja(140,176)+F.luna(140,176,40),O.naranja(260,176)+F.luna(260,176,40),O.naranja(200,140,.95)+F.luna(200,140,38),`<rect x="85" y="186" width="230" height="50" fill="#fff" opacity="0"/>`,F.cesta(200,236,230).replace(/<path[^>]*fill="#fff"[^>]*\/>/,'')],230);
S['1f345']=[`<rect x="20" y="40" width="360" height="200" fill="#fff" ${t(0)}/>`,F.etiqueta(300,40,'2,50€'),F.cesta(200,250,300),O.tomate(130,190)+F.luna(130,192,40),O.tomate(270,190)+F.luna(270,192,40),O.tomate(200,154,.95)+F.luna(200,156,38),
  `<path d="M50 250 L64 200 L336 200 L350 250 Z" fill="#fff"/>`+F.cesta(200,250,300).replace(/<path[^>]*fill="#fff"[^>]*\/>/,'<path d="M50 200 L64 250 L336 250 L350 200 Z" fill="none" '+T+'/>'),X.suelo(282,0,400)];
S['1fad1']=enMesa([`<rect x="60" y="224" width="280" height="14" rx="4" fill="#fff" ${T}/>`,O.pimiento(140,176)+F.luna(140,176,40,.6),O.pimiento(260,176)+F.luna(260,176,40,.6),O.pimiento(200,140,.95),`<path d="M300 224 l40 -40 l8 6 l-38 34 Z" fill="#fff" ${t(2.4)}/><path d="M340 184 l20 -20 l10 8 l-22 18 Z" fill="#111"/>`],230);
S['2615']=enMesa([F.plato(190,218,200),O.taza(190,160,1.3)+`<path d="M236 150 Q252 180 236 214 L226 214 Q240 180 226 150 Z" fill="url(#r)"/>`,`<path d="M300 220 l50 -6" ${t(3)}/><ellipse cx="300" cy="219" rx="10" ry="5" fill="#fff" ${t(2)}/>`,F.servilleta(40,222)],230);
S['1f375']=enMesa([F.plato(190,218,200),O.taza(190,160,1.3,true)+`<path d="M236 150 Q252 180 236 214 L226 214 Q240 180 226 150 Z" fill="url(#r)"/>`,`<path d="M300 222 Q300 196 330 196 Q360 196 360 222 Z" fill="#fff" ${T}/><path d="M318 200 Q322 186 336 186 Q344 186 344 200" fill="none" ${t(2.4)}/><path d="M360 206 q20 -6 26 -24" fill="none" ${t(3)}/>`,F.servilleta(30,222)],230);
S['1f95b']=enMesa([F.sombra(200,234,120,7),O.leche(200,165,1.5)+`<path d="M98 130 L98 236 L110 236 L110 130 Z" fill="url(#r)"/>`],230);
S['1f957']=enMesa([F.plato(200,232,280),O.ensalada(200,190,1.4),F.cubiertos(350,250)],230);
S['1f377']=enMesa([F.sombra(200,234,120,7),O.vino(200,165,1.55)+`<path d="M152 120 L152 238 L162 238 L162 130 Z" fill="url(#r)"/>`,F.plato(70,236,80)+`<path d="M50 232 l20 -14 l20 14 Z" fill="url(#r)" ${t(2)}/>`],230);
S['1f382']=enMesa([F.plato(200,236,250),O.tarta(200,150,1.8)+`<path d="M262 160 L262 222 L280 222 L280 166 Z" fill="url(#r)"/>`],230);
S['1f697']=[F.casas(190),F.calle(190),O.coche(200,236,1.15),F.sombra(200,266,160,8)];
S['1f68c']=[F.casas(180),F.calle(180),F.parada(370,250),O.bus(180,222,.95),F.sombra(185,254,170,7)];
S['1f9e5']=[F.perchero(200,40),`<g transform="translate(0,20)">${F.percha(200,30)}</g>`,O.chaqueta(200,150,1.15)+`<path d="M62 70 L80 70 L108 220 L72 220 Z" fill="url(#r)"/>`,X.suelo(282,0,400),`<path d="M310 282 l10 -60 l40 0 l10 60 Z" fill="#fff" ${t(2.4)}/><path d="M322 222 q18 -24 36 0" fill="none" ${t(2.4)}/>`];
S['1fab4']=[F.ventana(110,10,180,130),`<rect x="70" y="190" width="260" height="14" fill="#fff" ${T}/>`,O.planta(200,180,.8)+`<path d="M200 180 L232 180 L240 244 L214 244 Z" fill="url(#r)"/>`,`<rect x="60" y="204" width="280" height="96" fill="#fff"/>`+linea([[60,204],[60,300]],2.6,4)+linea([[340,204],[340,300]],2.6,5)];
S['1f97e']=[F.puerta(150,250,110,240),`<rect x="-4" y="250" width="408" height="54" fill="#fff"/>`+linea([[-4,250],[404,250]],2.4,7),F.felpudo(205,284,220),`<g transform="translate(205,256) scale(.85)">${O.botas(0,0,1)}</g>`];
S['1f3db']=[F.nubes(),O.museo(200,200,1.05),O.arbol(30,288,.9),O.arbol(372,288,.9),X.suelo(288,0,400),
  `<path d="M14 288 H386" ${t(2.4)}/>`];
S['1f4f7']=enMesa([F.sombra(200,236,120,8),O.camara(200,166,1.15),`<rect x="300" y="210" width="60" height="22" rx="3" fill="#fff" ${t(2)}/><path d="M308 218 h40" ${t(1.4)}/>`],236);
module.exports=S;
if(require.main===module){const E=Object.entries(S).map(([k,v])=>escena(v,k));fs.writeFileSync(process.argv[2]||'todas.html',pagina(E,4));}
