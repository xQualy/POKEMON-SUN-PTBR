# Retomada editorial e controle de qualidade

Diretriz operacional: `PM-2026-12-13-v1`, fornecida pelo proprietário e adotada explicitamente na sessão. O escopo deste ciclo é pesquisa, revisão, configuração, validação e persistência editorial. A tradução jogável e novas releases dependem de autorização específica futura.

## Fonte de verdade

Consultar `registro.json`, `acervo.json`, `checkpoint.json`, `comunicacao/diretivas.json` e a rodada ativa. O índice cumulativo conserva seus campos históricos. O corpus vigente é a variante acentuada; o original, os endereços e os controles são imutáveis. Cada decisão nova referencia commit, blob, endereço e hashes SHA-256 UTF-8. Pares literais podem ser recuperados do blob, evitando reproduzir novamente grandes trechos do corpus no registro público.

O inventário público contém apenas metadados, hashes e referências relativas. Os arquivos históricos integrais e o índice SQLite de recuperação ficam no acervo local. Duplicatas são identificadas por conteúdo e nunca apagadas. Ocorrências históricas divergentes são candidatas a investigação, sem substituir a decisão mais recente automaticamente.

## Produção e auditoria

As filas listam endereços exclusivos, responsável, prioridade, dependências, versão e critério de conclusão. Os produtores escrevem apenas no arquivo da própria tarefa. Somente o coordenador consolida o índice. Uma tarefa não avança de estado por passagem de tempo.

Toda formalização exige comparação individual do original e alvo, consulta ao histórico, conceito e contexto, referências entre bancos, justificativa específica e validação dos controles. Uma pendência identificada pode ser documentada; um diagnóstico automatizado isolado permanece triagem. Modelos repetitivos exigem equivalência demonstrada por ocorrência e verificação integral das exceções. Não contabilizar regras genéricas como leitura semântica.

Fontes A: oficiais diretamente correspondentes; B: outro produto oficial, sem equivalência mecânica automática; C: comunitárias ou extração de recursos; D: decisão editorial própria. Uma fonte apenas herdada do histórico não é considerada reaberta ou revalidada nesta sessão. Mecânicas devem corresponder a Sun, geração VII.

Toda proposta passa por auditor independente. Aprovação linguística, validação estrutural, validação binária, visual e em jogo são estados distintos. Parsing e reserialização do codec não provam reconstrução GARC nem renderização. Não aprovar pela simples ausência de erros detectados.

## Compatibilidade de estados

Os estados históricos permanecem intactos. `PRESERVAR_TECNICO` corresponde a preservação técnica; `MANTER_PROVISORIAMENTE`, a manutenção provisória; `PENDENCIA` exige detalhamento no novo registro; `PROPOSTA_NAO_LIBERADA` permanece não liberada. `DOCUMENTADO`, `reviewed` e contagem de cobertura não constituem aprovação editorial final.

## Consolidação

Conferir unicidade, presença no corpus, versão, hashes, provas, dependências e totais antes da atualização cumulativa. Publicar somente arquivos editoriais apropriados. Não incluir credenciais, caminhos pessoais, ROMs ou índice integral de textos. Fazer commits incrementais, conferir divergências remotas antes do push e confirmar o SHA remoto depois. Nunca usar push forçado. Registrar impedimentos e a próxima tarefa concreta quando o ciclo precisar de retomada.
