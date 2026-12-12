"""Make a portable text project and an explicitly labelled test or release package."""
from pathlib import Path
from workbench import ROOT, SOURCE, read, progress
import hashlib,zipfile,json,sys
def digest(b):return hashlib.sha256(b).hexdigest()
def pack():
 p=progress()
 assert not set(p['counts']) & {'pending','blocked'}
 mode='release' if p['complete'] else 'dev'
 out=ROOT/(mode+'_build')
 rep=read(ROOT/'reports'/('build_'+mode+'.json'))
 assert rep['status']=='passed' and rep['status_counts']==p['counts'] and rep['all_output_records_verified']
 assert rep['release_ready']==p['complete']
 snap=rep['translation_snapshots']
 assert len(snap)==898
 md=['# Pokémon Sun (USA) | English e PT-BR\n','Cada entrada mostra o banco, o subarquivo e o ID. O primeiro texto é o original. O segundo é o texto para o jogo. Os comandos estao em formato editável nos JSONs.\n']
 for s in snap:
  f=ROOT/s['path']
  assert digest(f.read_bytes())==s['sha256'],f
  b=read(f)
  key=f"{b['category']}/{b['bank']:04d}/{b['subindex']:02d}"
  md.append(f'## {key}\n')
  for r in b['records']:
   md.append(f"### {key}/{r['id']:04d} · {r['status']}\n\n    EN    {r['source']}\n    PT-BR {r['target']}\n")
 title=('Edicao revisada' if p['complete'] else 'Edicao de teste com revisao linguística em curso')
 status=f"""# Pokémon Sun PT-BR

{title}

## Instalar no Azahar

Abra a pasta de mods de Pokémon Sun no Azahar. Extraia a pasta romfs do ZIP do mod diretamente nela. Se já usar outro mod de texto, guarde uma cópia antes de substituir arquivos. Selecione English. A pasta de mods deve conter romfs/a/0/3/2 e romfs/a/0/4/2. Para desfazer, retire apenas os dois arquivos deste mod e restaure suas cópias.

## Referência e cobertura

Pokémon Sun (USA), CTR-P-BNDA, Title ID 0004000000164800. Base do cartucho, sem verificacao de atualizacoes instaladas. SHA-256 da ROM de referência conforme a extracao original.

    3bf16643f7d8a285b19fbbbdf1a39f954efff094d0b18eea2202f6db7dde03ce

O conjunto English traz 33.689 registros gerais em 122 bancos e 10.353 de história em 776 bancos. Todos têm destino. {p['counts'].get('reviewed',0)} passaram por revisao, {p['counts'].get('translated',0)} foram traduzidos e aguardam revisao adicional, {p['counts']['preserved']} foram mantidos por motivo registrado, incluindo lacunas, comandos, nomes e vocalizacoes. O estado de cada entrada fica no JSON. O filtro de acentos segue o repertório do original inglês e remove til em letras e cedilha. Nomes de Pokémon preservados.

## Testes e limites

Os dois GARC foram reconstruídos e decodificados. A comparacao dos 44.042 registros verificou texto, índices, ordem, comandos, parametros, alternativas e campos reservados. As assinaturas dos binários constam em build_report.json. A integridade de cada ZIP foi verificada.

Sem teste de execucao no Azahar. Ficam sem confirmacao a inicializacao, a escolha de idioma, as fontes, a largura das caixas, menus, diálogos, batalhas, itens, golpes, Pokédex, variáveis em uso e transicoes. Imagens e fontes nao foram alteradas. Textos embutidos em gráficos podem continuar em inglês. A ROM e o executável ficam intactos.
"""
 how=""" 
## Projeto de textos

Pokemon_Sun_PTBR.md agrupa original e destino por ID. Extraia o ZIP inteiro para editar os JSONs em pokemon_sun_ptbr/translations. Preserve os dois diretórios irmaos. O campo source é imutável. Altere target, registre o motivo da mudanca e devolva a entrada ao estado translated enquanto aguarda revisao. Os glossários e o guia editorial ficam na pasta do projeto.

Para regenerar os arquivos, abra a pasta pokemon_sun_ptbr e use Python 3.11 ou superior. Nenhuma ferramenta é necessária para instalar o mod.

    python tools/build_mod.py --mode dev
    python tools/pack_ptbr.py

Para a edicao final, depois da revisao de todas as entradas, substitua o primeiro comando por python tools/build_mod.py --mode release. O pacote de teste identifica as pendências de revisao. O modo release rejeita entradas pendentes, bloqueadas e sem revisao.
"""
 (ROOT/'RELATORIO_PTBR.md').write_text(status+how,encoding='utf-8')
 base='Pokemon_Sun_PTBR_'
 def putzip(name,fill):
  dst=ROOT.parent/(base+name+'.zip')
  temp=dst.with_suffix('.zip.tmp')
  with zipfile.ZipFile(temp,'w',zipfile.ZIP_DEFLATED,compresslevel=6) as z:fill(z)
  with zipfile.ZipFile(temp) as z:
   assert z.testzip() is None and len(set(z.namelist()))==len(z.namelist())
   if name.startswith('Mod'):
    assert sorted(x for x in z.namelist() if x.startswith('romfs/'))==['romfs/a/0/3/2','romfs/a/0/4/2']
    for a in rep['outputs']:assert digest(z.read(a['relative']))==a['sha256']
   else:
    assert sum('/translations/' in x for x in z.namelist())==898
    assert z.read('Pokemon_Sun_PTBR.md').count(b'\n### ')==44042
  temp.replace(dst)
  print(dst.name,dst.stat().st_size)
 def mod(z):
  for a in rep['outputs']:z.write(out/a['relative'],a['relative'])
  z.writestr('LEIA-ME.txt',status)
  z.write(out/'build_report.json','build_report.json')
 def project(z):
  z.writestr('Pokemon_Sun_PTBR.md','\n'.join(md))
  z.writestr('LEIA-ME.md',status+how)
  z.write(out/'build_report.json','build_report.json')
  def add(f):z.write(f,f.relative_to(ROOT.parent).as_posix())
  for s in snap:add(ROOT/s['path'])
  for f in ROOT.glob('glossary*.json'):add(f)
  for f in ['GUIA_EDITORIAL.md','progress.json','tools/text_codec.py','tools/workbench.py','tools/text_policy.py','tools/pokemon_name_policy.py','tools/build_mod.py','tools/pack_ptbr.py','tools/review_rows.py']:add(ROOT/f)
  for f in ['tools/decode_text.py','romfs/a/0/3/2','romfs/a/0/4/2','decoded/game_text.json','decoded/story_text.json']:add(SOURCE/f)
 putzip('Textos',project)
 putzip('Mod' if p['complete'] else 'Mod_Teste',mod)
if __name__=='__main__':pack()
