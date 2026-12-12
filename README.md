# Tradução Pokémon Sun PT-BR

<div align="center">

![Plataforma](https://img.shields.io/badge/Plataforma-Nintendo%203DS-24292f?style=for-the-badge)
![Idioma](https://img.shields.io/badge/Idioma-PT--BR-15803d?style=for-the-badge)
![Tradução](https://img.shields.io/badge/Tradu%C3%A7%C3%A3o%20inicial-100%25-22c55e?style=for-the-badge)
![Revisão aprofundada](https://img.shields.io/badge/Revis%C3%A3o%20aprofundada-Em%20andamento-orange?style=for-the-badge)
![Beta Test](https://img.shields.io/badge/BETA%20TEST-orange?style=for-the-badge)
![Acesso](https://img.shields.io/badge/Acesso-Gratuito-15803d?style=for-the-badge)
![Presente de Natal](https://img.shields.io/badge/Presentinho_de-Natal-15803d?style=for-the-badge)

</div>

Projeto independente de tradução de Pokémon Sun para Nintendo 3DS.

## Por que comecei esse projeto?

Sempre achei contraditório o conceito de uma tradução feita de fãs para fãs quando é necessário pagar para ter acesso às versões de desenvolvimento.

Não tenho problema com doações ou com quem decide apoiar financeiramente um projeto. O problema, na minha opinião, começa quando esse apoio deixa de ser voluntário para quem deseja ter acesso à tradução.

Decidi desenvolver minha própria versão. Sem equipe, sem financiamento coletivo e sem cobrar acesso ao beta.

**Afinal, não é necessário fazer parte de nenhuma elite para jogar Pokémon em português.**

## Progresso

<div align="center">

![Progresso da tradução e da revisão aprofundada por porcentagem.](assets/progresso.svg)

</div>

**Última atualização: 12/12/2026.**

A tradução inicial dos textos está concluída e todos os registros traduzíveis possuem revisão inicial registrada. A revisão editorial aprofundada está em andamento. Ainda não existe um percentual confiável de conclusão global, pois a cobertura dos testes e o escopo completo das correções não foram determinados. O mod já está funcionando no Azahar, e os primeiros testes de menus e diálogos foram bem-sucedidos. Se encontrar algum erro durante a aventura, pode avisar pela seção Issues.

Esse é meu presentinho de Natal para a comunidade brasileira. Não precisa esperar até o dia 25 para jogar.

## Desenvolvimento e correções

A tradução está disponível em fase de testes. Este painel acompanha as melhorias identificadas durante a análise dos arquivos e a partir do retorno da comunidade.

<div align="center">

![Painel de desenvolvimento: etapas das correções e progresso da pesquisa terminológica.](assets/desenvolvimento.svg)

</div>

### Problemas conhecidos

| Problema | Situação | Identificado em |
|---|---|---|
| Nomes de golpes divergentes da terminologia brasileira | Correções preparadas | 12/12/2026 |
| Nomes de habilidades e itens inconsistentes | Correções preparadas | 12/12/2026 |
| Diálogos robóticos ou pouco naturais | Em análise | 12/12/2026 |
| Falhas de concordância de gênero | Identificado | 12/12/2026 |
| Expressões, rimas e trocadilhos forçados | Em análise | 12/12/2026 |
| Possíveis textos cortados ou problemas de espaçamento | Em investigação | 12/12/2026 |
| Elementos gráficos ainda em inglês | Melhoria planejada | 12/12/2026 |
| Erros de interpretação e omissões na Pokédex | Correções preparadas | 12/12/2026 |

As datas indicam quando os problemas foram registrados neste acompanhamento, não necessariamente quando ocorreram pela primeira vez. As etapas do painel representam o estado do trabalho. Até o lote 06, foram preparadas 89 alterações editoriais, com 789 registros com decisões ou correções documentadas (1,79% do corpus) e 69 das 802 espécies parcialmente estudadas. A verificação estrutural experimental abrangeu os 44.042 registros, mas as novas alterações ainda não foram aplicadas à distribuição nem testadas dentro do jogo. Os números do levantamento terminológico inicial são mantidos como referência histórica.

**Última atualização:** 12/12/2026.

Encontrou outro problema? Ajude abrindo uma [Issue](https://github.com/xQualy/POKEMON-SUN-PTBR/issues/new) ou enviando uma [Pull Request](https://github.com/xQualy/POKEMON-SUN-PTBR/pulls).

## Sobre a tradução

O jogo possui 44.042 registros de texto distribuídos em 898 bancos.

Desse total:

| Registros do corpus publicado | Quantidade | % dos 44.042 registros |
|---|---:|---:|
| Traduzidos na etapa inicial | 32.780 | 74,43% |
| Preservados intencionalmente | 11.262 | 25,57% |
| Aguardando tradução inicial | 0 | 0% |
| **Total** | **44.042** | **100%** |

### Revisão editorial aprofundada

| Indicador | Quantidade | Cobertura |
|---|---:|---:|
| Registros com decisão ou correção documentada | 789 / 44.042 | 1,79% |
| Registros ainda sem decisão individual documentada nos lotes | 43.253 / 44.042 | 98,21% |
| Textos gerais com decisão ou correção documentada | 789 / 33.689 | 2,34% |
| Registros da história com decisão documentada nos lotes | 0 / 10.353 | 0% |
| Espécies parcialmente estudadas | 69 / 802 | 8,60% |
| Correções editoriais preparadas | 89 | — |
| Correções preparadas aplicadas ao mod publicado | 0 / 89 | 0% |

A cobertura é calculada pela união dos registros identificados por categoria, banco, subíndice e ID nas decisões dos lotes 02–06 e no patch cumulativo 01–06, sem contar duplicidades. Inclui decisões provisórias e não representa a aprovação final de cada texto.

[Histórico e metodologia de cálculo](docs/PROGRESSO.md)

Minha preocupação durante o desenvolvimento foi evitar aquele português engessado que parece ter saído diretamente de um tradutor automático.

Algumas expressões precisaram ser adaptadas para fazer sentido em português, principalmente nos diálogos mais informais.

Até as rimas da Equipe Skull receberam atenção para que continuassem fazendo sentido em português.

Os nomes originais dos Pokémon, a história e as características dos personagens foram preservados.

## Desenvolvimento

Utilizei Python e engenharia reversa para desenvolver as ferramentas responsáveis pela extração, interpretação e reconstrução dos bancos de texto do jogo.

Também utilizei o OpenAI Codex durante a programação, tradução e revisão. Não vejo motivo para esconder isso.

O projeto possui glossários, regras editoriais, controle de progresso por registro e verificações estruturais dos arquivos reconstruídos.

## Código aberto

Além da tradução, pretendo disponibilizar as ferramentas desenvolvidas durante o projeto.

Se alguém quiser estudar como os arquivos funcionam, melhorar as ferramentas ou utilizar o conhecimento adquirido em outra tradução, terá acesso ao código-fonte.

Não vejo sentido em fazer outra pessoa passar pelas mesmas dificuldades que tive simplesmente porque decidi guardar esse conhecimento para mim.

## Contribua com o projeto

Mesmo com a tradução inicial concluída, ainda há muito que pode ser testado durante a aventura. Conto com a ajuda da comunidade para encontrar bugs, erros de tradução, textos cortados e possíveis problemas de compatibilidade.

- Encontrou algum problema? Abra uma [Issue](https://github.com/xQualy/POKEMON-SUN-PTBR/issues/new), informando a versão do mod, o emulador ou console utilizado e o local do jogo onde ocorreu o erro. Se possível, inclua uma imagem e os passos para reproduzi-lo.
- Quer corrigir algum erro ou melhorar as ferramentas? Faça um fork do repositório e envie uma [Pull Request](https://github.com/xQualy/POKEMON-SUN-PTBR/pulls) explicando suas alterações.
- Sugestões de melhorias na tradução também são bem-vindas.

Toda contribuição é voluntária. Quero que esse projeto continue evoluindo com a ajuda de quem realmente gosta de Pokémon. Obrigado a todos que puderem ajudar!

## Compatibilidade

| | |
|---|---|
| Jogo | Pokémon Sun |
| Plataforma | Nintendo 3DS |
| Região | USA |
| Title ID | `0004000000164800` |
| Emulador | Azahar |
| Formato | ROMFS |

Os primeiros testes no Azahar foram bem-sucedidos. A campanha inteira ainda não foi testada.

## Download

Os downloads da tradução e das ferramentas ficam na seção [Releases](https://github.com/xQualy/POKEMON-SUN-PTBR/releases) deste repositório.

Para instalar no Azahar:

1. Baixe o ZIP da tradução na seção Releases.
2. Abra a pasta de mods do Pokémon Sun pelo emulador.
3. Extraia a pasta `romfs` diretamente nesse diretório.
4. Inicie o jogo com o idioma English selecionado.

Não será necessário fazer doações, assinaturas ou pagamentos para ter acesso.

## Aviso

Este é um projeto independente, sem qualquer vínculo com a Nintendo, Game Freak ou The Pokémon Company.

Nenhuma ROM completa será disponibilizada. É necessário possuir uma cópia do jogo.

---

Desenvolvido por **xQualy**.

De fã para fã, sem condições. Se utilizar ou divulgar a tradução ou as ferramentas, dê os devidos créditos a xQualy e indique este repositório.
