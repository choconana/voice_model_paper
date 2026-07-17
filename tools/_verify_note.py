import sys
from pathlib import Path
p = Path(sys.argv[1])
text = p.read_text(encoding='utf-8')
lines = text.split('\n')
print(f'FILE: {p.name}')
print(f'Total lines: {len(lines)}')
print(f'Total chars: {len(text)}')
print('---FIRST 5 LINES---')
for l in lines[:5]:
    print(l)
print('---LAST 3 LINES---')
for l in lines[-3:]:
    print(l)