# Селезнев Александр | РПО 25/2
import csv
import sys
from statistics import mean

with open(sys.argv[1], encoding='utf-8-sig') as f:
    rows = list(csv.DictReader(f))
if not rows:
    raise ValueError('Нет данных')
values = []
for r in rows:
    adc, mv, alarm = (int(r[k]) for k in ('adc', 'mv', 'alarm'))
    assert 0 <= adc <= 1023 and mv == (adc * 5000 + 511) // 1023
    assert alarm == int(mv > 3000)
    values.append(mv)
print('min, mean, max (mV)', min(values), mean(values), max(values))
print('samples above threshold', sum(v > 3000 for v in values))
