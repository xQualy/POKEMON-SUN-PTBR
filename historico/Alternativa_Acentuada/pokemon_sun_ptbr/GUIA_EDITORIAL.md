# Pokémon Sun — guia editorial PT-BR

## Restrição de caracteres solicitada pelo usuário

A instrução mais recente tem prioridade: não usar til em letras nem cedilha nos textos traduzidos. Converter `ç/Ç` em `c/C` e `ã/õ/Ã/Õ` em `a/o/A/O`. Outros caracteres latinos acentuados só são admitidos quando já existem no corpus inglês original. A lista é medida em `reports/character_policy.json`; `tools/text_policy.py` aplica a regra às traduções, e o construtor rejeita violações. Isso registra a preferência expressa do usuário, sem afirmar que todos os acentos quebrariam o motor. Preservar fontes originais, variáveis, parâmetros e o til técnico de `[~ N]`. A documentação pode manter a ortografia convencional; a restrição vale para o conteúdo exibido pelo mod.

Esta é uma localização comunitária. O glossário registra separadamente termos oficiais consultados, nomes preservados e decisões editoriais. Ele não declara existir uma localização oficial brasileira de Pokémon Sun. O corpus inglês e seus metadados permanecem como referência de fidelidade.

## Terminologia

Usar os tipos **Normal, Lutador, Voador, Venenoso, Terrestre, Pedra, Inseto, Fantasma, Aço, Fogo, Água, Planta, Elétrico, Psíquico, Gelo, Dragão, Sombrio e Fada**, conforme o uso oficial de [Pokémon GO](https://pokemongo.com/pt-BR/news/go-battle-league-tales-of-transformation?hl=pt_BR) e dos [materiais Pokémon](https://www.pokemon.com/br/atividades-para-imprimir/). Não importar as regras de GO ou do TCG para Sun.

Por instrução posterior expressa do usuário, **não alterar o nome de nenhum Pokémon**. Manter todas as espécies e apelidos exatamente como no original, inclusive **Type: Null** e **Nebby**. A regra prevalece sobre qualquer tradução oficial ou comunitária. Preservar também nomes completos de formas que incluam a espécie, como **White Kyurem**, **Heat Rotom** e **Hoopa Confined**. Rótulos descritivos de formas sem nome de espécie continuam traduzíveis. **Egg → Ovo** é um descritor, não uma espécie. O validador `pokemon_name_policy.py` protege os nomes nas gravações e na construção. Preservar nomes geográficos de Alola; traduzir descritores como rota, ilha, cidade ou monte conforme a função da entrada.

Nomes de personagens com equivalência oficial confirmada: **Lílian, Samina, Gladio e Lara**. As referências estão no JSON. Outros nomes potencialmente localizados ficam pendentes de confirmação material, sem alegar que não exista nome brasileiro. **Equipe Skull**, **Ultracriatura** e **Bola Criatura** têm uso oficial no GO. **Fundação Aether**, **Movimento Z**, **Cristal Z**, **Pulseira Z**, **prova**, **grande prova**, **desafio das ilhas** e **Pokémon Totem** são as escolhas editoriais deste projeto, não apresentadas como traduções oficiais verificadas.

Usar **golpe** para a categoria geral de movimentos, **Habilidade** para a capacidade passiva, **Ataque** para o atributo e **dano** para a perda de PS. PS = pontos de saúde; PP = pontos de poder. Distinguir envenenamento comum e grave, sono e desmaio, precisão e evasão. Manter números, condições, alvos, chances e exceções do inglês. Descrições de golpes não recebem efeitos modernos de outras gerações.

As naturezas do banco 87 têm uma tabela editorial própria, com adjetivos no feminino concordando com “natureza”. Não substituir uma natureza por um sinônimo já usado para outra: os nomes representam valores mecânicos distintos.

## Voz e redação

Usar português brasileiro claro, sem sintaxe calcada no inglês. Em interface e tutoriais, preferir instruções diretas e concisas; em diálogos, preservar intenção, ritmo e personalidade. “Você”, “a gente”, “pra”, “tá” e “né” cabem na oralidade quando sustentados pela voz, sem distribuir gírias indiscriminadamente.

- Kukui: acolhedor e descontraído, com confiança de professor. Hau: otimista e espontâneo, sem infantilização.
- Lílian: cortês e inicialmente hesitante; maior firmeza acompanha sua trajetória. Gladio: econômico e direto.
- Guzma e Equipe Skull: provocações e humor com oralidade, sem acrescentar violência ou palavrões. Recriar rimas quando preservarem sua função.
- Samina: controladora e polida quando a cena pede; mudanças emocionais devem permanecer perceptíveis. Hala: caloroso, experiente e respeitável.
- Rotom Dex: enérgico e expressivo. Preservar seus efeitos vocais quando presentes, sem inventá-los em todas as falas.

Não atribuir uma voz quando o interlocutor não estiver comprovado. Consultar entradas relacionadas; proximidade de IDs não comprova sequência narrativa. Não alterar objetivos, pistas, relações ou revelações. Adaptar humor e expressões por intenção, nunca com uma tabela automática de ditados. Alola mantém sua cultura, comidas e saudações; não adicionar referências brasileiras alheias ao original.

Usar “Pokémon” com inicial maiúscula e plural invariável. Capitalizar tipos, nomes oficiais e rótulos da interface; evitar maiúsculas inglesas em toda palavra de uma frase. Aplicar concordância ao referente conhecido. Para nomes dinâmicos de gênero desconhecido, preferir construção neutra sintaticamente, sem inventar gênero ou eliminar informação.

## Integridade e aprovação

Cada registro conserva ID, banco, subíndice e dados técnicos. Não modificar `[VAR ...]`, `[WAIT N]`, `[U+XXXX]`, `[~ N]`, `\n`, `\r`, `\c`, escapes literais ou parâmetros numéricos sem suporte do encoder. As quebras visuais do Markdown não são controles do jogo. Alterações linguísticas dentro de ramificações exigem verificação específica; não deixar terminações inglesas embutidas numa frase traduzida.

Manter registros vazios e marcadores de teste; não classificar uma palavra curta automaticamente como não traduzível. Repetições continuam com seus próprios IDs. Reutilizar tradução somente após conferir função, controles e contexto.

Revisar original e tradução individualmente: sentido, naturalidade, voz, terminologia, gênero, número, valores, negações e condições. Aprovar somente após revisão. Marcar o restante como pendente com motivo. Texto em português não basta para comprovar qualidade.

A largura depende da fonte e das variáveis expandidas. Não declarar compatibilidade visual usando apenas contagem de caracteres. Testes de ida e volta comprovam integridade de dados, não leitura perfeita em tela; distinguir verificação estática e execução no Azahar no relatório.

## Pesquisa delimitada

O JSON contém fontes e escopo de cada decisão. Fontes do TCG sustentam nomenclatura, não mecânicas de videogame. Não foram consultados o japonês, o VOLP ou estudos NURC nesta etapa: só serão necessários diante de dúvida linguística real. Pesquisar novamente apenas quando surgir ambiguidade material ou termo ainda sem decisão. Não usar documentação para substituir trabalho de tradução.
