"""Independent source/target review, story banks 9--17 (no visual-fit claim)."""
from workbench import ROOT,read,write,bank_path,apply
from text_codec import make_branch

fixes={
(12,26):r'Eu tenho Bounsweet. É o Pokémon perfeito\npara a Colina Brooklet.\c\nSe quiser, troco pelo seu Lillipup.',
(12,49):r'Uahaha! Que bobagem! Nao dá para trocar\ncom um Pokémon só na equipe!',
(17,28):r'Você também tem fossilomania?\nÉ amor por fósseis, '+make_branch('GENDBR',0x00FF,'meu caro','minha cara')+r'!\c\nEntao talvez saiba responder...\c\nNo que meu querido [VAR ITEM2(000A)] se\ntransformou quando mandei restaurá-lo?\c\nSe quiser ver com seus próprios olhos,\nque tal uma batalha Pokémon?',
}
for i in (1,2,3,4):
    r=read(bank_path('story_text',13))['records'][i]
    assert 'Poké Finder' in r['target']
    fixes[13,i]=r['target'].replace('Poké Finder','Pokévisor')
count=0
for bank in range(9,18):
    b=read(bank_path('story_text',bank))
    updates=[]
    for r in b['records']:
        if r['status']!='translated':continue
        updates.append({'id':r['id'],'source':r['source'],'target':fixes.get((bank,r['id']),r['target']),
          'status':'reviewed','reviewed_by':'root',
          'reason':'Original e tradução comparados individualmente: significado, números, condições, voz e comandos revisados. Ajustes terminológicos documentados; adequação visual pendente.'})
    apply('story_text',bank,updates)
    count+=len(updates)
write(ROOT/'reports/story_0009_0017_review.json',{'reviewed_entries':count,'banks':list(range(9,18)),
 'corrected_ids':[f'{b}/{i}' for b,i in fixes],
 'decisions':['Colina Brooklet e Pokévisor conforme glossário.','Fossilomania adapta neologismo de fã; ramificação de tratamento mantém ambos os gêneros.',
 'Neutralizada referência masculina ao jogador em12/49.'],'runtime_tested':False})
print(count,'story entries reviewed')
