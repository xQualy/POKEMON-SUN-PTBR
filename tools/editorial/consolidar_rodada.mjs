// Consolidação por tarefa completa, reutilizando a fila e a validação do codec.
import fs from 'node:fs';
import assert from 'node:assert/strict';
import {execFileSync} from 'node:child_process';
import {root,sha,read,write,indexMap,corpusMap} from './preparar_fila.mjs';
const rodada=Number(process.argv[2]),n=String(rodada).padStart(3,'0'),check=process.argv.includes('--check');
assert(Number.isInteger(rodada)&&rodada>=73);
const dir='.editorial/rodadas/'+n+'/',fila='.editorial/filas/rodada'+n+'.json',validation='.editorial/validacoes/codec_'+n+'.json';
const q=read(fila),base=q.commit_base;
assert(/^[a-f0-9]{40}$/.test(base)&&q.rodada===rodada);
const git=(...args)=>execFileSync('git',args,{cwd:root,encoding:'utf8',maxBuffer:16e6}).trim();
const idx=JSON.parse(git('show',base+':.editorial/registro.json')),prev=indexMap(idx),corpus=corpusMap(),ac=read('.editorial/acervo.json');
assert.equal(git('diff','--name-only',base,'--','pokemon_sun_ptbr/translations'),'');
assert.equal(idx.checkpoint.proxima_rodada,rodada);
assert.equal(prev.size,idx.checkpoint.enderecos_documentados);
assert.equal(corpus.size,44042);
const inventory=read('.editorial/inventario/inventario.json');
const docs=new Map([...inventory.files,...inventory.members].map(x=>[x.location??x.path,x.sha256]));
const all=q.tarefas.flatMap(t=>t.enderecos),checks=read(validation).registros;
assert.equal(q.total,Math.min(1500,corpus.size-prev.size));
assert.equal(new Set(all).size,q.total);
assert.equal(all.length,q.total);
assert.deepEqual(checks.map(r=>r.text_id),all);
const vs=new Map(checks.map(v=>[v.text_id,v])),blobs=new Map();
const lotes=[],decisoes=[],seen=new Set(),por_decisao={},por_banco={},aguardando=[];
const exists=p=>fs.existsSync(root+'/'+p);
const hash=p=>sha(fs.readFileSync(root+'/'+p,'utf8').replaceAll('\r\n','\n'));
const inc=(o,k)=>o[k]=(o[k]??0)+1;
for(const t of q.tarefas){
 const task=t.tarefa_id,p=dir+'tarefas/'+task+'.json',a=dir+'auditoria_'+task+'.json';
 assert.equal(base,t.commit_base);
 assert.deepEqual(t.hashes.map(x=>x.text_id),t.enderecos);
 for(const h of t.hashes){
  const k=h.text_id,c=corpus.get(k),v=vs.get(k);
  assert(c&&!prev.has(k)&&v,k);
  for(const x of [h,v]){
   assert.equal(x.sha256_original_utf8,sha(c.source),k);
   assert.equal(x.sha256_alvo_utf8,sha(c.target),k);
  }
  assert(v.codec_parse_ok&&v.comandos_compativeis&&v.roundtrip_original&&v.roundtrip_alvo&&v.unicode_nfc_ok,k);
 }
 if(!exists(a)||!exists(p)){
  assert.notEqual(t.estado,'CONSOLIDADA',task);
  if(exists(p))t.estado='PRODUZIDA_AGUARDANDO_AUDITORIA';
  aguardando.push(task);continue;
 }
 const lot=read(p),audit=read(a),amostra=new Set(audit.amostra.map(r=>r.text_id)),digest=hash(p);
 assert.equal(lot.agente,t.especialista_responsavel);
 assert.equal(lot.commit_base,base);
 assert.equal(lot.tarefa_id,task);
 assert.equal(audit.tarefa_id,task);
 assert(audit.auditor&&audit.auditor!==lot.agente);
 assert.equal(audit.bloqueios.length,0);
 assert(amostra.size>0&&amostra.size===audit.amostra.length);
 for(const x of audit.amostra)assert(t.enderecos.includes(x.text_id)&&x.parecer?.trim(),x.text_id);
 if(audit.sha256_tarefas)assert.equal(audit.sha256_tarefas[p],digest);
 assert.deepEqual(lot.decisoes.map(x=>x.text_id),t.enderecos);
 for(const [i,r] of lot.decisoes.entries()){
  const k=r.text_id,v=vs.get(k),c=corpus.get(k),s=r.decisao;
  assert.equal([r.categoria,r.banco,r.subindice,r.id].join('/'),k);
  assert.equal(r.rodada,rodada);assert.equal(r.agente_responsavel,lot.agente);assert.equal(r.tarefa_id,task);
  if(!blobs.has(c.path))blobs.set(c.path,git('rev-parse',base+':'+c.path));
  assert.equal(r.texto_referenciado.path,c.path);assert.equal(r.blob_sha,blobs.get(c.path));assert.equal(r.commit_base,base);
  assert.equal(r.sha256_original_utf8,v.sha256_original_utf8);assert.equal(r.sha256_alvo_utf8,v.sha256_alvo_utf8);
  assert.deepEqual(r.validacao_estrutural,v);
  assert(r.liberada===false&&r.layout_pendente&&!r.runtime_tested&&!r.alvo_proposto,k);
  assert(/^(MANTER_PROVISORIAMENTE|PRESERVAR_TECNICO|PENDENCIA_(LINGUISTICA|CONTEXTUAL|TECNICA|TERMINOLOGICA))$/.test(s),k+' '+s);
  assert(r.justificativa.trim()&&!seen.has(r.justificativa)&&!/[\uFFFD]|Ã[£§ª¡©³º]|â€/.test(r.justificativa),k);
  seen.add(r.justificativa);
  assert(r.dependencias.length&&r.dependencias.every(d=>corpus.has(d)&&d!==k),k+' dependências');
  assert(r.ocorrencias_relacionadas.every(d=>d!==k&&corpus.get(d)?.source===c.source&&corpus.get(d)?.target===c.target),k);
  assert(r.fontes.length&&r.historico_consultado.length&&r.conceito&&r.contexto,k);
  for(const f of [...r.historico_consultado,...r.fontes.filter(x=>x.arquivo)]){
   assert(f.sha256&&docs.get(f.arquivo)===f.sha256&&f.json_pointer?.startsWith('/'),k+' '+f.arquivo);
  }
  if(s.startsWith('PENDENCIA'))assert(amostra.has(k)&&r.pendencias.length,k+' sem segunda leitura');
  assert(v.quebras_iguais||s.startsWith('PENDENCIA'),k);
  const bank=k.slice(0,k.lastIndexOf('/')),group=rodada+':'+s,g=idx.indice_por_banco[bank]??={};
  g[group]=(g[group]?g[group]+',':'')+r.id;
  inc(por_decisao,s);inc(por_banco,bank);
  decisoes.push({text_id:k,decisao:s,justificativa:r.justificativa,detalhes:p+'#/decisoes/'+i,auditoria:a,auditor:amostra.has(k)?audit.auditor:null,liberada:false});
 }
 t.estado='CONSOLIDADA';t.resultado=p;t.auditoria=a;
 lotes.push({tarefa:task,produtor:lot.agente,auditor:audit.auditor,quantidade:t.enderecos.length,segunda_leitura:amostra.size,sha256_lote_lf:digest,sha256_auditoria_lf:hash(a)});
}

