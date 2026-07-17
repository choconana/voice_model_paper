"""Probe Aaltodoc for PDF bitstream URL."""
import requests
import re

HEADERS = {'User-Agent': 'Mozilla/5.0'}
url = 'https://aaltodoc.aalto.fi/items/23caee75-c90d-4c10-9e02-b80ec5c887c6'
r = requests.get(url, headers=HEADERS, timeout=30)
print('status:', r.status_code, 'ct:', r.headers.get('Content-Type'), 'len:', len(r.text))

# Search for any link to .pdf
for pat in [
    r'href="([^"]+\.pdf)"',
    r"'([^']+\.pdf)'",
    r'(/server/api/core/bitstreams/[a-z0-9-]+)',
    r'(/bitstreams/[a-z0-9-]+/download)',
    r'href="(/items/[^"]+)"',
]:
    matches = re.findall(pat, r.text)
    print(f'  pattern {pat[:50]}: {len(matches)} matches, sample: {matches[:3]}')
