from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from ptbr_lines import entries
a=r'Ocorreu um erro no servidor do\nPokémon Global Link.\n'
b=r'Ocorreu um erro no servidor de\ncódigos de autenticacao.\n'
again='Tente de novo.'
later=r'Aguarde um pouco e tente de novo.'
custom={12:r'O servidor está em manutencao.\nTente de novo mais tarde.',17:a+r'Desconecte-se da internet e\ntente de novo.',20:r'Game Sync cancelado. É preciso\nesperar mais tempo para usá-lo\nde novo. Aguarde um pouco antes\nde tentar outra vez.',23:r'O Pokémon Global Link está em\nmanutencao. Nao é possível conectar.\nAguarde e tente de novo.',24:r'Este programa nao é mais compatível\ncom a conexao ao Pokémon Global Link.\nhttp://www.pokemon-gl.com',36:r'O servidor de códigos de autenticacao\nestá em manutencao. Nao é possível\nconectar.\nAguarde um pouco e tente de novo.',37:r'A conexao de Pokémon Sun e\nPokémon Moon ao Pokémon Global Link\nnao é mais compatível.',41:r'Conexao ao Pokémon Global Link\nnegada para estes dados salvos.',42:r'Uso do Game Sync negado para\nestes dados salvos.'}
t={}
for r in read(bank_path('game_text',53))['records']:
    if r['status']!='pending':continue
    i=r['id']
    code=r['source'].split(r'\n')[-1]
    assert 'Error' in code
    body=custom.get(i,(r'Ocorreu um erro no servidor.\n' if i<12 else a if i<29 else b)+(later if 'HTTP' in code else again))
    t[i]=body+r'\n'+code.replace('Error Code','Código de erro').replace('HTTP Error','Erro HTTP')
entries(53,'\n'.join(str(i)+' '+x for i,x in t.items()),'game_text')
