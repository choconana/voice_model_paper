import sys
from pathlib import Path
p = Path(sys.argv[1])
text = p.read_text(encoding='utf-8')
lines = text.split('\n')
with open(r'D:\projects\codes\voice_models\paper\tools\_verify_out.txt','w',encoding='utf-8') as f:
    f.write(f'FILE: {p.name}\n')
    f.write(f'Total lines: {len(lines)}\n')
    f.write(f'Total chars: {len(text)}\n')
    f.write('---FIRST 5 LINES---\n')
    for l in lines[:5]:
        f.write(l+'\n')
    f.write('---LAST 3 LINES---\n')
    for l in lines[-3:]:
        f.write(l+'\n')
print('WROTE')