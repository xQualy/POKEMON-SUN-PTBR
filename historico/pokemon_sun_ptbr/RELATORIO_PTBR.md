# Pokémon Sun PT-BR

Edicao revisada

## Instalar no Azahar

Abra a pasta de mods de Pokémon Sun no Azahar. Extraia a pasta romfs do ZIP do mod diretamente nela. Se já usar outro mod de texto, guarde uma cópia antes de substituir arquivos. Selecione English. A pasta de mods deve conter romfs/a/0/3/2 e romfs/a/0/4/2. Para desfazer, retire apenas os dois arquivos deste mod e restaure suas cópias.

## Referência e cobertura

Pokémon Sun (USA), CTR-P-BNDA, Title ID 0004000000164800. Base do cartucho, sem verificacao de atualizacoes instaladas. SHA-256 da ROM de referência conforme a extracao original.

    3bf16643f7d8a285b19fbbbdf1a39f954efff094d0b18eea2202f6db7dde03ce

O conjunto English traz 33.689 registros gerais em 122 bancos e 10.353 de história em 776 bancos. Todos têm destino. 32780 passaram por revisao, 0 foram traduzidos e aguardam revisao adicional, 11262 foram mantidos por motivo registrado, incluindo lacunas, comandos, nomes e vocalizacoes. O estado de cada entrada fica no JSON. O filtro de acentos segue o repertório do original inglês e remove til em letras e cedilha. Nomes de Pokémon preservados.

## Testes e limites

Os dois GARC foram reconstruídos e decodificados. A comparacao dos 44.042 registros verificou texto, índices, ordem, comandos, parametros, alternativas e campos reservados. As assinaturas dos binários constam em build_report.json. A integridade de cada ZIP foi verificada.

Sem teste de execucao no Azahar. Ficam sem confirmacao a inicializacao, a escolha de idioma, as fontes, a largura das caixas, menus, diálogos, batalhas, itens, golpes, Pokédex, variáveis em uso e transicoes. Imagens e fontes nao foram alteradas. Textos embutidos em gráficos podem continuar em inglês. A ROM e o executável ficam intactos.
 
## Projeto de textos

Pokemon_Sun_PTBR.md agrupa original e destino por ID. Extraia o ZIP inteiro para editar os JSONs em pokemon_sun_ptbr/translations. Preserve os dois diretórios irmaos. O campo source é imutável. Altere target, registre o motivo da mudanca e devolva a entrada ao estado translated enquanto aguarda revisao. Os glossários e o guia editorial ficam na pasta do projeto.

Para regenerar os arquivos, abra a pasta pokemon_sun_ptbr e use Python 3.11 ou superior. Nenhuma ferramenta é necessária para instalar o mod.

    python tools/build_mod.py --mode dev
    python tools/pack_ptbr.py

Para a edicao final, depois da revisao de todas as entradas, substitua o primeiro comando por python tools/build_mod.py --mode release. O pacote de teste identifica as pendências de revisao. O modo release rejeita entradas pendentes, bloqueadas e sem revisao.
