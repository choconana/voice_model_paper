"""Fetch Aaen Aarhus Pure publications page and find PDF URLs."""
import re
import requests

HEADERS = {'User-Agent': 'Mozilla/5.0'}
r = requests.get('https://pure.au.dk/portal/en/persons/mathias-aaen(2b4c305b-7a4f-4f53-b31d-2e8b65c9e08d)/publications/', headers=HEADERS, timeout=30)
print('status:', r.status_code, 'len:', len(r.text))
for pat in [
    r'href="([^"]+/files/[0-9]+/[^"\']+\.pdf)"',
    r'href="([^"]+/portalfiles/[^"]+\.pdf)"',
    r'href="(https?://[^"]+\.pdf)"',
    r'(/ws/files/[\d]+/[^\s"<>]+\.pdf)',
]:
    matches = re.findall(pat, r.text)
    print(f'pattern: {matches[:8]}')
# Also extract publication links
pub_urls = re.findall(r'href="(/portal/en/publications/[a-z0-9-]+)"', r.text)
print('pub_links:', pub_urls[:8])
