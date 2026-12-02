#!/usr/bin/env python3
"""Make every table in the book fit the 4.6 inch measure of the 6 x 9 trim.

A table that overruns the measure is not a cosmetic problem: LaTeX pushes
the overflow into the margin, and on a narrow trim that is where it gets
noticed. The fix is either to wrap the columns, so that the text breaks
inside them, or to set the table in a smaller face.

Run from the repository root:  python3 build/fit_tables.py
"""
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent.parent
CH = ROOT / 'source' / 'chapters'
BS = chr(92)


def wrap_table(path, spec_old, spec_new, label=None, font=None):
    """Convert one tabular to a wrapping tabularx of the given width."""
    p = pathlib.Path(path)
    t = p.read_text(encoding='utf-8')
    old = BS + 'begin{tabular}{' + spec_old + '}'
    new = BS + 'begin{tabularx}{' + BS + 'textwidth}{' + spec_new + '}'
    if old not in t:
        return False
    t = t.replace(old, new, 1)
    i = t.index(new)
    j = t.index(BS + 'end{tabular}', i)
    t = t[:j] + BS + 'end{tabularx}' + t[j + len(BS + 'end{tabular}'):]
    if font:
        k = t.rindex(BS + 'small', 0, i)
        t = t[:k] + BS + font + t[k + len(BS + 'small'):]
    p.write_text(t, encoding='utf-8')
    return True


def set_font(path, size='footnotesize', count=1, near=None):
    """Set the font of one table to a smaller face."""
    p = pathlib.Path(path)
    t = p.read_text(encoding='utf-8')
    n = 0
    for m in list(re.finditer(re.escape(BS + 'small'), t)):
        if near is None or near in t[m.start():m.start() + 400]:
            t = t[:m.start()] + BS + size + t[m.end():]
            n += 1
            if n >= count:
                break
    p.write_text(t, encoding='utf-8')
    return n


def tighten(path, label=None):
    """Reduce the column separation inside one table."""
    p = pathlib.Path(path)
    t = p.read_text(encoding='utf-8')
    marker = BS + 'begin{tabular'
    if label:
        i = t.rindex(BS + 'label{' + label + '}', 0, t.rindex(marker) + 1)
    else:
        i = t.rindex(marker)
    j = t.index(BS + 'end{tabular}', i)
    block = t[i:j]
    if BS + 'setlength{' + BS + 'tabcolsep}' in block:
        return 0
    inject = (BS + 'setlength{' + BS + 'tabcolsep}{4pt}' + chr(10) + '  ')
    k = i + len(marker)
    # insert right after the column spec, which ends at the closing brace
    depth = 0
    m = k
    while m < len(t):
        if t[m] == '{':
            depth += 1
        elif t[m] == '}':
            depth -= 1
            if depth == 0:
                break
        m += 1
    t = t[:m + 1] + chr(10) + '  ' + BS + 'setlength{' + BS + 'tabcolsep}{4pt}' + t[m + 1:]
    p.write_text(t, encoding='utf-8')
    return 1


# --- tables that need wrapping rather than a smaller face -----------------
JOBS = [
    (CH / 'ch01.tex', 'll', '@{}L{0.30' + BS + 'textwidth}L{0.30' + BS + 'textwidth}L{0.28' + BS + 'textwidth}@{}',
     'eq:energy'),
    (CH / 'ch04.tex', 'llr', '@{}L{0.34' + BS + 'textwidth}L{0.44' + BS + 'textwidth}r@{}',
     'tab:concentration'),
    (CH / 'ch11.tex', 'p{52mm}rl', '@{}L{0.40' + BS + 'textwidth}L{0.34' + BS + 'textwidth}L{0.14' + BS + 'textwidth}@{}',
     'tab:1990s'),
    (CH / 'ch13.tex', 'llll', '@{}L{0.26' + BS + 'textwidth}L{0.24' + BS + 'textwidth}L{0.16' + BS + 'textwidth}L{0.16' + BS + 'textwidth}@{}',
     'tab:prices'),
    (CH / 'ch13.tex', 'lrp{56mm}', '@{}L{0.30\textwidth}L{0.16\textwidth}L{0.44\textwidth}@{}',
     'tab:demand'),
]

for path, old, new, label in JOBS:
    ok = wrap_table(path, old, new, label)
    print(('wrapped ' if ok else 'MISS    ') + str(path.name) + '  ' + label)

# --- tables that only need a smaller face ---------------------------------
SMALL = [
    (CH / 'ch12.tex', 'tab:budget'),
    (CH / 'ch22.tex', 'tab:flips'),
    (CH / 'ch22.tex', 'tab:agenda'),
]
for path, label in SMALL:
    n = set_font(path, 'footnotesize', 1, near=label)
    print('small face', path.name, label, n)
