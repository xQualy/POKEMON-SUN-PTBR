"""Hand-authored battle-message translations, with exact role-variant reuse.

Every template refers to an inspected source ID in immutable English bank 15.
Only actor roles and ordinary line wrapping may differ within one reuse group.
Line count is retained; wrapping remains subject to font/layout review.
"""
import re
from collections import Counter
from workbench import ROOT, SOURCE, read, write, apply, bank_path
from text_policy import normalize_text
from text_codec import parse_string,control_signature,inspect_branches
from battle_scope_view import P,canonical

BANK=15
records=read(bank_path('game_text',BANK))['records']
PREFIX='[VAR BD06(0000)]'
def canon(s):
    return canonical(s.removeprefix(PREFIX))

def reflow(text,n):
    if not n:return text
    words=re.findall(r'(?:\[[^\]]+\]|[^ ])+',text)
    # Atomic control tokens, with conservative placeholder length for balancing;
    # this is not a rendered-width or truncation assertion.
    weights=[len(re.sub(r'\[[^\]]+\]','xxxxxxxxxx',w))+1 for w in words]
    total=sum(weights);out=[];acc=0;cut=1
    for i,(word,weight) in enumerate(zip(words,weights)):
        if i and cut<=n and acc>=total*cut/(n+1):out.append(r'\n');cut+=1
        elif i:out.append(' ')
        out.append(word);acc+=weight
    assert cut==n+1,(text,n)
    return ''.join(out)

def render(template,source):
    bindings={}
    for m in P.finditer(re.sub(' +',' ',source.replace(r'\n',' '))):
        arg=int(m['arg'],16);role=m['role'] or '';token=m['token']
        suffix=(' selvagem' if 'wild' in role else ' adversário' if 'opposing' in role else ' Totem' if 'Totem' in role else '')
        noun=('o ' if suffix else '')+token+suffix
        forms={'p':noun,'d':('do ' if suffix else 'de ')+token+suffix,
               'a':('ao ' if suffix else 'a ')+token+suffix,
               'e':('no ' if suffix else 'em ')+token+suffix,
               'b':('pelo ' if suffix else 'por ')+token+suffix}
        for key,value in forms.items():
            k=f'{key}{arg}'
            assert k not in bindings or bindings[k]==value,(source,k)
            bindings[k]=value
    result=template.format_map(bindings)
    if result.startswith('o '):result='O '+result[2:]
    if source.startswith(PREFIX):result=PREFIX+result
    assert r'\r' not in source and r'\c' not in source
    result=reflow(result,source.count(r'\n'))
    return normalize_text(result)

