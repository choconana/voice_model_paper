"""Search Aarhus Pure for PDF versions via websearch→file pattern probing."""
from pathlib import Path
import requests
import re

HEADERS = {'User-Agent': 'Mozilla/5.0'}

# Aarhus Pure URL pattern — files have numbers like 134874874, 134875241
# Try probing for common Aarhus pure publication ID patterns by guessing some
# But this is costly. Instead use search of arXiv / OSF etc.

DOIs = [
    '10.1016/j.jvoice.2017.12.020',  # aaen2017rough
    '10.1016/j.jvoice.2019.09.001',  # aaen2019air
    '10.1016/j.jvoice.2021.11.010',  # aaen2021extreme
    '10.1016/j.jvoice.2022.05.002',  # aaen2022extreme_health
    '10.1016/j.jvoice.2024.03.039',  # aaen2024timbre
    '10.1159/000542842',             # aaen2024density
    '10.1044/2024_persp-24-00140',   # aaen2024taxonomy
]

for d in DOIs:
    # Try BASE search
    r = requests.get(
        f'https://api.base-search.net/json?query=doi:{d}&rows=3&fl=link,url,fulltextLink,dcterms:title',
        headers=HEADERS, timeout=20
    )
    try:
        d_data = r.json().get('response',{})
        docs = d_data.get('docs', [])
        for doc in docs:
            url = doc.get('fulltextLink') or doc.get('link','')
            print(f'  BASE {d}: {url[:100]}')
        if not docs:
            print(f'  BASE {d}: (no result)')
    except Exception as e:
        print(f'  BASE {d}: ERR {e}')

    # Try OpenAlex's primary_location's pdf_url OR landing url
    r = requests.get(f'https://api.openalex.org/works/doi:{d}', headers=HEADERS, timeout=20)
    try:
        data = r.json()
        locs = data.get('locations',[])
        for L in locs[:6]:
            src = L.get('source') or {}
            purl = L.get('pdf_url') or L.get('landing_page_url') or ''
            sname = src.get('display_name','') if isinstance(src, dict) else ''
            if purl:
                print(f'  OA {d}: [{sname[:30]}] {L.get("is_oa")} {purl[:90]}')
        print(f'  --')
    except Exception as e:
        print(f'  OA {d}: ERR {e}')
