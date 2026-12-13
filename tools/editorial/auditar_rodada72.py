"""Auditoria reproduzível da base histórica 72, sem alterar o corpus ou os índices.

Uso: python tools/editorial/auditar_rodada72.py --acervo C:/sun
O resultado separa verificações determinísticas de observações editoriais do auditor.
"""
from __future__ import annotations

import argparse
from collections import Counter
import csv
import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[2]
BASE = '31c224c7b6584635900042d4558edccbe5801ac9'
DATE = '2026-12-13'
sys.path.insert(0, str(ROOT / 'pokemon_sun_ptbr/tools'))
from text_codec import parse_string, inspect_branches, control_signature, render_units
from text_policy import violations, POLICY


def sha(value):
    return hashlib.sha256(value if isinstance(value, bytes) else value.encode('utf-8')).hexdigest()


def git(*args):
    return subprocess.check_output(['git', '-C', str(ROOT), *args])


def from_base(path):
    return json.loads(git('show', f'{BASE}:{path}'))


def load(path):
    return json.loads(Path(path).read_text(encoding='utf-8-sig'))


def address_key(value):
    parts = value.split('/')
    return (parts[0], *map(int, parts[1:]))


def expanded_index(data):
    out, duplicates = {}, []
    for bank, groups in data['indice_por_banco'].items():
        for decision, ranges in groups.items():
            for token in ranges.split(','):
                if not token:
                    continue
                span = [int(i) for i in token.split('-')]
                for i in range(span[0], span[-1] + 1):
                    key = f'{bank}/{i}'
                    if key in out:
                        duplicates.append(key)
                    out[key] = decision
    return out, duplicates


