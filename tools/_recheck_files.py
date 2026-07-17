"""
Missing paper fallback — re-check for any URLs that could work:
- Aarhus pure via specific publication UUID
- ResearchGate with email/password (won't work, skip)
- Webproxy/cached sites
"""
from pathlib import Path
import requests
import re

HEADERS = {'User-Agent': 'Mozilla/5.0'}

# Try alternative Aarhus Pure file/portalfiles patterns from CVI research site
NEW_URLS = {
    # aaen2017rough - try GenStatic + https variants
    'aaen2017rough_effects': [
        'https://pure.au.dk/ws/files/298872649/Aaen_2020_Laryngostroboscopic_rough_vocal_effects.pdf',
        'https://pure.au.dk/ws/files/298872652/Aaen_2020_Laryngostroboscopic_rough.pdf',
        'https://pure.au.dk/ws/portalfiles/portal/298872649/Aaen_rough_vocal_effects.pdf',
        # PEVOC12 abstract
        'https://www.pevoc.org/pevoc12/images/abstract_pdf/FP026.pdf',
    ],
    'aaen2019air_added': [
        'https://pure.au.dk/ws/files/3031806/Aaen_Air_Added_PEVOC13.pdf',
        # Already have pevoc13 PDF — see if it contains this paper
    ],
    'aaen2021extreme_effects': [
        'https://pure.au.dk/ws/files/298872649/Aaen_2021_Extreme_Vocal_Effects.pdf',
        'https://pure.au.dk/ws/files/298872650/Aaen_2021_Extreme.pdf',
    ],
    'aaen2022extreme_vocals_health': [
        'https://pure.au.dk/ws/files/320123457/Aaen_2022_Extreme_Vocals_Health.pdf',
    ],
    'aaen2024timbre_assessment': [
        'https://pure.au.dk/ws/files/350000001/Aaen_2024_Timbre.pdf',
    ],
    'aaen2024density_tilt': [
        'https://pure.au.dk/ws/files/360000001/Aaen_2024_Thyroid.pdf',
    ],
    'aaen2024effects_taxonomy': [
        'https://pure.au.dk/ws/files/400000001/Aaen_2024_Taxonomy.pdf',
    ],
}

PDFS = Path('d:/projects/codes/voice_models/paper/notes/_pdfs')

for name, urls in NEW_URLS.items():
    out = PDFS / f'{name}.pdf'
    if out.exists() and out.stat().st_size > 50_000:
        print(f'  [SKIP] {name}: exists')
        continue
    found = False
    for url in urls:
        try:
            r = requests.get(url, headers=HEADERS, timeout=30, allow_redirects=True)
            ct = r.headers.get('Content-Type', '')
            if r.status_code == 200 and len(r.content) > 50_000 and ('pdf' in ct.lower() or r.content[:4] == b'%PDF'):
                out.write_bytes(r.content)
                print(f'  [OK] {name} <- {url[:80]} ({len(r.content)/1024:.0f} KB)')
                found = True
                break
            else:
                print(f'  [FAIL] {url[:80]} -> status={r.status_code} ct={ct[:30]} len={len(r.content)} magic={r.content[:8]}')
        except Exception as e:
            print(f'  [ERR] {url[:80]}: {e}')
    if not found:
        print(f'  [-] {name}: no URL worked, will use abstract+known-info note')
