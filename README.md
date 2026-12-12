# Tradução Pokémon Sun PT-BR

<div align="center">

![Plataforma](https://img.shields.io/badge/Plataforma-Nintendo%203DS-24292f?style=for-the-badge)
![Idioma](https://img.shields.io/badge/Idioma-PT--BR-15803d?style=for-the-badge)
![Tradução](https://img.shields.io/badge/Tradu%C3%A7%C3%A3o-100%25-22c55e?style=for-the-badge)
![Revisão](https://img.shields.io/badge/Revis%C3%A3o-77%2C93%25-22c55e?style=for-the-badge)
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

![Progresso da tradução: 100% dos textos traduzidos, 77,93% de revisão geral e 13,62% de revisão dos diálogos. Testes pendentes.](assets/progresso.svg)

</div>

**Última atualização: 11/12/2026 às 23h24.**

A tradução dos textos foi concluída. Atualmente, estou trabalhando na revisão dos diálogos e na preparação dos arquivos para os testes dentro do jogo.

Esse projeto é um presentinho de Natal para a comunidade brasileira. A tradução será disponibilizada gratuitamente assim que estiver pronta, sem precisar esperar até o dia 25.

## Sobre a tradução

O jogo possui 44.042 registros de texto distribuídos em 898 bancos.

Desse total:

| Registros | Quantidade |
|---|---:|
| Traduzidos (incluindo revisados) | 32.780 |
| Marcados como revisados | 25.545 |
| Aguardando revisão | 7.235 |
| Preservados intencionalmente | 11.262 |
| Aguardando tradução | 0 |

[Histórico e metodologia de cálculo](docs/PROGRESSO.md)

Minha preocupação durante o desenvolvimento foi evitar aquele português engessado que parece ter saído diretamente de um tradutor automático.

Algumas expressões precisaram ser adaptadas para fazer sentido em português, principalmente nos diálogos mais informais.

| Original | Tradução |
|---|---|
| A piece of cake | Mamão com açúcar |
| Cost an arm and a leg | Custar os olhos da cara |
| Thick as thieves | Unha e carne |
| Took a liking to you | Foi com a sua cara |
| Homie | Mano |
| Big Mo | Mozão |
| Y'know? | Tá ligado? |
| Rack my brain | Quebrar a cabeça |

Até as rimas da Equipe Skull receberam atenção para que continuassem fazendo sentido em português.

Os exemplos estão acentuados para facilitar a leitura. A compatibilidade dos caracteres especiais ainda precisa ser testada.

Os nomes originais dos Pokémon, a história e as características dos personagens foram preservados.

## Desenvolvimento

Utilizei Python e engenharia reversa para desenvolver as ferramentas responsáveis pela extração, interpretação e reconstrução dos bancos de texto do jogo.

Também utilizei o OpenAI Codex durante a programação, tradução e revisão. Não vejo motivo para esconder isso.

O projeto possui glossários, regras editoriais, validação de caracteres, controle de progresso por registro e verificações estruturais dos arquivos reconstruídos.

## Código aberto

Além da tradução, pretendo disponibilizar as ferramentas desenvolvidas durante o projeto.

Se alguém quiser estudar como os arquivos funcionam, melhorar as ferramentas ou utilizar o conhecimento adquirido em outra tradução, terá acesso ao código-fonte.

Não vejo sentido em fazer outra pessoa passar pelas mesmas dificuldades que tive simplesmente porque decidi guardar esse conhecimento para mim.

## Compatibilidade

| | |
|---|---|
| Jogo | Pokémon Sun |
| Plataforma | Nintendo 3DS |
| Região | USA |
| Title ID | `0004000000164800` |
| Emulador | Azahar |
| Formato | ROMFS |

A compatibilidade definitiva ainda depende dos testes de execução.

## Download

A tradução ainda não foi publicada.

Quando estiver pronta, será disponibilizada gratuitamente na seção [Releases](https://github.com/xQualy/POKEMON-SUN-PTBR/releases) deste repositório.

Não será necessário fazer doações, assinaturas ou pagamentos para ter acesso.

## Aviso

Este é um projeto independente, sem qualquer vínculo com a Nintendo, Game Freak ou The Pokémon Company.

Nenhuma ROM completa será disponibilizada. É necessário possuir uma cópia do jogo.

---

Desenvolvido por **xQualy**.

De fã para fã, sem condições.
