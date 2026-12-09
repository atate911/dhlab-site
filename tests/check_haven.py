"""HAVEN is never defined. Run from any directory with Python 3: python3 tests/check_haven.py [site-folder]

The site may say what HAVEN does (keeps four levels apart), what it has (layers, generations, reference
families, an architecture) and how it relates to other records (the subject of DHLAB-AR-001). It must never
say what HAVEN is, not even abstractly or by elimination: no category after a copula or in apposition, no
category noun used as a label for it, no table field that files it under a category, and no answer to an
identity question that picks, or rules out, a kind of thing. See internal/editorial.md.

Checks the built pages (visible text, alt text, aria labels, meta descriptions), the search index, the
figures and, when pdftotext is installed, the PDFs.
"""
import re, shutil, subprocess, sys
from html import unescape
from html.parser import HTMLParser
from pathlib import Path

SITE = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else Path(__file__).resolve().parents[1] / 'site'

KINDS = (r'architecture|framework|platform|product|system|technology|methodology|method|specification|protocol|'
         r'tool|toolkit|model|standard|service|software|hardware|concept|foundation|approach|engine|program|unit|'
         r'consultant|consultancy|layer|record|way|means|language|notation|database|network|solution')

RULES = [
    ('copula', re.compile(r'\bHAVEN\b\]?(?:\s+(?:itself|today|now))?\s+(?:is|was|are|remains|became|becomes|'
                          r'serves as|acts as|functions as|represents|represented|constitutes)\s+'
                          r'(?:a|an|the|our|one|either|neither|both|not|simply|essentially|basically)\b')),
    ('apposition', re.compile(rf'\b(?:{KINDS})s?,\s+(?:called\s+|named\s+|known as\s+)?\[?HAVEN\b', re.I)),
    ('apposition', re.compile(rf'\bHAVEN\]?(?:\([^)]*\))?,\s+(?:a|an|the|our)\s+(?:\w+\s+)?(?:{KINDS})\b')),
    ('label', re.compile(rf'(?<!Is )\bHAVEN\s+(?!layers\b)(?:{KINDS})s?\b(?!\s+(?:record|references?|families|family)\b)')),
    ('label', re.compile(rf'\b(?:{KINDS})\s+(?:called|named|known as)\s+HAVEN\b', re.I)),
    ('implied', re.compile(r'architecture (?:behind (?:our work|everything)|at the heart of)|one common architecture|'
                           r'share one architecture|shared architecture|our current architecture|'
                           r'common foundation for different|a way of describing a system', re.I)),
]
# Not labels: HAVEN as the answer to a question (the homepage), its layers, and questions about what it is.
ALLOWED = ['HAVEN is our answer']
IDENTITY_Q = re.compile(r'(What is HAVEN\?|Is HAVEN (?:\w+ )+or (?:an? )?\w+\?)\s*(?:¶\s*)*(.{0,80})')
BAD_START = re.compile(rf'^(?:(?:It is|It\'s|It can be)\b|(?:An?|Our|The)\s+(?:\w+[- ])?(?:{KINDS})\b|'
                       r'(?:Neither|Both|Either|Hardware|Software|Yes|No)\b[.,;:]?(?!\s+(?:term|word|label)))')


class Text(HTMLParser):
    def __init__(self):
        super().__init__(); self.out = []; self.skip = 0; self.cell = None; self.row = []; self.rows = []

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag in ('script', 'style'): self.skip += 1
        for key in ('alt', 'aria-label', 'title'):
            if a.get(key): self.out.append(f' ¶ {a[key]} ¶ ')
        if tag == 'meta' and a.get('content') and a.get('name', a.get('property', '')).endswith('description'):
            self.out.append(f' ¶ {a["content"]} ¶ ')
        if tag in ('p', 'h1', 'h2', 'h3', 'h4', 'li', 'tr', 'td', 'th', 'dt', 'dd', 'figcaption', 'div', 'section',
                   'title', 'br', 'nav', 'small'):
            self.out.append(' ¶ ')
        if tag in ('td', 'th'): self.cell = []
        if tag == 'tr': self.row = []

    def handle_endtag(self, tag):
        if tag in ('script', 'style'): self.skip -= 1
        if tag in ('td', 'th') and self.cell is not None: self.row.append(' '.join(self.cell).strip()); self.cell = None
        if tag == 'tr': self.rows.append(self.row)
        if tag in ('p', 'li', 'td', 'th', 'dd', 'dt', 'h1', 'h2', 'h3', 'h4', 'small'): self.out.append(' ¶ ')

    def handle_data(self, d):
        if not self.skip:
            self.out.append(d)
            if self.cell is not None: self.cell.append(d)


def problems(text):
    text = re.sub(r'\s+', ' ', text)
    for name, rule in RULES:
        for m in rule.finditer(text):
            around = text[max(0, m.start() - 40):m.end() + 40]
            if not any(a in around for a in ALLOWED):
                yield name, around
    for m in IDENTITY_Q.finditer(text):
        if BAD_START.search(m.group(2).strip()):
            yield 'identity answer', m.group(1) + ' ' + m.group(2)


def sources():
    for f in sorted(SITE.rglob('*.html')):
        p = Text(); p.feed(f.read_text())
        yield f, ''.join(p.out)
        for row in p.rows:
            if len(row) >= 2 and re.fullmatch(rf'(?:{KINDS})', row[0], re.I) and 'HAVEN' in row[1]:
                yield f, f'{row[0]}: {row[1]} (table field)'
    for f in sorted((SITE / 'assets').glob('*.js')):
        yield f, unescape(f.read_text().replace('\\n', ' '))
    for f in sorted((SITE / 'assets').glob('*.svg')):
        labels = re.findall(r'(?:aria-label|alt|title)="([^"]*)"|<(?:text|title|desc)[^>]*>([^<]*)', f.read_text())
        yield f, ' ¶ '.join(a or b for a, b in labels)
    if shutil.which('pdftotext'):
        for f in sorted((SITE / 'assets').glob('*.pdf')):
            t = subprocess.run(['pdftotext', str(f), '-'], capture_output=True, text=True).stdout
            yield f, re.sub(r'-\n(?=[a-z])', '', t)
    else:
        print('note: pdftotext not found, PDFs not checked')


found = []
for f, text in sources():
    if text.endswith('(table field)'):
        found.append((f, 'table field', text)); continue
    found += [(f, name, around) for name, around in problems(text)]
for f, name, around in found:
    print(f'{f.relative_to(SITE.parent)}: {name}: …{around}…')
if found:
    sys.exit(f'FAIL: {len(found)} place(s) say what HAVEN is.')
print('PASS: HAVEN is not defined anywhere on the site, in its search index, figures or publications.')
