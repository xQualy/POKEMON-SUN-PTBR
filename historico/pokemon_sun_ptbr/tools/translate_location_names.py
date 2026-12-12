"""Individually selected map labels; exact full-string reuse within bank67."""
from workbench import ROOT,read,write,bank_path,apply
from text_policy import normalize_text
from text_codec import parse_string,control_signature

PAIRS='''Mystery Zone|Zona Misteriosa
Faraway Place|Lugar Distante
Hau’oli Outskirts|Arredores de Hau’oli
Kala’e Bay|Baía de Kala’e
Melemele Sea|Mar de Melemele
Hau’oli City|Cidade de Hau’oli
Beachfront|Orla
Shopping District|Distrito Comercial
Marina|Marina
Iki Town|Vila Iki
Mahalo Trail|Trilha Mahalo
Plank Bridge|Ponte de Madeira
Ruins of Conflict|Ruínas do Conflito
Ten Carat Hill|Monte Ten Carat
Farthest Hollow|Recanto Distante
Hau’oli Cemetery|Cemitério de Hau’oli
Melemele Meadow|Prado de Melemele
Seaward Cave|Caverna Seaward
Berry Fields|Campos de Frutas
Verdant Cavern|Caverna Verdant
Trial Site|Local da Prova
Totem’s Den|Covil do Totem
Hano Grand Resort|Grande Resort Hano
Hano Beach|Praia de Hano
Akala Meadow|Prado de Akala
Paniola Town|Vila Paniola
Heahea City|Cidade de Heahea
Konikoni City|Cidade de Konikoni
Royal Avenue|Avenida Royal
Memorial Hill|Colina Memorial
Paniola Ranch|Rancho Paniola
Wela Volcano Park|Parque do Vulcao Wela
Brooklet Hill|Colina Brooklet
Lush Jungle|Selva Lush
Ruins of Life|Ruínas da Vida
Akala Outskirts|Arredores de Akala
Diglett’s Tunnel|Túnel de Diglett
Battle Royal Dome|Domo da Batalha Real
Secluded Shore|Praia Isolada
Tapu Village|Vila Tapu
Haina Desert|Deserto de Haina
Ula’ula Meadow|Prado de Ula’ula
Po Town|Cidade de Po
Malie City|Cidade de Malie
Malie Garden|Jardim de Malie
Mount Hokulani|Monte Hokulani
Blush Mountain|Monte Blush
Ruins of Abundance|Ruínas da Abundancia
Lake of the Sunne|Lago do Sol
Lake of the Moone|Lago da Lua
Mount Lanakila|Monte Lanakila
Shady House|Casa Sombria
Thrifty Megamart|Megamercado Thrifty
Abandoned Site|Local Abandonado
Hokulani Observatory|Observatório de Hokulani
Pokémon League|Liga Pokémon
Poni Meadow|Prado de Poni
Poni Wilds|Campos de Poni
Ancient Poni Path|Caminho Antigo de Poni
Poni Breaker Coast|Costa das Ondas de Poni
Poni Grove|Bosque de Poni
Poni Plains|Planícies de Poni
Poni Coast|Costa de Poni
Poni Gauntlet|Desafio de Poni
Seafolk Village|Vila do Povo do Mar
Vast Poni Canyon|Grande Canion de Poni
Altar of the Sunne|Altar do Sol
Altar of the Moone|Altar da Lua
Ruins of Hope|Ruínas da Esperanca
Resolution Cave|Caverna da Determinacao
Exeggutor Island|Ilha de Exeggutor
Battle Tree|Árvore de Batalha
Aether Paradise|Paraíso Aether
Ultra Space|Ultraespaco
Outer Cape|Cabo Exterior'''
names=dict(line.split('|') for line in PAIRS.splitlines())
names.update({f'Route {i}':f'Rota {i}' for i in range(1,18)})

if __name__=='__main__':
    b=read(bank_path('game_text',67))
    updates=[]
    for r in b['records']:
        if r['status']!='pending':continue
        if r['source']=='——————':
            updates.append({'id':r['id'],'source':r['source'],'target':r['source'],
                'status':'preserved','reason':'Marcador composto somente por travessões; ausência de nome de local.'})
            continue
        target=normalize_text(names[r['source']])
        assert control_signature(parse_string(r['source']))==control_signature(parse_string(target))
        updates.append({'id':r['id'],'source':r['source'],'target':target,
            'status':'translated','reason':'Nome geográfico localizado individualmente; rótulos idênticos do mesmo mapa reutilizados por igualdade integral. Revisão posterior e largura pendentes.'})
    apply('game_text',67,updates)
    write(ROOT/'glossary_locations.json',{'schema_version':1,'entries':[
        {'en':en,'pt':pt,'rendered_pt':normalize_text(pt),'category':'location','origin':'editorial',
         'note':'Escolha editorial do projeto, alinhada ao mapa e aos diálogos; não apresentada como oficial.'}
        for en,pt in names.items()]})
    print(len(updates),'map labels processed')
