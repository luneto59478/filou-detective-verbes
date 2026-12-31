// Liste les phrases dites dans les quatre jeux : node phrases-jeux.mjs > phrases.json
import fs from "node:fs";
const s=fs.readFileSync(new URL("../index.html",import.meta.url),"utf8");
const bout=(a,b)=>s.slice(s.indexOf(a),s.indexOf(b,s.indexOf(a)));
const parle=Function(bout("const parle=","\n")+";return parle")();
const J=Function(bout("const M=(","const focus=")+";return JEUX")();
const T=new Set(["Je suis Filou, le chat détective. Je cherche les verbes. Tu m'aides ?","Bonjour ! Je suis Filou, le chat détective.","Un verbe, c'est ce que l'on fait.","Bravo ! Tu es un vrai détective des verbes."]);
for(const k in J){T.add(J[k].intro);for(const q of J[k].q){T.add(k==="attrape"?"Touche le verbe. "+q.m:q.dit);T.add("Bien vu ! "+q.why);T.add("Essaie encore. "+(q.h||q.indice))}}
console.log(JSON.stringify([...T].map(t=>[t,parle(t)]),null,1));