const fresh=indexMap(idx),done=decisoes.length,closed=done===q.total,documentados=fresh.size,restantes=corpus.size-documentados,delta=q.total-done;
assert(done>0);
assert.equal(documentados,prev.size+done);
for(const [k,v] of indexMap())assert.equal(fresh.get(k),v,k);
const data=check ? read(dir+'registro.json').data :
 (process.env.EDITORIAL_DATE || new Intl.DateTimeFormat('sv-SE',{timeZone:'America/Sao_Paulo'}).format(new Date()));
const metricas=dir+'metricas.json';
assert(/^\d{4}-\d{2}-\d{2}$/.test(data),'Data editorial inválida');
const cp={ultima_rodada:rodada,proxima_rodada:closed?rodada+1:rodada,total:corpus.size,enderecos_documentados:documentados,pendentes_sem_formalizacao:restantes,novas_formalizacoes_rodada:done,manutencoes_provisorias:por_decisao.MANTER_PROVISORIAMENTE||0,preservacoes_tecnicas:por_decisao.PRESERVAR_TECNICO||0,pendencias:Object.entries(por_decisao).reduce((s,[k,v])=>s+(k.startsWith('PENDENCIA')?v:0),0),propostas_nao_liberadas:0,aprovacoes_definitivas_rodada:0,estado_rodada:closed?'CONCLUIDA_DOCUMENTALMENTE':'PARCIAL',restantes_nos_bancos_priorizados:delta,triagem_nao_formalizada:delta,meta_minima_restante:delta,meta_formalizacoes:q.total};
q.concluidos=done;
idx.checkpoint=cp;
idx.historico_rodadas[rodada]=dir+'registro.json';
idx.procedimento[4]='Consolidar a cada 1500 formalizações ou ao esgotar o corpus. Manter checkpoints parciais.';
idx.procedimento[5]='Retomar pela fila indicada em .editorial/checkpoint.json e preservar as pendências para resolução posterior.';
ac.checkpoint={...cp,documentados,pendentes:restantes};
ac.checkpoint_conferido=data;
const contagens={formalizacoes:done,por_decisao,por_banco,documentados,restantes,aprovacoes_definitivas:0,implementadas:0,testes_em_jogo:0};
const registro={schema:1,rodada,estado:cp.estado_rodada,data,commit_base:base,contagens,limites:'Segunda leitura de todas as pendências e amostragem dos demais registros. Preservação técnica não equivale a revisão semântica. Layout e execução em jogo pendentes.',decisoes,metricas,fila};
const metrics={rodada,contagens,novos:done,segunda_leitura:lotes.reduce((s,l)=>s+l.segunda_leitura,0),validacoes_estruturais_novas:done,ressalvas_de_quebra_novas:decisoes.filter(x=>!vs.get(x.text_id).quebras_iguais).length,preservacoes_tecnicas_novas:cp.preservacoes_tecnicas,lotes,cobertura_documental_percentual:Number((100*documentados/corpus.size).toFixed(4))};
const checkpoint={...cp,commit_base:base,fila,codec:validation,metricas,validacao:'node tools/editorial/consolidar_rodada.mjs '+rodada+' --check',proxima_acao:!restantes?'Cobertura documental concluída. Preservar as pendências.':closed?'Iniciar a rodada '+(rodada+1)+' pelo saldo do índice.':'Concluir as tarefas restantes na fila ativa.',aguardando};
if(rodada===73)checkpoint.retomada_anterior='8a23ac9c3443574ed991408f0c787dbe8aea96d6:.editorial/checkpoint.json';
for(const [p,d] of [[fila,q],[dir+'registro.json',registro],[metricas,metrics],['.editorial/registro.json',idx],['.editorial/acervo.json',ac],['.editorial/checkpoint.json',checkpoint]]){
 if(check)assert.deepEqual(read(p),d,p);
 else write(p,d);
}
console.log({rodada,done,documentados,restantes,pendencias:cp.pendencias,segunda_leitura:metrics.segunda_leitura,check});