def structural(source, target):
    result = {}
    try:
        original_units = parse_string(source)
        target_units = parse_string(target)
        result.update(
            parse_original=True, parse_alvo=True,
            assinatura_controles_igual=control_signature(original_units) == control_signature(target_units),
            ramos_original=inspect_branches(original_units),
            ramos_alvo=inspect_branches(target_units),
            alvo_nfc=not violations(target),
            palavras_utf16_original=len(original_units), palavras_utf16_alvo=len(target_units),
            roundtrip_notacao_original=render_units(original_units)['text'] == source,
            roundtrip_notacao_alvo=render_units(target_units)['text'] == target,
            escapes_iguais=re.findall(r'\\[ncr]', source) == re.findall(r'\\[ncr]', target),
        )
    except (ValueError, KeyError, TypeError) as exc:
        result['erro'] = str(exc)
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--acervo', type=Path, required=True)
    args = parser.parse_args()
    history_paths = {
        'consolidacao70': args.acervo / 'Pokemon_Sun_PTBR_Rodada_70_Consolidacao.json',
        'fila71': args.acervo / 'Pokemon_Sun_PTBR_Rodada_71_Fila_Preparada.json',
        'registro71': args.acervo / 'Pokemon_Sun_PTBR_Rodada_71_Registro_Editorial.json',
        'corpus_historico_tsv': args.acervo / '01_registros_integral.tsv',
    }
    historical = {k: load(p) for k, p in history_paths.items() if p.suffix == '.json'}
    round72 = from_base('.editorial/rodadas/072/registro.json')
    index_data = from_base('.editorial/registro.json')
    index, index_duplicates = expanded_index(index_data)
    tree = {}
    for line in git('ls-tree', '-r', BASE, 'pokemon_sun_ptbr/translations').decode().splitlines():
        metadata, path = line.split('\t', 1)
        tree[path] = metadata.split()[2]
    corpus, banks, worktree_differences = {}, {}, []
    status_counts, policies, category_counts = Counter(), Counter(), Counter()
    bank_errors = []
    for path, blob in tree.items():
        raw = (ROOT / path).read_bytes()
        object_hash = hashlib.sha1(f'blob {len(raw)}\0'.encode() + raw).hexdigest()
        # Git checkout may convert line endings. Compare semantic JSON as well.
        data = json.loads(raw.decode('utf-8-sig'))
        if object_hash != blob and data != from_base(path):
            worktree_differences.append(path)
        key = f"{data['category']}/{data['bank']}/{data['subindex']}"
        banks[key] = {'path': path, 'blob_sha': blob, 'records': len(data['records']), 'source_sha256': data['source_sha256']}
        if [x['id'] for x in data['records']] != list(range(len(data['records']))):
            bank_errors.append(key)
        for row in data['records']:
            text_id = f"{key}/{row['id']}"
            if text_id in corpus:
                bank_errors.append(text_id)
            corpus[text_id] = row
            status_counts[row['status']] += 1
            policies[str(row.get('text_policy'))] += 1
            category_counts[data['category']] += 1
    if worktree_differences:
        raise RuntimeError('Corpus diverge semanticamente da base: ' + ', '.join(worktree_differences))

    decisions, rows, errors = round72['decisoes'], [], []
    decision_ids = [d['text_id'] for d in decisions]
    duplicate_ids = [k for k, count in Counter(decision_ids).items() if count != 1]
    for number, decision in enumerate(decisions):
        tid = decision['text_id']
        bank = tid.rsplit('/', 1)[0]
        current = corpus.get(tid)
        row = {'text_id': tid, 'ponteiro_decisao': f'/decisoes/{number}', 'decisao_historica': decision['decisao'],
               'commit_base': BASE, 'blob_sha': banks.get(bank, {}).get('blob_sha'), 'endereco_valido': current is not None}
        if current:
            row.update(
                original_coincide=current['source'] == decision['source'],
                alvo_coincide=current['target'] == decision['target'],
                caminho_coincide=decision['base']['path'] == banks[bank]['path'],
                blob_coincide=decision['base']['blob_sha'] == banks[bank]['blob_sha'],
                sha256_original_utf8=sha(current['source']), sha256_alvo_utf8=sha(current['target']),
                indice_cumulativo_coincide=index.get(tid) == f"72:{decision['decisao']}",
                justificativa_presente=bool(decision.get('justificativa', '').strip()),
                validacao_estrutural=structural(current['source'], current['target']),
            )
            if 'proposta' in decision:
                row['sha256_proposta_utf8'] = sha(decision['proposta'])
                row['validacao_proposta'] = structural(current['source'], decision['proposta'])
            if bank == 'game_text/38/0':
                branches = row['validacao_estrutural'].get('ramos_alvo', [])
                row['ramos_coincidem_bancos36_37'] = (
                    len(branches) == 1 and branches[0]['alternatives'] == [
                        corpus[f"game_text/{b}/0/{current['id']}"]['target'] for b in (36, 37)])
            row['afirmacoes_estruturais_historicas_coincidem'] = (
                decision['validacao']['escapes_iguais'] == row['validacao_estrutural'].get('escapes_iguais'))
            for field in ('original_coincide', 'alvo_coincide', 'caminho_coincide', 'blob_coincide', 'indice_cumulativo_coincide',
                          'justificativa_presente', 'afirmacoes_estruturais_historicas_coincidem'):
                if not row[field]:
                    errors.append({'text_id': tid, 'checagem': field})
            structure = row['validacao_estrutural']
            if 'erro' in structure or not structure.get('assinatura_controles_igual') or not structure.get('alvo_nfc'):
                errors.append({'text_id': tid, 'checagem': 'codec_ou_nfc'})
        else:
            errors.append({'text_id': tid, 'checagem': 'endereco_inexistente'})
        row['aprovacao_linguistica_inferida_pela_automacao'] = False
        row['runtime_tested'] = False
        rows.append(row)

    prior = set(historical['consolidacao70']['indice_decisoes_anteriores'])
    d71 = {d['text_id'] for d in historical['registro71']['decisoes']}
    q71 = {d['text_id'] for d in historical['fila71']['registros']}
    residual71 = q71 - d71
    triage72 = {d['text_id'] for d in round72['triagem']}
    priority_banks = {f'game_text/{b}/0' for b in (35, 38, 55, 96, 112, 113, 114, 116, 118)}
    reconstructed = {t for t in corpus if t.rsplit('/', 1)[0] in priority_banks} - (prior | d71)
    extra = reconstructed - residual71
    q70 = historical['consolidacao70']['fila_pendente']
    extra_details = [
        {'text_id': d['text_id'], 'posicao_fila70_base1': i + 1, 'ponteiro_fila70': f'/fila_pendente/{i}',
         'categoria_fila70': d['categoria'], 'complexidade_fila70': d['complexidade_estimativa'],
         'motivo_ausencia_fila71': 'Posição posterior ao corte de 1.300 registros; não era parte da fila selecionada.',
         'sha256_original_utf8': sha(corpus[d['text_id']]['source']), 'sha256_alvo_utf8': sha(corpus[d['text_id']]['target'])}
        for i, d in enumerate(q70) if d['text_id'] in extra]
    with history_paths['corpus_historico_tsv'].open(encoding='utf-8-sig', newline='') as f:
        historical_tsv = list(csv.DictReader(f, delimiter='\t'))
    status_differences = []
    for old in historical_tsv:
        tid = '/'.join(old[k] for k in ('categoria', 'banco', 'subindice', 'id'))
        if tid in corpus and old['estado_anterior'] != corpus[tid]['status']:
            status_differences.append({'text_id': tid, 'status_tsv': old['estado_anterior'], 'status_atual': corpus[tid]['status'],
                                      'sha256_original_tsv': old['sha256_original_utf8'], 'sha256_original_atual': sha(corpus[tid]['source']),
                                      'sha256_alvo_tsv': old['sha256_json_alvo_utf8'], 'sha256_alvo_atual': sha(corpus[tid]['target'])})
    proposal_audits = []
    for decision in decisions:
        if decision['decisao'] != 'PROPOSTA_NAO_LIBERADA':
            continue
        tid = decision['text_id']
        patterns = ('Bomba Ima', 'Bomba Ímã', 'Magnet Bomb') if tid.endswith('/443') else ('A Prova de Calor', 'À Prova de Calor', 'Heatproof')
        occurrences = [{'text_id': t, 'campos': [field for field in ('source', 'target') if any(p in r[field] for p in patterns)]}
                       for t, r in corpus.items() if any(p in r[field] for p in patterns for field in ('source', 'target'))]
        name = 'ímã' if tid.endswith('/443') else 'à prova de'
        proposal_audits.append({
            'text_id': tid, 'original': decision['source'], 'alvo_esperado': decision['target'], 'alvo_proposto': decision['proposta'],
            'sha256_original_utf8': sha(decision['source']), 'sha256_alvo_utf8': sha(decision['target']),
            'sha256_proposta_utf8': sha(decision['proposta']),
            'resultado': 'CORRECAO_ORTOGRAFICA_SUSTENTADA_COM_PENDENCIAS', 'estado_compatibilidade': 'PROPOSTA_NAO_LIBERADA',
            'validacao_linguistica': 'REALIZADA_NO_ESCOPO_ORTOGRAFICO', 'liberada': False,
            'justificativa_auditor': (
                'Magnet identifica o objeto magnético: a grafia brasileira ímã exige acento agudo no i e til no a. A proposta restaura ambos sem alterar letras-base ou comprimento UTF-16. A fonte comunitária de Pokémon GO não estabelece, sozinha, adoção oficial em Sun.'
                if name == 'ímã' else
                'O nome funciona como locução adjetiva que qualifica a resistência ao calor. A expressão à prova de recebe crase; a proposta coincide com o campo pt do glossário histórico, cujo rendered_pt perdeu o acento. A correção não afirma imunidade nem altera a descrição mecânica.'),
            'classificacao_evidencia': 'D', 'escopo_classificacao': 'Decisão editorial ortográfica; referências linguísticas externas não são oficialidade Pokémon.',
            'fontes': [{'url': 'https://www.dicio.com.br/ima-2/' if name == 'ímã' else 'https://www12.senado.leg.br/manualdecomunicacao/verbetes-acessorio/locucoes-em-que-ocorre-crase',
                        'consultada_em': DATE, 'tipo': 'referencia_linguistica',
                        'sustenta': 'grafia brasileira do objeto magnético' if name == 'ímã' else 'crase na locução à prova de'}],
            'fonte_terminologica_historica': decision.get('glossario'),
            'validacao_estrutural': structural(decision['source'], decision['proposta']),
            'ocorrencias_relacionadas': occurrences,
            'dependencias': ['game_text/112/0/443', 'pokemon_sun_ptbr/glossary.json'] if name == 'ímã' else ['game_text/97/0/85', 'pokemon_sun_ptbr/glossary_abilities_forms.json'],
            'pendencias': ['Nomenclatura oficial brasileira específica não confirmada.', 'Renderização dos diacríticos e layout ainda sem teste visual.', 'Implementação depende da autorização e da conferência do alvo esperado.'],
            'layout_pendente': True, 'runtime_tested': False, 'auditor': 'auditoria_rodada72',
        })
    sample_notes = {
        'game_text/38/0/0': 'Nenhum denota ausência de item nas duas alternativas; os ramos são confrontados com bancos36/37 e comprimentos reais pelo codec.',
        'game_text/114/0/201': 'One form / Forma única conserva o rótulo genérico; endereço não deve ser confundido com espécie ou prova de disponibilidade.',
        'game_text/114/0/351': 'Normal permanece Normal; forma alternativa permanece dependente da identificação no banco de formas.',
        'game_text/114/0/678': 'Male / Macho designa sexo do Pokémon, não gênero do jogador; par complementar Fêmea no ID1004.',
        'game_text/114/0/841': 'Mega Aerodactyl preserva literalmente o nome próprio e prefixo; isso não comprova obtenção em Sun.',
        'game_text/114/0/842': 'Mega Mewtwo X preserva o discriminador X e difere do Y no registro seguinte.',
        'game_text/114/0/843': 'Mega Mewtwo Y preserva o discriminador Y em correspondência com o original.',
        'game_text/114/0/845': 'Forma única repete o mesmo par do ID201; repetição verificada deterministicamente, sem converter em leitura individual de todas as ocorrências.',
        'game_text/114/0/924': 'Arceus permanece nome próprio; repetir o nome não identifica tipo nem disponibilidade da forma.',
        'game_text/114/0/957': 'Genesect permanece nome próprio; revisão não atribui disponibilidade no jogo.',
        'game_text/114/0/1004': 'Female / Fêmea é rótulo de sexo; contraparte contextual do ID678.',
        'game_text/114/0/1017': 'Mega Diancie mantém prefixo e espécie; confirmação de disponibilidade é tarefa distinta.',
        'game_text/118/0/0': 'Completion / Progresso funciona como título associado aos contadores da Pokédex; conclusão definitiva exige observação da tela.',
        'game_text/118/0/4': 'Pokédex de Alola preserva o nome regional e a relação genitiva; subíndices das ilhas são paralelos.',
        'game_text/118/0/23': 'Macho/Fêmea nos IDs23/24 mantêm rótulos de sexo do espécime.',
        'game_text/118/0/36': 'Vive em outra ilha conserva a indicação de habitat; não identifica uma ilha específica ausente do original.',
        'game_text/118/0/42': 'A negativa e condição de captura para o QR são preservadas; pega/captura tem variação de registro que precisa ser harmonizada com95/96.',
        'game_text/118/0/45': 'A variável PKNAME continua sujeito dos dados incluídos; a inclusão futura na Pokédex é conservada.',
        'game_text/118/0/48': 'Pergunta sobre atribuição de apelido mantém PKNICK; ausência de artigo antes do nome evita pressupor gênero.',
        'game_text/118/0/55': 'Seleção recai sobre Pokémon já na equipe, coerente com o fluxo53–58; teste visual deve confirmar seleção e substituição.',
        'game_text/118/0/57': 'PKNICK0000 entra na equipe e PKNICK0001 vai à Caixa; nenhuma inversão das variáveis.',
        'game_text/118/0/59': 'it é explicitado como item, conservando a escolha entre Bolsa e Caixa nos60/61; ITEM2 e cor preservados.',
        'game_text/118/0/66': 'Item retirado preserva o resultado da remoção e o ITEM2, evitando gênero fixo do item.',
        'game_text/118/0/79': 'Ordenação pesado→leve é inversa do ID80; sentidos das setas preservados.',
        'game_text/118/0/82': 'Ordenação baixo→alto é inversa do ID81; dimensão é altura, coerente com26.',
        'game_text/118/0/94': 'Brilhante é tradução editorial provisória de Shiny; falta uma fonte terminológica brasileira específica e revisão das ocorrências cruzadas.',
        'game_text/118/0/102': 'A pergunta conserva sair sem salvar alterações, mas a quebra original foi removida; layout permanece bloqueado para aprovação final.',
        'game_text/118/0/105': 'A justificativa Pokémon especial continua ligada à ausência de QR; não inventar restrição adicional.',
        'game_text/118/0/108': 'A condição trocar esse Pokémon e a consequência impedir continuação da aventura estão preservadas; contexto de uso requer tela/evento.',
        'game_text/116/0/803': 'Gênio corresponde ao ser mítico Djinn; ID803 neste banco é uma entrada de categoria e não prova de espécie nacional803.',
        'game_text/55/0/0': 'Egg / Ovo é marcador no banco de nomes; não contabilizar como espécie.',
    }
    sample = [{'text_id': tid, 'observacao': note, 'estado_mantido': 'MANTER_PROVISORIAMENTE', 'aprovacao_definitiva': False}
              for tid, note in sample_notes.items()]
    evidence = [{'nome': p.name, 'sha256_arquivo': sha(p.read_bytes()), 'bytes': p.stat().st_size} for p in history_paths.values()]
    old_tsv_counts = Counter(r['estado_anterior'] for r in historical_tsv)
    missing_registry = sorted(set(index) - set(corpus), key=address_key)
    stage_counts = dict(Counter(d['decisao'] for d in decisions))
    report = {
        'schema': 1, 'rodada': 72, 'data': DATE, 'auditor': 'auditoria_rodada72', 'commit_base': BASE,
        'tipo': 'AUDITORIA_DA_BASE_716_SEM_NOVAS_FORMALIZACOES',
        'fontes_locais': evidence,
        'corpus': {'total': len(corpus), 'por_categoria': dict(category_counts), 'bancos': len(banks),
                   'bancos_com_registros': sum(b['records'] > 0 for b in banks.values()), 'status_atuais': dict(status_counts),
                   'status_tsv_historico': dict(old_tsv_counts), 'diferencas_status': status_differences,
                   'politica_ativa': POLICY, 'rotulos_politica_por_registro': dict(policies),
                   'nota_status': 'O rótulo de idioma em game_text/51/0/8 passou de preservado para revisado. O TSV histórico tem 32.780 revisados e 11.262 preservados.',
                   'identidade': {'declarada': 'Pokémon Sun (USA)', 'title_id': '0004000000164800', 'product_code': 'CTR-P-BNDA',
                                 'evidencias': ['LEIAME.txt', 'pokemon_sun_ptbr/LEIAME.txt', 'pokemon_sun_ptbr/tools/build_mod.py'],
                                 'confirmacao_criptografica_ROM': False, 'versao_atualizacao_instalada_verificada': False,
                                 'limite': 'Metadados e corpus conferidos; originais GARC ausentes impedem confirmação binária da edição e versão.'}},
        'indice': {'documentados': len(index), 'duplicados': index_duplicates, 'enderecos_inexistentes': missing_registry,
                   'uniao70_71_72_confere': set(index) == prior | d71 | set(decision_ids),
                   'documentados_antes72': len(prior | d71), 'novos72': len(set(decision_ids) - (prior | d71)),
                   'sobreposicao72_com_anteriores': sorted(set(decision_ids) & (prior | d71), key=address_key)},
        'reconciliacao54': {'estado': 'RESOLVIDA_POR_RECONSTRUCAO_EXATA', 'fila71_igual_primeiros1300_fila70': historical['fila71']['registros'] == q70[:1300],
                           'fila71': len(q71), 'decisoes71': len(d71), 'residual71': len(residual71),
                           'ausentes_nove_bancos_antes72': len(reconstructed), 'diferenca': len(extra),
                           'residual71_nao_coberto_pela_retomada': sorted(residual71 - reconstructed, key=address_key),
                           'retomada72_confere': reconstructed == set(decision_ids) | triage72,
                           'explicacao': 'A fila da rodada 71 tinha limite de 1.300 entradas e saldo de 983. A retomada cobriu nove bancos e incluiu mais 54 endereços após o corte. São 39 da Pokédex nas posições 1.301 a 1.339 e 15 marcadores nas posições 1.791 a 1.991. Nenhum endereço do saldo se perdeu.',
                           'extras': extra_details},
        'resumo_validacao': {'decisoes_auditadas_deterministicamente': len(rows), 'por_decisao': stage_counts,
                             'duplicados_rodada': duplicate_ids, 'erros': errors, 'bancos_com_erros_ids': bank_errors,
                             'codec_parse_e_controles_ok': sum(r.get('validacao_estrutural', {}).get('assinatura_controles_igual', False) for r in rows),
                             'escapes_iguais': sum(r.get('validacao_estrutural', {}).get('escapes_iguais', False) for r in rows),
                             'excecoes_escapes': [r['text_id'] for r in rows if not r.get('validacao_estrutural', {}).get('escapes_iguais', False)],
                             'novas_formalizacoes': 0, 'aprovacoes_definitivas': 0, 'testes_em_jogo': 0},
        'avaliacao_qualidade': {'conclusao': '716 formalizações documentais confirmadas; nenhuma conversão para aprovação editorial.',
                               'limite_semantico': 'A validação integral automatizada não é leitura semântica individual. A amostra editorial abaixo e as duas propostas têm observações próprias.',
                               'justificativas_genericas': 'As famílias de comparação de glossário sustentam a existência de pendência, não oficialidade ou revisão linguística concluída. Manutenções de interface contêm fórmulas genéricas e permanecem provisórias.',
                               'amostragem': {'criterio': 'Estratificada pelos bancos38,114,118,116,55 e por ramos, nomes próprios, formas, variáveis, ordenação e casos terminológicos. Autor/complexidade não foram registrados na base, logo não podem ser estratos afirmados.',
                                              'quantidade': len(sample), 'registros': sample},
                               'pendencias_destacadas': [{'text_id': 'game_text/118/0/94', 'tipo': 'TERMINOLOGICA', 'motivo': 'Brilhante/Shiny requer nomenclatura brasileira comprovada e ocorrências cruzadas.'},
                                                       {'text_id': 'game_text/118/0/102', 'tipo': 'LAYOUT', 'motivo': 'Quebra de linha do original ausente no alvo; já reconhecida no registro histórico.'}],
                               'novos_defeitos_semanticos_confirmados_na_amostra': 0},
        'propostas_auditadas': proposal_audits, 'registros': rows,
        'ferramentas': [{'path': p, 'blob_sha': git('rev-parse', f'{BASE}:{p}').decode().strip(), 'sha256_worktree': sha((ROOT / p).read_bytes())}
                        for p in ['pokemon_sun_ptbr/tools/text_codec.py', 'pokemon_sun_ptbr/tools/text_policy.py', 'pokemon_sun_ptbr/tools/build_mod.py', 'pokemon_sun_textos/tools/decode_text.py']],
        'nao_executado': ['Reconstrução GARC: originais não disponibilizados no checkout.', 'Validação binária: nenhum binário reconstruído.', 'Emulador, layout e fonte de caracteres.', 'Confirmação direta de todas as fontes terminológicas históricas.'],
    }
    output = ROOT / '.editorial/rodadas/072/auditoria_base_2026-12-13.json'
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(report, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    print(json.dumps({'output': output.relative_to(ROOT).as_posix(), 'sha256': sha(output.read_bytes()),
                      'resumo': report['resumo_validacao'], 'discrepancia54_resolvida': len(extra) == 54,
                      'indice_documentados': len(index), 'status_atuais': dict(status_counts)}, ensure_ascii=False, indent=2))
    if (errors or duplicate_ids or index_duplicates or missing_registry or bank_errors
            or worktree_differences or not report['indice']['uniao70_71_72_confere']
            or not report['reconciliacao54']['fila71_igual_primeiros1300_fila70']
            or reconstructed != set(decision_ids) | triage72 or residual71 - reconstructed
            or len(extra) != 54 or len(extra_details) != 54 or len(rows) != 716):
        raise SystemExit(1)


if __name__ == '__main__':
    main()
