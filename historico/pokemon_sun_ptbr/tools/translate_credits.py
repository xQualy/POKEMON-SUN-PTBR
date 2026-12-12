"""Credit roles translated after reading all660 rows; actual attributions kept."""
from workbench import ROOT,read,write,bank_path,apply

TEXTS={
0:'DIRECAO',2:'DIRECAO DE PROGRAMACAO',4:'DIRECAO GRÁFICA',6:'DIRECAO DE PLANEJAMENTO',
7:'CRIACAO DE FILMES DIGITAIS',8:'CRIACAO DE EFEITOS',9:'DIRECAO DE SECAO',11:'DESIGN GRÁFICO DA INTERFACE',
13:'DESIGN DO SISTEMA DE BATALHA',15:'DESIGN DO SISTEMA DE JOGO EM REDE',17:'SOM',19:'ROTEIRO',
21:'CONCEITOS DOS POKÉMON E TEXTOS DA POKÉDEX',25:'PROGRAMACAO DO CONTEÚDO DOS CENÁRIOS',26:'LIDERANCA:',
32:'PROGRAMACAO DE EVENTOS',37:'PROGRAMACAO DO AMBIENTE DOS CENÁRIOS',40:'PROGRAMACAO DA RENDERIZACAO DOS POKÉMON',
44:'PROGRAMACAO DO SISTEMA DIGITAL',45:'PROGRAMACAO DE FERRAMENTAS',52:'PROGRAMACAO DO SISTEMA DE INTERFACE',
58:'PROGRAMACAO DO SISTEMA DE BATALHA',63:'PROGRAMACAO DE REDE',68:'DESIGN DOS POKÉMON',
87:'COORDENACAO DO DESIGN DOS POKÉMON',88:'DESIGN GRÁFICO DOS TREINADORES',95:'APOIO À ILUSTRACAO',
97:'GRÁFICOS DOS MAPAS 3D',118:'MODELAGEM DE PERSONAGENS',144:'ANIMACAO DE PERSONAGENS',
155:'INSPECAO DOS MODELOS DE POKÉMON',180:'ILUSTRACAO CONCEITUAL / DESIGN DE ITENS',
183:'PLANEJAMENTO DE EVENTOS / DIRECAO DE VÍDEO',190:'CRIACAO DE STORYBOARDS',192:'DESIGN DOS MAPAS DO JOGO',
198:'DESIGN DO SISTEMA DOS CENÁRIOS',202:'CRIACAO DOS DIÁLOGOS DO JOGO',204:'APOIO À LOCALIZACAO DOS TEXTOS',
205:'CONCEITOS DOS PERSONAGENS TREINADORES',206:'PLANEJAMENTO DAS BATALHAS',210:'DESIGN DO SISTEMA DE INTERFACE DO JOGO',
212:'PLANEJAMENTO DOS RECURSOS DE COMUNICACAO',215:'PLANEJAMENTO CONCEITUAL',216:'BALANCEAMENTO DO DESIGN DO JOGO',
220:'MÚSICA',225:'CRIACAO DAS VOZES DOS POKÉMON',228:'EFEITOS SONOROS',229:'COORDENACAO DE GRAVACAO',
231:'ENGENHARIA DE GRAVACAO',234:'GRAVACAO VOCAL',240:'GRAVACAO INSTRUMENTAL',243:'AGRADECIMENTOS ESPECIAIS - SOM',
246:'MODELAGEM 3D DOS POKÉMON',247:'DIRECAO DE ARTE',249:'GERÊNCIA DE PRODUTO',257:'MODELAGEM DOS POKÉMON',
275:'ANIMACAO DOS POKÉMON',291:'VOZ DE PIKACHU',293:'LOCALIZACAO PARA O INGLÊS',299:'TRADUCAO PARA O INGLÊS',
305:'EDICAO EM INGLÊS',310:'LOCALIZACAO EUROPEIA',321:'TRADUCAO PARA O FRANCÊS',327:'EDICAO EM FRANCÊS',
331:'TRADUCAO PARA O ALEMAO',338:'EDICAO EM ALEMAO',342:'TRADUCAO PARA O ITALIANO',349:'EDICAO EM ITALIANO',
353:'TRADUCAO PARA O ESPANHOL',360:'EDICAO EM ESPANHOL',364:'TRADUCAO E EDICAO EM COREANO',
372:'LOCALIZACAO PARA O CHINÊS',380:'TRADUCAO E EDICAO EM CHINÊS',384:'ARTE EM CHINÊS',
387:'DESIGN GRÁFICO EM INGLÊS E PARA A EUROPA',392:'APOIO À LOCALIZACAO EM INGLÊS E EUROPEIA',
397:'APOIO À LOCALIZACAO - NOA',402:'APOIO À LOCALIZACAO - NOE',405:'APOIO À LOCALIZACAO - NOK',
412:'AGRADECIMENTOS ESPECIAIS - LOCALIZACAO',421:'SUPORTE TÉCNICO',425:'DESENVOLVIMENTO DO SERVIDOR',
456:'GESTAO DA DEPURACAO',465:'DEPURACAO',468:'TESTES DE PRODUTO - NOA',482:'Técnicos de Testes de Produto da NOA',
483:'COORDENACAO DE QUALIDADE - NOE',487:'GARANTIA DE QUALIDADE - NOE',511:'TESTES E GARANTIA DE QUALIDADE - NOK',
514:'Setor de Controle de Qualidade da NOK',515:'TESTES DE PRODUTO EM CHINÊS',524:'ARTE',528:'APOIO À ARTE',
531:'AGRADECIMENTOS ESPECIAIS',595:'PLANEJAMENTO DA PULSEIRA Z E DO SCANNER QR',606:'CONCEITO',
607:'EDICAO DO MANUAL',615:'COORDENACAO DE INFORMACOES',620:'COORDENACAO',627:'PRODUZIDO POR',
630:'PRODUCAO GERAL',632:'PRODUCAO EXECUTIVA',636:'DESENVOLVIDO POR',
644:'Nintendo, The Pokémon Company e',645:'GAME FREAK inc. sao as autoras deste',
646:'software para fins de direitos autorais.',647:'Todos os direitos reservados.',
648:'Nintendo, The Pokémon Company e',649:'GAME FREAK inc. sao as autoras deste',
650:'software para fins de direitos autorais.',651:'Todos os direitos reservados.',652:'FIM',
653:'O sorriso de todos brilha tanto.',654:'Esses sorrisos nos levaram a tantas outras pessoas.',
655:'E esses encontros nos levarao a um futuro brilhante.',656:'Fico tao feliz por ter conhecido todos.',
657:'Fico tao feliz por ter conhecido você.',658:'DIRECAO DE GRAVACAO DE VOZ',659:'COORDENACAO DE GRAVACAO DE VOZ',
}

