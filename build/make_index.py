#!/usr/bin/env python3
"""Insert index entries into the chapters.

The book uses a hand-built index: each chapter carries \\idx{headword} markers
at the first substantive mention of a term, and \\printindex at the end of the
backmatter typesets them.

This script places those markers from a curated term list, so that the
index is reproducible and consistent rather than hand-scattered. It only
ever inserts a marker immediately after the word it describes, and it
refuses to touch a word that appears inside math mode, inside a verbatim
block, or inside an existing index or citation command.

Usage:
    python3 build/make_index.py            # dry run, prints the plan
    python3 build/make_index.py --write    # apply

Run from the repository root.
"""
import argparse
import pathlib
import re
import sys

BB = chr(92) + chr(92)   # regex fragment: two backslashes == one literal
SB = chr(92)             # a single literal backslash
ROOT = pathlib.Path(__file__).resolve().parent.parent
CHAPTERS = ROOT / 'source' / 'chapters'

# Terms to index, per chapter file. Each entry is (search term, headword).
# The search term is matched case-insensitively as a whole word; the
# headword is what the index prints.
PLAN = {    'ch01.tex': [
        ('helium-3', 'helium-3'),
        ('deuterium-tritium', 'deuterium-tritium fusion'),
        ('Coulomb barrier', 'Coulomb barrier'),
        ('tritium', 'tritium'),
        ('neutron', 'neutrons'),
        ('plasma', 'plasma'),
        ('isotope', 'isotopes'),
        ('energy density', 'energy density'),
        ('uranium', 'uranium'),
        ('coal', 'coal'),
    ],
    'ch02.tex': [
        ('solar wind', 'solar wind'),
        ('magnetosphere', 'magnetosphere'),
        ('implantation', 'solar wind implantation'),
        ('flare', 'solar flares'),
        ('ratio', 'solar wind helium isotope ratio'),
        ('fractionation', 'isotope fractionation'),
        ('gardening', 'regolith gardening'),
        ('helium', 'helium'),
        ('exosphere', 'exosphere'),
        ('corona', 'solar corona'),
    ],
    'ch03.tex': [
        ('inventory', 'helium-3 inventory'),
        ('Chang', 'Chang-E-1 radiometer'),
        ('mare', 'maria'),
        ('regolith thickness', 'regolith thickness'),
        ('tonnes', 'tonnes of regolith'),
        ('spread', 'the inventory spread'),
        ('maturity', 'regolith maturity'),
        ('concentration', 'concentration'),
    ],
    'ch04.tex': [
        ('parts per billion', 'parts per billion'),
        ('total helium', 'total helium'),
        ('ppm', 'the 40 ppm claim'),
        ('ilmenite', 'ilmenite'),
        ('maturity', 'regolith maturity'),
        ('concentration', 'concentration'),
        ('titanium', 'titanium oxide'),
        ('sample', 'Apollo samples'),
    ],
    'ch05.tex': [
        ('excavat', 'excavation'),
        ('regolith', 'regolith'),
        ('throughput', 'throughput'),
        ('power', 'power budget'),
        ('bucket', 'bucket-wheel excavator'),
        ('scoop', 'scoop excavation'),
        ('drill', 'drilling'),
        ('abrasion', 'abrasion'),
        ('trench', 'trenching'),
        ('site', 'site selection'),
    ],
    'ch06.tex': [
        ('beneficiation', 'beneficiation'),
        ('sieve', 'sieving'),
        ('fines', 'fines'),
        ('electrostatic', 'electrostatic sizer'),
        ('fluidised', 'fluidised bed'),
        ('enrichment', 'enrichment ratio'),
        ('separation', 'separation'),
        ('agglutinat', 'agglutinates'),
        ('yield', 'yield'),
    ],
    'ch07.tex': [
        ('pyrolysis', 'pyrolysis'),
        ('collector', 'solar-thermal collector'),
        ('heliostat', 'heliostat'),
        ('recuperation', 'recuperation'),
        ('hydrogen', 'hydrogen'),
        ('carbon monoxide', 'carbon monoxide'),
        ('release', 'gas release curve'),
        ('temperature', 'release temperature'),
        ('megawatt', 'collector thermal power'),
        ('bed', 'moving bed'),
    ],
    'ch08.tex': [
        ('superleak', 'superleak separation'),
        ('cryogenic', 'cryogenic separation'),
        ('condens', 'condensation'),
        ('storage', 'cryogenic storage'),
        ('isotope', 'isotopic separation'),
        ('heat', 'heat exchangers'),
        ('tank', 'storage tanks'),
        ('boil', 'boiling point'),
        ('shuttle', 'heat pipes'),
        ('pump', 'pumping'),
    ],
    'ch09.tex': [
        ('rideshare', 'rideshare launch'),
        ('architecture', 'extraction architectures'),
        ('launch price', 'launch price'),
        ('mass amplification', 'mass amplification'),
        ('Earth', 'Earth return'),
        ('surface', 'lunar surface delivery'),
        ('kg', 'mass of the hardware'),
        ('mill', 'the mill route'),
        ('alternative', 'alternative architectures'),
    ],
    'ch10.tex': [
        ('mass amplification', 'mass amplification'),
        ('parts per billion', 'parts per billion'),
        ('tonnes', 'regolith per kilogram'),
        ('water', 'water co-product'),
        ('carbon dioxide', 'carbon dioxide co-product'),
        ('hydrogen', 'hydrogen co-product'),
        ('methane', 'methane co-product'),
        ('helium-4', 'helium-4 co-product'),
        ('nitrogen', 'nitrogen co-product'),
        ('ratio', 'co-product ratios'),
    ],
    'ch11.tex': [
        ('capital', 'capital cost'),
        ('Mark', 'Mark II miner'),
        ('discount', 'discount rate'),
        ('operating', 'operating cost'),
        ('fleet', 'miner fleet'),
        ('break-even', 'break-even'),
        ('hardware', 'landed hardware'),
        ('price', 'price per kilogram'),
        ('lifetime', 'lifetime'),
        ('scale', 'scale of the operation'),
    ],
    'ch12.tex': [
        ('budget', 'cost budget'),
        ('delivered', 'delivered cost per kilogram'),
        ('crossover', 'crossover price'),
        ('break', 'break-even'),
        ('capital recovery', 'capital recovery factor'),
        ('sensitivity', 'sensitivity analysis'),
        ('chain', 'the cost chain'),
        ('architecture', 'costed architectures'),
        ('revenue', 'revenue'),
    ],
    'ch13.tex': [
        ('market', 'helium-3 market'),
        ('tube', 'neutron detector tubes'),
        ('substitute', 'substitutes'),
        ('price', 'helium-3 price'),
        ('fusion', 'fusion fuel demand'),
        ('demand', 'demand'),
        ('cryogenic', 'cryogenics'),
        ('litres', 'litres per year'),
        ('shortage', 'the shortage era'),
        ('contract', 'contract book'),
    ],
    'ch14.tex': [
        ('verdict', 'verdict'),
        ('dilution', 'dilution'),
        ('condition', 'conditions on the conclusion'),
        ('bench', 'bench experiment'),
        ('instrument', 'instrumentation'),
        ('furnace', 'the furnace'),
        ('plant', 'the plant'),
        ('measurement', 'measurement'),
        ('defect', 'the defect in the argument'),
        ('conclusion', 'the conclusion'),
    ],
    'ch15.tex': [
        ('friction', 'angle of internal friction'),
        ('density', 'bulk density'),
        ('cohesion', 'cohesion'),
        ('specific heat', 'specific heat capacity'),
        ('thermal conductivity', 'thermal conductivity'),
        ('agglutinat', 'agglutinates'),
        ('regolith', 'regolith'),
        ('mechanical', 'mechanical properties'),
        ('grain', 'grain size distribution'),
        ('temperature', 'temperature'),
    ],
    'ch16.tex': [
        ('seal', 'seals'),
        ('wear', 'wear rate'),
        ('electrostatic', 'electrostatic charging'),
        ('vacuum', 'vacuum'),
        ('bearing', 'bearings'),
        ('lubrication', 'lubrication in vacuum'),
        ('outgassing', 'outgassing'),
        ('cold', 'cold operations'),
        ('lunar night', 'the lunar night'),
        ('thermal vacuum', 'thermal vacuum testing'),
        ('hazard', 'hazard'),
    ],
    'ch21.tex': [
        ('Monte Carlo', 'Monte Carlo'),
        ('model.py', 'the shipped model'),
        ('seed', 'random seed'),
        ('numpy', 'numpy'),
        ('figure', 'the generated figures'),
        ('JSON', 'JSON output'),
        ('input', 'model inputs'),
        ('output', 'model outputs'),
    ],
    'ch22.tex': [
        ('condition', 'the four conditions'),
        ('measurement', 'measurement agenda'),
        ('status', 'status of each condition'),
        ('flip', 'the flipping input'),
        ('price', 'price as the flipping input'),
        ('yield', 'yield as the flipping input'),
        ('fusion', 'fusion plant'),
        ('conclusion', 'the conclusion'),
    ],
    'ch23.tex': [
        ('phase', 'the five phases'),
        ('CLPS', 'CLPS task order'),
        ('co-products', 'co-products'),
        ('kill criterion', 'kill criterion'),
        ('entry condition', 'entry condition'),
        ('demonstration', 'end-to-end demonstration'),
        ('bench', 'bench experiment'),
        ('programme', 'engineering programme'),
        ('lander', 'lander'),
        ('milling', 'milling'),
        ('radiator', 'radiator'),
        ('wear', 'wear model'),
    ],
    'ch17.tex': [
        ('dust', 'lunar dust'),
        ('agglutinat', 'agglutinates'),
        ('electrostatic', 'electrostatic charging'),
        ('toxicity', 'dust toxicity'),
        ('exposure', 'dust exposure'),
        ('shield', 'electrodynamic dust shield'),
        ('grain', 'grain size distribution'),
        ('regolith', 'regolith'),
        ('abrasion', 'abrasion'),
        ('shielding', 'shielding'),
    ],
    'ch18.tex': [
        ('night', 'the lunar night'),
        ('radiator', 'radiator'),
        ('heliostat', 'heliostat'),
        ('collector', 'solar-thermal collector'),
        ('power', 'power for the night'),
        ('storage', 'storage'),
        ('cryogenic', 'cryogenic separation'),
        ('battery', 'battery storage'),
        ('fission', 'fission power source'),
        ('light', 'daylight hours'),
    ],
    'ch19.tex': [
        ('cryogenic', 'cryogenic separation'),
        ('superleak', 'superleak'),
        ('distillation', 'cryogenic distillation'),
        ('tritium', 'tritium'),
        ('breeder', 'breeding blanket'),
        ('helium-4', 'helium-4'),
        ('lambda', 'lambda temperature'),
        ('liquefaction', 'liquefaction'),
        ('boiling point', 'boiling point of helium-3'),
        ('embrittlement', 'hydrogen embrittlement'),
    ],
    'ch20.tex': [
        ('abrasion', 'abrasion'),
        ('wear', 'wear rate'),
        ('agglutinat', 'agglutination'),
        ('clog', 'blockage'),
        ('radiator', 'radiator structure'),
        ('heat pipe', 'heat pipes'),
        ('embrittlement', 'hydrogen embrittlement'),
        ('redundancy', 'modular maintainability'),
        ('seal', 'seals'),
        ('failure', 'failure modes'),
    ],

}


