// Gera os painéis e resumos públicos a partir das contagens consolidadas.
import {readFileSync,writeFileSync} from "node:fs";
import {fileURLToPath} from "node:url";
import {resolve,dirname} from "node:path";
function validate(d){
 const int=(n)=>Number.isInteger(n)&&n>=0;
 for(const [a,b] of [[d.gerais.documentados,d.gerais.total],[d.narrativos.documentados,d.narrativos.total],[d.traducao.traduzidos,d.traducao.total_traduziveis],[d.build_publicado.validados,d.corpus.total],...d.frentes.map(x=>[x.documentados,x.total])])if(!int(a)||!int(b)||a>b||b===0)throw Error("Contagem inválida");
 if(d.gerais.total+d.narrativos.total!==d.corpus.total||d.gerais.documentados+d.narrativos.documentados!==d.documentados)throw Error("Corpus inconsistente");
 if(d.traducao.total_traduziveis+d.traducao.preservados!==d.corpus.total)throw Error("Tradução inicial inconsistente");
 if(!d.historico.length||d.historico.at(-1).rodada!==d.rodada||d.historico.at(-1).documentados!==d.documentados)throw Error("Histórico inconsistente");
 d.historico.forEach((x,i)=>{if(!int(x.rodada)||!int(x.documentados)||!int(x.novos)||x.documentados>d.corpus.total||x.novos>x.documentados||(i&&(x.rodada!==d.historico[i-1].rodada+1||x.documentados-d.historico[i-1].documentados!==x.novos)))throw Error("Série inconsistente")});
}
function fromDossier(p,old,date){
 const q=p.fila_integral_revisao,b=q.por_banco,s=q.estatisticas,groups={};for(const kind of ["game_text","story_text"]){const rows=Object.entries(b).filter(([k])=>k.startsWith(kind+"/")).map(([,v])=>v);groups[kind]={total:rows.reduce((n,v)=>n+v.total,0),documentados:rows.reduce((n,v)=>n+v.documentados,0)}}
 const total=groups.game_text.total+groups.story_text.total,done=groups.game_text.documentados+groups.story_text.documentados;
 if(total!==old.corpus.total||done!==s.uniao_documentada||total-done!==s.pendentes_sem_decisao_documentada)throw Error("Dossiê inconsistente");
 const frentes=old.frentes.map(f=>{const rows=f.bancos.map(k=>{if(!b[k])throw Error("Banco ausente: "+k);return b[k]});return {...f,total:rows.reduce((n,v)=>n+v.total,0),documentados:rows.reduce((n,v)=>n+v.documentados,0)}});
 const historico=[];for(let i=old.historico[0].rodada;i<=s.ultima_rodada_documentada;i++){const t=p.estado["rodada_"+i];if(!t)throw Error("Rodada ausente: "+i);historico.push({rodada:i,documentados:t.uniao_documentada,novos:t.novos_enderecos_documentados})}
 const d={...old,atualizado_em:date,rodada:s.ultima_rodada_documentada,documentados:done,gerais:groups.game_text,narrativos:groups.story_text,frentes,historico};validate(d);return d;
}
function renderRoadmap(d){
 const esc=s=>String(s).replace(/&/g,"&amp;").replace(/</g,"&lt;").replace(/>/g,"&gt;").replace(/"/g,"&quot;");
 const ms=d.marcos;if(!Array.isArray(ms)||ms.length!==6)throw Error("Marcos inválidos");
 const p=d.documentados/d.corpus.total;
 const shortDate=d.atualizado_em.slice(2).split("-").reverse().join("/");
 const pct=(p*100).toFixed(2).replace(".",",")+"%";
 const x=24,w=712,seg=w/ms.length,y=54,h=24;
 const filled=ms.reduce((n,m)=>n+(m.estado==="concluido"?1:m.estado==="em_andamento"?p:0),0)*seg;
 const txt=(x,y,s,size=12,color="#e6edf3",weight=400,anchor="middle")=>`<text x="${x}" y="${y}" font-size="${size}" fill="${color}" text-anchor="${anchor}" font-weight="${weight}">${esc(s)}</text>`;
 let b=txt(24,27,"ETAPAS DO PROJETO",14,"#e6edf3",700,"start")+txt(736,27,`Revisão aprofundada: ${pct}`,12,"#a5b4fc",700,"end");
 b+=`<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="12" fill="#272b38"/><rect x="${x}" y="${y}" width="${filled.toFixed(3)}" height="${h}" rx="12" fill="url(#gradient)"/>`;
 for(let i=1;i<ms.length;i++)b+=`<path d="M${(x+i*seg).toFixed(3)} ${y}v${h}" stroke="#0d1117" stroke-width="3"/>`;
 ms.forEach((m,i)=>{const cx=(x+(i+.5)*seg).toFixed(2),done=m.estado==="concluido",active=m.estado==="em_andamento",color=done?"#36c9c7":active?"#9185ff":"#697586";
 b+=`<circle cx="${cx}" cy="94" r="4" fill="${done||active?color:"none"}" stroke="${color}" stroke-width="1.5"/>`;
 m.linhas.forEach((s,j)=>b+=txt(cx,113+j*15,s,11,done||active?"#e6edf3":"#9da7b3",600));
 const date=done?`${m.qualificador?m.qualificador+" ":""}${m.data||"sem data"}`:active?`${shortDate} · atual.`:"Sem data";
 if(m.data_inicio){b+=txt(cx,143,"Início "+m.data_inicio,9,"#9da7b3");b+=txt(cx,155,m.qualificador?date:"Fim "+date,9,"#9da7b3");}else b+=txt(cx,145,date,9,"#9da7b3");
 });
 b+=txt(380,168,"Etapas de desenvolvimento · a barra não representa uma porcentagem global",9,"#9da7b3");
 return `<svg xmlns="http://www.w3.org/2000/svg" width="760" height="184" viewBox="0 0 760 184" role="img" aria-labelledby="title desc"><title id="title">Etapas do projeto Pokémon Sun PT-BR</title><desc id="desc">Tradução inicial e beta concluídas; revisão aprofundada ${pct} documentada; testes e versão final pendentes.</desc><defs><linearGradient id="gradient" x1="0" x2="1" y1="0" y2="0"><stop offset="0%" stop-color="#08c5b5"/><stop offset="55%" stop-color="#2689ee"/><stop offset="100%" stop-color="#7b5cff"/></linearGradient></defs><rect x=".5" y=".5" width="759" height="183" rx="14" fill="#0d1117" stroke="#30363d"/><g font-family="Verdana,Arial,sans-serif">${b}</g></svg>\n`;
}
function render(d){
 validate(d);
 const esc=s=>String(s).replace(/&/g,"&amp;").replace(/</g,"&lt;").replace(/>/g,"&gt;").replace(/"/g,"&quot;");
 const n=x=>String(x).replace(/\B(?=(\d{3})+(?!\d))/g,".");
 const pct=(a,b)=>(a/b*100).toFixed(2).replace(".",",")+"%";
 const v=(a,b)=>`${n(a)} / ${n(b)} · ${pct(a,b)}`;
 const date=d.atualizado_em.split("-").reverse().join("/");
 const t=(x,y,s,size=13,fill="#e6edf3",anchor="start",weight=400)=>`<text x="${x}" y="${y}" font-size="${size}" fill="${fill}" text-anchor="${anchor}" font-weight="${weight}">${esc(s)}</text>`;
 const rect=(x,y,w,h,fill,rx=5)=>`<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="${rx}" fill="${fill}"/>`;
 const line=(x1,y1,x2,y2)=>`<line x1="${x1}" y1="${y1}" x2="${x2}" y2="${y2}" stroke="#30363d"/>`;
 const svg=(height,title,desc,body)=>`<svg xmlns="http://www.w3.org/2000/svg" width="760" height="${height}" viewBox="0 0 760 ${height}" role="img" aria-labelledby="title desc"><title id="title">${esc(title)}</title><desc id="desc">${esc(desc)}</desc><rect x=".5" y=".5" width="759" height="${height-1}" rx="16" fill="#0d1117" stroke="#30363d"/><g font-family="Verdana,Arial,sans-serif">${body}</g></svg>\n`;
 const bar=(y,label,a,b,color="#388bfd")=>t(26,y,label,13,"#e6edf3","start",700)+t(734,y,v(a,b),13,"#e6edf3","end",700)+rect(26,y+11,708,12,"#30363d",6)+(a?rect(26,y+11,(708*a/b).toFixed(3),12,color,6):"");
 let body=t(26,35,"PROGRESSO DO PROJETO",21,"#e6edf3","start",700)+t(734,35,date,12,"#9da7b3","end")+t(26,62,"BETA · Revisão aprofundada em andamento",13,"#e3b341");
 body+=bar(99,"Extração e catalogação",d.corpus.total,d.corpus.total,"#238636")+bar(152,"Tradução inicial dos textos traduzíveis",d.traducao.traduzidos,d.traducao.total_traduziveis,"#238636")+bar(205,"Validação estrutural do build publicado",d.build_publicado.validados,d.corpus.total,"#238636")+line(26,243,734,243)+t(26,271,`REVISÃO EDITORIAL · RODADA ${d.rodada}`,15,"#e6edf3","start",700)+bar(306,"Cobertura documentada",d.documentados,d.corpus.total)+bar(359,"Textos gerais",d.gerais.documentados,d.gerais.total)+bar(412,"História e diálogos",d.narrativos.documentados,d.narrativos.total)+line(26,450,734,450)+t(26,477,`${n(d.corpus.total-d.documentados)} registros sem decisão documentada`,14,"#e3b341","start",700)+t(26,500,"Cobertura inclui decisões provisórias, pendências e preservações técnicas.",11,"#9da7b3")+t(26,521,"Aprovação linguística final e testes completos em jogo: sem percentual aferido.",11,"#9da7b3");
 const progress=svg(545,"Progresso do projeto Pokémon Sun PT-BR",`Rodada ${d.rodada}. ${v(d.documentados,d.corpus.total)} documentados.`,body);
 const h=d.historico,latest=h.at(-1);
 let dev=t(26,35,"EVOLUÇÃO DO DESENVOLVIMENTO",20,"#e6edf3","start",700)+t(734,35,date,12,"#9da7b3","end")+t(26,63,"Cobertura documentada acumulada · escala fixa de 0 a 100%",12,"#9da7b3");
 const x0=78,x1=714,y0=90,y1=260,xx=i=>h.length===1?x1:x0+(x1-x0)*i/(h.length-1),yy=a=>y1-(y1-y0)*a/d.corpus.total;
 for(const p of [0,25,50,75,100]){let y=y1-(y1-y0)*p/100;dev+=line(x0,y,x1,y)+t(66,y+4,p+"%",11,"#9da7b3","end")}
 dev+=`<polyline fill="none" stroke="#58a6ff" stroke-width="3" stroke-linejoin="round" points="${h.map((r,i)=>`${xx(i).toFixed(2)},${yy(r.documentados).toFixed(2)}`).join(" ")}"/>`;
 const step=Math.max(1,Math.ceil(h.length/9));h.forEach((r,i)=>{const x=xx(i),y=yy(r.documentados);dev+=`<circle cx="${x.toFixed(2)}" cy="${y.toFixed(2)}" r="${i===h.length-1?5:2.5}" fill="#58a6ff"><title>Rodada ${r.rodada}: ${n(r.documentados)} (${pct(r.documentados,d.corpus.total)})</title></circle>`;if(i===h.length-1||(i%step===0&&h.length-1-i>=step))dev+=t(x,280,r.rodada,11,"#9da7b3","middle")});
 dev+=t(26,310,"Avanço da última rodada",13,"#e6edf3","start",700)+t(734,310,`+${n(latest.novos)} registros · ${pct(d.documentados,d.corpus.total)} acumulados`,13,"#56d364","end",700)+line(26,332,734,332)+t(26,358,"COBERTURA POR FRENTE DE TRABALHO",15,"#e6edf3","start",700);
 d.frentes.forEach((f,i)=>dev+=bar(393+i*53,f.label,f.documentados,f.total));
 const end=393+d.frentes.length*53;
 dev+=line(26,end-14,734,end-14)+t(26,end+12,"Cada barra usa os endereços documentados dos bancos correspondentes.",11,"#9da7b3")+t(26,end+33,"As frentes podem conter pendências; não indicam aprovação final.",11,"#9da7b3");
 const development=svg(end+55,"Evolução do desenvolvimento Pokémon Sun PT-BR","Série acumulada por rodada e cobertura das frentes de trabalho.",dev);
 const summary=`| Indicador | Quantidade | Cobertura |\n|---|---:|---:|\n| Registros com decisão documentada | ${n(d.documentados)} / ${n(d.corpus.total)} | ${pct(d.documentados,d.corpus.total)} |\n| Textos gerais | ${n(d.gerais.documentados)} / ${n(d.gerais.total)} | ${pct(d.gerais.documentados,d.gerais.total)} |\n| Textos narrativos | ${n(d.narrativos.documentados)} / ${n(d.narrativos.total)} | ${pct(d.narrativos.documentados,d.narrativos.total)} |\n| Registros sem decisão documentada | ${n(d.corpus.total-d.documentados)} | ${pct(d.corpus.total-d.documentados,d.corpus.total)} |`;
 const history=`| Rodada | Novos endereços | Cobertura acumulada |\n|---|---:|---:|\n${h.map(r=>`| ${r.rodada} | ${n(r.novos)} | ${n(r.documentados)} (${pct(r.documentados,d.corpus.total)}) |`).join("\n")}`;
 return {progress,development,readmeBlock:`**Última atualização: ${date} · rodada ${d.rodada}.**`,docsBlock:`Atualização: **${date} · rodada ${d.rodada}**.\n\n${summary}\n\n${history}`};
}
function replaceBlock(content,key,block){const start=`<!-- ${key}:START -->`,end=`<!-- ${key}:END -->`;if(content.split(start).length!==2||content.split(end).length!==2||content.indexOf(start)>content.indexOf(end))throw Error("Marcadores inválidos: "+key);return content.slice(0,content.indexOf(start)+start.length)+"\n\n"+block+"\n\n"+content.slice(content.indexOf(end));}
function versionGraphLinks(content,d){const tag="r"+d.rodada+"-"+d.documentados;return content.replace(/assets\/(blue|progresso|evolucao-editorial)(?:-r\d+-\d+)?\.svg(?:\?v=[\w-]+)?/g,(_,name)=>"assets/"+name+"-"+tag+".svg");}
const root=resolve(dirname(fileURLToPath(import.meta.url)),"..");
const read=p=>readFileSync(resolve(root,p),"utf8");
let data=JSON.parse(read("docs/progresso.json"));
const args=process.argv.slice(2);const i=args.indexOf("--dossie");
if(i>=0){const j=args.indexOf("--data");if(!args[i+1]||j<0||!/^\d{4}-\d{2}-\d{2}$/.test(args[j+1]||""))throw Error("Informe --dossie ARQUIVO --data AAAA-MM-DD");data=fromDossier(JSON.parse(readFileSync(args[i+1],"utf8")),data,args[j+1]);}
const o=render(data);const files={"assets/etapas.svg":renderRoadmap(data),"assets/etapas-projeto.svg":renderRoadmap(data),"assets/blue.svg":renderRoadmap(data),"docs/progresso.json":JSON.stringify(data,null,2)+"\n","assets/progresso.svg":o.progress,"assets/desenvolvimento.svg":o.development,"assets/evolucao-editorial.svg":o.development,"README.md":versionGraphLinks(replaceBlock(read("README.md"),"PROGRESSO",o.readmeBlock),data),"docs/PROGRESSO.md":replaceBlock(read("docs/PROGRESSO.md"),"PROGRESSO",o.docsBlock)};
const tag="r"+data.rodada+"-"+data.documentados;
files["assets/blue-"+tag+".svg"]=renderRoadmap(data);
files["assets/progresso-"+tag+".svg"]=o.progress;
files["assets/evolucao-editorial-"+tag+".svg"]=o.development;
if(args.includes("--check")){for(const [p,s] of Object.entries(files))if(read(p)!==s)throw Error("Desatualizado: "+p);console.log("Dados, gráficos e resumos consistentes.");}else{for(const [p,s] of Object.entries(files))writeFileSync(resolve(root,p),s);console.log("Painéis regenerados. Nenhum commit realizado.");}
