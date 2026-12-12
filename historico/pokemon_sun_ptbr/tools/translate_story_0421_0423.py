from story_batch import put
from text_codec import make_branch
from workbench import read,bank_path
put(421,{
0:'Bull! Baw!',
1:r'Se nao for urgente, pode voltar depois?\nDesculpe, mas estou no meu intervalo.',
2:'Bull! Baw!',
3:r'O que foi, parceiro?\nEstá farejando um caso?',
4:r'Qual é o problema?\nHouve um roubo? Um sequestro?\c\nDeixe com a melhor dupla de combate ao crime\nda Delegacia de Konikoni!',
5:'Bull?',
6:r'Sei que meu parceiro pode ter uma cara\nmeio assustadora, mas ele é um amor.\c\nNinguém faz uma crianca perdida sorrir\ntao depressa quanto ele!',
7:r'Deixe tudo com a gente, a dupla número um\nda cidade em resolver problemas!\c\nHum? Quer saber por que somos os melhores?',
8:r'Porque somos a única dupla da cidade!\nHahahahaha!',
9:r'Dá para perceber só de olhar para nós, hein!\nHahahahaha!',
10:r'Tome, leve isto e lembre-se\nda dupla número um de Konikoni!',
11:r'Nossa dupla nao tem nada para fazer,\nmas, para mim, assim está ótimo!',
},preserved=(0,2,5))
put(422,{
0:r'Olá, jovem.\c\nTem interesse em dominar a arte das Frutas?',
1:r'Você parece ter talento.\c\nMuito bem. Primeiro, consiga uma Fruta Persim!',
2:r'Oho? Está com vergonha?\c\nSe quiser dominar a arte das Frutas,\nnao tenha vergonha. É só falar comigo.',
5:r'Deixe eu ver.\nConseguiu uma Fruta Persim?',
6:r'Uau! Você tem uma Fruta Persim!\c\nNao sei se pegou numa árvore\nou se seu Pokémon estava segurando, mas é\r\num ótimo comeco para dominar a arte das Frutas!\c\nVou dar isto como recompensa.',
7:r'A Fruta Persim cura a confusao!\nA Fruta Pecha cura o envenenamento!\c\nE a Fruta Sitrus restaura mais PS\nque a Fruta Oran!',
8:r'Alola é ótima!\c\nVocê consegue muitas Frutas\nsem precisar plantar nos campos!\c\nMas alguns Pokémon também se reúnem\nperto das árvores para pegar Frutas!',
9:r'Mufufu! Se conseguir uma Fruta Persim,\nmostre para mim, por favor.',
})
texts={
1:r'Ei! Escute, escute, escute.\nVocê precisa ouvir isto!',
2:'Certo',3:'Certo...?',
4:r'Ah, obrigado! ♪\nMeu nome é Gester!\c\nSei que você nao me conhece, mas sabe\ncomo cada um tem sua pose favorita\r\npara lancar Pokébolas nas batalhas?\c\nEsses movimentos formam seu estilo de batalha.\c\nE eu sou o coreógrafo que criou\ntodos esses estilos, tempos atrás.\c\nMas nao tenho ninguém para herdar\nmeu conhecimento. É aí que você entra.',
5:'Quero que você herde minha arte dos estilos de batalha!',
6:r'Olhe, sou mais velho e estou pedindo\num favor! Você nao pode dizer nao!',
7:'Certo',8:'Nao',
9:r'Isso!\nAgora tenho para quem passar meu legado! ♪\c\nEntao vamos comecar agora mesmo\ncom uma aula para meu talento favorito!',
10:r'É só me imitar!\nAgora, faca igual a mim!',
11:r'Um! Dois! Três!\nFaca! A! Pose!',
12:'Você aprendeu o estilo elegante!',
13:r'Agora pode usar o estilo elegante em batalha!\c\nÉ só falar comigo quando quiser\nmudar seu estilo de batalha.\c\nMas, por hoje, é SÓ isso!\c\nAdoraria dar mais aulas de estilo,\nmas primeiro você precisa de MAIS experiência!\c\nQuando tiver MAIS experiência,\nvolte para me ver!',
14:r'Olá, futuro da minha arte!\nO que houve? Precisa de mim?',
15:'Quero mudar meu estilo de batalha',
16:'Quero aprender novos estilos de batalha',
17:'Por enquanto, nada',
18:r'Nada? Nao precisa de mim?!\nAssim você parte meu coracao!',
19:r'Mas que disposicao!\nÉ por isso que você vai herdar minha arte!',
20:r'Entao vou dar uma dica para colocar você\nno caminho de estilos ainda mais incríveis!',
21:r'Sobre qual estilo de batalha gostaria\nde saber mais, humm?',
30:'Por enquanto, nada',
31:r'O estilo feminino?\nHumm...\c\nBem, se quiser aprender esses movimentos,\ndeveria passar mais tempo perto\r\nde '+make_branch('GENDBR',0xFF,'garotas fofas','outras garotas fofas')+', nao acha?',
32:r'O estilo reverente?\nDeixe eu pensar...\c\nBem, se quiser aprender esses movimentos,\ndeveria passar mais tempo perto\r\nde alguém sonhador. Uma pessoa romântica, sabe?',
33:r'O estilo convencido?\nDeixe eu pensar...\c\nBem, se quiser aprender esses movimentos,\ndeveria andar com o tipo de sujeito\r\nque sempre tenta bancar o descolado, né?',
34:r'O estilo canhoto?\nDeixe eu pensar...\c\nBem, se quiser aprender esses movimentos,\ndeveria passar mais tempo com alguém\r\nque realmente SEJA canhoto, certo?',
35:r'O estilo apaixonado?\nDeixe eu pensar...\c\nBem, se quiser aprender esses movimentos,\neu diria que precisa de experiência para vencer\r\n50 batalhas SEGUIDAS na Árvore de Batalha, certo?',
36:r'O estilo ídolo?\nDeixe eu pensar...\c\nBem, se quiser aprender esses movimentos,\neu diria que precisa ter habilidade para ficar\r\nacima de todos na Batalha Real!',
37:r'Ah, você!\nSabe que já tivemos essa aula!',
38:r'Minha. Nossa. Senhora.\c\nOlhe só quem vai herdar minha arte!\nVocê já viveu muitas experiências!\c\nDepois de tudo isso, já deve poder\nreceber outra aula de estilo de batalha.',
39:r'É só me imitar!\nAgora, faca igual a mim!',
40:r'Um! Dois! Três!\nFaca! A! Pose!',
53:r'Nao. Acredito.\nOlhe só para você!\c\nVocê conseguiu, meu grande talento!\c\nAprendeu todos os estilos de batalha!\c\nOu seja, concluiu o curso!\nNao tenho mais nada para ensinar!\c\nFico um pouco triste e vou sentir saudade,\nmas tenho TANTO orgulho de você!\c\nAgora vá pelo mundo e ARRASЕ\ncom esses estilos por mim!',
54:r'É exatamente para isso que estou aqui!\nEntao qual estilo de batalha você quer?',
63:r'Entao vou mudar para esse!\nImagine que estamos num palco reluzente!',
64:'Isso! Isso! Isso! Isso! Isso! Isso!',
65:'Pronto! Seu estilo de batalha foi definido!',
66:r'Agora vá partir coracoes\ncom seu novo estilo de arrasar!',
}
bank=read(bank_path('story_text',423))
styles=[('Normal','normal'),('Elegant','elegante'),('Girlish','feminino'),('Reverent','reverente'),('Smug','convencido'),('Left-handed','canhoto'),('Passionate','apaixonado'),('Idol','ídolo')]
for j,(en,pt) in enumerate(styles):
    assert bank['records'][22+j]['source']==en+' style'
    texts[22+j]='Estilo '+pt
    assert bank['records'][55+j]['source']==en+' style? OK!'
    texts[55+j]='Estilo '+pt+'? Certo!'
    if j<2: continue
    assert bank['records'][39+j]['source']=='You learned the '+en.lower()+' style!'
    texts[39+j]='Você aprendeu o estilo '+pt+'!'
    assert bank['records'][45+j]['source']==r'Now you can use the '+en.lower()+r' style in battle!\c\nJust come talk to me if you want to change your\nbattle style anytime.'
    texts[45+j]='Agora pode usar o estilo '+pt+r' em batalha!\c\nÉ só falar comigo quando quiser\nmudar seu estilo de batalha.'
texts[53]=texts[53].replace('ARRASЕ','ARRASE')
put(423,texts)
