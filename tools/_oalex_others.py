import json, sys
sys.stdout.reconfigure(encoding='utf-8')

def parse(p):
    with open(p) as f: return json.load(f)

for label, p in [
    ('TechSinger', r'C:\Users\Administrator\.cursor\projects\d-projects-codes-voice-models\agent-tools\dc5b4848-4b81-44cf-957a-2d262053483a.txt'),
    ('VocalSet',    r'C:\Users\Administrator\.cursor\projects\d-projects-codes-voice-models\agent-tools\91be5129-d1e5-42e2-91e2-356f1fc37c30.txt'),
]:
    print('===', label, '===')
    d = parse(p)
    for r in d['results'][:3]:
        title = r.get('title','') or ''
        print(f"  - {r['publication_year']} | {title[:90]}")
        print(f"    OpenAlex: {r.get('id')}  DOI: {r.get('doi')}")
        print(f"    OA: {r.get('open_access',{}).get('oa_status')} -> {r.get('open_access',{}).get('oa_url')}")
        for loc in r.get('locations',[]):
            pdf = loc.get('pdf_url')
            land = loc.get('landing_page_url')
            if pdf or land:
                print(f"      loc pdf={pdf} land={land}")
        print()

# Humphrey 单独搜
import urllib.request, urllib.parse
q = urllib.parse.urlencode({'filter': 'title.search:Introduction Signal Processing Singing-Voice Analysis'})
url = 'https://api.openalex.org/works?' + q
with urllib.request.urlopen(url) as resp:
    d = json.loads(resp.read())
print('=== Humphrey ===')
for r in d['results'][:3]:
    title = r.get('title','') or ''
    print(f"  - {r['publication_year']} | {title[:90]}")
    print(f"    OpenAlex: {r.get('id')}  DOI: {r.get('doi')}")
    print(f"    OA: {r.get('open_access',{}).get('oa_status')} -> {r.get('open_access',{}).get('oa_url')}")
    for loc in r.get('locations',[]):
        pdf = loc.get('pdf_url')
        land = loc.get('landing_page_url')
        if pdf or land:
            print(f"      loc pdf={pdf} land={land}")
    print()