#!/usr/bin/env python3
"""Body-word counter for the book chapters."""
import re
import sys


def strip_latex(t):
    t = re.sub(r'(?<!\\)%[^\n]*', ' ', t)
    for env in ('tabularx', 'table', 'figure', 'itemize',
                'description', 'equation', 'thebibliography'):
        t = re.sub(r'\\begin\{' + env + r'\}.*?\\end\{' + env + r'\}',
                   ' ', t, flags=re.S)
    t = re.sub(r'\$\$.*?\$\$', ' ', t, flags=re.S)
    t = re.sub(r'\\\$.*?\\\$', ' ', t, flags=re.S)
    t = re.sub(r'\$[^$]*\$', ' ', t)
    t = re.sub(r'\\[a-zA-Z]+\*?', ' ', t)
    t = re.sub(r'[{}\\&~^_]', ' ', t)
    return t


def words(t):
    return len([w for w in re.split(r'\s+', t) if re.search(r'[A-Za-z0-9]', w)])


def main(paths):
    for p in paths:
        raw = open(p, encoding='utf-8').read()
        boxes = ''
        prose = raw
        for env in ('deeper', 'keytakeaways', 'commonmyths'):
            pat = r'\\begin\{' + env + r'\}.*?\\end\{' + env + r'\}'
            for m in re.finditer(pat, raw, flags=re.S):
                boxes += ' ' + m.group(0)
                prose = prose.replace(m.group(0), ' ')
        print('%s: prose=%d boxes=%d total=%d' % (
            p, words(strip_latex(prose)), words(strip_latex(boxes)),
            words(strip_latex(raw))))


if __name__ == '__main__':
    main(sys.argv[1:])
