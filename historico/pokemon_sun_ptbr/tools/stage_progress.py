"""Count saved translation coverage once per completed drafting batch."""
from workbench import progress, ROOT, read, write

def record(label):
    p=progress(); c=p['counts']
    translated=c.get('translated',0)+c.get('reviewed',0)
    denominator=p['total']-c.get('preserved',0)
    record={'stage':label,'translated_or_reviewed':translated,'translatable_current':denominator,
            'translation_percent':round(100*translated/denominator,2),
            'preserved':c.get('preserved',0),'counts':c,
            'note':'Traducao salva inclui rascunhos. Exclui entradas preservadas; nao indica revisao final ou mod pronto.'}
    path=ROOT/'reports/stage_progress.json'
    history=read(path) if path.exists() else []
    history.append(record);write(path,history)
    print(f'Traducao salva: {record["translation_percent"]:.2f}% ({translated}/{denominator}).')
    return record

if __name__=='__main__':
    import sys
    record(' '.join(sys.argv[1:]) or 'Checkpoint')