# Targets are written individually for the complete inspected message, not by
# substituting isolated English words. The numbered placeholders are actors.
T={
0:'{p0} desmaiou!',4:'{p0} se recuperou do desmaio!',
8:'É supereficaz contra {p0}!',12:'É supereficaz contra {p0} e {p1}!',
16:'É supereficaz contra {p0}, {p1} e {p2}!',
20:'É pouco eficaz contra {p0}.',24:'É pouco eficaz contra {p0} ou {p1}.',
28:'É pouco eficaz contra {p0}, {p1} ou {p2}!',32:'Mas nao afetou {p0}!',
260:'As alteracoes nos atributos {d0} foram removidas!',
264:'Os atributos {d0} nao foram reduzidos!',
268:'O Ataque {d0} nao foi reduzido!',272:'A Defesa {d0} nao foi reduzida!',
276:'A precisao {d0} nao foi reduzida!',280:'Nao afeta {p0}...',
284:'{p0} evitou o ataque!',288:'{p0} nao foi afetado!',
292:'[VAR ITEM2(0001)] reduziu o dano sofrido {b0}!',
296:'{p0} se transformou!',300:'{p0} largou seu item [VAR ITEM2(0001)]!',
304:'{p0} se recuperou da condicao de estado!',308:'{p0} foi para o centro!',
312:'{p0} foi envenenado!',316:'{p0} foi gravemente envenenado!',
320:'{p0} foi gravemente envenenado por [VAR ITEM2(0001)]!',
324:'{p0} sofreu dano pelo veneno!',328:'{p0} se curou do envenenamento.',
332:'{p0} já está envenenado.',336:'{p0} nao pode ser envenenado!',
340:'{p0} foi queimado!',344:'{p0} foi queimado por [VAR ITEM2(0001)]!',
348:'{p0} sofreu dano pela queimadura!',352:'A queimadura {d0} foi curada.',
353:'A queimadura {d0} foi curada!',356:'{p0} já está queimado.',
360:'{p0} nao pode ser queimado!',364:'{p0} está paralisado! Talvez nao consiga se mover!',
368:'{p0} está paralisado! Nao consegue se mover!',372:'{p0} se curou da paralisia.',
376:'{p0} já está paralisado!',380:'{p0} nao pode ser paralisado!',
384:'{p0} foi congelado!',388:'{p0} está congelado!',392:'{p0} descongelou!',
396:'{p0} já está congelado!',400:'{p0} nao pode ser congelado!',
404:'{p0} derreteu o gelo com [VAR MOVE(0001)]!',408:'{p0} adormeceu!',
412:'{p0} está dormindo profundamente.',416:'{p0} acordou!',420:'{p0} já está dormindo!',
424:'{p0} permanece acordado!',428:'{p0} comecou a ter um pesadelo!',
432:'{p0} está preso num pesadelo!',436:'{p0} se apaixonou!',
440:'{p0} se apaixonou por causa de [VAR ITEM2(0001)]!',444:'{p0} está apaixonado {b1}!',
448:'{p0} nao consegue agir por estar apaixonado!',452:'{p0} deixou de estar apaixonado.',
456:'A condicao de estado {d0} voltou ao normal!',460:'{p0} ficou confuso!',
464:'{p0} está confuso!',468:'{p0} se livrou da confusao.',469:'{p0} se livrou da confusao!',
472:'{p0} já está confuso!',476:'{p0} nao fica confuso!',480:'{p0} ficou confuso de tanto cansaco!',
484:'{p0} hesitou e nao conseguiu agir!',488:'{p0} perdeu a concentracao e nao conseguiu agir!',
492:'{p0} foi identificado!',496:'{p0} sofre dano de [VAR MOVE(0001)]!',
500:'{p0} se libertou de [VAR MOVE(0001)]!',504:'{p0} sofre dano de recuo!',
508:'Copiou a Habilidade {d0}: [VAR ABILITY(0001)]!',
512:'[VAR BD00(0007,0000,0000)]Acerto crítico[VAR BD01] {e0}!',
516:'Os PS {d0} foram restaurados.',517:'{p0} teve seus PS restaurados.',
520:'{p0} teve os PP de [VAR MOVE(0001)] restaurados!',
523:'{p0} teve os PP de [VAR MOVE(0001)] restaurados!',
524:'{p0} restaurou os PP de todos os seus golpes!',
525:'{p0} selvagem teve os PP de todos os seus golpes restaurados!',
526:'{p0} teve os PP de seus golpes restaurados!',527:'{p0} teve os PP de todos os seus golpes restaurados!',
528:'{p0} sofre dano da tempestade de areia!',532:'{p0} sofre dano do granizo!',
536:'{p0} sofre dano!',540:'{p0} adquiriu [VAR ABILITY(0001)]!',
544:'{p0} flutua com seu Balao de Ar!',548:'O Balao de Ar {d0} estourou!',
552:'{p0} saiu da batalha pelo efeito do Botao de Fuga!',
556:'{p0} mostrou seu Cartao Vermelho {a1}!',
566:'{p0} sofreu dano do Capacete de Pedra!',570:'O poder dos golpes de Fogo {d0} aumentou!',
574:'{p0} sofreu dano!',578:'Anteviu o golpe {d0}: [VAR MOVE(0001)]!',
582:'{p0} estremeceu!',586:'{p0} revistou {p1} e encontrou seu item [VAR ITEM2(0002)]!',
590:'{p0} quebra os moldes!',594:'{p0} está de preguica!',598:'{p0} recebeu o ataque!',
606:'{p0} se firma no lugar!',610:'{p0} sugou o lodo líquido!',
614:'Roubou o item {d0}: [VAR ITEM2(0001)]!',618:'A Habilidade {d0} se tornou Múmia!',
622:'Refletiu o golpe {d0}: [VAR MOVE(0001)]!',626:'{p0} evita ataques de Pokémon aliados!',
630:'Envenenou {p0}!',634:'{p0} colheu [VAR ITEM2(0001)]!',638:'A ilusao {d0} se desfez!',
642:'{p0} aumentou seu Ataque ao máximo!',646:'{p0} está atormentado!',
650:'{p0} está exercendo pressao!',654:'{p0} encontrou [VAR iCOLOR2(0001)][VAR ITEM2(0001)]!',
658:'O item {d0} nao pode ser removido!',662:'{p0} nao consegue pegar no tranco!',
666:'{p0} finalmente pegou no tranco!',670:'{p0} irradia uma aura explosiva!',
674:'{p0} irradia uma aura flamejante!',678:'{p0} trocou de Habilidade com seu alvo!',
682:'{p0} se preparou para resistir!',686:'{p0} resistiu ao golpe!',
690:'{p0} se protegeu!',694:'Rompeu a protecao {d0}!',702:'{p0} caiu na finta!',
706:'{p0} voou bem alto!',710:'A fúria {d0} está aumentando!',
714:'{p0} se escondeu debaixo d\'água!',718:'{p0} cavou e se escondeu no subsolo!',
722:'{p0} sumiu num instante!',726:'{p0} saltou bem alto!',
730:'{p0} criou um redemoinho!',734:'{p0} se envolveu numa luz intensa!',
738:'{p0} absorveu luz!',742:'{p0} recolheu a cabeca!',746:'{p0} recebeu um bis!',
750:'O bis {d0} terminou!',754:'A Habilidade {d0} foi suprimida!',
758:'{p0} caiu na provocacao!',762:'{p0} nao pode usar [VAR MOVE(0001)] após a provocacao!',
766:'A provocacao {d0} perdeu o efeito!',770:'{p0} foi atormentado!',
774:'{p0} nao pode usar o mesmo golpe duas vezes seguidas por causa do tormento!',
778:'O tormento {d0} terminou!',782:'{p0} selou os golpes que seu alvo tem em comum com ele!',
786:'{p0} nao pode usar o golpe selado [VAR MOVE(0001)]!',
790:'{p0} teve seu golpe [VAR MOVE(0001)] desativado!',
794:'{p0} está com o golpe [VAR MOVE(0001)] desativado!',
798:'O golpe {d0} nao está mais desativado!',802:'{p0} se envolveu num véu de água!',
806:'Um véu de água restaurou os PS {d0}!',810:'{p0} recebeu sementes!',
814:'{p0} tem seus PS drenados por {MOVE73}!',
818:'{p0} sacrificou parte dos seus PS e aumentou seu Ataque ao máximo!',
822:'{p0} está se concentrando!',826:'{p0} copiou a Habilidade {d1}: [VAR ABILITY(0002)]!',
836:'{p0} espera levar seu atacante junto consigo!',840:'{p0} levou seu atacante junto consigo!',
844:'{p0} quer deixar rancor em seu alvo!',
848:'{p0} teve todos os PP de [VAR MOVE(0001)] esgotados por causa do rancor!',
852:'{p0} dormiu e se recuperou!',
856:'Reduziu os PP do golpe {d0}, [VAR MOVE(0001)], em [VAR NUM1(0002)]!',
860:'{p0} se transformou {e1}!',870:'{p0} mirou {e1}!',
880:'{p0} levitou com eletromagnetismo!',884:'O eletromagnetismo {d0} perdeu o efeito!',
888:'{p0} comecou a carregar energia!',892:'{p0} ficou sonolento!',
896:'{p0} virou o centro das atencoes!',900:'{p0} trocou as alteracoes de atributos com seu alvo!',
904:'{p0} trocou todas as alteracoes de Ataque e Atq. Esp. com seu alvo!',
908:'{p0} trocou todas as alteracoes de Defesa e Def. Esp. com seu alvo!',
912:'{p0} trocou de item com seu alvo!',916:'{p0} obteve [VAR iCOLOR2(0001)][VAR ITEM2(0001)].',
920:'{p0} aprendeu [VAR MOVE(0001)]!',924:'{p0} esbocou [VAR MOVE(0001)]!',
928:'{p0} se envolveu numa luz lunar mística!',932:'O desejo de cura se realizou para {p0}!',
936:'O desejo {d0} se realizou!',940:'{p0} fez uma algazarra!',
944:'A algazarra acordou {p0}!',948:'Mas a algazarra manteve {p0} acordado!',
952:'Mas {p0} nao consegue dormir com essa algazarra!',956:'{p0} está fazendo uma algazarra!',
960:'{p0} se acalmou.',964:'{p0} acumulou [VAR NUM1(0001)]!',
968:'O efeito acumulado {d0} acabou!',972:'{p0} nao pode mais usar itens!',
976:'{p0} pode usar itens de novo!',984:'{p0} criou raízes!',
988:'{p0} absorveu nutrientes com suas raízes!',992:'{p0} se prendeu ao solo com suas raízes!',
996:'{p0} está armazenando energia!',1000:'{p0} liberou sua energia!',
1004:'{p0} espera que um alvo use um golpe!',1008:'{p0} roubou o golpe {d1}!',
1018:'{p0} se envolveu em {MOVE277}!',1022:'{p0} refletiu [VAR MOVE(0001)]!',
1026:'{p0} fugiu da batalha!',1030:'{p0} voltou para [VAR TRNAME(0001)]!',
1034:'{p0} trocou seu Ataque com sua Defesa!',
1038:'{p0} roubou e comeu o item [VAR ITEM2(0001)] de seu alvo!',
1042:'{p0} arremessou seu item [VAR ITEM2(0001)]!',1046:'{p0} dispersou [VAR MOVE(0001)]!',
1050:'{p0} criou um substituto!',1054:'{p0} já tem um substituto!',
1058:'O substituto recebeu o dano no lugar {d0}!',1062:'O substituto {d0} desapareceu!',
1066:'{MOVE469} protegeu {p0}!',1070:'{MOVE501} protegeu {p0}!',1074:'{MOVE578} protegeu {p0}!',
1078:'{p0} foi apertado {b1}!',1088:'{p0} foi enrolado {b1}!',
1098:'{p1} prendeu {p0} com sua concha!',1108:'{p0} ficou preso no redemoinho!',
1112:'{p0} ficou preso no redemoinho de fogo!',1116:'{p0} ficou preso no turbilhao de magma!',
1120:'{p0} ficou preso na areia movedica!',1124:'{p0} está sem golpes disponíveis!',
1128:'{p0} está protegido por {MOVE219}!',1132:'{p0} está protegido pela névoa!',
1136:'{p0} foi forcado a entrar na batalha!',1140:'{p0} precisa recarregar!',
1144:'{p0} sofre dano dos espinhos!',1148:'Pedras pontiagudas atingiram {p0}!',
1152:'{p0} distorceu as dimensoes!',1156:'A contagem de extincao {d0} caiu para [VAR NUM1(0001)]!',
1160:'{p0} se envolveu numa luz congelante!',1164:'{p0} se envolveu em ar congelante!',
1168:'{p0} impede a fuga com [VAR ABILITY(0001)]!',1172:'{p0} nao pode mais fugir!',
1176:'{p0} nao consegue fugir!',1180:'{p0} impede trocas com [VAR ABILITY(0001)]!',
1184:'{p0} foi impedido de se curar!',1188:'O efeito de {MOVE377} sobre {p0} acabou!',
1192:'{p0} foi impedido de se curar por {MOVE377}!',
1196:'{p0} nao pode usar [VAR MOVE(0001)] por causa de {MOVE377}!',
1200:'{p0} está com os PS cheios!',1204:'{p0} se tornou do tipo [VAR TYPE(0001)]!',
1208:'O tipo [VAR TYPE(0001)] foi adicionado {a0}!',1212:'{p0} teve sua energia drenada!',
1216:'{p0} passou direto e se chocou!',1220:'{p0} nao pode usar [VAR MOVE(0001)]!',
1224:'{p0} restaurou sua saúde usando [VAR ITEM2(0001)]!',
1228:'{p0} restaurou os PP de [VAR MOVE(0002)] usando [VAR ITEM2(0001)]!',
1232:'{p0} restaurou um pouco de PS usando [VAR ITEM2(0001)]!',
1236:'{p0} usou [VAR ITEM2(0001)] e se curou do envenenamento!',
1240:'{p0} usou [VAR ITEM2(0001)] e se curou da paralisia!',
1244:'{p0} usou [VAR ITEM2(0001)] e acordou!',1248:'{p0} usou [VAR ITEM2(0001)] e descongelou!',
1252:'{p0} usou [VAR ITEM2(0001)] e se curou da queimadura!',
1256:'{p0} usou [VAR ITEM2(0001)] e se livrou da confusao!',
1260:'{p0} deixou de estar apaixonado usando [VAR ITEM2(0001)]!',
1348:'{p0} usou [VAR ITEM2(0001)] para se concentrar!',
1352:'{p0} fugiu usando [VAR ITEM2(0001)]!',1356:'{p0} resistiu usando [VAR ITEM2(0001)]!',
1360:'{p0} curou sua condicao de estado usando [VAR ITEM2(0001)]!',
1364:'{p0} perdeu parte dos seus PS!',1368:'...Mas {p0} nao está aqui!',
1372:'...Mas {p0} nao estava segurando um item utilizável!',
1376:'{p0} carregou toda a sua energia gracas a [VAR ITEM2(0001)]!',
1380:'{p0} usou [VAR ITEM2(0001)] e conseguiu agir primeiro!',
1384:'{p0} aumentou a precisao de seu próximo golpe usando [VAR ITEM2(0001)]!',
1388:'{p0} sofre dano do item {d1}: [VAR ITEM2(0002)]!',
1398:'{p0} sofre dano do seu item [VAR ITEM2(0001)]!',1402:'{p0} está se concentrando!',
1406:'{p0} está pronto para ajudar {p1}!',1410:'{p0} copiou as alteracoes nos atributos {d1}!',
1414:'{p0} derrubou o item {d1}: [VAR ITEM2(0002)]!',
1424:'{p0} roubou o item {d1}: [VAR ITEM2(0002)]!',
1434:'{p0} sacrificou parte dos seus PS e amaldicoou {p1}!',1444:'{p0} sofre os efeitos da maldicao!',
1448:'{p0} previu um ataque!',1452:'{p0} escolheu {MOVE353} como seu destino!',
1456:'{p0} recebeu o ataque [VAR MOVE(0001)]!',
1460:'{p0} nao conseguiu continuar no ar por causa da gravidade!',
1464:'{p0} nao pode usar [VAR MOVE(0001)] por causa da gravidade!',
1468:'O tipo {d0} se tornou igual ao {d1}!',1478:'{p0} dividiu seu poder com o alvo!',
1482:'{p0} dividiu sua defesa com o alvo!',1486:'{p0} ficou mais ágil!',
1490:'As chamas explosivas atingiram {p0}!',1494:'{p0} teve seu item [VAR ITEM2(0001)] incinerado!',
1498:'{p0} recebeu [VAR ITEM2(0002)] {d1}!',1508:'{p0} levou {p1} para o céu!',
1518:'{p0} se libertou de {MOVE507}!',1522:'{p0} caiu direto no chao!',
1526:'O golpe {d0} foi adiado!',1530:'{p0} aceitou a gentil oferta!',
1534:'{p0} e {p1} trocaram de lugar!',1538:'{p0} foi lancado no ar!',
1542:'{p0} se libertou da telecinese!',1546:'{p0} está esperando o golpe {d1}...',
1548:'{p0} está esperando {p1}...',1556:'Está em perfeita sintonia com {p0}!',
1560:'{p0} sofre dano do mar de fogo!',
1564:'O item {d0}, [VAR ITEM2(0002)], está reagindo a [VAR ITEM2(0003)]!',
1565:'{p0} está reagindo a [VAR ITEM2(0002)]!',
1567:'O item {d0}, [VAR ITEM2(0002)], está reagindo ao seu item [VAR ITEM2(0003)]!',
1568:'{p0} megaevoluiu para Mega {p1}!',1580:'Todas as alteracoes nos atributos {d0} foram invertidas!',
1584:'{p0} se envolveu num véu de pétalas!',1588:'{p0} está protegido por um véu aromático!',
1592:'{p0} se envolveu num véu doce!',
1596:'{p0} pretende erguer um tatame para bloquear os ataques!',
1600:'{p0} nao comeu nenhuma Fruta que segurava, entao nao pode arrotar!',
1604:'Os golpes {d0} foram eletrificados!',
1608:'{p0} nao é afetado por [VAR MOVE(0002)] gracas a [VAR ITEM2(0001)]!',
1612:'{p0} irradia uma aura sombria!',1616:'{p0} irradia uma aura de fada!',
1620:'{p0} se cerca de um terreno eletrificado!',1624:'{p0} está coberto de pó!',
1628:'{p0} está absorvendo poder!',1636:'{p0} compartilhou [VAR ITEM2(0001)] com {p2}!',
1640:'{p0} ficou preso numa teia grudenta!',1644:'{p0} se cerca de uma névoa protetora!',
1648:'{p0} é pesado demais para ser erguido!',1652:'{p0} inverteu as auras dos outros Pokémon!',
1656:'{p0} foi infestado {b1}!',
1666:'Reversao Primitiva {d0}! Voltou ao seu estado primitivo!',
1672:'O desejo fervoroso de [VAR TRNAME(0001)] chegou até {p0}!',
1680:'{p0} libera seu Movimento Z com forca total!',1684:'{p0} se envolveu em seu Poder Z!',
1688:'{p0} aumentou sua chance de acerto crítico com seu Poder Z!',
1788:'{p0} restaurou seus atributos reduzidos ao normal com seu Poder Z!',
1792:'{p0} restaurou seus PS com seu Poder Z!',
1796:'{p0} vai restaurar os PS de quem entrar em seu lugar com seu Poder Z!',
1800:'Os PS {d0} foram restaurados pelo Poder Z!',
1804:'{p0} virou o centro das atencoes com seu Poder Z!',
1808:'{p0} vai transformar [VAR MOVE(0001)], escolhido por {MOVE118}, em seu Movimento Z!',
1812:'{p0} vai transformar [VAR MOVE(0001)] em seu Movimento Z usando {MOVE119}!',
1816:'{p0} usou {MOVE267}, que se transformou em [VAR MOVE(0001)]!',
1820:'{p0} vai transformar [VAR MOVE(0001)], escolhido por {MOVE274}, em seu Movimento Z!',
1824:'{p0} vai transformar [VAR MOVE(0001)], roubado com {MOVE382}, em seu Movimento Z!',
1828:'{p0} vai transformar [VAR MOVE(0001)], escolhido por {MOVE214}, em seu Movimento Z!',
1832:'{p0} vai transformar [VAR MOVE(0001)], copiado com {MOVE383}, em seu Movimento Z!',
1840:'{p0} se concentrou intensamente!',1844:'{p0} trocou de Velocidade com seu alvo!',
1846:'{p0} trocou de Velocidade com seu [VAR BD06(0000)]alvo!',
1848:'{p0} consumiu todo o seu fogo!',
1852:'Os efeitos de {MOVE675} impedem {p0} de usar certos golpes!',
1856:'{p0} formou um cardume!',1860:'{p0} deixou de formar um cardume!',
1864:'{p0} se cerca de um terreno psíquico!',1870:'{p0} virou o centro das atencoes!',
1872:'{p0} comecou a aquecer o bico!',1876:'{p0} preparou uma armadilha de casco!',
1880:'A armadilha de casco {d0} nao funcionou!',
1884:'{p1} usou o golpe instruído {b0}!',1894:'{p0} teve sua Habilidade [VAR ABILITY(0001)] tomada!',
1898:'{p0} está cochilando!',1902:'O disfarce {d0} foi destruído!',
1906:'{p0} carregou toda a sua energia gracas ao vínculo com seu Treinador!',
1907:'{p0} carregou toda a sua energia gracas ao seu vínculo!',
1910:'{p0} se tornou Ash-Greninja!',1914:'{p0} se transformou em sua Forma Completa!',
1918:'{p0} nao conseguiu se proteger por completo e sofreu dano!',
1922:'{p0} se protegeu com os Protetores!',1926:'{p0} roubou os aumentos de atributos do alvo!',
}

