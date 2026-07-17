"""Try alternate Aalto bitstream download URLs."""
import requests

HEADERS = {'User-Agent': 'Mozilla/5.0'}
for url in [
    'https://aaltodoc.aalto.fi/bitstreams/8578ee58-a18f-4564-b5d1-aab0d327b683/download',
    'https://aaltodoc.aalto.fi/server/api/core/bitstreams/8578ee58-a18f-4564-b5d1-aab0d327b683/content',
    'https://research.aalto.fi/en/publications/classification-of-phonation-modes-in-classical-singing-using-mod',
]:
    r = requests.get(url, headers=HEADERS, timeout=60, allow_redirects=True)
    ct = r.headers.get('Content-Type', '')
    print(f'{url[:90]}\n  status={r.status_code} ct={ct[:30]} len={len(r.content)} magic={r.content[:8]}')
