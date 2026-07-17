"""Quick probes for IEEE Access alternative article numbers (Brandner 2023 phonation MPS)."""
import requests

HEADERS = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 '
                         '(KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'}

# Find the right articleNumber for the access paper; scan likely candidates
for arn in [10105993, 10078264, 10043839, 10043718, 10043822, 10043852, 10043718, 10043699, 10043500]:
    url = f'https://ieeexplore.ieee.org/stamp/stamp.jsp?tp=&arnumber={arn}'
    r = requests.get(url, headers=HEADERS, timeout=60, allow_redirects=True)
    ct = r.headers.get('Content-Type','')
    print(f'{arn}: status={r.status_code} ct={ct[:30]} len={len(r.content)}')
