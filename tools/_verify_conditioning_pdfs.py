import fitz, os, hashlib
for p in [r'd:\projects\codes\voice_models\paper\notes\_pdfs\perez2018film.pdf',
          r'd:\projects\codes\voice_models\paper\notes\_pdfs\houlsby2019adapter.pdf',
          r'd:\projects\codes\voice_models\paper\notes\_pdfs\pasad2023layerwise.pdf']:
    d = fitz.open(p)
    meta = d.metadata or {}
    title = (meta.get('title') or '').strip()
    size = os.path.getsize(p)
    h = hashlib.sha1(open(p,'rb').read()).hexdigest()
    print(f"{os.path.basename(p)}: {d.page_count} pages | {size} bytes | sha1={h} | title={title!r}")
    d.close()
