import json, sys
sys.stdout.reconfigure(encoding='utf-8')

# 已知目标 - 查 aaen2021 deconstructing
def parse(p):
    with open(p) as f: return json.load(f)

# 1. aaen2021 deconstructing (DOI 已查)
p1 = r'C:\Users\Administrator\.cursor\projects\d-projects-codes-voice-models\agent-tools\0c8b502f-8faa-4007-951c-666ff887ff0f.txt'
d = parse(p1)
r = d['results'][0] if 'results' in d else d
print('=== aaen2021 deconstructing_timbre ===')
print('Title:', r['title'])
print('Year:', r['publication_year'])
print('OpenAlex:', r['id'])
print('DOI:', r['doi'])
print('OA:', r.get('open_access'))
print('Best OA:', r.get('best_oa_location'))
print('Locations:')
for loc in r.get('locations', []):
    src = loc.get('source', {}).get('display_name') if loc.get('source') else '?'
    v = loc.get('version', '?')
    is_oa = loc.get('is_oa')
    pdf = loc.get('pdf_url')
    land = loc.get('landing_page_url')
    if pdf or 'au.dk' in (land or ''):
        print(f"  - is_oa={is_oa} v={v} src={src}  pdf={pdf}  landing={land}")
print()

# 2. Aaen 作者页 - 找 leppavuori 共同作者 / MRI 论文
p2 = r'C:\Users\Administrator\.cursor\projects\d-projects-codes-voice-models\agent-tools\2c8ed177-14b6-40fc-b744-91123e0cc404.txt'
d = parse(p2)
print('=== Aaen 2021 papers ===')
for r in d['results']:
    title = r.get('title','')[:80]
    if 'timbre' in title.lower() or 'deconstruct' in title.lower() or 'density' in title.lower() or 'extreme' in title.lower() or 'tilt' in title.lower() or 'coloring' in title.lower() or 'timb' in title.lower():
        print(f"  - {r['publication_year']} | {title}")
        print(f"    DOI: {r.get('doi')}")
        print(f"    OA: {r.get('open_access',{}).get('oa_status')} -> {r.get('open_access',{}).get('oa_url')}")
print()

# 3. Sadolin 作者页 - 找 Leppavuori 合作
p3 = r'C:\Users\Administrator\.cursor\projects\d-projects-codes-voice-models\agent-tools\df893d69-d94a-4927-913c-dc2117eef7c7.txt'
d = parse(p3)
print('=== Sadolin papers (search for Leppavuori / MRI) ===')
for r in d['results']:
    authors = ', '.join(a['author']['display_name'] for a in r.get('authorships',[])[:6])
    title = r.get('title','')[:60]
    if 'lepp' in authors.lower() or 'mri' in (r.get('title','') or '').lower() or 'magnetic' in (r.get('title','') or '').lower():
        print(f"  - {r['publication_year']} | {title}")
        print(f"    DOI: {r.get('doi')}")
        print(f"    Authors: {authors}")
        print(f"    OA: {r.get('open_access',{}).get('oa_status')} -> {r.get('open_access',{}).get('oa_url')}")
        for loc in r.get('locations',[]):
            pdf = loc.get('pdf_url')
            land = loc.get('landing_page_url')
            if pdf or 'au' in (land or '') or 'oulu' in (land or ''):
                print(f"      loc pdf={pdf} land={land}")
        print()