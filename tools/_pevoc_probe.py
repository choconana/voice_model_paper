"""Probe PEVOC13 PDF download."""
import requests

HEADERS = {'User-Agent': 'Mozilla/5.0'}
url = 'https://www.pevoc.org/pevoc13/images/3031806_Pevoc_-_WEB.pdf'
r = requests.get(url, headers=HEADERS, timeout=120, allow_redirects=True)
ct = r.headers.get('Content-Type', '')
print(f'status={r.status_code} ct={ct[:30]} len={len(r.content)} magic={r.content[:8]}')
