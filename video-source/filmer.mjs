// Fabrique ../filou-verbe.mp4 : node filmer.mjs <dossier temporaire>
import http from "node:http";import fs from "node:fs";import path from "node:path";import {spawn} from "node:child_process";
const ici=import.meta.dirname,tmp=path.join(process.argv[2],"profil-film");
const nav=["C:/Program Files/Google/Chrome/Application/chrome.exe","C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe"].find(f=>fs.existsSync(f));
let p;const fin=c=>{p.kill();srv.close();process.exit(c)};
const srv=http.createServer((q,r)=>{
  const v=/^\/voix\/(\d[a-e])\.mp3$/.exec(q.url);if(v)return r.end(fs.readFileSync(path.join(ici,"../voix/eloise",v[1]+".mp3")));
  if(q.method==="GET"){r.setHeader("content-type","text/html; charset=utf-8");return r.end(q.url.startsWith("/film")?fs.readFileSync(path.join(ici,"film.html")):"")}
  const b=[];q.on("data",x=>b.push(x)).on("end",()=>{r.end();const o=Buffer.concat(b);
    if(q.url==="/erreur"){console.error("ERREUR",o.toString());return fin(1)}
    fs.writeFileSync(path.join(ici,"../filou-verbe.mp4"),o);console.log("ok",q.url,o.length);fin(0)});
}).listen(0,"127.0.0.1",()=>{p=spawn(nav,["--headless=new","--autoplay-policy=no-user-gesture-required","--no-first-run","--mute-audio","--window-size=1280,800","--user-data-dir="+tmp,`http://127.0.0.1:${srv.address().port}/film?filmer`],{stdio:"ignore"})});
setTimeout(()=>{console.error("trop long");fin(2)},200000);
