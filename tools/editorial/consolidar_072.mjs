// Integra somente decisões de tarefas completas e auditadas. Reproduz a partir da base imutável.
import fs from 'node:fs';
import assert from 'node:assert/strict';
import {execFileSync} from 'node:child_process';
import {root,sha,read,write,indexMap,corpusMap} from './preparar_fila.mjs';
const base='31c224c7b6584635900042d4558edccbe5801ac9',dir='.editorial/rodadas/072/',bank='game_text/112/0';
const git=(...args)=>execFileSync('git',args,{cwd:root,encoding:'utf8',maxBuffer:8e6});
const original=p=>JSON.parse(git('show',base+':'+p));
const idx=original('.editorial/registro.json'),previous=indexMap(idx),round=original(dir+'registro.json');
const corpus=corpusMap(),files=new Map(),result=new Map(),seen=new Set(),audited=new Set();
const inv=read('.editorial/inventario/inventario.json');
const docs=new Map([...inv.files,...inv.members].map(f=>[f.location??f.path,f.sha256]));
docs.set(dir+'registro.json',sha(git('show',base+':'+dir+'registro.json')));
const queue=read('.editorial/filas/rodada072_golpes.json');
const reference=read(dir+'auditoria_base_2026-12-13.json');
assert.equal(reference.indice.uniao70_71_72_confere,true);
assert.equal(reference.resumo_validacao.erros.length,0);
assert.equal(reference.indice.documentados,previous.size);
assert.equal(reference.indice.novos72,round.decisoes.length);
assert.equal(corpus.size,44042);
assert.equal(git('diff','--name-only',base,'--','pokemon_sun_ptbr/translations').trim(),'');
assert.equal(reference.registros.length,round.decisoes.length);
for(const [i,r] of reference.registros.entries()){
  const d=round.decisoes[i],c=corpus.get(r.text_id),v=r.validacao_estrutural;
  assert.equal(d.text_id,r.text_id);
  assert.equal(d.decisao,r.decisao_historica);
  assert.equal(sha(c.source),r.sha256_original_utf8);
  assert.equal(sha(c.target),r.sha256_alvo_utf8);
  assert(v.parse_original && v.parse_alvo && v.assinatura_controles_igual && v.alvo_nfc &&
    v.roundtrip_notacao_original && v.roundtrip_notacao_alvo,r.text_id);
}
const toMap=a=>new Map(a.map(r=>[r.text_id,r]));
const codec=toMap(read('.editorial/validacoes/codec_banco112_2026-12-13.json').registros);
const triage=toMap(round.triagem);
assert.deepEqual([...triage.keys()],queue.tarefas.flatMap(t=>t.enderecos));
const count=(a,key)=>a.reduce((s,r)=>{const k=key(r);s[k]=(s[k]||0)+1;return s},{});
const rawHash=p=>sha(fs.readFileSync(root+'/'+p,'utf8').replaceAll('\r\n','\n'));
const approvedStates=/^(MANTER_PROVISORIAMENTE|PRESERVAR_TECNICO|PENDENCIA_(CONTEXTUAL|TECNICA|LINGUISTICA|TERMINOLOGICA))$/;
const checkText=s=>assert(!/[�]|[a-zA-ZÀ-ÿ]\?[a-zA-ZÀ-ÿ]|\?\?|Ã[£§ª¡©³º]|â€/.test(s),s);
const checkpoints=[],patterns=read(dir+'criterios_cruzados.json');
const adjustments=new Map(patterns.reclassificacoes.map(x=>[x.text_id,x]));
const entry=(r,t,i,p,a,expected)=>{
  const id=r.text_id,c=corpus.get(id),v=codec.get(id);
  assert(c && !previous.has(id) && !result.has(id),id);
  assert.equal(id,[r.categoria,r.banco,r.subindice,r.id].join('/'));
  assert.equal(r.agente_responsavel,t.especialista_responsavel);
  assert.equal(r.tarefa_id,t.tarefa_id);
  assert.equal(r.commit_base,base);
  if(!files.has(c.path))files.set(c.path,git('rev-parse',base+':'+c.path).trim());
  assert.equal(files.get(c.path),r.blob_sha);
  assert.equal(c.path,r.texto_referenciado.path);
  for(const x of [expected,r,v]){
    assert.equal(x.sha256_original_utf8,sha(c.source),id);
    assert.equal(x.sha256_alvo_utf8,sha(c.target),id);
  }
  assert.deepEqual(r.validacao_estrutural,v);
  assert(v.codec_parse_ok && v.comandos_compativeis && v.roundtrip_original && v.roundtrip_alvo && v.unicode_nfc_ok,id);
  assert(r.liberada===false && !r.runtime_tested && r.layout_pendente && !r.alvo_proposto,id);
  assert(approvedStates.test(r.decisao),id);
  assert(r.justificativa.trim() && !seen.has(r.justificativa),id);
  seen.add(r.justificativa);
  checkText(JSON.stringify([r.justificativa,r.pendencias,r.validacao_semantica,r.validacao_linguistica]));
  assert(r.dependencias.length && r.dependencias.every(k=>corpus.has(k)),id);
  assert(r.ocorrencias_relacionadas.every(k=>k!==id&&corpus.get(k)?.source===c.source&&corpus.get(k)?.target===c.target),id);
  assert(r.historico_consultado.length && r.fontes.length,id);
  for(const f of r.fontes.filter(f=>f.arquivo)){
    assert(f.json_pointer?.startsWith('/') && f.sha256,id);
    assert.equal(f.sha256,docs.get(f.arquivo),id+' '+f.arquivo);
  }
  for(const h of r.historico_consultado){
    assert.equal(h.sha256,docs.get(h.arquivo),id+' '+h.arquivo);
    assert(h.sha256 && h.json_pointer?.startsWith('/'),id);
  }
  if(r.banco===112){
    assert(triage.has(id) && r.dependencias.includes('game_text/113/0/'+r.id),id);
    const alt=r.id>=623 && r.id<=657 && r.id%2===1;
    assert.equal(alt,r.decisao==='PRESERVAR_TECNICO',id);
    if(alt){
      assert.equal(c.source,'Dummy Data');assert.equal(c.target,c.source);
      for(const b of [19,113])for(const f of ['source','target'])
        assert.equal(corpus.get('game_text/'+b+'/0/'+r.id)[f],corpus.get('game_text/'+b+'/0/'+(r.id-1))[f]);
    }
  }
  const adj=adjustments.get(id),state=adj?.decisao??r.decisao;
  if(adj)assert.equal(adj.anterior,r.decisao,id);
  assert(approvedStates.test(state),id);
  if(state.startsWith('PENDENCIA')){
    assert(adj?.motivo || r.pendencias.length,id);
    assert(a.sample.has(id),id+' sem segunda leitura');
  }
  assert(v.quebras_iguais||state.startsWith('PENDENCIA'),id+' redistribuição sem ressalva');
  const sampled=a.sample.has(id);
  if(sampled)audited.add(id);
  const item={text_id:id,decisao:state,justificativa:r.justificativa,detalhes:p+'#/decisoes/'+i,
    auditoria:a.path,auditor:sampled?a.reviewer:null,liberada:false};
  if(adj)item.ressalva_auditoria=adj.motivo;
  result.set(id,item);
};
function integrate(q,name) {
  assert.equal(q.commit_base,base);
  assert.equal(q.total,q.tarefas.flatMap(t=>t.enderecos).length);
  assert.equal(q.total,new Set(q.tarefas.flatMap(t=>t.enderecos)).size);
  for(const t of q.tarefas){
    const num=t.tarefa_id.slice(-2),p=dir+'tarefas/'+t.tarefa_id+'.json';
    const aPath=dir+'auditoria_'+name+'_'+(name==='G112'&&Number(num)>7?'08_09':num)+'.json';
    if(!fs.existsSync(root+'/'+aPath)||!fs.existsSync(root+'/'+p)){
      assert.notEqual(t.estado,'CONSOLIDADA');continue;
    }
    const lot=read(p),audit=read(aPath),sample=toMap(audit.amostra);
    assert.equal(lot.commit_base,base);
    assert.equal(t.commit_base,base);
    const scope=new Set(q.tarefas.filter(s=>(audit.tarefas??[audit.tarefa_id]).includes(s.tarefa_id)).flatMap(s=>s.enderecos));
    for(const k of sample.keys())assert(scope.has(k),'Amostra fora da atribuição '+k);
    assert.equal(sample.size,audit.amostra.length);
    assert.equal(audit.bloqueios.length,0);
    assert(audit.auditor && audit.auditor!==lot.agente);
    assert((audit.tarefas??[audit.tarefa_id]).includes(t.tarefa_id));
    assert.equal(t.especialista_responsavel,lot.agente);
    assert.equal(t.tarefa_id,lot.tarefa_id);
    assert.deepEqual(lot.decisoes.map(r=>r.text_id),t.enderecos);
    assert.equal(t.hashes.length,t.enderecos.length);
    if(audit.sha256_tarefas)assert.equal(rawHash(p),audit.sha256_tarefas[p]);
    const a={path:aPath,sample,reviewer:audit.auditor};
    const expected=toMap(t.hashes);
    lot.decisoes.forEach((r,i)=>entry(r,t,i,p,a,expected.get(r.text_id)));
    const n=t.enderecos.filter(k=>sample.has(k)).length;
    assert(n>0);
    t.estado='CONSOLIDADA';t.resultado=p;t.auditoria=aPath;
    checkpoints.push({tarefa:t.tarefa_id,produtor:lot.agente,quantidade:t.enderecos.length,sha256_lote_lf:rawHash(p),
      auditor:audit.auditor,segunda_leitura:n,sha256_auditoria_lf:rawHash(aPath)});
  }
  q.concluidos=q.tarefas.filter(t=>t.estado==='CONSOLIDADA').reduce((s,t)=>s+t.enderecos.length,0);
}
integrate(queue,'G112');
const withDex=process.argv.includes('--dex');
const withComplement=process.argv.includes('--complemento');
let dex,complement;
if(withDex){
  assert.equal(queue.concluidos,321);
  dex=read('.editorial/filas/rodada072_dex.json');
  for(const r of read('.editorial/validacoes/codec_dex_2026-12-13.json').registros)codec.set(r.text_id,r);
  integrate(dex,'DEX');
}
if(withComplement){
  assert(withDex);
  complement=read('.editorial/filas/rodada072_complemento.json');
  for(const r of read('.editorial/validacoes/codec_complemento_2026-12-14.json').registros)codec.set(r.text_id,r);
  integrate(complement,'COMP');
}
const current=indexMap();
for(const [k,s] of current)assert(previous.get(k)===s||('72:'+result.get(k)?.decisao)===s,'Risco de regressão '+k);
for(const item of result.values()){
  const b=item.text_id.split('/').slice(0,3).join('/'),g='72:'+item.decisao;
  const obj=idx.indice_por_banco[b]??={};
  obj[g]=(obj[g]?obj[g]+',':'')+item.text_id.split('/').at(-1);
  round.decisoes.push(item);
}
round.triagem=round.triagem.filter(x=>!result.has(x.text_id));
const fresh=indexMap(idx),n=fresh.size,total=corpus.size;
assert.equal(n,previous.size+result.size);
assert.equal(n,33281+round.decisoes.length);
const changes=[...result.values()],types=count(round.decisoes,x=>x.decisao);
const outstanding=Object.entries(types).filter(([s])=>s.startsWith('PENDENCIA')).reduce((s,[,n])=>s+n,0);
const done=round.decisoes.length,remaining=round.triagem.length;
const closed=done===1500 && remaining===0 && dex?.concluidos===dex?.total && complement?.concluidos===complement?.total && withComplement;
assert(done<=1500);
assert.equal(new Set(round.decisoes.map(d=>d.text_id)).size,done);
for(const d of round.decisoes)assert.equal(fresh.get(d.text_id),'72:'+d.decisao,d.text_id);
if(closed) {
  for(const k of adjustments.keys())assert(result.has(k),k);
  for(const [k,r] of corpus)if(r.category==='game_text'&&[112,119,120,121].includes(r.bank))assert(fresh.has(k),k);
  assert.equal(read(dir+'auditoria_fontes_complementares.json').registros,dex.total+complement.total);
}
const cp=idx.checkpoint;
Object.assign(cp,{proxima_rodada:closed?73:72,enderecos_documentados:n,pendentes_sem_formalizacao:total-n,
  novas_formalizacoes_rodada:done,manutencoes_provisorias:types.MANTER_PROVISORIAMENTE,preservacoes_tecnicas:types.PRESERVAR_TECNICO,
  pendencias:outstanding,estado_rodada:closed?'CONCLUIDA_DOCUMENTALMENTE':'PARCIAL',restantes_nos_bancos_priorizados:remaining,
  triagem_nao_formalizada:remaining,meta_formalizacoes:1500,meta_minima_restante:Math.max(0,1500-done)});