if __name__=='__main__':
    bank=read(bank_path('game_text',91))
    assert len(bank['records'])==660
    updates=[]
    preserved=[]
    for row in bank['records']:
        if row['status']!='pending':continue
        i=row['id']
        if i in TEXTS:
            updates.append({'id':i,'source':row['source'],'target':TEXTS[i],
                'status':'translated','reason':'Cargo, área, aviso ou fala dos créditos traduzido após leitura das entradas adjacentes. Atribuições do jogo original mantidas; revisão posterior pendente.'})
        else:
            reason=('Marcador de desenvolvimento <未決定> entre nomes, literalmente “não decidido”, preservado como registro não preenchido.' if i in (391,583) else
                    'Nome próprio de pessoa, pseudônimo, empresa, serviço, título do jogo ou linha de copyright com data; identidade original preservada após leitura individual dos créditos.')
            updates.append({'id':i,'source':row['source'],'target':row['source'],'status':'preserved','reason':reason})
            preserved.append(i)
    apply('game_text',91,updates)
    write(ROOT/'reports/credits_draft.json',{'processed':len(updates),'translated_ids':sorted(TEXTS),'preserved_ids':preserved,
        'attributions_changed':False,'visual_fit_approved':False})
    print(len(updates),'credits processed,',len(TEXTS),'localized labels')
