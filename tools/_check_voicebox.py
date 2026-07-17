import requests
url = 'https://arxiv.org/pdf/2305.19163'
r = requests.head(url, headers={'User-Agent':'Mozilla/5.0'}, timeout=60, allow_redirects=True)
print('status', r.status_code, 'ct', r.headers.get('Content-Type'))
print('url', r.url)
