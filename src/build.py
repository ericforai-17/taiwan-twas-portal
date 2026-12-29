import base64
import csv
import json
import os
import sys

here = os.path.dirname(os.path.abspath(__file__))

def rd(path):
    with open(path, encoding='utf-8') as f:
        return f.read()

ph = []
if len(sys.argv) > 1 and sys.argv[1]:
    with open(sys.argv[1], encoding='utf-8-sig', newline='') as f:
        ph = sorted(
            ([r['phecode'], r['phecode_name'], r['phecode_grp']] for r in csv.DictReader(f)),
            key=lambda r: float(r[0]),
        )

with open(os.path.join(here, 'iepm-logo.jpg'), 'rb') as f:
    logo = 'data:image/jpeg;base64,' + base64.b64encode(f.read()).decode()

out = (
    rd(os.path.join(here, 'query-site.tpl.html'))
    .replace('__DATA__', rd(os.path.join(here, 'data_block.js')).rstrip())
    .replace('__NAMES__', rd(os.path.join(here, 'names.js')).rstrip())
    .replace('__PHEC__', json.dumps(ph, ensure_ascii=False, separators=(',', ':')))
    .replace('__LOGO__', logo)
)

dest = sys.argv[2] if len(sys.argv) > 2 else os.path.join(here, '..', 'index.html')
with open(dest, 'w', encoding='utf-8', newline='\n') as f:
    f.write(out)

extra = f'; sample {ph[0]} {ph[-1]}' if ph else ''
print('built', len(out), 'chars;', len(ph), 'phecodes' + extra)
