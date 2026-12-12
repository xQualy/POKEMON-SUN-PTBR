"""Preserve the inspected technical placeholders in the Sun move description bank."""
from workbench import read, apply, bank_path


def main():
    rows = read(bank_path('game_text', 112))['records']
    updates = []
    # Each alternate Z-Move slot below contains exactly this technical marker,
    # not a player-facing description to invent or copy from its adjacent slot.
    for ident in range(623, 658, 2):
        row = rows[ident]
        assert row['source'] == 'Dummy Data', ident
        if row['status'] != 'pending':
            continue
        updates.append({
            'id': ident,
            'source': row['source'],
            'target': row['source'],
            'status': 'preserved',
            'reason': 'Marcador tecnico literal Dummy Data preservado apos leitura individual do slot alternativo de Movimento Z; a fonte nao contem descricao de golpe nesta entrada.',
        })
    apply('game_text', 112, updates)
    print('Technical placeholders preserved:', len(updates))


if __name__ == '__main__':
    main()