def find_insert_point(text, term, occupied):
    """Find the safe offset at which to insert an index marker.

    Returns the offset just after the matched term, or None.
    """
    # The word boundary must not split an apostrophe or a hyphen, so that
    # Chang'E-1 is never broken after Chang.
    pattern = re.compile(r'(?<![A-Za-z0-9])' + re.escape(term)
                       + r'(?![A-Za-z0-9\u0027-])', re.IGNORECASE)
    for m in pattern.finditer(text):
        start, end = m.span()
        if any(s <= start < e for s, e in occupied):
            continue
        prefix = text[:start]
        unescaped = unescaped_dollar_count(prefix)
        if unescaped % 2 == 1:
            continue
        if prefix.rfind(SB + 'begin{verbatim}') > prefix.rfind(SB + 'end{verbatim}'):
            continue
        if prefix.rfind(SB + 'idx{') > prefix.rfind('}'):
            continue
        window = text[max(0, start - 80):start]
        if window.rfind(SB + 'label{') > window.rfind('}'):
            continue
        if any(c in window for c in (SB + 'cite{', SB + 'ref{', SB + 'label{',
                                     SB + 'input{', SB + 'include{', SB + 'bibitem{')):
            continue
        return end
    return None


def unescaped_dollar_count(text):
    """Number of dollars that open or close math mode."""
    return len(re.findall('(?<!' + BB + ')' + re.escape(chr(36)), text))


