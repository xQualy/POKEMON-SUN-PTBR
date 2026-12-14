// Prepara tarefas exclusivas; não formaliza decisões nem modifica traduções.
import fs from 'node:fs';
import path from 'node:path';
import crypto from 'node:crypto';
import {execFileSync} from 'node:child_process';
import {fileURLToPath} from 'node:url';

export const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '../..');
export const read = p => JSON.parse(fs.readFileSync(path.resolve(root,p),'utf8').replace(/^\uFEFF/,''));
export const sha = s => crypto.createHash('sha256').update(s,'utf8').digest('hex');
export function expand(s) {
  if (!s) return [];
  return s.split(',').flatMap(x => {
    if (!/^\d+(?:-\d+)?$/.test(x)) throw Error('Intervalo inválido: '+x);
    const [a,b=a]=x.split('-').map(Number);
    if(b<a) throw Error('Intervalo invertido: '+x);
    return Array.from({length:b-a+1},(_,i)=>a+i);
  });
}
export function indexMap(index=read('.editorial/registro.json')) {
  const out=new Map();
  for(const [bank,groups] of Object.entries(index.indice_por_banco))
    for(const [state,ranges] of Object.entries(groups))
      for(const id of expand(ranges)) {
        const key=bank+'/'+id;
        if(out.has(key)) throw Error('Endereço repetido no índice: '+key);
        out.set(key,state);
      }
  return out;
}
export function corpusMap() {
  const out=new Map();
  for(const category of ['game_text','story_text']) {
    const dir='pokemon_sun_ptbr/translations/'+category;
    for(const file of fs.readdirSync(path.join(root,dir)).filter(x=>x.endsWith('.json')).sort()) {
      const relative=dir+'/'+file, bank=read(relative);
      for(const row of bank.records) {
        const key=[category,bank.bank,bank.subindex,row.id].join('/');
        if(out.has(key)) throw Error('Endereço repetido no corpus: '+key);
        out.set(key,{...row,path:relative,category,bank:bank.bank,subindex:bank.subindex});
      }
    }
  }
  return out;
}
export function write(p,data) {
  const dest=path.resolve(root,p);
  fs.mkdirSync(path.dirname(dest),{recursive:true});
  fs.writeFileSync(dest,JSON.stringify(data,null,2)+'\n','utf8');
}
function main() {
  if (fs.existsSync(path.resolve(root,'.editorial/filas/rodada072_golpes.json')))
    throw Error('A fila da rodada 72 já existe. Retome as tarefas sem recriar as atribuições.');
  const index=indexMap(), corpus=corpusMap(), round=read('.editorial/rodadas/072/registro.json');
  const base=execFileSync('git',['rev-parse','HEAD'],{cwd:root,encoding:'utf8'}).trim();
  const ids=round.triagem.map(x=>x.text_id);
  if(ids.length!==321||new Set(ids).size!==ids.length) throw Error('Triagem base inesperada');
  const tasks=[];
  for(let i=0;i<ids.length;i+=40) {
    const addresses=ids.slice(i,i+40);
    for(const id of addresses) if(index.has(id)||!corpus.has(id)) throw Error('Endereço indisponível: '+id);
    tasks.push({tarefa_id:'R072-G112-'+String(tasks.length+1).padStart(2,'0'),
      enderecos:addresses,especialista_responsavel:null,papel:'mecanicas_gen7_e_linguistica',prioridade:1,
      complexidade_estimada:'alta; estimativa de distribuição, não julgamento editorial',
      dependencias:['inventario_historico','auditoria_base_072','consulta_historica_por_endereco'],
      commit_base:base,estado:'PREPARADA',prazo_logico:'ciclo_072_2026-12-13',
      criterio_conclusao:'Leitura individual bilíngue, histórico e dependências; justificativa específica; hashes e codec válidos; propostas auditadas; consolidação pelo coordenador.',
      hashes:addresses.map(id=>({text_id:id,sha256_original_utf8:sha(corpus.get(id).source),sha256_alvo_utf8:sha(corpus.get(id).target)}))});
  }
  write('.editorial/filas/rodada072_golpes.json',{schema:1,rodada:72,commit_base:base,
    total:ids.length,concluidos:0,regra:'Um único produtor por endereço; auditoria independente pode reler.',tarefas:tasks});
  console.log(JSON.stringify({tarefas:tasks.length,enderecos:ids.length,documentados:index.size,corpus:corpus.size,commit_base:base}));
}
if(process.argv[1]&&path.resolve(process.argv[1])===fileURLToPath(import.meta.url)) main();