stats=[('Attack','o Ataque'),('Defense','a Defesa'),('Special Attack','o Atq. Esp.'),
       ('Special Defense','a Def. Esp.'),('Speed','a Velocidade'),('accuracy','a precisao'),('evasiveness','a evasao')]
for i,(en,pt) in enumerate(stats):
    for start,suffix,verb in [(36,'rose','aumentou'),(64,'rose sharply','aumentou muito'),(92,'rose drastically','aumentou drasticamente'),
        (120,'fell','caiu'),(148,'harshly fell','caiu muito'),(176,'severely fell','caiu drasticamente'),
        (204,'won’t go any higher','nao pode aumentar mais'),(232,'won’t go any lower','nao pode diminuir mais')]:
        rid=start+i*4
        assert canon(records[rid]['source'])=='{PKNICK0000}’s '+en+' '+suffix+'!'
        T[rid]=pt[0].upper()+pt[1:]+' {d0} '+verb+'!'
    for start,adverb,target_adverb in [(1264,'',''),(1292,'sharply ','muito '),(1320,'drastically ','drasticamente ')]:
        rid=start+i*4
        assert canon(records[rid]['source'])=='The [VAR ITEM2(0001)] '+adverb+'raised {PKNICK0000}’s '+en+'!'
        T[rid]='[VAR ITEM2(0001)] aumentou '+target_adverb+pt+' {d0}!'
    for start,adverb,target_adverb in [(1692,'',''),(1720,' sharply',' muito'),(1748,' drastically',' drasticamente')]:
        rid=start+i*4
        assert canon(records[rid]['source'])=='{PKNICK0000} boosted its '+en+adverb+' using its Z-Power!'
        T[rid]='{p0} aumentou'+target_adverb+' '+pt+' com seu Poder Z!'