def title_spans(text):
    """Spans of chapter, section and caption titles, which must stay clean."""
    spans = []
    commands = ('chapter', 'section', 'subsection', 'subsubsection', 'caption')
    for cmd in commands:
        needle = chr(92) + cmd + '{'
        pos = 0
        while True:
            k = text.find(needle, pos)
            if k < 0:
                break
            pos = k + len(needle)
            depth = 0
            i = k + len(needle) - 1
            while i < len(text):
                if text[i] == '{':
                    depth += 1
                elif text[i] == '}':
                    depth -= 1
                    if depth == 0:
                        spans.append((k, i + 1))
                        break
                i += 1
    return spans


def occupied_spans(text):
    """Spans that must not be touched: math, verbatim, commands."""
    spans = []
    for m in re.finditer('(?<!' + BB + ')' + re.escape(chr(36)), text):
        spans.append((m.start(), m.start() + 1))
    for m in re.finditer(BB + 'begin' + BB + '{verbatim}.*?' + BB + 'end' + BB + '{verbatim}', text,
                         re.DOTALL):
        spans.append((m.start(), m.end()))
    for m in re.finditer(BB + '(?:cite|ref|label|input|include|bibitem)' + BB + '{[^}]*' + BB + '}',
                         text):
        spans.append((m.start(), m.end()))
    spans.extend(title_spans(text))
    return spans


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--write', action='store_true',
                    help='apply the changes instead of only reporting them')
    args = ap.parse_args()

    total_new = 0
    for fname, entries in sorted(PLAN.items()):
        path = CHAPTERS / fname
        if not path.exists():
            print('SKIP  %s (not present)' % fname)
            continue
        text = path.read_text(encoding='utf-8')
        # Markers already in the file count as done.
        existing = set(re.findall(BB + 'idx' + r'\{([^}]*)\}', text))
        planned = []
        for term, headword in entries:
            if headword in existing:
                continue
            offset = find_insert_point(text, term, occupied_spans(text))
            if offset is None:
                print('  MISS %-12s %-28s (term not found or unsafe)' % (fname, headword))
                continue
            planned.append((offset, headword))

        if not planned:
            continue
        planned.sort(reverse=True)
        for offset, headword in planned:
            text = text[:offset] + '\idx{%s}' % headword + text[offset:]
        total_new += len(planned)
        print('%-12s %2d markers' % (fname, len(planned)))
        if args.write:
            path.write_text(text, encoding='utf-8')
        else:
            for _, headword in sorted(planned):
                print('         + %s' % headword)

    print()
    print('%d markers %s' % (total_new, 'written' if args.write else 'planned'))
    return 0


if __name__ == '__main__':
    sys.exit(main())
