from pathlib import Path
import zipfile,hashlib,json
out=Path('release_build')
report=json.loads((out/'build_report.json').read_text('utf8'))
assert report['release_ready'] and report['all_output_records_verified']
guide="""Pokémon Sun (USA) — Português do Brasil com acentos e cedilha
Título 0004000000164800 | LayeredFS | Idioma do jogo: English

Instalação no Azahar
1. Feche o jogo. Na lista do emulador, clique com o botão direito em Pokémon Sun e abra a pasta de mods do jogo.
2. Se já usa a outra tradução, guarde a pasta romfs dela em um local separado. As duas edições usam os mesmos arquivos.
3. Extraia a pasta romfs deste ZIP diretamente na pasta de mods do jogo. Confira se os caminhos terminam em romfs/a/0/3/2 e romfs/a/0/4/2.
4. Inicie o jogo no idioma inglês (English).

Para voltar à edição anterior, retire a romfs desta edição e recoloque a cópia anterior.
Se você usa outros mods, preserve os demais arquivos. Apenas os dois caminhos listados acima pertencem a esta tradução.

Esta edição usa a fonte do jogo. A leitura dos textos recompilados foi verificada, mas a exibição dos caracteres e o encaixe nas caixas de diálogo não foram testados no emulador.
"""
(out/'LEIA-ME.txt').write_text(guide,'utf-8-sig')
target=Path.cwd().parents[1]/'Pokemon_Sun_PTBR_Mod_Acentuado.zip'
with zipfile.ZipFile(target,'w',zipfile.ZIP_DEFLATED,compresslevel=9) as z:
 for f in ['LEIA-ME.txt','build_report.json']+[i['relative'] for i in report['outputs']]:
  z.write(out/f,f)
with zipfile.ZipFile(target) as z:
 assert z.testzip() is None
 for i in report['outputs']:
  assert hashlib.sha256(z.read(i['relative'])).hexdigest()==i['sha256']
 print(target,target.stat().st_size,z.namelist())
with Path('../Pokemon_Sun_PTBR_Acentuado.md').open('w',encoding='utf8') as md:
 print('# Pokémon Sun (USA) — Português do Brasil com acentos e cedilha\n\nOs comandos de texto aparecem como no arquivo de tradução.\n',file=md)
 for p in sorted(Path('translations').rglob('*.json')):
  data=json.loads(p.read_text('utf8'))
  prefix=f"{data['category']}/{data['bank']:04d}/{data['subindex']:02d}"
  print('## '+prefix+'\n',file=md)
  for r in data['records']:
   print(f"### {prefix}/{r['id']:04d}\n\n    EN    {r['source']}\n    PT-BR {r['target']}\n",file=md)