idx.procedimento[5]=remaining?'Retomar o banco 112 pela fila de golpes da rodada 72.':'Banco 112 documentado. Consultar as pendências e o próximo lote em .editorial/checkpoint.json.';
round.estado=cp.estado_rodada;
round.ultima_consolidacao='2026-12-14';
Object.assign(round.contagens,{formalizacoes:done,triagem_nao_formalizada:remaining,por_decisao:types,documentados:n,restantes:total-n,
  por_banco:count(round.decisoes,r=>r.text_id.slice(0,r.text_id.lastIndexOf('/')))});
round.reconciliacao.nota='Diferença de 54 resolvida por conjuntos e posições no histórico. Ver auditoria_base_2026-12-13.json, campo reconciliacao54.';
round.limites[0]='Codec textual conferido. Reconstrução GARC, renderização e emulador permanecem pendentes.';
round.limites[3]='Hashes individuais da base em auditoria_base_2026-12-13.json. Para incrementos, consultar detalhes e ressalvas de auditoria por endereço.';
round.triagem_historica={commit:base,path:dir+'registro.json',ponteiro:'/triagem',total:321};
round.metricas=dir+'metricas.json';
const acervo=read('.editorial/acervo.json');
acervo.checkpoint_conferido='2026-12-14';
acervo.checkpoint={...cp,documentados:n,pendentes:total-n};
const metrics={rodada:72,commit_base:base,formais_antes_da_retomada:716,novos:changes.length,por_estado_novo:count(changes,x=>x.decisao),
  por_banco_novo:count(changes,x=>x.text_id.slice(0,x.text_id.lastIndexOf('/'))),validacoes_estruturais_novas:changes.length,
  leituras_semanticas_individuais_novas:changes.filter(x=>x.decisao!=='PRESERVAR_TECNICO').length,
  preservacoes_tecnicas_novas:changes.filter(x=>x.decisao==='PRESERVAR_TECNICO').length,
  segunda_leitura:audited.size,lotes:checkpoints,contagens:round.contagens,alteracoes_jogaveis:0,aprovacoes_definitivas:0,
  cobertura_documental_percentual:Number((100*n/total).toFixed(2)),cobertura_por_categoria:count([...fresh.keys()],x=>x.split('/')[0])};
