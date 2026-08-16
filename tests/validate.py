from html.parser import HTMLParser
from pathlib import Path
from collections import Counter
ROOT=Path(__file__).resolve().parents[1]
required=['README.md','PROPOSAL.md','BUSINESS_MODEL.md','VALIDATION_PLAN.md','index.html','styles.css','LICENSE']
missing=[p for p in required if not (ROOT/p).is_file()]
assert not missing, f'Missing files: {missing}'
class P(HTMLParser):
    def __init__(self): super().__init__(); self.ids=[]
    def handle_starttag(self,t,a):
        d=dict(a)
        if d.get('id'): self.ids.append(d['id'])
p=P(); p.feed((ROOT/'index.html').read_text())
dup=[i for i,c in Counter(p.ids).items() if c>1]
assert not dup, f'Duplicate ids: {dup}'
proposal=(ROOT/'PROPOSAL.md').read_text()
for heading in ['Problem Understanding','Proposed Solution','System Architecture','Key Features','Technology Stack','Implementation Plan']:
    assert heading in proposal, f'Missing section: {heading}'
print(f'Validated concept package with {len(p.ids)} unique HTML ids')