for rid,adverb,target_adverb in [(1776,'',''),(1780,' sharply',' muito'),(1784,' drastically',' drasticamente')]:
    assert canon(records[rid]['source'])=='{PKNICK0000} boosted its stats'+adverb+' using its Z-Power!'
    T[rid]='{p0} aumentou'+target_adverb+' seus atributos com seu Poder Z!'

# Move names come from the independently reviewed ID table, not a replacement
# pass over prose. Each occurrence above is a contextual editorial decision.
moves=read(bank_path('game_text',113))['records']
for rid,t in list(T.items()):
    def name(m):
        r=moves[int(m[1])]
        assert r['status']=='reviewed'
        return r['target']
    T[rid]=re.sub(r'\{MOVE(\d+)\}',name,t)

def main():
    templates={}
    for rid,target in T.items():
        key=canon(records[rid]['source'])
        assert key not in templates or templates[key]==target,(rid,key)
        templates[key]=target
    updates=[];coverage=[]
    for r in records:
        if r['status'] not in ('pending','translated'):continue
        key=canon(r['source'])
        if key not in templates:continue
        target=render(templates[key],r['source'])
        src_units=parse_string(r['source']);target_units=parse_string(target)
        assert control_signature(src_units)==control_signature(target_units),(r['id'],r['source'],target)
        inspect_branches(target_units)
        updates.append({'id':r['id'],'source':r['source'],'target':target})
        coverage.append({'id':r['id'],'source_template':key,'target':target})
    apply('game_text',BANK,updates)
    write(ROOT/'reports/battle_messages_draft.json',{'translated':len(updates),'bank':BANK,'coverage':coverage,'independent_review':False,'runtime_tested':False,'visual_fit_tested':False})
    print('Battle messages translated:',len(updates))
    print('Remaining:',[(r['id'],r['source']) for r in read(bank_path('game_text',BANK))['records'] if r['status']=='pending'])

if __name__=='__main__':main()
