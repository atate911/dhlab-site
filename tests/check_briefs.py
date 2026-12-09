"""Check the content modules of the technical publications (source/brief_*.py) against the format in
internal/technical-briefs.md before they are typeset.

  python3 tests/check_briefs.py            all modules
  python3 tests/check_briefs.py rc002      one module
"""
import importlib
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'source'))
from brief_figures import FIGURES  # noqa: E402

REQUIRED = ['id', 'title', 'kind', 'rev', 'date', 'status', 'abstract', 'revisions', 'clauses']
KINDS = {'Technical reference', 'Method description', 'Classification standard', 'Internal memorandum'}
BANNED = re.compile(r'\b(joke|satir\w*|parod\w*|prank|fictional|lol)\b|!', re.I)
LINK = re.compile(r'\[([^\]]+)\]\(([a-z0-9/._-]+)\)')


def walk(blocks, where, errs, stats, reqs):
    for b in blocks:
        if isinstance(b, str):
            text(b, where, errs, stats); continue
        if not isinstance(b, tuple) or not b:
            errs.append(f'{where}: block is not a tuple or string: {b!r:.80}'); continue
        t = b[0]
        if t == 'clause':
            if len(b) != 4: errs.append(f'{where}: clause needs 4 fields'); continue
            walk(b[3], f'{where} > {b[1]}', errs, stats, reqs)
        elif t in ('note', 'example'):
            text(b[1], where, errs, stats)
        elif t == 'list':
            if len(b) > 2 and b[2] not in ('dash', 'alpha', 'num', 'plain'): errs.append(f'{where}: list kind {b[2]!r}')
            for it in b[1]: text(it, where, errs, stats)
        elif t == 'term':
            if len(b) != 6: errs.append(f'{where}: term needs 6 fields ({b[1] if len(b) > 1 else "?"})'); continue
            for x in (b[3], *(b[4] or [])): text(x, where, errs, stats)
        elif t == 'abbr':
            if not all(isinstance(r, tuple) and len(r) == 2 for r in b[1]): errs.append(f'{where}: abbr rows must be pairs')
        elif t == 'req':
            if len(b) != 4: errs.append(f'{where}: req needs 4 fields'); continue
            if b[1] in reqs: errs.append(f'{where}: duplicate requirement id {b[1]}')
            reqs.add(b[1]); text(b[2], where, errs, stats)
        elif t == 'table':
            if len(b) not in (5, 6): errs.append(f'{where}: table needs 5 or 6 fields'); continue
            cap, head, rows = b[1], b[2], b[3]
            for r in rows:
                if len(r) != len(head): errs.append(f'{where}: table "{cap}" row has {len(r)} cells for {len(head)} headers')
                for c in r: text(str(c), where, errs, stats)
            if len(b) > 4 and b[4] and (len(b[4]) != len(head) or abs(sum(b[4]) - 1) > 0.06):
                errs.append(f'{where}: table "{cap}" width fractions {b[4]}')
            if len(b) > 5 and b[5] not in ('col', 'full'): errs.append(f'{where}: table span {b[5]!r}')
        elif t == 'figure':
            if b[1] not in FIGURES: errs.append(f'{where}: unknown figure key {b[1]!r}')
            if len(b) > 3 and b[3] not in ('col', 'full'): errs.append(f'{where}: figure span {b[3]!r}')
        elif t == 'chart':
            from brief_figures import CHARTS
            if b[1] not in CHARTS: errs.append(f'{where}: unknown chart kind {b[1]!r}')
        elif t == 'eq':
            text(b[1], where, errs, stats)
        elif t == 'box':
            walk(b[2], f'{where} > box', errs, stats, reqs)
        else:
            errs.append(f'{where}: unknown block type {t!r}')


def text(s, where, errs, stats):
    if not isinstance(s, str):
        errs.append(f'{where}: expected text, got {type(s).__name__}'); return
    stats['words'] += len(s.split())
    if BANNED.search(s): errs.append(f'{where}: banned word or exclamation: {s[:70]!r}')
    if re.search(r'\bIF-[1-4]\b', s): errs.append(f'{where}: interface designations are IF-S/R/C/A/X: {s[:60]!r}')
    for m in LINK.finditer(s):
        if not (ROOT / 'site' / m[2].strip('/') / 'index.html').exists():
            errs.append(f'{where}: link to missing page {m[2]}')


def check(name):
    m = importlib.import_module(f'brief_{name}')
    from brief_charts import augment
    d = augment(m.DOC); errs = []; stats = {'words': 0}; reqs = set()
    for k in REQUIRED:
        if k not in d: errs.append(f'missing key {k}')
    if d.get('kind') not in KINDS: errs.append(f"kind {d.get('kind')!r}")
    if d.get('kind') == 'Internal memorandum' and 'memo' not in d: errs.append('memorandum without memo block')
    text(d.get('abstract', ''), 'abstract', errs, stats)
    for part in ('foreword', 'introduction'):
        walk(d.get(part, []), part, errs, stats, reqs)
    for num, title, items in d.get('clauses', []):
        walk(items, f'clause {num}', errs, stats, reqs)
    for a, kind, title, items in d.get('annexes', []):
        if kind not in ('normative', 'informative'): errs.append(f'annex {a} kind {kind!r}')
        walk(items, f'annex {a}', errs, stats, reqs)
    print(f"{name}: DHLAB-{d.get('id')} rev {d.get('rev')}, about {stats['words']} words, {len(reqs)} requirements, "
          f"{len(errs)} problem(s)")
    for e in errs[:40]:
        print('   ', e)
    return not errs


if __name__ == '__main__':
    names = sys.argv[1:] or [p.stem[6:] for p in sorted((ROOT / 'source').glob('brief_*.py'))
                             if p.stem not in ('brief_engine', 'brief_figures', 'brief_charts', 'brief_addenda')]
    ok = all([check(n) for n in names])
    sys.exit(0 if ok else 1)
