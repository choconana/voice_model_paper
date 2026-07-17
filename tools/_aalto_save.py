"""Save the Brandner MPS PDF."""
from pathlib import Path
import requests

HEADERS = {'User-Agent': 'Mozilla/5.0'}
url = 'https://aaltodoc.aalto.fi/server/api/core/bitstreams/8578ee58-a18f-4564-b5d1-aab0d327b683/content'
r = requests.get(url, headers=HEADERS, timeout=120, allow_redirects=True)
print(f'status={r.status_code} ct={r.headers.get("Content-Type")[:30]} len={len(r.content)} magic={r.content[:8]}')
if r.content[:4] == b'%PDF':
    out = Path(__file__).parent.parent / 'notes' / '_pdfs' / 'access2023phonation_mps.pdf'
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_bytes(r.content)
    print(f'SAVED {out} {len(r.content)/1024:.0f} KB')
else:
    print('NOT PDF')
