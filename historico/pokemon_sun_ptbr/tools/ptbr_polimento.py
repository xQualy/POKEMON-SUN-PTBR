from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from pathlib import Path
import re
from text_codec import control_signature,parse_string,inspect_branches
from text_policy import normalize_text
fix={
'g20.4':'dá pra usar o Poder Z! Olha só!',
'g27.21':('Você so podera','Você só poderá'),
'g34.1':'Calma aí. Só um segundinho...',
'g34.2':('Você esta','Você está'),
'g48.6':'Já comprado','g48.22':('você ja'.capitalize(),'Você já'),
'g84.19':('local de teste','local de prova'),
'g84.21':('do teste','da prova'),
'g84.49':('esse teste','essa prova'),
'g84.57':('Próximo teste','Próxima prova'),
'g84.71':('O próximo teste','A próxima prova'),
'g84.72':('Terceiro teste','Terceira prova'),
'g84.85':r'Conhece o Grande Resort Hano, né? Zzz!\nÉ só o hotel mais famoso de Alola!',
'g84.97':('Esse teste','Essa prova'),
'g84.99':('no teste','na prova'),
'g84.104':('O teste','A prova'),
'g84.105':('local de teste','local de prova'),
'g84.106':('o teste','a prova'),
'g84.107':('um teste vencido','uma prova vencida'),
'g84.145':('pro grande teste','pra grande prova'),
'g84.150':('um teste no','uma prova no'),
'g84.151':r'Que prova é essa no Grande Canion de Poni?\nNao lembra um pouco a de Ilima, zzz?',
'g84.152':('um teste vencido','uma prova vencida'),
'g98.0':r'Enfim chegou a hora de o meu talento\nflorescer!',
'g98.3':r'Confie no meu talento!\nVeja que beleza quando eu floresco!',
'g98.24':'Até mais! Nao esquente a cabeca!',
'g98.156':r'Nao vou pegar leve só porque você\nmal saiu das fraldas!',
'g98.167':r'Ser meio mau tem suas vantagens.\nVocê fala na lata e ainda faz sucesso.',
'g98.199':r'Três eliminados, hora de trocar de lado...\nBom defensor palita os dentes até em jejum.',
'g98.347':'Quem perde nao tem direito a dar palpite...',
'g98.449':r'Foi culpa minha. Imaginei como seria se\nvocê fosse a garota de quem eu gosto...',
'g98.925':'...Empate.',
'g98.955':r'Mostre a verdadeira forca do primeiro\nCampeao de Alola!',
'g104.39':r'Preciso pegar mais Pokémon!\nAdoro Pokémon com joelhos estilosos.',
'g104.51':r'As Frutas ficam ao pé das árvores.\nAfinal, é pra isso que serve um pé de Fruta!',
'g104.100':('Guia do Teste','Guia de Prova'),
'g104.106':r'Quem pesca com anzol é um pescador.\nNo meu caso, sou um Pescador!',
'g104.141':r'Sou Criador!\nCuido dos Pokémon e da reproducao deles!',
'g104.372':('os testes','as provas'),
'g104.373':('os testes','as provas'),
'g104.399':r'Mesmo se esqueci a bermuda, prepare-se!\nEu e meus Pokémon estamos no pique!',
'g104.556':('testes e grandes testes','provas e grandes provas'),
'g104.557':r'Será que as suas provas foram mais intensas\nque as minhas?',
'g104.620':('os testes','as provas'),
'g104.916':('qualquer teste','qualquer prova'),
'g104.863':r'Com golpes bem variados, os Pokémon\npodem enganar o Treinador rival!',
'g104.932':r'Quando todos dao mesmo o máximo de si,\nserá que ainda existe vitória ou derrota?',
'g119.749':r'A lama nos cascos de Mudbray melhora a\naderência ao solo e dá mais potência\nàs passadas durante a corrida.',
'g120.810':r'Entra em atividade ao anoitecer. Corre\npela cidade em busca de comida boa para\nRaticate, o chefe de seu ninho.',
's544.10':(' ate ',' até '),'s544.14':(' ate ',' até ')
}
for i in [24,26,28,30]:fix['g102.'+str(i)]=[('Testes','Provas'),('concluídos','concluídas')]
for i in [39,42,125,126]:fix['g106.'+str(i)]=('Guia de Teste','Guia de Prova')
for key,t in [
('5.51 5.52 5.53 562.0 562.2',('o teste','a prova')),
('384.37',[('os testes','as provas'),('um teste','uma prova')]),
('384.38',('neste teste','nesta prova')),
('384.42 457.94',('no meu teste','na minha prova')),
('424.39 446.19',('nos seus testes','nas suas provas')),
('427.0 446.8 585.3 617.10 677.9 748.2',('os testes','as provas')),
('429.4 617.11',('testes','provas')),
('457.84 457.95 457.96',('de Teste','de Prova')),
('457.85',('um testezinho meu','uma provinha minha')),
('457.87 457.99 457.105',('meu testezinho','minha provinha')),
('457.92',[('O testezinho','A provinha'),('de Teste','de Prova')]),
('457.93',('do meu testezinho','da minha provinha')),
('457.104',[('o testezinho','a provinha'),('de Teste','de Prova')]),
('522.1',('pelo teste','pela prova')),
('522.2 595.0',('seu teste','sua prova')),
('523.5',('do primeiro teste','da primeira prova')),
('523.6',[('no teste','na prova'),('nesse teste','nessa prova')]),
('525.4',('no grande teste','na grande prova')),
('535.24',('no seu primeiro teste','na sua primeira prova')),
('544.0',[('do teste','da prova'),('uma ultima','uma última')]),
('548.0',('do teste','da prova')),
('555.3 562.1 595.2 600.1 624.2',('no teste','na prova')),
('573.13',[('mais um dos seus testes','mais uma das suas provas'),('local de teste','local de prova')]),
('620.4 624.0 624.1',('de teste','de prova')),
('623.1',('os quatro grandes testes','as quatro grandes provas')),
('655.5',('nos sete testes','nas sete provas')),
('655.6',('todos os testes','todas as provas')),
('741.2',('O teste','A prova'))]:
 for i in key.split():fix['s'+i]=t
def edit():
 total=0
 unseen=set(fix)
 for p in sorted(Path('translations').glob('*/*.json')):
  b=read(p)
  u=[]
  for r in b['records']:
   if r['status']!='translated':continue
   k=b['category'][0]+str(b['bank'])+'.'+str(r['id'])
   old=r['target']
   t=old
   if k in fix:
    unseen.remove(k)
    op=fix[k]
    if isinstance(op,str):t=op
    else:
     for a,z in op if isinstance(op,list) else [op]:
      if a not in t and z not in t:print('check',k,a,t)
      t=t.replace(a,z)
   t=re.sub(r'(?<![A-Za-z])([vV])oce(s?)(?!\w)',r'\1ocê\2',t)
   t=t.replace('Paraiso Aether','Paraíso Aether')
   t=normalize_text(t)
   if t==old:continue
   a=parse_string(t)
   assert control_signature(a)==control_signature(parse_string(r['source'])),k
   inspect_branches(a)
   u.append(dict(id=r['id'],target=t,source=r['source']))
  if u:apply(b['category'],b['bank'],u)
  total+=len(u)
 print(total,unseen)
if __name__=='__main__':edit()
