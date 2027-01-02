// ANTIGUO: desde la 4.66 los dibujos salen de iconos/iconos.js, todos con el mismo trazo. Este borraría los nuevos.
// Genera res/drawable/dib_<código>.png para cada dibujo de examen (escenas.js).
// Uso (desde esta carpeta): npm i react@18.3.1 react-dom@18.3.1 react-peeps@0.1.10 playwright  &&  node render.js
// Escenas y objetos dibujados aquí, sin personas (para que el género no dé pistas). lib.js aún carga react-peeps, pero no se usa.
const fs=require('fs'),path=require('path');const {chromium}=require('playwright');
const S=require('./escenas');const {escena,pagina}=require('./lib');
const RAIZ=path.join(__dirname,'..');
// Comprueba que todos los emojis del JSON tienen dibujo
const d=JSON.parse(fs.readFileSync(path.join(RAIZ,'res/raw/examenes.json'),'utf8'));
const claves=(s)=>{const out=[];let k=null,une=false;for(const ch of s){const cp=ch.codePointAt(0);if(cp==0xFE0F)continue;if(cp==0x200D){une=true;continue;}
 const pict=cp>=0x2190&&!/[\p{L}\p{N}]/u.test(ch)&&cp!=0x2013&&cp!=0x2014;if(pict){if(une&&k){k.push(cp.toString(16));out[out.length-1]=k.join('_');}else{k=[cp.toString(16)];out.push(k[0]);}}else k=null;une=false;}return out;};
const usadas=new Set();(function walk(o){if(Array.isArray(o))return o.forEach(walk);if(o&&typeof o=='object'){
 if(o.img)(o.o||[]).forEach(x=>{const c=claves(x);c.forEach(k=>usadas.add(k));if(c.length>1)usadas.add(c.join('_'));});
 if(o.bilder)o.bilder.forEach(x=>claves(x).forEach(k=>usadas.add(k)));Object.values(o).forEach(walk);}})(d);
const falta=[...usadas].filter(k=>!S[k]&&!(k.includes('_')&&k.split('_').every(x=>S[x])));
if(falta.length){console.error('Faltan dibujos para:',falta.join(' '));process.exit(1);}
(async()=>{
 const b=await chromium.launch();const p=await b.newPage({viewport:{width:400,height:300},deviceScaleFactor:1.2});
 const out=path.join(RAIZ,'res/drawable');
 for(const f of fs.readdirSync(out))if(f.startsWith('dib_'))fs.unlinkSync(path.join(out,f));
 for(const [k,capas] of Object.entries(S)){
  const html=pagina([escena(capas,'')],1).replace('.e{border:2px solid #111;','.e{border:0;').replace('padding:20px','padding:0').replace(/<div class="l"><\/div>/,'');
  fs.writeFileSync('/tmp/_dib.html',html);await p.goto('file:///tmp/_dib.html');
  const e=await p.$('svg.e');await e.screenshot({path:path.join(out,'dib_'+k+'.png')});
 }
 await b.close();console.log('dibujos:',Object.keys(S).length);
})();