metrics.validacoes_estruturais_rodada=reference.registros.length+changes.length;
metrics.ressalvas_de_quebra_novas=changes.filter(x=>!codec.get(x.text_id).quebras_iguais).length;
metrics.criterios_cruzados=dir+'criterios_cruzados.json';
metrics.escopo_segunda_leitura='Endereços novos com parecer de auditor distinto do produtor na retomada. A amostra das 716 decisões anteriores está na auditoria da base.';
if(closed)metrics.auditoria_fontes=dir+'auditoria_fontes_complementares.json';
const checkpoint={...cp,commit_base:base,fila:'.editorial/filas/rodada072_golpes.json',auditoria_base:dir+'auditoria_base_2026-12-13.json',metricas:dir+'metricas.json',
  proxima_acao:remaining?'Concluir auditorias e integrar os lotes restantes do banco 112.':closed?'Retomar naturezas em game_text/103/0/24 e demais pendências não formalizadas na rodada 73.':'Concluir as filas DEX e complemento da rodada 72 até 1500 formalizações.'};
if(withDex)checkpoint.fila_dex='.editorial/filas/rodada072_dex.json';
if(withComplement)checkpoint.fila_complemento='.editorial/filas/rodada072_complemento.json';
if(closed){
  checkpoint.fechamento='.editorial/validacoes/fechamento_072_2026-12-14.json';
  const review=read(checkpoint.fechamento);
  assert.equal(review.registros_unicos,done);
  assert.equal(review.hashes_bilingues_conferidos,done);
  assert.equal(review.retomada.segunda_leitura_novos,audited.size);
  assert.equal(review.quebras.total,metrics.ressalvas_de_quebra_novas+reference.resumo_validacao.excecoes_escapes.length);
  assert.equal(review.painel_publico.documentados_no_indice,n);
  checkpoint.validacao='node tools/editorial/consolidar_072.mjs --dex --complemento --check';
  checkpoint.proxima_tarefa={rodada:73,estado:'NAO_INICIADA',enderecos:['game_text/103/0/24','game_text/103/0/25'],
    dependencias:['game_text/87/0/23','game_text/87/0/24','game_text/10/0/22'],
    criterio:'Concluir as duas etiquetas de natureza restantes, cotejando a decisão da rodada 16, o destaque COLOR e a concordância com Natureza. Atribuir antes de produzir.'};
  for(const k of checkpoint.proxima_tarefa.enderecos)assert(corpus.has(k)&&!fresh.has(k),k);
}
if(!process.argv.includes('--check')){
  write(checkpoint.fila,queue);if(withDex)write(checkpoint.fila_dex,dex);
  if(withComplement)write(checkpoint.fila_complemento,complement);
  write(dir+'registro.json',round);write('.editorial/registro.json',idx);write('.editorial/acervo.json',acervo);
  write(dir+'metricas.json',metrics);write('.editorial/checkpoint.json',checkpoint);
}else{
  assert.deepEqual(read('.editorial/registro.json'),idx);assert.deepEqual(read(dir+'registro.json'),round);
  assert.deepEqual(read(dir+'metricas.json'),metrics);assert.deepEqual(read('.editorial/checkpoint.json'),checkpoint);
  assert.deepEqual(read('.editorial/acervo.json'),acervo);assert.deepEqual(read(checkpoint.fila),queue);
  if(withDex)assert.deepEqual(read(checkpoint.fila_dex),dex);
  if(withComplement)assert.deepEqual(read(checkpoint.fila_complemento),complement);
}
console.log(JSON.stringify({novos:changes.length,segunda_leitura:audited.size,por_estado:metrics.por_estado_novo,documentados:n,restantes:total-n,rodada:done}));
