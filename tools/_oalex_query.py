"""
_oalex_query.py — query OpenAlex for OA PDF URLs for all 8 target DOIs.
"""
import requests
import json

HEADERS = {'User-Agent': 'Mozilla/5.0'}

DOIS = [
  '10.1016/j.jvoice.2017.12.020',
  '10.1016/j.jvoice.2019.09.001',
  '10.1016/j.jvoice.2021.11.010',
  '10.1016/j.jvoice.2022.05.002',
  '10.1016/j.jvoice.2024.03.039',
  '10.1159/000542842',
  '10.1044/2024_persp-24-00140',
  '10.1109/ACCESS.2023.3260187',
]

for d in DOIS:
    r = requests.get(f'https://api.openalex.org/works/doi:{d}', headers=HEADERS, timeout=30)
    try:
        data = r.json()
        title = data.get('title','?')
        locs = data.get('locations',[])
        print(f'\nDOI: {d}')
        print(f'  title: {title[:80]}')
        print(f'  best_oa_location: {data.get("best_oa_location")}')
        # look through all locations for pdf urls
        seen = set()
        for L in locs[:6]:
            src = L.get('source') or {}
            sname = src.get('display_name','') if isinstance(src, dict) else ''
            purl = L.get('pdf_url') or L.get('landing_page_url') or ''
            if purl and purl not in seen:
                print(f'  [{sname[:30]}] oa={L.get("is_oa")} {L.get("pdf_url")} <{L.get("landing_page_url","")}>')
                seen.add(purl)
        # cited_by_count
        print(f'  cited_by_count: {data.get("cited_by_count")}')
    except Exception as e:
        print(f'doi {d}: ERR {e}')
