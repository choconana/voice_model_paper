import requests
url = 'https://arxiv.org/pdf/2306.15687'
r = requests.get(url, headers={'User-Agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'}, timeout=60, allow_redirects=True)
print('status', r.status_code, 'ct', r.headers.get('Content-Type'), 'size', len(r.content))
if r.status_code == 200 and len(r.content) > 50_000:
    open(r'D:/projects/codes/voice_models/paper/notes/_pdfs/le2023voicebox.pdf','wb').write(r.content)
    print('saved Voicebox')
