"""Save PEVOC13 PDF + scan Crossref for resource links."""
from pathlib import Path
import requests
import json

HEADERS = {'User-Agent': 'Mozilla/5.0'}

# Save PEVOC13 PDF
url = 'https://www.pevoc.org/pevoc13/images/3031806_Pevoc_-_WEB.pdf'
r = requests.get(url, headers=HEADERS, timeout=120, allow_redirects=True)
if r.content[:4] == b'%PDF':
    out = Path('d:/projects/codes/voice_models/paper/notes/_pdfs/_pevoc13_web.pdf')
    out.write_bytes(r.content)
    print(f'Saved PEVOC13 {len(r.content)/1024:.0f} KB to {out.name}')

# Scan Crossref for OA resource links
for d in [
    '10.1016/j.jvoice.2017.12.020',
    '10.1016/j.jvoice.2019.09.001',
    '10.1016/j.jvoice.2021.11.010',
    '10.1016/j.jvoice.2022.05.002',
    '10.1016/j.jvoice.2024.03.039',
    '10.1159/000542842',
    '10.1044/2024_persp-24-00140',
]:
    try:
        r = requests.get(f'https://api.crossref.org/works/{d}', headers=HEADERS, timeout=20)
        msg = r.json().get('message', {})
        link = msg.get('link', [])
        for L in link:
            u = L.get('URL','')
            tag = L.get('content-type','')
            appl = L.get('intended-application','')
            if u and 'jvoice.org/article' not in u and 'sciencedirect' not in u.lower():
                print(f'  {d}: {tag[:20]} {appl[:20]} {u[:90]}')
        # also check if any ielx link
        issn = msg.get('ISSN', [])
        if not isinstance(issn, list):
            issn = [issn]
        cited = msg.get('is-referenced-by-count', 0)
        oa = msg.get('open-access', {})
        oa_type = oa.get('type') if isinstance(oa, dict) else None
        print(f'  -- {d}: issn={issn[:2]}, cited={cited}, oa={oa_type}\n')
    except Exception as e:
        print(f'  {d}: ERR {e}')
