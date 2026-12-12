"""Name Rater, Island Scan, move reminder/deleter, and pledge tutoring."""
from story_batch import put
from text_codec import make_branch, parse_string, control_signature
from workbench import ROOT, read, write, bank_path, apply
from text_policy import normalize_text

put(362,{
0:r'Alola!\nSou o Avaliador de Nomes oficial!\c\nConsigo dizer mais ou menos a sorte\ndo seu Pokémon pelo nome.\c\nQuer que eu avalie\nos apelidos dos seus Pokémon?',
1:r'Qual apelido de Pokémon\ndevo avaliar?\c',
2:r'Hum... [VAR PKNICK(0000)], é?\c\nVocê escolheu um belo apelido.\c\nMas acho que podemos dar\num ainda melhor. O que acha?',
3:r'Entendi! Qual gostaria\nque fosse o novo apelido?\c',
4:r'Pronto! De agora em diante, este Pokémon\nserá conhecido como [VAR PKNICK(0000)]!\c\nVocê tem razao, combina mais com ele.\nMuito bem!',
5:r'Certo! Volte a me ver\nse mudar de ideia.',
6:r'Pronto! De agora em diante, este Pokémon\nserá conhecido como [VAR PKNICK(0000)]!\c\nPode parecer igual ao anterior, mas sabemos\nque este nome é muito melhor!\r\nQue sorte a sua!',
7:r'Hum... [VAR PKNICK(0000)]!\nÉ um apelido realmente impecável!\r\nNao posso dizer nada de ruim sobre ele!\c\nCuide bem de [VAR PKNICK(0000)]!',
8:r'Ora, ora...\nIsso é só um Ovo!',
9:r'Ou prefere desistir de dar um apelido\ne voltar ao nome que o Pokémon tinha\r\nquando vocês se conheceram?',
10:r'Sim, sim. [VAR PKNAME(0001)]!\c\nFaz você lembrar de quando\nconheceu o Pokémon!\c\nVolte se quiser dar\napelidos aos Pokémon.',
})
put(363,{
0:r'O rastro de Pokémon detectado\npela Busca Insular desapareceu...\c\nA Busca Insular terminou.',
1:r'A energia da Busca Insular acabou.\c\nO rastro do Pokémon detectado\npela Busca Insular se perdeu...',
2:r'Você perdeu de vista, mas ainda\nhá vestígios por perto...',
3:r'Você capturou a Ultracriatura!\nAinda há [VAR NUM1(0000)] '+make_branch('NUMBRNCH',0x0000,'criatura','criaturas')+' para capturar!',
4:r'Você concluiu a missao!\nAvise Looker!',
5:r'Você capturou a misteriosa forma de vida\nque parecia ser uma Ultracriatura...',
})
put(364,{
0:r'Hum...\nQuem sou eu mesmo?\c\n... ... ...\n... ... ...\c\nAh, sim! Sou o Apagador de Golpes!\nFaco Pokémon esquecerem seus golpes.',
1:r'Veio para eu fazer seu Pokémon\nesquecer um golpe, nao é?',
2:'Qual Pokémon seria?',
3:r'Lembre de mim quando tiver\nalgo que queira esquecer!',
4:r'O que foi?\nEsse Pokémon só conhece um golpe, sabia?',
5:r'O que é isso?\nOvos nao conhecem golpes antes de eclodir.',
6:r'Hum...\nE qual golpe ele deve esquecer?',
7:r'Foi um sucesso!\c\nSeu Pokémon esqueceu até\nque um dia soube usar [VAR MOVE(0000)]!',
8:r'Todos me chamam de Madame Memória.\c\nConheco todos os golpes que um Pokémon\naprende conforme cresce.\c\nTambém posso ajudar seu Pokémon a lembrar\ndos golpes que esqueceu no passado.\c\nAjudo seus Pokémon a recuperar golpes\nem troca de Escamas Coracao, se tiver alguma.',
9:r'Quer fazer seu Pokémon lembrar\nde um golpe esquecido há muito tempo?',
10:r'Se quiser que um Pokémon lembre\nde um golpe, traga uma [VAR ITEM2(0000)]!',
11:'Qual Pokémon é?',12:'Isso é um Ovo.',
13:r'Este Pokémon ainda nao tem\ngolpes para recuperar.',
14:'Qual golpe quer que ele lembre?',
15:'Você deu uma [VAR ITEM2(0000)] como agradecimento.',
16:r'Agora ele lembrou do golpe!\nVolte se precisar de mais alguma coisa!',
17:r'Quer que eu ensine Investida Trovao\nao seu Pikachu?',
18:r'Se trouxer Pikachu, vou ensinar\nInvestida Trovao a ele.',
19:r'Pikanium Z transforma a Investida Trovao\nde Pikachu em seu Movimento Z!',
20:r'A qual Pikachu você quer\nque eu ensine o golpe?',
21:r'Esse Pokémon nao pode aprender Investida Trovao.\nSó Pikachu pode aprender esse golpe.',
22:r'Um Ovo que usa Investida Trovao... Adoraria ver,\nmas nao posso ensinar o golpe a um Ovo.',
23:r'Muito bem. Uau! Esse Pikachu\njá aprendeu Investida Trovao!',
24:r'Quer que eu ensine Investida Trovao\na esse seu [VAR PKNAME(0000)]?',
25:'Pikachu ficará feliz com seu Poder Z!',
26:r'Escolha um golpe para substituir\npor [VAR MOVE(0000)].',
27:r'[VAR PKNICK(0000)] aprendeu\n[VAR MOVE(0001)]![VAR BE05(0004)][VAR BE05(0001)]',
28:r'1, [WAIT 20]2, e[WAIT 20]... [WAIT 20]... [WAIT 20]... Pronto![VAR BE05(0003)][VAR BE05(0000)]\c\n[VAR PKNICK(0000)] esqueceu como\nusar [VAR MOVE(0001)].\c\nE...\c\n[VAR PKNICK(0000)] aprendeu\n[VAR MOVE(0002)]![VAR BE05(0004)][VAR BE05(0001)]',
29:r'[VAR PKNICK(0000)] nao aprendeu\n[VAR MOVE(0001)].',
})
put(365,{
0:r'Você tem algum Pokémon\nrecebido de um kahuna?\c\nNao importa se ele evoluiu\npara outro Pokémon desde entao.\c\nSe for um Pokémon de Fogo, Água ou Planta\nrecebido de um kahuna, e tiver muita amizade\r\ncom você, ensinarei um golpe especial:\r\num golpe que se combina com outros na batalha.',
1:r'Um golpe especial...\c\nQuer que eu ensine ao seu Pokémon\num golpe para combinacoes de batalha?',
2:r'Nao tenho golpes para ensinar\na nenhum dos Pokémon que estao com você...',
3:r'Entendo...\nBem, até a próxima.',
4:'Entao, qual Pokémon será?',
5:'Esse Pokémon nao pode aprender um golpe comigo.',
6:r'Quer que eu ensine meu golpe a um Ovo?!\nIsso nao faz sentido.',
7:r'Esse Pokémon... Ainda nao parece\nse sentir muito à vontade com você.',
8:'Esse Pokémon já conhece um dos meus golpes.',
9:r'Quer que eu ensine [VAR PKNAME(0000)]\na usar [VAR MOVE(0001)]?',
10:r'Meus Pokémon favoritos sao os que você\npode receber de professores e de um kahuna.\c\nEnsino golpes especiais que se combinam\nem batalha a eles e a suas evolucoes.\r\nÉ isso que eu faco!',
11:r'Escolha um golpe para substituir\npor [VAR MOVE(0000)].',
12:r'[VAR PKNICK(0000)] aprendeu\n[VAR MOVE(0001)]![VAR BE05(0004)][VAR BE05(0001)]',
13:r'1, [WAIT 20]2, e[WAIT 20]... [WAIT 20]... [WAIT 20]... Pronto![VAR BE05(0003)][VAR BE05(0000)]\c\n[VAR PKNICK(0000)] esqueceu como\nusar [VAR MOVE(0001)].\c\nE...\c\n[VAR PKNICK(0000)] aprendeu\n[VAR MOVE(0002)]![VAR BE05(0004)][VAR BE05(0001)]',
14:r'[VAR PKNICK(0000)] nao aprendeu\n[VAR MOVE(0001)].',
})

