import json, sys
sys.stdout.reconfigure(encoding='utf-8')

# 找 Leppavuori 合作 + 2021 MRI 论文
def parse(p):
    with open(p) as f: return json.load(f)

for label, p in [
    ('Sadolin p2', r'C:\Users\Administrator\.cursor\projects\d-projects-codes-voice-models\agent-tools\b8bec242-595f-498c-ba28-30a30231589e.txt'),
    ('Sadolin p1 (asc)', r'C:\Users\Administrator\.cursor\projects\d-projects-codes-voice-models\agent-tools\01d8fea2-2971-4970-8604-7825188878a1.txt'),
]:
    print('===', label, '===')
    d = parse(p)
    for r in d['results']:
        title = r.get('title','') or ''
        if 'mri' in title.lower() or 'magnetic' in title.lower() or 'lepp' in (','.join(a['author']['display_name'] for a in r.get('authorships',[]))).lower() or 'vocal tract dimension' in title.lower() or 'vocal mode' in title.lower() or 'phonation' in title.lower():
            authors = ', '.join(a['author']['display_name'] for a in r.get('authorships',[])[:5])
            print(f"  - {r['publication_year']} | {title[:90]}")
            print(f"    DOI: {r.get('doi')}  OpenAlex: {r.get('id')}")
            print(f"    Authors: {authors}")
            print(f"    OA: {r.get('open_access',{}).get('oa_status')} -> {r.get('open_access',{}).get('oa_url')}")
            for loc in r.get('locations',[]):
                pdf = loc.get('pdf_url')
                land = loc.get('landing_page_url')
                if pdf or land:
                    print(f"      loc pdf={pdf} land={land}")
            print()