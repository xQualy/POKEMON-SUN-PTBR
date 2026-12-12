"""Persist terminology selected while translating these scenes, without re-auditing the corpus."""
from workbench import ROOT,read,write
from text_policy import normalize_text
terms=[
('Battle Buffet','Bufê de Batalha','location','Nome editorial do restaurante com disputas por pratos; bancos 392 e 428.'),
('Hidden Machines','Máquinas Ocultas','mechanic','Nome descritivo, abreviado MOs; usado nos bancos 403 e 404.'),
('Hidden Maidens','Mocas Ocultas','group','Adapta o trocadilho entre o grupo e a sigla MOs de Maquinas Ocultas; banco 404.'),
('Faller','Desgarrado','story','Termo editorial para pessoas que atravessaram Ultrafendas ou receberam muita de sua energia; flexao Desgarrada. Nao e nome de Pokemon.'),
('UB Task Force','Forca-Tarefa das Ultracriaturas','group','Traducao descritiva da divisao da Policia Internacional.'),
]
for en,pt in [('normal','normal'),('elegant','elegante'),('girlish','feminino'),('reverent','reverente'),('smug','convencido'),('left-handed','canhoto'),('passionate','apaixonado'),('idol','ídolo')]:
    terms.append((en+' style','estilo '+pt,'battle_style','Escolha editorial do banco 423; alinhar menus correspondentes ao traduzi-los.'))
for code in ['Symbiont','Absorption','Beauty','Lighting','Blade','Blaster','Glutton']:
    terms.append((code,code,'ub_codename','Codinome original preservado de forma consistente; nomes das especies tambem permanecem originais.'))
g=read(ROOT/'glossary.json')
for en,pt,category,note in terms:
    if not any(e['en']==en and e['category']==category for e in g['entries']):
        g['entries'].append({'en':en,'pt':normalize_text(pt),'category':category,'origin':'editorial','note':note})
write(ROOT/'glossary.json',g)
