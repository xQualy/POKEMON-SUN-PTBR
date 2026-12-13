# Progresso da tradução

Atualização: **12/12/2026**. Alvo: Pokémon Sun (USA), Nintendo 3DS.

## Corpus publicado e histórico

| Indicador | Valor |
|---|---:|
| Registros totais | 44.042 |
| Bancos de texto | 898 |
| Textos gerais | 33.689 |
| Textos narrativos | 10.353 |
| Traduzidos na etapa inicial | 32.780 |
| Marcados como revisados na etapa inicial | 32.780 |
| Preservados intencionalmente | 11.262 |
| Pendentes de tradução inicial | 0 |

A tradução inicial atingiu 100% dos registros traduzíveis (32.780/32.780), de acordo com os estados do corpus publicado. A marcação de revisão inicial não equivale à revisão editorial independente, definitiva ou à validação em jogo. O relatório de build da versão publicada registra 44.042 registros validados estruturalmente.

| Versão | Tradução inicial | Revisão inicial registrada |
|---|---:|---:|
| 11/12/2026 (anterior) | 96,52% | 30,44% |
| 11/12/2026 às 23h24 | 100% | 77,93% |
| 12/12/2026 | 100% | 100% |

## Ciclo atual: protocolo Grão de Areia

A referência de acompanhamento é o dossiê editorial cumulativo (rodada de cruzamento integral), incluindo os pacotes históricos disponíveis. O material de pesquisa não é uma atualização do mod.

| Indicador | Valor |
|---|---:|
| Espécies parcialmente estudadas (acumulado informado) | 216 / 802 (26,93%) |
| Propostas de alteração únicas no patch cumulativo 01–12 | 139 |
| Propostas incorporadas à distribuição neste ciclo | 0 / 139 |
| Decisões registradas no lote 11 | 507 |
| Decisões registradas no lote 12, após complementações | 358 |
| Registros únicos com decisão ou correção no recorte disponível | 940 |
| Textos gerais nesse recorte | 922 |
| Textos narrativos nesse recorte | 18 |

### Método e limites da cobertura editorial

O recorte de 940 é a união, por (categoria, banco, subíndice, ID), das 507 decisões do lote 11, das 358 decisões da versão mais recente do lote 12 e das 139 propostas do patch cumulativo 01–12. Há sobreposição entre esses conjuntos; não se somam seus totais. O recorte inclui manutenção, pendências e correções, não somente textos aprovados.

- 940/44.042 = 2,13% do corpus.
- 922/33.689 = 2,74% dos textos gerais.
- 18/10.353 = 0,17% dos textos narrativos.

Os relatórios completos de decisões de todos os lotes antigos não estão reunidos no recorte disponível. Assim, 940 é um mínimo documentado e não a cobertura global definitiva. A contagem anterior dos lotes 01–06 era 789 registros únicos (1,79% do corpus), com 89 propostas de alteração. Não somamos 789 a 940, pois a interseção completa não é conhecida.

O número acumulado de 216 espécies representa o acompanhamento histórico da pesquisa parcial, não 216 fichas integralmente aprovadas. A indexação literal do corpus e os cruzamentos terminológicos são métricas separadas; não contam como aprovação editorial.

## Inventário e cruzamento terminológico

| Grupo | Registros | Candidato no glossário | Coincidências exatas | Divergências exatas | Sem candidato |
|---|---:|---:|---:|---:|---:|
| Golpes | 719 | 687 | 439 | 248 | 32 |
| Habilidades | 232 | 220 | 98 | 122 | 12 |
| **Total** | **951** | **907** | **537** | **370** | **44** |

Os 951 IDs dos bancos de nomes foram confrontados com o glossário comunitário; isso não comprova que 951 traduções sejam oficiais nem que todos os termos tenham sido aprovados. As contagens referem-se a registros, incluindo duplicidades de golpes Z. Diferenças de grafia e nomenclatura exigem avaliação por contexto.

| Outros cruzamentos e inventários | Resultado |
|---|---:|
| Nomes de espécies confrontados com espelho de GO | 802 (2 diferenças exatas) |
| Categorias da Pokédex confrontadas com espelho de GO | 802 (6 diferenças exatas) |
| Nomes de golpes com pares no espelho de GO | 290 (13 diferenças, incluindo variantes; 3 sem tradução PT confirmada) |
| Nomes de itens com pares no espelho de GO | 32 (32 coincidências) |
| Espécies da Pokédex original de Alola | 302 |
| Ligações evolutivas do grafo de referência | 386 |
| Rótulos de formas não vazios | 293 |
| Posições no banco de nomes de itens | 921 (inclui reservadas) |

O grafo evolutivo é filtrado até a espécie 802. As condições de evolução, formas e disponibilidade em Sun exigem verificação própria; não devem ser inferidas automaticamente de dados atuais da franquia.

### Fontes e política de evidência

- [Bancos de texto do próprio projeto](../pokemon_sun_ptbr/translations/game_text/): fonte de escopo e identificadores.
- [Glossário comunitário de terminologia brasileira](https://bulbapedia.bulbagarden.net/wiki/User:Shinka/Glossary_of_Pok%C3%A9mon_terminology_in_Brazilian_Portuguese): índice secundário de candidatos e referências.
- [Pokémon UNITE — publicações brasileiras](https://unite.pokemon.com/pt-br/): fonte direta de nomes quando confrontados com a publicação correspondente em inglês.
- [Espelho comunitário de textos de Pokémon GO](https://github.com/WatWowMap/pogo-data-api/tree/main/data/v1/translations): referência secundária de nomes e categorias, não fonte de mecânicas de Sun.
- [PokeAPI — dados estruturados](https://github.com/PokeAPI/pokeapi/tree/master/data/v2/csv): referência de inventário e relações, sujeita à verificação de versão.

A pesquisa busca também evidências na Panini, anime e TCG. Não houve acesso integral aos glossários internos licenciados. Cada termo deve distinguir fonte oficial direta, fonte indireta, adaptação editorial e pendência. Não se deve importar automaticamente descrições ou efeitos de outras mídias.

## Validação e próximos passos

O relatório experimental do lote 11 registra reconstrução com 123 alterações e verificação estrutural de 44.042 registros, sem teste visual em jogo. A rodada de cruzamento integral registra 139 propostas com correspondência dos textos originais e hashes dos alvos esperados; não realizou nova reconstrução GARC nem teste no emulador. Esses resultados não devem ser confundidos com a validação binária do patch atual.

Os primeiros testes da versão publicada no Azahar foram bem-sucedidos segundo o histórico do projeto. Cobertura completa da campanha, console físico, localização gráfica e largura renderizada dos novos textos não foram validadas integralmente.

Próximas frentes: resolver divergências com fontes primárias; verificar evoluções e mecânicas de Sun; revisar descrições, itens e diálogos em contexto; consolidar instruções determinísticas para implementação; reconstruir e verificar os GARC; testar visualmente a aventura.

**Status: beta disponível, revisão aprofundada em andamento, patch cumulativo ainda não liberado para implementação definitiva.** Não se calcula um percentual global pela média de métricas com denominadores distintos.
