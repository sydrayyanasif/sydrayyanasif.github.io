"""Check the pinned research tables and the selected portfolio metrics."""
import csv
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sources = json.loads((ROOT / 'sources.json').read_text(encoding='utf-8'))
tables = {}
for name, source in sources.items():
    path = ROOT / (name + '.csv')
    assert hashlib.sha256(path.read_bytes()).hexdigest() == source['sha256'], name
    with path.open(encoding='utf-8-sig', newline='') as stream:
        tables[name] = list(csv.DictReader(stream))


def row(name, **conditions):
    matches = [r for r in tables[name] if all(r[k] == v for k, v in conditions.items())]
    assert len(matches) == 1, (name, conditions)
    return matches[0]


llm = 'llm-evaluation-lab'
assert f"{float(row(llm, group='Original', detector='length_only')['AUC']):.3f}" == '0.970'
assert f"{float(row(llm, group='Matched', detector='length_only')['AUC']):.3f}" == '0.500'
streaming = 'streaming-ml-platform'
assert f"{float(row(streaming, policy='Every 4000')['MAE']):.2f}" == '2.04'
assert f"{float(row(streaming, policy='Every 250')['MAE']):.2f}" == '1.71'
assert f"{float(row(streaming, policy='Frozen')['MAE']):.2f}" == '12.42'
for method, expected in [('Hybrid', 11), ('Keyword', 2)]:
    matches = [r for r in tables['LocalMind'] if r['method'] == method and r['group'] == 'Paraphrase']
    assert len(matches) == 12
    assert sum(bool(r['rank']) and 0 < int(r['rank']) <= 3 for r in matches) == expected
for model, expected in [('UNet', '0.686'), ('Threshold', '0.726')]:
    values = [float(r['Dice']) for r in tables['medvision-segmentation'] if r['model'] == model]
    assert f'{sum(values) / len(values):.3f}' == expected
print('Pinned research tables and selected metrics verified.')
