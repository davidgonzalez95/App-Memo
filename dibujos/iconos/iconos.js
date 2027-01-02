// Genera res/drawable/dib_<código>.png: todos los dibujos de los exámenes A1 y A2 con el mismo trazo (4.66).
// Salen de la letra Noto Emoji en blanco y negro (licencia OFL, sirve también para vender la app; ver OFL.txt).
// Uso: node dibujos/iconos/iconos.js   (necesita playwright). Mira en examenes.json qué dibujos hacen falta y borra los que sobran.
const fs=require('fs'),path=require('path');const {chromium}=require('playwright');
const RAIZ=path.join(__dirname,'../..'),OUT=path.join(RAIZ,'res/drawable');
const d=JSON.parse(fs.readFileSync(path.join(RAIZ,'res/raw/examenes.json'),'utf8'));
// Igual que ExamenActivity.emojis
const claves=s=>{const out=[];let une=false,k=false;for(const ch of s){const cp=ch.codePointAt(0);if(cp==0xFE0F)continue;if(cp==0x200D){une=true;continue;}
 const p=cp>=0x2190&&!/[\p{L}\p{N}]/u.test(ch)&&cp!=0x2013&&cp!=0x2014;if(p){if(une&&k)out[out.length-1]+='_'+cp.toString(16);else out.push(cp.toString(16));k=true;}else k=false;une=false;}return out;};
const usos=new Map();
(function anda(o){if(Array.isArray(o))return o.forEach(anda);if(!o||typeof o!='object')return;
 const l=[...(o.img?o.o||[]:[]),...(o.bilder||[])];
 for(const x of l){const c=claves(x);if(c.length>1)usos.set(c.join('_'),c);else c.forEach(k=>usos.set(k,[k]));}
 Object.values(o).forEach(anda);})(d);
const letra=k=>k.split('_').map(h=>String.fromCodePoint(parseInt(h,16))+(h=='2640'||h=='2642'||h=='2695'||h=='2708'?'\uFE0E':'')).join('\u200D');
(async()=>{
 const b=await chromium.launch(),p=await b.newPage({viewport:{width:480,height:360}});
 const f=fs.readFileSync(path.join(__dirname,'NotoEmoji.ttf')).toString('base64');
 await p.setContent(`<style>@font-face{font-family:N;src:url(data:font/ttf;base64,${f});font-weight:300 700}body{margin:0}canvas{display:block}</style><canvas id=c width=480 height=360></canvas><span style="font:400 20px N">a</span>`);
 await p.evaluate(()=>document.fonts.load('400 200px N','🍎'));
 for(const x of fs.readdirSync(OUT))if(x.startsWith('dib_'))fs.unlinkSync(path.join(OUT,x));
 const raros=[];
 for(const [n,ks] of usos){
  const r=await p.evaluate(ls=>{
   const c=document.getElementById('c'),g=c.getContext('2d');g.fillStyle='#fff';g.fillRect(0,0,480,360);g.fillStyle='#111';
   const W=480/ls.length;let ancho=0;
   ls.forEach((t,i)=>{   // cada dibujo, centrado por lo que ocupa su tinta y siempre del mismo tamaño
    g.font='400 200px N';let m=g.measureText(t),w=m.actualBoundingBoxLeft+m.actualBoundingBoxRight,h=m.actualBoundingBoxAscent+m.actualBoundingBoxDescent;
    const z=200*Math.min((ls.length>1?190:270)/w,(ls.length>1?190:270)/h);g.font='400 '+z+'px N';m=g.measureText(t);w=m.actualBoundingBoxLeft+m.actualBoundingBoxRight;h=m.actualBoundingBoxAscent+m.actualBoundingBoxDescent;
    g.fillText(t,W*i+(W-w)/2+m.actualBoundingBoxLeft,(360-h)/2+m.actualBoundingBoxAscent);ancho=w/h;});
   return [c.toDataURL('image/png'),ancho];},ks.map(letra));
  if(r[1]>1.6)raros.push(n+' '+r[1].toFixed(1));
  fs.writeFileSync(path.join(OUT,'dib_'+n+'.png'),Buffer.from(r[0].split(',')[1],'base64'));
 }
 await b.close();console.log('dibujos:',usos.size,'anchos:',raros.join(', '));
})();
