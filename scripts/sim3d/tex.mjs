// TeX -> SVG im Format der Originaldateien (class="tx", aria-label mit Backslash->Leerzeichen)
import { createRequire } from 'module'; const req=createRequire(import.meta.url);
const {mathjax}=req('mathjax-full/js/mathjax.js');const {TeX}=req('mathjax-full/js/input/tex.js');const {SVG}=req('mathjax-full/js/output/svg.js');const {liteAdaptor}=req('mathjax-full/js/adaptors/liteAdaptor.js');const {RegisterHTMLHandler}=req('mathjax-full/js/handlers/html.js');const {AllPackages}=req('mathjax-full/js/input/tex/AllPackages.js');
import fs from 'fs';
const A=liteAdaptor();RegisterHTMLHandler(A);const D=mathjax.document('',{InputJax:new TeX({packages:AllPackages}),OutputJax:new SVG({fontCache:'none'})});
const out={};for(const s of JSON.parse(fs.readFileSync(0,'utf8'))){let h=A.innerHTML(D.convert(s,{display:false}));if(/merror|data-mjx-error/.test(h))throw new Error('TeX: '+s);
 h=h.replace(/<defs>.*?<\/defs>/,'').replace(/ data-c="[^"]*"/g,'').replace(/ data-mml-node="[^"]*"/g,'').replace(/ xmlns(:\w+)?="[^"]*"/g,'');
 out[s]=h.replace(/^<svg /,`<svg class="tx" aria-label="${s.replace(/\\/g,' ').replace(/[{}]/g,' ').replace(/"/g,'')}" `);}
console.log(JSON.stringify(out));
