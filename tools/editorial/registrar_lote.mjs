// Somente enriquece revisões individuais escritas pelo produtor; nunca cria pareceres.
import fs from 'node:fs';
import path from 'node:path';
import {execFileSync} from 'node:child_process';
import {root,read,sha,corpusMap,write} from './preparar_fila.mjs';

const [notesPath,historyPath,queuePath='.editorial/filas/rodada072_golpes.json',codecPath='.editorial/validacoes/codec_banco112_2026-12-13.json']=process.argv.slice(2);
if(!notesPath||!historyPath) throw Error('Uso: node registrar_lote.mjs REVISOES.json CONSOLIDACAO70.json');
const notes=JSON.parse(fs.readFileSync(notesPath,'utf8'));
const queue=read(queuePath);
const task=queue.tarefas.find(t=>t.tarefa_id===notes.tarefa_id);
if(!task||task.especialista_responsavel!==notes.agente) throw Error('Tarefa não atribuída ao produtor');
const dest='.editorial/rodadas/'+String(queue.rodada).padStart(3,'0')+'/tarefas/'+task.tarefa_id+'.json';
if(task.estado==='CONSOLIDADA')throw Error('Lote já consolidado');
const corpus=corpusMap();
const history=JSON.parse(fs.readFileSync(historyPath,'utf8'));
const historyHash=sha(fs.readFileSync(historyPath,'utf8'));
const pending=new Map(history.fila_pendente.map((r,i)=>[r.text_id,{row:r,pointer:'/fila_pendente/'+i}]));
const checks=read(codecPath);
const validated=new Map(checks.registros.map(r=>[r.text_id,r]));
const inventory=read('.editorial/inventario/inventario.json');
const documentHashes=new Map([...inventory.files,...inventory.members].map(f=>[f.location??f.path,f.sha256]));
const blobs=new Map();
const seen=new Set();
const pairs=new Map();
for(const [id,row] of corpus){
  const k=JSON.stringify([row.source,row.target]);
  if(!pairs.has(k))pairs.set(k,[]);
  pairs.get(k).push(id);
}
const decisions=notes.revisoes.map(note=>{
  const address=note.text_id||'game_text/112/0/'+note.id;
  if(!task.enderecos.includes(address)||seen.has(address)) throw Error('Endereço não autorizado ou duplicado '+address);
  if(typeof note.justificativa!=='string'||note.justificativa.length<65) throw Error('Exigir parecer individual detalhado '+address);
  seen.add(address);
  const row=corpus.get(address), name=corpus.get('game_text/'+(row.bank===112?113:55)+'/0/'+note.id);
  const species=[119,120].includes(row.bank)&&row.id>0&&row.id<=802;
  const sources=[...(note.fontes||[])];
  if(species){
    const ficha='03_especies_802.tsv',pointer='/rows/'+(row.id-1);
    const found=sources.find(f=>f.arquivo===ficha);
    if(found&&found.json_pointer!==pointer)throw Error('Ficha divergente '+address);
    if(!found)sources.push({classe:'C',tipo:'ficha_especie',arquivo:ficha,json_pointer:pointer,consultada_em:'2026-12-14'});
  }
  const check=validated.get(address);
  if(!check||sha(row.source)!==check.sha256_original_utf8||sha(row.target)!==check.sha256_alvo_utf8) throw Error('Validação desatualizada '+address);
  const expected=task.hashes.find(r=>r.text_id===address);
  if(expected.sha256_original_utf8!==sha(row.source)||expected.sha256_alvo_utf8!==sha(row.target)) throw Error('Alvo mudou '+address);
  if(!blobs.has(row.path)) blobs.set(row.path,execFileSync('git',['rev-parse',task.commit_base+':'+row.path],{cwd:root,encoding:'utf8'}).trim());
  const previous=pending.get(address);
  if(!previous) throw Error('Histórico pendente não encontrado '+address);
  if(previous.row.sha256_original_utf8!==sha(row.source)||previous.row.sha256_alvo_utf8!==sha(row.target))throw Error('Histórico divergente '+address);
  const exact=pairs.get(JSON.stringify([row.source,row.target])).filter(id=>id!==address);
  const defaults=row.bank===112?['game_text/113/0/'+note.id]:[];
  const dependencies=[...new Set([...defaults,...(note.dependencias||[]),...exact])];
  if(!dependencies.length||dependencies.some(k=>!corpus.has(k))) throw Error('Dependências ausentes ou inválidas '+address);
  const out={text_id:address,categoria:row.category,banco:row.bank,subindice:row.subindex,id:row.id,
    texto_referenciado:{path:row.path,campos:['source','target'],motivo:'Par literal recuperável por blob; evitar republicação integral do corpus.'},
    sha256_original_utf8:sha(row.source),sha256_alvo_utf8:sha(row.target),sha256_proposta_utf8:note.alvo_proposto?sha(note.alvo_proposto):null,
    commit_base:task.commit_base,blob_sha:blobs.get(row.path),conceito:note.conceito||(row.bank===112||([119,120].includes(row.bank)&&row.id<=802)?name.source:address),
    contexto:note.contexto||(species?'Verbete de '+name.target+' ('+corpus.get('game_text/116/0/'+row.id).target+') no banco '+row.bank+'. Relato complementar em '+(239-row.bank)+' para a mesma espécie.':row.bank===112?'Descrição autônoma do golpe identificado pelo mesmo ID no banco 113; não é diálogo narrativo.':'Contexto explicitado no parecer individual e nas dependências; não inferir espécie ou disponibilidade pelo endereço.'),
    justificativa:note.justificativa,fontes:[{classe:'C',tipo:'extracao_corpus',path:row.path,blob_sha:blobs.get(row.path)},...sources.map(f=>{
      const known=documentHashes.get(f.arquivo);
      if(f.sha256&&known&&f.sha256!==known) throw Error('Hash de fonte divergente '+f.arquivo);
      return known?{...f,sha256:known,consultada_em:f.consultada_em??'2026-12-14'}:f;
    })],
    classificacao_evidencia:['C','D'],dependencias:dependencies,ocorrencias_relacionadas:exact,
    historico_consultado:[{arquivo:path.basename(historyPath),sha256:historyHash,json_pointer:previous.pointer,
      estado:previous.row.estado,decisao_anterior_no_indice:history.indice_decisoes_anteriores[address]??null}],
    validacao_semantica:{comparacao_bilingue_individual:note.decisao!=='PRESERVAR_TECNICO',escopo:'Fidelidade ao original do corpus Sun; exceções externas somente quando citadas.',resultado:note.resultado_semantico||('Parecer individual: '+note.justificativa)},
    validacao_linguistica:{realizada:note.decisao!=='PRESERVAR_TECNICO',resultado:note.resultado_linguistico||'Leitura individual de gramática, naturalidade e referências; não constitui aprovação final.'},
    validacao_estrutural:check,layout_pendente:true,runtime_tested:false,
    pendencias:note.pendencias||['Validação visual no jogo e auditoria final.'],
    decisao:note.decisao,rodada:queue.rodada,tarefa_id:task.tarefa_id,agente_responsavel:notes.agente,auditor:null,liberada:false};
  if(queue.rodada>=73){
    out.conceito=note.conceito||task.papel+' — '+address;
    out.contexto=note.contexto||task.papel+' no banco '+row.bank+'. Ver parecer e dependências do registro.';
    out.validacao_semantica.resultado=note.resultado_semantico||'Ver justificativa individual.';
    if(note.decisao==='PRESERVAR_TECNICO')out.validacao_linguistica.resultado='Preservação técnica sem prosa traduzível.';
    out.classificacao_evidencia=[...new Set(['C','D',...out.fontes.map(f=>f.classe).filter(Boolean)])];
  }
  if(note.alvo_proposto) out.alvo_proposto=note.alvo_proposto;
  if(note.historico_adicional) out.historico_consultado.push(...note.historico_adicional);
  return out;
});
if(seen.size!==task.enderecos.length) throw Error('Lote incompleto: '+seen.size+'/'+task.enderecos.length);
write(dest,{schema:1,tarefa_id:task.tarefa_id,agente:notes.agente,commit_base:task.commit_base,
  estado:'PRODUZIDA_AGUARDANDO_AUDITORIA',aprovacoes_definitivas:0,decisoes:decisions});
console.log(JSON.stringify({arquivo:dest,decisoes:decisions.length}));
