"""Package the Cloudflare deployment from the same docs served by GitHub Pages."""
from pathlib import Path
import json
import sys
import zipfile

scripts = Path(__file__).resolve().parent
docs = scripts.parent / 'docs'
manifest = json.loads((scripts/'release.json').read_text())
for item in manifest['current']:
    assert item['file'] in (docs/'index.html').read_text(encoding='utf8')
    assert item['sha'] in (docs/'install.html').read_text(encoding='utf8')
worker = (scripts/'download-worker.js').read_text().replace('RELEASE_MANIFEST',json.dumps(manifest))
with zipfile.ZipFile(sys.argv[1],'w',zipfile.ZIP_DEFLATED) as z:
    for f in docs.rglob('*'):
        if f.is_file():
            z.write(f,f.relative_to(docs))
    z.writestr('_worker.js',worker)
    z.writestr('_routes.json',json.dumps(dict(version=1,include=['/download/*'],exclude=[])))