# Correct agreement in the preceding party scene, preserving both branch selectors.
row=read(bank_path('story_text',352))['records'][15]
target='Vamos, mostre '+make_branch('NUMBRNCH',0x00FD,'aquele parceiro','aqueles parceiros')+' que '+make_branch('NUMBRNCH',0x00FD,'esteve presente','estiveram presentes')+r'\nem tantas descobertas,\r\nexperiências novas e aventuras\r\nno seu desafio das ilhas![VAR 0114(0005)]'
assert control_signature(parse_string(row['source']))==control_signature(parse_string(target))
apply('story_text',352,[{'id':15,'source':row['source'],'target':target}])

data=read(ROOT/'glossary.json')
for en,pt,category in [('Island Scan','Busca Insular','feature'),('Name Rater','Avaliador de Nomes','npc_service'),
    ('Move Deleter','Apagador de Golpes','npc_service'),('Madam Memorial','Madame Memória','npc_service')]:
    existing=[e for e in data['entries'] if e['en']==en and e['category']==category]
    if existing: assert all(normalize_text(e['pt'])==normalize_text(pt) for e in existing)
    else: data['entries'].append({'en':en,'pt':pt,'category':category,'origin':'editorial',
        'note':'Termo de servico usado nos bancos Story 362-365; manter nos menus relacionados.'})
write(ROOT/'glossary.json',data)
