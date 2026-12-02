# Mining Helium-3 on the Moon

**An Engineering Roadmap, a Full Cost Budget, and What Could Kill the Plant**

Gerald Enrique Nelson Mc Kenzie — Tico Internet LLC
2026 First Edition · Apache License 2.0 · DOI 10.5281/zenodo.24757821

---

## What this book is

Helium-3 is on the Moon. That part is not in dispute. What is in dispute is
everything else in the popular account of it — the concentration, the cost,
the market, and the date on which fusion will need the stuff.

This book works through all four on the numbers, and then lays out what you
would actually build, in what order, and with whose money.

The thesis is one the arithmetic forces: **the resource is not scarce, it is
diluted.** The Moon holds somewhere between 2.2 × 10⁸ and 2.6 × 10⁹ kg of
helium-3 depending on which published estimate you take — a twelve-fold
spread that the book traces to a single unresolved question: nobody has
measured the vertical profile. At the measured concentration of a few parts
per billion, one kilogram of fuel means tens of thousands of tonnes of
regolith. That is a transport problem with a market problem attached, not a
treasure hunt with an engineering obstacle in the way.

## The corrections, which are the point

The popular figures are wrong, and they are wrong in the direction that
flatters the project.

- The famous "40 ppm" is **total helium**. Measured helium-3 is **2.4 to
  26 ppb**, about four orders of magnitude lower.
- The famous "$28 per kilogram", "$60 per kilogram" and "$3 trillion" figures
  have **no primary source**. They are not quoted here because they cannot be
  traced to one.
- The 1990s design costed helium-3 at **$3,000 per kilogram** to the lunar
  surface. The measured price NASA's commercial task orders actually paid in
  2023 was **$1.2 million per kilogram**. That is a factor of 1,200.
- The Earth-return break-even is **$0.22 per kilogram of regolith**, against
  a best-ever launch price of about $1,400 per kilogram. The gap is three and
  a half orders of magnitude, and it is a launch cost, not a mining cost.
- The world market for helium-3 is about **11,000 litres a year — 1.5 kg —
  worth roughly $25 million**. One customer accounts for about 85% of it.
- The energy payback is **about 31:1** with 85% heat recuperation. Heat was
  never the constraint.
- A **1,000-fold yield gap** sits unreconciled in the public record: the 1996
  Mark II design yields 33 kg/yr from an 18-tonne unit, the 2026 excavator
  design yields 25 to 30 g/yr. The book flags it rather than picking a
  side.

## The engineering is real

There is a complete, costed lunar helium-3 mining concept, and this book
sets it out: a bucket-wheel excavator at 1,630 t/hr, a moving-bed solar-thermal
heat exchanger, a fluidised-bed beneficiation train, a cryogenic separation
train down to 5 K, and a published capital estimate. It also works through
the hazards that a plant handling a thousand tonnes of abrasive,
electrostatically charged powder a day in vacuum has to survive: the
fourteen-day night, the cold, the dust, the tritium cycle, and the failure
modes that arrive first.

And then it lays out a **five-phase engineering roadmap** — from a bench
experiment that costs less than a used car to a demonstration that costs a
few hundred million dollars — with an entry condition and a kill criterion
for every phase. Three of the five need no flight at all.

The hazards are taken seriously and in two separate parts: the regolith as
a working material, the vacuum it lives in, the dust, the fourteen-day
night, the cryogenic end at 1.5 K, and the failure modes that arrive first.
The last of these closes with the question the 1990s literature never
answered: not one of the plant's wear rates has ever been measured, and the
first three failure modes would be found in the first months of operation.

205 pages, 23 chapters in 6 parts, 8 original figures, 16 tables, a
145-headword index, and the model that computes them.

## Contents

```
source/          the LaTeX manuscript
  preamble.tex   identity, design tokens, page furniture
  frontmatter.tex, body.tex, backmatter.tex
  cover_front.tex, cover_back.tex
  chapters/      ch01.tex .. ch23.tex
figures/         cover plates and eight book figures
build/           figure, cover, index and verification scripts
research/        source ledger and the two findings reports
code/            the shipped model
output/          the finished PDF
```

## The model

Every number in the book that is not quoted from a source is computed by one
file, `code/model.py`, and every figure in the book is drawn from it.

```sh
python3 code/model.py                 # a summary
python3 code/model.py --json          # the result set
python3 code/model.py --mc --json --samples 50000 --seed 7
```

The dependency is numpy and nothing else. The model computes the mass
amplification, the energy balance with and without recuperation, the
Earth-return cost and break-even launch price, the in-situ unit economics,
a Monte Carlo over the resource (20,000 samples, seed 20261202), and the
fusion fuel demand and cost per kilowatt-hour.

## Building

```sh
./build.sh
```

XeLaTeX, `makeindex`, Python 3 with matplotlib and Pillow. The book needs no
`biblatex`, `biber`, `latexmk` or `tectonic`: the reference list is
typeset directly. `build/verify.py` runs the release gates and exits
non-zero if any of them fails.

## Licence

Apache License 2.0. See `LICENSE`.

## Citation

> Gerald Enrique Nelson Mc Kenzie, *Mining Helium-3 on the Moon: An
> Engineering Roadmap, a Full Cost Budget, and What Could Kill the Plant*,
> Tico Internet LLC, 2026 First Edition. DOI 10.5281/zenodo.24757821.
> Licensed under the Apache License, Version 2.0.
