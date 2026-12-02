# THE ECONOMICS OF LUNAR HELIUM-3 — FINDINGS REPORT

**Prepared:** 2 December 2026 · **Scope:** cost, price, market, investment case · **Status:** read-only primary-source sweep

---

## 0. Method, conventions, and how to read the tags

Every cost figure below carries four attributes, because the popular literature on this topic strips them
all: **year** (the year the number was struck), **currency basis** (nominal USD of that year unless stated),
**source class**, and **what the number actually is**.

Source classes used throughout:

| Tag | Meaning |
|---|---|
| **MEASURED** | Physically observed or measured value (e.g. Apollo sample He-3 concentration, a published contract price) |
| **VENDOR** | A price a supplier asks or a contract actually awards |
| **STUDY-EXTRAPOLATION** | An engineering/economic study's modelled number, dependent on its assumptions |
| **COMPUTED** | Arithmetic I performed on primary inputs, with the inputs and formula shown |
| **CLAIM** | A statement by an interested party with no supporting primary number attached |

A note on the "1985/1990 dollars" convention: the 1990–1993 NASA/DOE studies use **nominal dollars of the
early 1990s**. Inflation from 1991 to 2025 is roughly ×2.3 on the US CPI, so a 1991 "$1,000/g" is about
"$2,300/g (2025)". This matters because several popular retellings implicitly treat the 1990s figures as
*conservative* in today's money. They were not — they were optimistic by five orders of magnitude on fuel
price and three on delivery cost.

---

# 1. THE PROJECTED-PRICE HISTORY

## 1.1 The primary corpus (what actually exists)

The 1990s NASA/DOE literature on lunar He-3 is remarkably small and remarkably quotable. I recovered the
document set directly from NASA Technical Reports Server (NTRS) rather than from the secondary literature.
The load-bearing documents are:

- **NASA Conference Publication 10018, "Lunar Helium-3 and Fusion Power"** — proceedings of a workshop
  sponsored by the NASA Office of Exploration and the DOE Office of Fusion Energy, NASA Lewis Research
  Center, Cleveland, 25–26 April 1988 [S1].
- **"Economic Geology of Lunar Helium-3"** (Kulcinski/Schmitt) and **"Processes and Energy Costs for Mining
  Lunar Helium-3"**, both within CP-10018 [S2][S3].
- **"Assessment of Lunar Sources of He-3 for Use on Earth"** (Robert E. English, NASA Lewis Research Center,
  1988) [S4].
- **"NASA Lunar Energy Enterprise Case Study Task Force," Executive Summary** (NTRS 19900006520, 1990) [S5],
  with the appendix papers "Analysis of the Financial Factors Governing the Profitability of Lunar Helium-3"
  (19900006522) [S6] and "Importance of Helium-3 for the Future" (Gerald L. Kulcinski, 19900006527) [S7].
- **Second Conference on Lunar Bases and Space Activities of the 21st Century**, vol. 1 (1993), which contains the Li & Wittenberg mining paper and related economic studies [S17].
- **University of Wisconsin Fusion Technology Institute, WCSAR-TR-AR3-9107-1, "A Review of Helium-3
  Resources and Acquisition for Use as Fusion Fuel"** (Wittenberg, Santarius, Kulcinski, Ott, Sviatoslavsky,
  1991) [S8].
- **Li & Wittenberg, "Lunar Surface Mining for Automated Acquisition of Helium-3: Methods, Processes, and
  Equipment"** (1993) [S9], and **"Fusion Energy from the Moon for the Twenty-First Century"** (1993) [S10].

## 1.2 What the 1990s studies actually assumed

| Quantity | Value as stated | Year / currency | Source class | Source |
|---|---|---|---|---|
| Commercial price of lunar He-3 delivered to Earth | **~$1 billion per metric tonne** (≈ $1/g = $1,000/kg) | 1987 estimate, early-1990s nominal USD | STUDY-EXTRAPOLATION (Kulcinski & Schmitt 1987, cited in 1988) | [S2] |
| Value of lunar He-3 "if matched against the cost of fuels currently used to produce electricity" | **~$2 billion/tonne** (~$2,000/g) | 1988, nominal USD | STUDY-EXTRAPOLATION | [S2] |
| Energy-equivalent valuation of He-3 | **~$1,400/g (~$40,000/oz)** if matched against coal at $2.50/million Btu — benchmarked in the same passage against **gold at $28/g ($800/oz)** in early 2009 | 2006, nominal USD | STUDY-EXTRAPOLATION | [S45] |
| He-3 sale price "on Earth" | **$1,000/gram** base case; "optimistic estimates … as high as $2000/gram" | 1990, nominal USD | STUDY-EXTRAPOLATION | [S5][S6] |
| He-3 selling price implied by the NASA case study | **"He-3 could sell on Earth for a half million dollars per pound"** (≈ $1.1M/kg ≈ $1,100/g) | 1990, nominal USD | STUDY-EXTRAPOLATION | [S5] |
| Fuel cost of He-3 at $1,000/g | **9.18 mills/kWh** | 1990, nominal USD | STUDY-EXTRAPOLATION | [S6] |
| He-3 fuel cost at $1,000/g in the Wisconsin review | **~11 mills of a 69 mills/kWh** generation cost | 1991, constant 1990 USD | STUDY-EXTRAPOLATION | [S8] |
| Maximum He-3 price for a 10% utility return | **< $4,000/g**; at $3,000/g the lunar company still earns >30% | 1990, nominal USD | STUDY-EXTRAPOLATION | [S6] |
| Competitive range | **$1,000–2,000/g** still leaves D-³He fusion competitive with coal + nuclear | 1990/1991 | STUDY-EXTRAPOLATION | [S6][S8] |
| Cost to LEO | **"Today it costs = $4000/kg to place material in low earth orbit"**; "must be multiplied by 4 to 6 to place the same kg on [the Moon]" | 1990, nominal USD | MEASURED (quoted from contemporaneous NASA cost) | [S6] |
| Launch-cost base case | **$1,000/kg**, sensitivity $100–5,000/kg | 1990 | STUDY-EXTRAPOLATION | [S5] |
| Launch cost required for commercial viability | **"about $3000/kg"** to the Moon | 1990 | STUDY-EXTRAPOLATION | [S5] |
| Launch mass ceiling | **"< 150 tonnes/miner"**; He-3 selling price **"> $500/g"** | 1990 | STUDY-EXTRAPOLATION | [S5] |
| Capital cost assumptions of the fusion plant | coal **$1,400/kWe**, fission **$2,650/kWe** (DOE summaries of existing plants) | 1990 | MEASURED (existing plants) | [S6] |
| Mining cost implied | At a $1 billion/tonne target, mining+processing+shipping ≈ **$6/tonne of regolith**; $3/tonne for a 50% return | 1988 | STUDY-EXTRAPOLATION | [S1][S2] |
| Recoverable resource | **~2 × 10⁵ tonnes** readily recoverable (Wisconsin); **1,000,000 tonnes** "potential resource base" (Kulcinski) | 1991 / 1988 | STUDY-EXTRAPOLATION | [S8][S2] |
| Energy value of the resource | 10 GWe·y per tonne of He-3 → 2 × 10³ TWe·y total; ≈330 years of world demand at 6 TWe·y/yr | 1991 | STUDY-EXTRAPOLATION | [S8] |
| Energy payback of getting 1 kg of He-3 | ~1,750 GJ in vs ~600,000 GJ released fusing it with D₂ → **payback ≈ 340** | 1991 | STUDY-EXTRAPOLATION | [S8] |
| Sensitivity of cost of electricity to He-3 price | **~1 ¢/kWh for every additional ~$80/g** paid for fuel | 1993 | STUDY-EXTRAPOLATION | [S10] |
| D-T vs D-³He crossover | **$2,500–3,500/g** (i.e. $2.5–3.5 M/kg) | 1993 | STUDY-EXTRAPOLATION | [S10] |

## 1.3 The provenance of the three popular numbers — a correction

### "$28/kg (lunar) and $60/kg (terrestrial)" — NOT TRACEABLE TO A PRIMARY SOURCE

I searched the full recovered 1990s corpus (11 NASA/NTRS documents plus the Wisconsin review) for the
strings "$28", "28/kg", "$60", "60/kg", "trillion", plus exact-phrase web searches. **No primary document
contains either figure.** Every dollar figure in the primary corpus is per *gram* and per *tonne*, never
per kilogram: $1,000/g, $1,000–2,000/g, $2,500–3,500/g, $1–2 billion/tonne.

Two things make "$28/kg lunar / $60/kg terrestrial" look like a garbled transmission rather than a lost
primary source:

1. **A units collapse from "per gram" to "per kilogram."** The NASA numbers are $1,000–2,000 **per gram**
   = $1,000,000–2,000,000 **per kilogram**. Reproducing them as "$28/kg" misstates the primary figures by
   a factor of ~40,000–70,000.
2. **The only "$28" in the whole primary and scholarly corpus is the price of *gold*.** Schmitt's 2006 lunar He-3 chapter values He-3 at "~$1400/g (US $40,000/oz)" and immediately compares it with "about US $28/g (US $800/oz) for gold at the beginning of 2009" [S45]. A popular reteller who kept the number, dropped the commodity and converted per gram to per kilogram would produce exactly the "$28/kg" that now circulates for lunar helium-3.
3. **The "$60/kg" figure matches the bulk price of helium-4, not helium-3.** Industrial helium-4 is quoted at
   roughly **$60/kg (liquid, industrial grade)** in the same 2023–2025 USGS/BLM market summaries that quote
   He-3 at $2,000–2,500/L [S24]. A reader who picked up the wrong isotope price, then divided the NASA
   *per-gram* number by 1,000, would land on exactly this pair.

**Finding (flagged as unverified/unsourced):** the "$28/kg lunar, $60/kg terrestrial" pair has **no
traceable primary origin** in the NASA, DOE, USGS or NTRS corpus. It should not be cited in a book without
an explicit caveat, and any manuscript using it must state that the primary NASA/DOE figures were
$1,000–2,000 **per gram**. I could not locate a version of this pair with an attributable original author
after extensive searching; it should be treated as folklore, not as a finding of the 1990s studies.

### The "$3 trillion" lunar resource value — ALSO NOT A PRIMARY-SOURCE FIGURE

The popular "$3 trillion" also fails primary-source tracing:

- The 1990s primary resource base is **1,000,000 tonnes** (Kulcinski, 1988) or **2 × 10⁵ tonnes** readily
  recoverable (Wisconsin, 1991) [S2][S8]. At the NASA/DOE price of $1,000–2,000/**g**, 1,000,000 tonnes
  (= 10⁹ kg = 10¹² g) is worth **$1,000–2,000 trillion** — i.e. the primary studies imply a number three
  orders of magnitude *larger* than "$3 trillion."
- Current press reproduces "$3 trillion" in two ways: as a **ChatGPT-generated estimate** reported
  verbatim in 2026 space-trade press ("its total market value could reach at least $3 trillion – and
  possibly as much as a whopping $15 quadrillion, ChatGPT estimated" [S37]), and as press arithmetic
  (1 million tonnes × ~$3,000/kg = $3 trillion) that appears in no NASA, DOE or USGS document.

**Correct version:** the "$3 trillion" is neither a NASA projection nor a coherent market estimate. It
understates the 1990s study economics by ~3 orders of magnitude, and overstates any realistic near-term
market by ~8 orders of magnitude (the entire current world market is ~$25 M/yr, §2.3). The honest
statement is: *the 1990s NASA/DOE studies valued lunar He-3 in the range of $1,000–2,000 per gram, which
would make the resource base worth $10³–10⁶ trillion — and the reason that never approached reality is that
no fusion industry, and no bulk demand of any kind, ever materialised.*

## 1.4 What has happened to those projections since 1993

| Variable | 1990s assumption | 2025–2026 reality | Verdict |
|---|---|---|---|
| He-3 fuel price needed for viability | $1,000–4,000/g | Market price **$2,000–2,500/L (STP) ≈ $15–19 M/kg = $15,000–19,000/g** [S24][S27] | **Assumption validated and exceeded** — the price side of the old projection was if anything conservative |
| Delivery cost to the Moon | $4,000–6,000/kg (1990); $1,000/kg base case | **≈ $1.2 M/kg** (NASA OIG, on 2023 CLPS task orders; NASA's own 2019 estimate was $1 M/kg) [S21] | **Failed by ~200–1,200×** |
| Launch cost to LEO | $4,000/kg | Falcon 9 list $3,246/kg (2026 list price, 2025$); rideshare $6,868–7,000/kg; Electron $31,482/kg; SLS $47,477/kg [S30] | **Roughly flat in nominal terms; ~2.3× better in real terms** — the one assumption that held |
| Cost of the binding constraint on fusion | fuel was framed as the economic hinge | **Capital cost is the hinge.** NASEM (2021): a fusion FOAK plant needs total overnight construction cost **< $5–6 billion** to be viable in today's US market [S25]; EU Parliament 2026 model: **$11,000/kW (2035) → $8,000/kW (2050)** [S29] | **The 1990s framing is obsolete** |
| Fusion deployment timeline | commercial fusion "in the 1990s" [S6] | DOE Fusion S&T Roadmap (2026 update): **Fusion Pilot Plant in the 2030s**; D-T dominant; tritium breeding blanket is the critical path [S28] | **Optimistic by ~40 years** |
| Classification of lunar He-3 by the resource agency | "1,000,000 tonnes potential resource base" | **USGS Circular 1507 (2023): He-3 is an "inferred unrecoverable resource"; "there is little urgency in completing a formal assessment of 3He as a lunar resource"** [S16] | **Downgraded** |

**What would have to be true for the old projection to hold.** The 1990s case had three legs: (i) fusion
becomes commercial, so that He-3 has a buyer; (ii) He-3 sells at ≥$500/g; (iii) hardware reaches the Moon
at ~$3,000/kg. Legs (ii) and (iii) are the ones that broke. Leg (ii) held — the market price today is
~30× the base case — but only because the market is measured in **litres**, not tonnes. Leg (iii) failed by
two to three orders of magnitude and is the true binding constraint, because *the delivery cost of the
extraction plant is what the economics of lunar He-3 actually are about.* Leg (i) has slipped from the
1990s to the 2030s, and when it arrives it will be D-T fusion, for which He-3 is not required at all.

---

# 2. THE REAL MARKET TODAY

## 2.1 Price

| Product | Price | Year / basis | Class | Source |
|---|---|---|---|---|
| He-3, research grade, gas at STP | **$2,000–2,500 per litre** | 2024–2025 quote | VENDOR | DOE Isotope Program pricing, as compiled by industry [S24][S27] |
| He-3, same, converted to mass | **≈ $15–19 million per kg** (1 kg of He-3 = 7,480 L at STP; 3.016 g/mol ÷ 22.414 L/mol) | 2024–2025 | COMPUTED | as above |
| He-3, headline price in current press | "around $20 million per kilogram" | 2026 | CLAIM (press, consistent with the arithmetic above) | [S26][S32] |
| He-3, historical market price | **$100–200/L** for years before the shortage | pre-2009 | MEASURED (market) | [S18] |
| He-3, shortage-era commercial price | **"$2,000 per liter or more"** | 2009–2011 | MEASURED (market) | [S18] |
| Helium-4 (different isotope, for contrast) | **≈ $60/kg liquid, industrial grade** | 2023–2025 | MEASURED (market) | [S24] |

Suppliers quoted (request-a-quote, no public price lists): ISOFLEX (≥99.8% atomic fraction, tritium
≤1×10⁻¹¹) [S19], Spectra Gases, Air Liquide–Laurentis, Chart Industries. **There is no exchange-traded
price and no public per-kilogram list price; the per-litre figure is a negotiated quote for litre-scale
research quantities.** Any book chapter that quotes "the price of helium-3" must specify this.

## 2.2 Volume actually sold, and end uses

| End use | Current demand | Notes | Class | Source |
|---|---|---|---|---|
| Nuclear / homeland security (radiation portal monitors, well logging) | **6,000 L/yr** (capped by supply) | Down from ~70,000 L/yr in 2008; each portal monitor ~50 L | MEASURED (estimate) | [S27][S18] |
| Medical imaging (hyperpolarised ³He MRI) | **300–800 L/yr**, down from ~1,800 L/yr | Collapsed after XENOVIEW (non-He-3) replaced He-3 cardiac imaging | MEASURED (estimate) | [S27] |
| Dilution refrigerators (cryogenics, incl. quantum computing) | **3,000–3,500 L/yr** | Flat-to-modest growth; now the fastest-growing segment | MEASURED (estimate) | [S27] |
| Other scientific uses | **~1,000 L/yr** | NMR tracers, spectroscopy, lasers | MEASURED (estimate) | [S27] |
| **Total current demand** | **≈ 11,000 L/yr ≈ 1.5 kg/yr** | | MEASURED (estimate) | [S27] |
| Peak demand (2008) | 70,000–80,000 L/yr | Post-9/11 portal-monitor build-out; DOE/NIDC records demand "as high as 70,000 liters per year was outpacing government supply in 2008" | MEASURED | [S18][S20][S38] |

## 2.3 Market size in dollars — the number that reframes everything

**COMPUTED:** 11,000 L/yr × $2,000–2,500/L = **$22–28 million per year of total world He-3 sales.**

That is the entire global helium-3 market: roughly **$25 M/yr and ~1.5 kg/yr**. For comparison, the
helium-4 market is quoted at **$7.1 billion in 2024** [S23]. He-3 is ~0.3% of the helium market in
dollars and a rounding error in tonnage.

**This is the single most important number in the subject.** The 1990s studies assumed "potentially 100s of
tonnes [of He-3 demand] by 2050" [S2]. The actual market in 2026 is **1.5 kg/yr** — a factor of ~10⁵ short
of the 1990s demand assumption, with no fusion plant of any kind buying any of it.

## 2.4 Terrestrial supply: how it is made, and why it caps the price

Supply is an **annuity, not a flow**: it is fixed by the tritium stockpile and the tritium half-life
(12.32 yr ⇒ ~5.5%/yr decay rate [S18]). DOE's own Isotope Program states that it "projects its helium-3 (He-3) recovery and inventory management activities will meet important Federal demands for several decades to come," and that "each year, thousands of liters of He-3 gas are made available to crucial applications including government research, national security activities, and medical diagnostic procedures" [S38].

| Source | Volume | Class | Source |
|---|---|---|---|
| US nuclear-weapons programme (tritium decay at Savannah River; Watts Bar/Sequoyah TPBAR irradiation) | **8,000–10,000 L/yr**, of which ~6,000 L/yr is earmarked for US government use | MEASURED (estimate) | [S27] |
| Russian nuclear programme | **~300 L/yr**, not currently exported | MEASURED (estimate) | [S27] |
| Air Liquide–Laurentis (tritium byproduct from CANDU heavy-water reactors, Ontario) | **1,000 L/yr initially**, growth potential 3,000–5,000 L/yr | MEASURED (estimate) | [S27] |
| Recycled streams from detectors/MRI, other traces | **<1,000 L/yr** | MEASURED (estimate) | [S27] |
| Accelerator production of ³He/³H | Studied; not economic at present scale | STUDY-EXTRAPOLATION | [S18] |
| US total production | **~1 kg/yr**; worldwide **< 4 kg/yr** | MEASURED (estimate) | [S26] |

**Price-ceiling implication (analysis, not a source claim):** because supply is fixed by the tritium
decay rate and demand is now *falling* in security and medicine (substitutes: BF₃, Li-6 scintillators,
B-10-lined proportional counters [S20]; XENOVIEW [S27]), the price of He-3 is set by **R&D willingness to
pay**, not by scarcity economics. A $20 M/kg price therefore carries **no information** about the economic
viability of lunar supply: it is the price of a scarce research gas in litre quantities, not the price of
millions of tonnes of fusion fuel. Any economic argument that runs "He-3 is worth $20 M/kg, therefore lunar
He-3 is profitable" commits a category error, and it is the most common one in the popular literature.

## 2.5 If fusion worked: how much He-3, and at what fuel cost

**COMPUTED (mine, with the inputs shown):**

- D-³He reaction energy: 18.3 MeV = 2.932 × 10⁻¹² J per reaction; ³He atom mass 3.016 u = 5.009 × 10⁻²⁷ kg.
- **Thermal energy content of He-3 = 5.85 × 10¹⁴ J/kg = 1.63 × 10⁸ kWh_th/kg.**
- **1 GW thermal** of D-³He fusion consumes **54 kg of He-3 per year**.
- **1 GW electric** consumes **~106 kg/yr at 50% net efficiency**, ~135 kg/yr at 40%.
- **Primary cross-check:** Li & Wittenberg (1993) state that a **500-MW (electrical) fusion power plant
  required 53 kg/yr of He-3** [S9] — i.e. 106 kg/yr per GWe, matching the computation above.
- **D-T comparison:** 1 GW electric at 40% efficiency needs ~140 kg of **tritium** per year. At the
  unsubsidized DOE tritium production cost of **$84,000–130,000 per gram** [S18], purchased tritium would
  cost ~$12–18 M/yr per GWe — i.e. **$1.4–2.1/kWh**. That is precisely why D-T economics depend entirely on
  **in-plant tritium breeding** from lithium; the separated-tritium market price is irrelevant to D-T
  electricity cost.

**COMPUTED — He-3 fuel cost per kWh** (using 106 kg per GWe-yr, 8.76 × 10⁹ kWh per GWe-yr):

| He-3 price | Fuel cost | Note |
|---|---|---|
| $10/kg | 0.00012 ¢/kWh | irrelevant |
| $1,000/kg | 0.0012 ¢/kWh | the 1990s base case — fuel is free |
| $100,000/kg | 0.12 ¢/kWh | still small vs a fusion LCOE of tens of ¢/kWh |
| $1,000,000/kg | 1.21 ¢/kWh | ~ the 1993 D-T/D-³He crossover ($2.5–3.5 M/kg) [S10] |
| **$15–19 M/kg (today's market)** | **18–23 ¢/kWh** | **more than a plausible entire fusion LCOE** |

So: **He-3 at today's research-grade price would be a fuel-cost problem, not a solution.** For D-³He to
out-compete D-T on fuel alone, He-3 must land at **≲$1 M/kg** — the same order as the 1990s studies'
assumptions and roughly **1/20th of today's quoted price** (and note: a *bulk* price for thousands of
tonnes would be far below the litre-scale research price anyway).

---

# 3. THE COST SIDE: EXTRACTION

## 3.1 What the primary sources actually costed — and what they did not

**Critical methodological finding: the 1990s primary studies costed the *transport and the plant*, not the
"trillions."** The enormous figures in circulation are **resource values at an assumed price**, not
extraction capital costs. The primary costed items are:

| Item | Figure | Year / basis | Class | Source |
|---|---|---|---|---|
| Launch mass ceiling per miner | **< 150 t/miner** | 1990 | STUDY-EXTRAPOLATION | [S5] |
| Transport of a 25 t/yr mining system to the Moon | **"well under 30 billion dollars"** (at $1,000/kg this allows 30,000 t to be transported) | 1990 | STUDY-EXTRAPOLATION | [S5] |
| Operating cost of the lunar operation | **"well under a billion dollars per year"** | 1990 | STUDY-EXTRAPOLATION | [S5] |
| Mark II miner (Kulcinski et al., AIAA-96-0490, 1996) | **~18 t mass, 200 kWe, ~5 million t/yr regolith throughput, 1,630 t/hr excavation, ~1 km² footprint, 33 kg of He-3 per year per miner** | 1996 | STUDY-EXTRAPOLATION | [S13] |
| Fleet of 8 Mark II miners | 262 kg He-3/yr (vs. the 25 t/yr once discussed) **plus ~1,700 t LH₂ byproduct** | 2020 restatement of 1996 study | STUDY-EXTRAPOLATION | [S13] |
| Volatiles released per kg of He-3 mined | **18.2 t** (H₂, H₂O, CO, CO₂, CH₄) | 2020 restatement | STUDY-EXTRAPOLATION | [S13] |
| Regolith processed per kg of He-3 | **~1.4 × 10⁵ tonnes** | 1993 | STUDY-EXTRAPOLATION | [S9] |
| Radiator area needed to condense volatiles | **~830 m² per kg of He-3 per lunar month** | 1988 | STUDY-EXTRAPOLATION | [S1] |
| Current order-of-magnitude extraction cost | **$20–100 M per kg** | 2026 | STUDY-EXTRAPOLATION (secondary estimate) | [S26] |
| Modern excavator yield | **25–30 g of He-3 per year per unit** | 2026 | STUDY-EXTRAPOLATION (from Interlune's own design) | [S26] |

**The 1,000× discrepancy that breaks the 1990s economics.** The 1996 Mark II design (33 kg/yr of He-3 from an
18 t unit) and the 2026 Interlune excavator (25–30 g/yr per unit) differ by roughly **three orders of
magnitude in yield per unit of landed mass**. Nothing in the public record reconciles them. The 1990s
economics assumed the former; the 2026 extraction-cost estimates ($20–100 M/kg) reflect the latter. A book
chapter that quotes the 1990s capital cost structure without quoting the modern yield is quoting a dead
design.

## 3.2 Per-kilogram extraction cost — what exists

- **1990s:** no published per-kilogram *extraction* cost. The primary sources give a **resource value**
  ($1,000–2,000/g), a **fuel cost** (9.18 mills/kWh at $1,000/g), and a **mining cost limit**
  ($6/tonne of regolith at a $1 billion/tonne target price) [S1][S6].
- **1991 Wisconsin review:** the *mine-gate* cost path — "the unit cost is high in 2015 because of the
  startup of the lunar operation. After 10 years of operation the unit cost decreases to < $2000/g of ³He;
  thereafter, the cost per gram of ³He in constant 1990 dollars decreases rapidly and reaches a plateau of
  < $300/g after 2040" [S8]. **Note this is a modelled 1991 cash-flow path, not an observation**, and it
  assumes the whole 1990s fusion scenario materialises.
- **2026:** $20–100 M/kg (order of magnitude, cited by the Belfer Center explainer) [S26].

**Flagged:** the frequently repeated claim that lunar He-3 extraction would cost "trillions of dollars" is
a conflation of *resource value at $1,000–2,000/g* with *capital cost*. No primary source in the corpus
costs an extraction plant at trillions of dollars.

## 3.3 Earth-return vs in-situ: the published comparison

**Finding: there is no published, costed, head-to-head comparison of the two architectures that survives
scrutiny.** What exists:

- **In-situ is assumed, not compared.** CP-10018 assumes mining, beneficiation and separation happen on the
  Moon and the He-3 is returned; the economics are built around returning a *gas*, not ore [S1][S11]. The famous
  "830 m² radiator per kg of He-3 per lunar month" is an in-situ thermal-management cost [S1].
- **The economic argument for in-situ is structural, and can be shown arithmetically** (§4.2): because
  ~1.4 × 10⁵ t of regolith must be processed per kg of He-3, Earth-side processing is dead on arrival at
  any launch price above ~$221/kg (§4.4).
- **A thermal sanity check nobody in the primary corpus performs.** Heating regolith to release the
  solar-wind volatiles (the 1990s process was pyrolysis of ilmenite/agglutinates at ~700 °C) costs, at
  1.4 × 10⁵ t per kg of He-3, ΔT ≈ 600 K and c_p ≈ 0.8 kJ/kg·K: **Q ≈ 6.7 × 10¹³ J ≈ 18.7 GWh of heat per
  kg of He-3** (COMPUTED). Against He-3's 162 GWh_th/kg, that is an ~8.7:1 energy payback — acceptable, and
  it implies only ~230 MW of continuous thermal power for a 1 GWe plant. So the thermal case is *not* the
  killer; the killer is mass, yield and market (§4.3).
- **The genuinely under-studied variable is the 1990s-vs-2020s yield gap** (§3.1) and the processing energy
  of whatever replaces bulk pyrolysis — the 2021 NASA study's ~350 kWe figure corresponds to a far smaller
  throughput than the Mark II case [S12].

## 3.4 Is there a surviving published comparison of lunar vs terrestrial He-3?

**Finding: no.** The 1988 NASA assessment by Robert E. English is the closest thing, and its conclusion is
negative and methodological:

> "Because the processes of extracting and delivering energy from terrestrial and lunar sources differ so
> markedly, **only in the crudest sense could one equate their economics.**" [S4]

and, on the substance:

> "**Only the very richest lunar ores cited in reference 2 exceed coal in their energy density**, and the
> principal range of lunar energy sources has energy densities far below that of coal. **The leanest lunar
> ores are thus surely not economic as energy sources here on Earth.**" [S4]

English's numbers: lunar soil energy content **0.01–67 GJ/tonne**, versus coal **28 GJ/tonne** [S4]. He
also brackets ³He in He from **1.3 to 423 atoms per million** (the upper end being the solar-wind
fraction) [S4].

**Correct bottom line for a book:** the "lunar He-3 versus terrestrial He-3" comparison has **never been
done properly**. The honest framing is the one English used — a *crude* comparison — plus the modern
observation that terrestrial He-3 is limited to ~1.5 kg/yr of demand and that the binding constraint on
lunar He-3 is the landed mass of an extraction plant that has never been built.

---

# 4. THE MASS AMPLIFICATION ARGUMENT

## 4.1 Launch cost: achieved, and announced

| Vehicle | Price | Payload | $/kg | Year | Class | Source |
|---|---|---|---|---|---|---|
| Falcon 9, dedicated, LEO | $74M list | 22,800 kg | **$3,246** (2025$) | 2026 list | VENDOR → COMPUTED | [S30] |
| Falcon 9, rideshare | $6,500/kg list | — | **$6,868** (2025$) | 2023 list | VENDOR → COMPUTED | [S30] |
| Falcon 9, rideshare (live booking) | $350,000 per 50 kg | 50 kg | **$7,000** | flights from Mar 2027, quoted Nov 2026 | VENDOR | [S31] |
| Electron, dedicated, LEO | $7.5M | 300 kg | **$31,482** (2025$) | 2019 price | VENDOR → COMPUTED | [S30] |
| SLS Block 1 | $4.10B | 95 t | **$47,477** (2025$) | 2022 | MEASURED (NASA OIG audit) | [S30] |
| Starship | ~$10M per flight | 100 t | **~$100** | — | **CLAIM (announced target, not achieved)** | [S30] |
| **To the lunar surface (CLPS)** | NASA's 2019 estimate **$1,000,000/kg**; 2023 task-order prices **≈ $1,200,000/kg** ("or 20 percent more, and likely higher in future years") | — | **$1.2M/kg** | 2019/2023 | MEASURED (NASA OIG audit of task orders) | [S21] |

Per-mission CLPS task orders, for the actual delivered-price distribution (secondary compilation of NASA
task orders — treat as indicative, flag): Blue Ghost M1 $93.3M/150 kg = $622k/kg; IM-2 ≈$70M/130 kg =
$538k/kg; Peregrine M1 $79.5M/90 kg = $883k/kg [S46].

Two caveats that a technical book must carry: (i) **list price ≠ internal cost** — the $3,246/kg figure is
computed from a published price list, not from audited marginal cost; (ii) **NASA's $1.2M/kg is "price per
kg of mass delivered to the surface," which is the correct metric for ISRU business cases** and is the
number the 1990s studies needed and did not have.

## 4.2 The published concentration, and the resulting mass

| Source | Concentration of ³He in lunar regolith | Class | Source |
|---|---|---|---|
| USGS Circular 1507 (2023) | **2.4 – 26 ppb by mass**, from Apollo samples | MEASURED | [S16] |
| NASA / AIAA ASCEND 2021 (Olson, Kennedy Space Center) | Apollo 11 bulk sample 10084: **mean 11.8 ppb, range 9.22 – 17.9 ppb**; design value **10 ppb** | MEASURED | [S12] |
| Li & Wittenberg (1993) | **~1.4 × 10⁵ tonnes of regolith per kg of He-3** (≈ 7.1 ppb effective, i.e. losses and average grade) | STUDY-EXTRAPOLATION | [S9] |
| Belfer (2026) | "2.4 to 26 parts per billion by mass"; "these are estimates, not measurements" | secondary | [S26] |
| Popular/encyclopaedic | "over 150 tons of regolith must be processed to obtain 1 gram of helium-3" | tertiary | [S47] |

**COMPUTED — regolith mass per kg of He-3** (mass = 1 ÷ concentration):

| Concentration | Regolith per kg He-3 |
|---|---|
| 2.4 ppb (USGS low end) | 4.17 × 10⁸ kg = **417,000 t** |
| 7.1 ppb (Li & Wittenberg effective) | 1.41 × 10⁸ kg = **141,000 t** |
| 10 ppb (NASA 2021 design value) | 1.0 × 10⁸ kg = **100,000 t** |
| 11.8 ppb (Apollo 11 mean) | 8.47 × 10⁷ kg = **84,700 t** |
| 20 ppb | 5.0 × 10⁷ kg = **50,000 t** |
| 26 ppb (USGS high end) | 3.85 × 10⁷ kg = **38,500 t** |

## 4.3 The three architectures, costed out

**(a) Earth-return of raw regolith, processed on Earth.** 84,700 t of regolith per kg of He-3 must be
launched: 8.47 × 10⁷ kg × $6,868/kg (rideshare) = **$5.8 × 10⁸ per kg of He-3**; at $1.2 M/kg (CLPS-class
surface delivery) = **$1.0 × 10¹¹ per kg of He-3**. Dead on arrival. No serious study has proposed this.

**(b) Return of a beneficiated concentrate.** If beneficiation enriches ³He by 100×, 847 t per kg of He-3:
8.47 × 10⁵ kg × $6,868/kg = **$5.8 × 10⁶ per kg** — cheaper than today's $18.7 M/kg terrestrial He-3 by
~3×; but at $1.2 M/kg delivery it is **$1.0 × 10⁹ per kg**, far worse. The architecture therefore hinges
entirely on the enrichment ratio and on future launch prices, and no primary study establishes the former
in a form that supports a business case.

**(c) In-situ processing on the Moon (the only surviving architecture).** Nothing returns except the He-3
itself. The mass that must be landed is the *plant*. Using the 1996 Mark II design [S13]:

- 18 t of hardware per unit, 33 kg of He-3 per year per unit ⇒ **545 kg of landed hardware per (kg/yr) of
  production capacity**.
- Landed at today's CLPS price of $1.2 M/kg: **$654,000 per (kg/yr) of capacity**; capitalised over a
  10-year life at 10% (CRF 0.1627): **≈ $106,000 per kg of annual capacity**. Against a He-3 price of
  $18.7 M/kg that is **0.6% of revenue** — at *today's research-scale price*, the hardware is affordable.
- Landed at the 1990 target of $3,000/kg: $54M capex for a unit yielding 330 kg over its life =
  **$163,000/kg** — which is why the 1990s case worked on paper.

**But the modern design breaks it.** Interlune's excavator yields **25–30 g of He-3 per year per unit**
[S26], ~1,000× below the Mark II design. At $18.7 M/kg that is **$467,500 of revenue per unit per year**;
over 10 years at 10% (annuity factor 6.14) = **$2.87 M lifetime revenue per unit**. Therefore:

> **A commercially viable modern unit must land for less than ~$2.4 t** (at $1.2 M/kg), or the landed
> price must fall to **~$160/kg** for an 18 t Mark II-class unit.

This is the cleanest statement of the modern breakeven, and it is not something the primary literature says
out loud.

## 4.4 Breakeven launch costs, stated directly

| Question | Breakeven |
|---|---|
| At what launch cost does **Earth-side processing** of lunar regolith stop making sense? | It stops making sense at any price above **~$221/kg** of regolith launched (=$18.7 M/kg ÷ 8.47 × 10⁷ kg). Even at that price it loses to in-situ processing by ~3 orders of magnitude. |
| At what launch cost does **returning He-3** stop making sense? | Never a constraint: returning 1 kg from the Moon at $10,000/kg (Starship-class aspiration) costs $10,000 — **0.05%** of its $18.7 M/kg value. |
| At what landed cost does **in-situ extraction** work with modern yields? | **< ~2.4 t of hardware per unit** at $1.2 M/kg, or **≤ $160/kg** for an 18 t Mark II-class unit. |

## 4.5 What the arithmetic says

1. **The concentration problem is brutal**: 10⁸ kg of regolith per kg of fuel. Any architecture that moves
   regolith is dead.
2. **In-situ processing is not a preference, it is forced by arithmetic.**
3. **The economics are decided by (landed mass) × (yield)** — and the modern excavator's yield is ~1,000×
   worse than the 1990s design. That single factor moves extraction cost from ~$65,000/kg (Mark II at
   $1.2 M/kg landed: $21.6M ÷ 330 kg) to the $20–100 M/kg now quoted.
4. **The fuel price was never the problem.** At $1,000/g the 1990s case had fuel contributing 9–11 mills/kWh
   against a 69 mills/kWh plant cost; at today's $18.7 M/kg it would contribute 18–23 ¢/kWh. The old
   projection's fuel-price assumption is the one thing that was validated — by a market that buys 1.5 kg a
   year for dilution refrigerators.

---

# 5. COMPARATIVE ISRU ECONOMICS

## 5.1 What NASA itself identifies as the first rational target

The NASA Lunar ISRU Technology Overview (May 2022) states the doctrine plainly:

> "**ISRU starts with the easiest resources to mine, requiring the minimum infrastructure, and providing
> immediate local usage**" and "The initial focus is on the lunar South Pole region." [S14]

Its entire portfolio is water (3 mining approaches, 6 water-extraction technologies, 9 water-electrolysis
projects, industrial-scale target 10s of mT/yr), oxygen and metals from regolith (carbothermal reduction;
targets 10 mT O₂/yr and 10,000 kg/yr of product gas), and regolith construction. **There is no helium-3
programme anywhere in NASA's ISRU portfolio** [S14].

USGS Circular 1507 orders the same priority by a different method: regolith for construction and regolith
for oxygen have "stated needs"; helium-3 has "little urgency" because "fusion reactors are in the research
stage, and it is unclear if ones that use ³He will be producing power on an industrial scale in the next 30
years" [S16].

## 5.2 Ranked comparison on a common basis

| Target | Near-term market? | Price/economics anchor | Launch-mass avoided (per unit of product) | Verdict |
|---|---|---|---|---|
| **Water (propellant + life support)** | **Yes** — direct Artemis/CLPS-driven demand | Earth propellant: $1/kg at surface → $4,000/kg to LEO → **$36,000/kg delivered to the lunar surface**; lunar-made $500/kg at the surface; business case assumes lunar propellant sold at a **25% discount** to Earth delivery; NPV positive at 10% in many scenarios [S15] | Removes the propellant mass from Earth launch entirely | **First rational target.** |
| **Oxygen (LOX)** | **Yes** — life support and oxidiser | Industrial-scale NASA targets: 10 mT O₂/yr per facility [S14] | — | **Second.** |
| **Regolith for construction/shielding** | **Yes (in place)** | Each kg of shielding not launched saves **$1.2 M** at today's CLPS prices [S21] | 1:1 | **Third, and enormously undervalued** — the highest-value ISRU use is the material you never launch. |
| **Metals (silicon, aluminium)** | Partial — no established market | — | — | **Fourth.** |
| **Helium-3** | **No** — no bulk demand; the 2026 market is ~1.5 kg/yr for cryogenics | USGS: "inferred unrecoverable resource" [S16]; extraction cost $20–100 M/kg [S26] | — | **Last, by a wide margin.** |

**The He-3 synergy argument, in its strongest form:** 1996 Mark II mining releases **18.2 t of volatiles per
kg of He-3**, and eight Mark II miners would yield ~1,700 t of LH₂ alongside 262 kg of He-3 [S13]. So He-3
mining could, in principle, *feed* a propellant plant. But the causality runs the wrong way for a business
case: the propellant is worth more, and the propellant does not need the He-3.

---

# 6. INVESTMENT AND POLICY

## 6.1 The legal framework — what is settled and what is not

| Instrument | Content | Status | Source |
|---|---|---|---|
| Outer Space Treaty (1967), Art. I | Exploration and use "shall be the benefit and in the interests of all countries" and "the province of all mankind" | In force; does not address resource extraction | [S26][S48] |
| OST Art. II | Outer space, including the Moon, "is not subject to national appropriation by claim of sovereignty, by means of use or occupation, or by any other means" | In force; silent on extraction of a *resource* by a private company | [S26][S48] |
| Moon Agreement (1979) | Moon's resources are the "common heritage of mankind"; calls for an international regime | In force for **17 states**; **not ratified by the US, Russia or China** — so it binds nobody capable of extraction | [S26] |
| US Commercial Space Launch Competitiveness Act (2015), Title IV | "space resource" = "an abiotic resource in situ in outer space" (includes water and minerals); US citizens entitled to **possess, own, transport, use, and sell** space resources | In force | [S34] |
| US Executive Order 13914 (2020) | US "does not view [outer space] as a global commons"; directs objection to treating the Moon Agreement as customary law | In force | [S26] |
| Artemis Accords §10 (2020) | "The Signatories affirm that the extraction of utilization of space resources **does not inherently constitute national appropriation** under Article II"; safety zones as a coordination mechanism; reporting to the UN Secretary-General | **76 signatories by 25 Sept 2026**; **Russia and China have not signed**; Russia has called the Accords "too U.S.-centric" | [S33][S26] |
| National resource laws | Luxembourg 2017; UAE 2019; Japan 2021 (permit-based); others follow the US template | Unilateral, no international agreement | [S26][S35] |
| China | March 2024 submission to the COPUOS Working Group on Legal Aspects of Space Resource Activities: resource utilisation is permissible but must comply with the OST. The China–Russia ILRS "has published no legal position of its own on resource rights." | **No published national resource-ownership statute identified** | [S36][S26] |
| COPUOS Working Group on Legal Aspects of Space Resource Activities (2022– ) | Initial recommended principles | **Non-binding; no dispute-resolution body** | [S26] |

**Settled:** that extraction is not prohibited by the OST, at least in the interpretation adopted by the US
and the Artemis signatories; that no state has claimed lunar territory.
**Not settled:** whether unilateral safety zones can function as de facto first-in-time claims; how to
handle competing claims at the same site; what (if anything) non-spacefaring states are owed; and who
adjudicates any of it. **Flag:** the characterisation of China's 2024 COPUOS submission here rests on an
academic secondary source [S36]; I did not obtain the Chinese submission text itself.

## 6.2 Real, public money and real, public commitments

| Party | What is actually committed | Amount | Class | Source |
|---|---|---|---|---|
| Interlune (Seattle, founded 2020; CEO Rob Meyerson; chairman Harrison Schmitt) | **Equity raised** | **US$18M seed** (as of Mar 2024) | MEASURED (company-reported) | [S41] |
| Interlune | DOE grants, NASA TechFlights, NSF SBIR award (2023), US Air Force cryogenic-distillation contract | not disclosed | CLAIM | [S26] |
| Interlune → **Bluefors** (cryogenics, Finland) | Up to **10,000 L/yr (≈1.3 kg/yr)** of lunar He-3, deliveries **2028–2037** | reported **> $300M** | CLAIM / reported | [S26][S42][S43] |
| Interlune → **Maybell Quantum** | Thousands of litres/yr from 2029 | undisclosed | CLAIM | [S26] |
| Interlune → **DOE Isotope Program** | **3 litres**, delivery by **April 2029** | undisclosed | CLAIM | [S26][S27][S42] |
| Interlune, aggregate | "more than $500 million in binding purchase orders" | **≈ $500M by Sept 2026** | CLAIM (company-reported) | [S26] |
| **Black Moon Energy Corp.** (Houston) | **Contract to supply He-3 to the DOE Isotope Program** — signed 18 Mar 2026 | undisclosed | VENDOR/CLAIM | [S39] |
| Black Moon Energy | **Fusion 1** mission with **JPL/Caltech** for robotic systems, regolith sampling and He-3 resource quantification; CEO states He-3 "will be robotically compressed into transport cylinders and returned at a cost substantially lower than any potential terrestrial supply" | undisclosed | CLAIM | [S39] |
| Black Moon Energy ↔ **TAE Technologies** | Strategic helium-3 supply and commercialisation agreement, 5 Aug 2026 | undisclosed | CLAIM | [S40] |
| Pulsar Helium | **Terrestrial** He-3 discovery at Topaz, Minnesota: up to 14.5 ppb in produced gas (1 Oct 2025; analysed by Smart Gas, verified by WHOI) | n/a | MEASURED (lab) | [S44] |

**Precision matters here, and the popular version is wrong in three ways:**

1. **$500 million is customer *purchase commitment*, not capital committed to extraction.** The only
   publicly reported equity in the entire sector is ~$18M (Interlune, 2024) [S41]. Third-party trackers list
   only $5M of sourced equity [flag: tracker methodology unverified].
2. **The contract volumes are tiny in absolute terms.** Bluefors's 1.3 kg/yr is roughly **85% of the entire
   current world He-3 market** (11,000 L/yr ≈ 1.5 kg/yr) — i.e. the flagship "lunar resource" contract
   would roughly double a market that is itself a rounding error in the helium business.
3. **The contract price implies ~$22 M/kg** ($300M / (1.3 kg/yr × 10 yr)), i.e. lunar He-3 is being sold
   at today's *terrestrial research* price — there is no "lunar premium" discount visible in the pricing.

**Timing inconsistency worth stating plainly:** Interlune's deliveries (2028–2037) begin before the company
says lunar extraction can start ("the early 2030s", even if its 2028 lander mission succeeds) [S26]. The
contracts are, in effect, options on a technology and a launch campaign that do not yet exist.

**Nobody has extracted helium-3 from the Moon. No lunar sample of any kind has been returned for He-3
analysis.** The most advanced activity is (i) resource prospecting by rover (Black Moon Energy's Fusion 1
with JPL) and (ii) terrestrial separation-technology development by Interlune ("Cold Capture", reported at
99% purity from industrial-grade helium in 2026, with a claimed ceiling of ~2.5 kg/yr if deployed across US
helium infrastructure) [S26].

## 6.3 What a buildable, commercial-scale demonstration would actually cost

**This is my construction from public contract prices, not a published study figure — label it as such.**

| Milestone | Composition | Order-of-magnitude cost |
|---|---|---|
| **First end-to-end demo** (lander + excavator + return of grams) | One lunar lander (CLPS-class task orders run $70–120M for 90–150 kg); surface operations across multiple lunar days; the excavator; a return vehicle | **$150–400M all-in**, plus $10–20M of company equity |
| **First mine at Mark II scale** (8 units, 262 kg/yr) | 144 t of hardware landed at $1.2 M/kg = $173M; **at the 1990 target of $3,000/kg it is $0.43M — trivial**; plus power, maintenance, return | **$0.5–2B at today's delivery prices** |
| **Sustaining the 2026 contract book** (≈1.3 kg/yr to Bluefors) | With 25–30 g/yr units: **~45–50 units**; at 18 t each, ~850 t of hardware → **$1.0B landed at $1.2 M/kg** | **~$1B+** |

**Who would fund it:** no US agency has a lunar He-3 extraction programme today. The plausible funders are
NASA (IMSA / TechFlights / CLPS), DOE (as *customer* through the Isotope Program, and as R&D funder via
the Isotope Program and the Fusion S&T Roadmap), DoD (cryogenics demand, via Air Force R&D), and private
equity. The structural problem: the single biggest customer (DOE Isotope Program) wants **3 litres**, which
is $40–60M of business in total — smaller than the capital cost of the demonstration needed to deliver it.

---

# 7. THE HONEST BOTTOM LINE

## 7.1 What the most credible studies conclude, and when they place it

| Study | Conclusion (quoted) | Implied timing |
|---|---|---|
| English, NASA Lewis (1988) | "Only the very richest lunar ores cited in reference 2 exceed coal in their energy density, and the principal range of lunar energy sources has energy densities far below that of coal. **The leanest lunar ores are thus surely not economic as energy sources here on Earth.**" [S4] | Negative, on the resource as energy |
| Kulcinski (1993) | D-³He/D-T crossover at "~$2500-3500/g"; "a realistic figure for the worth of ³He on the Earth is ~1 billion dollars per tonne" [S10] | 2010s–2020s, now falsified |
| Kulcinski (1990) | "it is not possible to make detailed quantitative cost estimates" for FRC reactors; D-³He capital cost 20–50% below comparable D-T plants; commercial D-T needs "~$30 B and 30 years" [S5][S7] | Optimistic by ~40 years |
| Wisconsin FTI (1991) | Mine-gate cost falls to "< $2000/g" after 10 years and plateaus at "< $300/g after 2040" [S8] | 2040, in constant 1990 dollars, inside a fusion scenario that never arrived |
| USGS (2023) | "For now, ³He can be classified as an **inferred unrecoverable resource**"; "there is **little urgency** in completing a formal assessment of ³He as a lunar resource" [S16] | Not within 30 years |
| NASEM (2021) | A fusion FOAK plant "will need to have a total overnight construction cost less than **$5 billion to $6 billion** … in order to be viable in the present U.S. electrical marketplace" [S25] | Capex, not fuel, is the binding constraint |
| DOE Fusion S&T Roadmap (2026) | Fusion Pilot Plant **in the 2030s**; D-T dominant; tritium breeding blanket and fuel cycle are the critical path [S28] | 2030s, on D-T |
| Belfer Center (2026) | Extraction cost "$20 to $100 million" per kg, "well above the roughly $20 million for terrestrial helium-3 today"; a single excavator yields 25–30 g/yr; Interlune says "the early 2030s" [S26] | Early 2030s at the very earliest |

**Synthesis:** no credible study places commercial lunar He-3 before the early 2030s, and none places
*fusion-driven* demand — the demand that justified the 1990s economics — inside a decade of that. The
credible near-term activity is measured in litres (DOE's 3 L) and kilograms (Bluefors' ~1.3 kg/yr).

## 7.2 The single most common misrepresentation

> **The popular version:** "Lunar helium-3 is a $3-trillion resource that could be sold for about $28/kg,
> so mining the Moon for fusion fuel is a multi-billion-dollar industry waiting to happen — the obstacle is
> only engineering and launch cost."

> **The correct version:** (1) The primary NASA/DOE studies of 1988–1993 priced He-3 at **$1,000–2,000 per
> gram** — i.e. $1–2 **million** per kilogram — and assumed a fusion market consuming *hundreds of tonnes*
> by 2050. The "$28/kg" and "$3 trillion" figures have **no primary source**; the "$3 trillion" is a press
> artefact (and in one 2026 instance an explicitly AI-generated one), and it is ~3 orders of magnitude
> *below* what the 1990s studies themselves implied. (2) The actual market today is **~11,000 L/yr
> (≈1.5 kg) and ~$25M/yr**, bought by dilution refrigerators for quantum computers and by radiation
> portal monitors — **not by any fusion plant, none of which exists**. (3) The binding constraint on lunar
> He-3 is neither the fuel price nor the resource value: it is the **landed mass and yield of an extraction
> plant that has never been built**, against a delivery cost to the lunar surface of **$1.2 M/kg today**
> versus the **$3,000/kg** the 1990s studies assumed, and a modern per-unit yield of **25–30 g/yr** versus
> the **33 kg/yr** those studies costed. (4) The USGS itself classifies lunar He-3 as an **"inferred
> unrecoverable resource"** with "little urgency" for assessment. (5) And if fusion arrives on the most
> credible schedule — the DOE's 2030s pilot, on **D-T** — it does not need He-3 at all; in D-T the fuel is
> bred on-site from lithium, so there is **no lunar He-3 business case to rescue**.

**The defensible one-line summary for a book:** *lunar helium-3 is a chemically real but commercially
premature curiosity, whose price is currently set by a 1.5 kg/yr research market, whose delivery economics
are dominated by a $1.2 M/kg landing cost, and whose only credible customers are cryogenics, not fusion.*

---

# 8. SOURCE LEDGER

Primary (P) = the issuing body's own document. Secondary (S) = credible secondary analysis. Tertiary (T) =
press/marketing; use only with flags.

| ID | Document | Publisher / author | Date | URL | Class |
|---|---|---|---|---|---|
| S1 | *Lunar Helium-3 and Fusion Power*, NASA Conf. Pub. 10018 | NASA Lewis Research Center / DOE Office of Fusion Energy | Apr 1988 | https://ntrs.nasa.gov/api/citations/19890005471/downloads/19890005471.pdf | **P** |
| S2 | "Economic Geology of Lunar Helium-3" | Kulcinski & Schmitt, in CP-10018 | 1988 | https://ntrs.nasa.gov/api/citations/19890005478/downloads/19890005478.pdf | **P** |
| S3 | "Processes and Energy Costs for Mining Lunar Helium-3" | in CP-10018 | 1988 | https://ntrs.nasa.gov/api/citations/19890005477/downloads/19890005477.pdf | **P** |
| S4 | "Assessment of Lunar Sources of He-3 for Use on Earth" | Robert E. English, NASA Lewis Research Center | 1988 | https://ntrs.nasa.gov/api/citations/19890005482/downloads/19890005482.pdf | **P** |
| S5 | *NASA Lunar Energy Enterprise Case Study Task Force — Executive Summary* | NASA Office of Exploration | 1990 | https://ntrs.nasa.gov/api/citations/19900006520/downloads/19900006520.pdf | **P** |
| S6 | "Analysis of the Financial Factors Governing the Profitability of Lunar Helium-3" | NASA Office of Exploration | 1990 | https://ntrs.nasa.gov/api/citations/19900006522/downloads/19900006522.pdf | **P** |
| S7 | "Importance of Helium-3 for the Future" | Gerald L. Kulcinski, NASA | 1990 | https://ntrs.nasa.gov/api/citations/19900006527/downloads/19900006527.pdf | **P** |
| S8 | WCSAR-TR-AR3-9107-1, *A Review of Helium-3 Resources and Acquisition for Use as Fusion Fuel* | Wittenberg, Santarius, Kulcinski, Ott, Sviatoslavsky, Univ. of Wisconsin FTI | 1991 | https://fti.neep.wisc.edu/fti.neep.wisc.edu/pdf/wcsar9107-1.pdf | **P** |
| S9 | "Lunar Surface Mining for Automated Acquisition of He-3: Methods, Processes, and Equipment" | Y.T. Li & L.J. Wittenberg, Univ. of Wisconsin | 1993 | https://ntrs.nasa.gov/api/citations/19930004819/downloads/19930004819.pdf | **P** |
| S10 | *Fusion Energy from the Moon for the Twenty-First Century* (N93…) | NASA | 1993 | https://ntrs.nasa.gov/api/citations/19930004797/downloads/19930004797.pdf | **P** |
| S11 | "Synergism of He-3 Acquisition with Lunar Base Evolution" | NASA, in CP-10018 | 1988 | https://ntrs.nasa.gov/api/citations/19890005481/downloads/19890005481.pdf | **P** |
| S12 | "Lunar Helium-3: Mining Concepts, Extraction Research, and Potential ISRU Synergies" (AIAA ASCEND 2021, Paper 211018) | Aaron D.S. Olson, NASA Kennedy Space Center | 2021 | https://ntrs.nasa.gov/api/citations/20210022801/downloads/AIAA%20ASCEND%202021%20Paper_211018.pdf | **P** |
| S13 | "Commercialization and Human Settlement of the Moon and He-3" (Kornuta et al., NASA Glenn) | NASA Glenn Research Center | 2020 | https://ntrs.nasa.gov/api/citations/20200002036/downloads/20200002036.pdf | **P** |
| S14 | *NASA Lunar In-Situ Resource Utilization Technology Overview*, Rev B | NASA (KIGAM workshop) | May 2022 | https://ntrs.nasa.gov/api/citations/20220006072/downloads/LIVE-ISRU%20-Overview-RevB.pdf | **P** |
| S15 | *Commercial Lunar Propellant Architecture: A Collaborative Study of Lunar Propellant Production* | NASA/OSTI, doi 10.2172/1503160 | 2018 | https://www.osti.gov/pages/servlets/purl/1503160 | **P** |
| S16 | *Assessment of Lunar Resource Exploration in 2022*, Circular 1507 | Keszthelyi, Coyan, Bennett, Ostrach, Gaddis, Gabriel, Hagerty — USGS | 2023 | https://pubs.usgs.gov/circ/1507/cir1507.pdf | **P** |
| S17 | *Second Conference on Lunar Bases and Space Activities of the 21st Century*, vol. 1 | NASA | 1993 | https://ntrs.nasa.gov/api/citations/19930008225/downloads/19930008225.pdf | **P** |
| S18 | *The Helium-3 Shortage: Supply, Demand, and Options for Congress*, R41419 | Congressional Research Service | 2011 | https://www.everycrsreport.com/files/20111006_R41419_8165ae1feae50f6f35e059c4e1311028d661c331.pdf | **P** |
| S19 | Helium-3 product specification (≥99.8% atomic fraction, tritium ≤1×10⁻¹¹) | ISOFLEX | current | https://www.isoflex.com/products/specialties/helium-3 | **P** (vendor spec) |
| S20 | *Neutron Detectors: Alternatives to Using Helium-3*, GAO-11-753 | US Government Accountability Office | 2011 | https://www.gao.gov/assets/gao-11-753.pdf | **P** |
| S21 | *NASA's Commercial Lunar Payload Services Initiative*, IG-24-013 | NASA Office of Inspector General | 6 Jun 2024 | https://oig.nasa.gov/wp-content/uploads/2024/06/final-report-ig-24-013-nasas-commercial-lunar-payload-services-initiative.pdf | **P** |
| S23 | Helium market size ($7.1bn, 2024) | Market Research Future | 2025 | https://www.marketresearchfuture.com/reports/helium-market-8062 | **T** (market research) |
| S24 | ³He Hub — "About ³He" (compiles DOE Isotope Program 2024–25 pricing: $2,000–2,500/L; BLM/USGS 2023 He-4 $60/kg) | Pulsar Helium Inc. | 2026 | https://pulsarhelium.com/he-hub/about-he/ | **T** (industry; cites primary pricing) |
| S25 | *Bringing Fusion to the U.S. Grid* — FESAC slide summary of the NASEM report | NASEM / FESAC, via OSTI | 2021 | https://science.osti.gov/-/media/fes/fesac/pdf/2021/Hawryluk-NASEM-Report.pdf | **P** (slides) / report itself https://nap.nationalacademies.org/catalog/29916/bringing-fusion-to-the-us-grid |
| S26 | *Who Owns the Moon? A Case Study on Helium-3* | Maya Nasr, Harvard Kennedy School Belfer Center | 26 Oct 2026 | https://www.belfercenter.org/sites/default/files/2026-10/HKS_Explainer_Helium3_MayaNasr_26Oct2026_Final_HKScomms.pdf | **S** (well-cited academic) |
| S27 | *Helium-3* (2025 technical report: demand & supply tables, $2,000–2,500/L) | Ethos Space | 2025 | https://ethos-space.com/wp-content/uploads/2026/07/Ethos_Helium-3.pdf | **S** (industry) |
| S28 | *DOE Fusion Science & Technology Roadmap* (2026 update) | US DOE Office of Science | 2026 | https://science.osti.gov/-/media/fes/pdf/2026/Fusion-ST-RoadmapUpdateV122Singles.pdf | **P** |
| S29 | *Nuclear Fusion: State of Play* (EPRS briefing 2026/785740; $11,000/kW 2035 → $8,000/kW 2050) | European Parliamentary Research Service | 2026 | https://research.europarl.europa.eu/EPRS_BRI(2026)785740 | **P** (parliamentary briefing) |
| S30 | Launch-cost compilation from published vendor list prices | Space Economy Database | 2026 | https://www.spaceeconomydatabase.com/economy/launch-costs | **T** (compiled; cites vendor prices) |
| S31 | Live SpaceX rideshare booking prices ($350,000/50 kg) | Orbiteconomics | Nov 2026 | https://orbiteconomics.com/cost-to-launch-a-satellite/ | **T** (vendor price, read live) |
| S32 | "Can helium-3 create a 'gold rush' on the moon?" | Scientific American | 14 May 2026 | https://www.scientificamerican.com/article/can-helium-3-create-a-gold-rush-on-the-moon/ | **S** (press) |
| S33 | *The Artemis Accords* (full text, Section 10 "Space Resources") | NASA / US Dept. of State | 2020, rev. 2024 | https://www.nasa.gov/wp-content/uploads/2024/09/artemis-accords-full-text.pdf | **P** |
| S34 | *Commercial Space Launch Competitiveness Act*, P.L. 114-90, Title IV (Space Resource Exploration and Utilization Act of 2015) | US Congress / govinfo | 2015 | https://www.govinfo.gov/content/pkg/COMPS-15975/pdf/COMPS-15975.pdf | **P** |
| S35 | *Asia's skyrocketing space race* (national resource laws: US 2015, Luxembourg 2017, UAE 2019, Japan 2021) | EPRS Briefing 2024/762460 | 2024 | https://www.europarl.europa.eu/RegData/etudes/BRIE/2024/762460/EPRS_BRI(2024)762460_EN.pdf | **S** |
| S36 | "Legal measures to preserve lunar security and safety … an appraisal from China's perspective" (China's March 2024 COPUOS submission) | Leiden Journal of International Law (Cambridge Core) | 2024/25 | https://www.cambridge.org/core/journals/leiden-journal-of-international-law/article/legal-measures-to-preserve-lunar-security-and-safety-in-the-context-of-chinaus-competition-to-the-moon-an-appraisal-from-chinas-perspective/5912CA7AC6756FBFA87B4E19A846CBCC | **S** |
| S37 | Lunar excavator / "$3 trillion … ChatGPT estimated" | UNILAD | Jun 2026 | https://www.uniladtech.com/science/space/lunar-excavator-moon-value-233270-20250603 | **T** (press; explicitly AI-derived) |
| S38 | *Supply and Demand of Helium-3 (He-3)* | DOE National Isotope Development Center | current | https://www.isotopes.gov/Supply-and-Demand-of-Helium-3 | **P** |
| S39 | "Black Moon Energy Signs Contract with Department of Energy for Purchase of Lunar Helium-3" | PR Newswire | 18 Mar 2026 | https://www.prnewswire.com/news-releases/black-moon-energy-signs-contract-with-department-of-energy-for-purchase-of-lunar-helium-3-302716516.html | **T** (company press release) |
| S40 | TAE Technologies / Black Moon Energy strategic He-3 supply agreement (SEC Form 425 filing) | US SEC EDGAR | 5 Aug 2026 | https://www.sec.gov/Archives/edgar/data/1849635/000114036126031402/ef20079557_425.htm | **P** (regulatory filing) |
| S41 | "Interlune Aims to Mine the Moon for Helium-3" ($18M seed) | IEEE Spectrum | 25 Mar 2024 | https://spectrum.ieee.org/moon-mining | **S** |
| S42 | "Moon helium deal is biggest purchase of natural resources from space" | The Washington Post | 16 Sep 2025 | https://www.washingtonpost.com/technology/2025/09/16/moon-mining-helium-quantum-computing/ | **S** |
| S43 | "Interlune plans to gather scarce lunar Helium-3 for quantum computing on Earth" | SpaceNews | 2025 | https://spacenews.com/interlune-plans-to-gather-scarce-lunar-helium-3-for-quantum-computing-on-earth/ | **S** |
| S44 | Pulsar Helium announces He-3 discovery at Topaz Project, Minnesota (14.5 ppb; WHOI verification) | GlobeNewswire / FCA | 1 Oct 2025 | https://data.fca.org.uk/artefacts/NSM/RNS/5842489.html | **T** (company press release) |
| S45 | "Lunar Helium-3 Energy Resources" (Schmitt; $1,400/g energy-equivalent value; $28/g gold comparison) | H.H. Schmitt, 2006 (mirror) | 2006 | https://i2mconsultants.com/downloads/corp/CHAPTER02.pdf | **P** (author's text, non-official mirror) |
| S46 | CLPS per-mission $/kg compile | FusioNet / liveinthefuture | 2026 | https://liveinthefuture.org/stories/lunar-delivery-cost-per-kg-starship-rideshare | **T** (secondary compile of NASA task orders) |
| S47 | "Lunar resources" (150 t regolith per gram; feasibility scepticism) | Wikipedia | current | https://en.wikipedia.org/wiki/Lunar_resources | **T** |
| S48 | Outer Space Treaty (1967) and Moon Agreement (1979) texts | UN Office for Outer Space Affairs / UN Treaty Collection | 1967/1979 | https://www.unoosa.org/oosa/en/ourwork/spacelaw/treaties.html | **P** |

---

# 9. FLAGS: UNVERIFIED, MISSTATED, AND NOT-FOUND

| # | Claim as commonly stated | Status |
|---|---|---|
| 1 | "He-3 costs $28/kg on the Moon and $60/kg terrestrially" | **NOT FOUND in any primary source.** All primary NASA/DOE figures are $1,000–2,000 **per gram**. The "$60/kg" matches industrial **helium-4** pricing. Treat as folklore; do not cite without a caveat. |
| 2 | "The Moon's helium-3 is worth $3 trillion" | **NOT a primary-source figure.** Arises from press arithmetic (1 Mt × ~$3,000/kg) and, in at least one 2026 instance, from an explicitly AI-generated estimate [S37]. The primary 1990s studies imply $10³–10⁶ trillion for the same resource base. |
| 3 | "Extraction plants cost trillions" | **Category error.** The primary sources cost *transport and operations* ($1,000–3,000/kg; "<150 t/miner"; "well under $30 billion" for a 25 t/yr system) and separately assign a *resource value* ($1,000–2,000/g). "Trillions" comes from multiplying the latter by the resource base. |
| 4 | "He-3 is worth $20 million/kg" | **Arithmetically correct** ($2,000–2,500/L ÷ 7,480 L/kg) but **category-limited**: it is a *research-grade, litre-scale* price, not a bulk commodity price. No bulk price exists. |
| 5 | "$1.2 M/kg to the lunar surface" | **MEASURED (NASA OIG)** for CLPS task-order pricing, 2023 basis; NASA OIG also notes cost increases and 14-month average schedule slip. It is a *price*, not an internal cost, and it excludes the cost of the customer's own hardware. |
| 6 | "Starship will do $100/kg" | **CLAIM / announced target.** No operational payload deployment. Do not present as achieved. |
| 7 | "$500 million committed to lunar helium-3" | **MISLEADING.** It is customer purchase orders at Interlune; reported equity in the sector is ~$18M (2024). |
| 8 | "Moon Agreement binds the US/China/Russia" | **FALSE.** 17 states; the US, China and Russia have not ratified it. |
| 9 | "Artemis Accords settle resource law" | **FALSE.** §10 is an interpretation by signatories, not a treaty; China and Russia are not signatories; COPUOS has produced only non-binding principles. |
| 10 | "Lunar He-3 is a proven resource" | **CONTRADICTED.** USGS Circular 1507: "inferred unrecoverable resource"; concentration is measured only in returned Apollo samples and extrapolated globally. |
| 11 | "Fusion needs He-3" | **CONTRADICTED by current plans.** DOE's 2030s roadmap is D-T with tritium breeding; NASEM's pilot-plant findings are D-T. D-3He is a later, harder option. |
| 12 | Li, G. (1997), "Helium-3 and Fusion Energy", *Energy Policy* 25(11) 1097–1100 | **NOT VERIFIED.** Widely cited as the origin of popular He-3 figures; paywalled and not obtained. **The most likely remaining candidate** for a citable origin of the $28/kg/$60/kg pair — recommended next step for the author. |

**Recommended next verification steps for the author:** (a) obtain Li (1997) via library access to
*Energy Policy* and check its price figures directly; (b) retrieve NASA's official DTIC-hosted copies of the
CP-10018 papers for clean page citations (the NTRS copies are OCR scans and some figures above carry OCR
ambiguity — specifically the "125% vs 25%" return figure and the "1.4 × 10⁵ tonnes" cell in [S9], both of
which I have reported conservatively); (c) obtain the DOE Isotope Program's current He-3 price list
directly from the NIDC rather than via industry compilation [S24][S27]; (d) obtain the DOE's own
Li-3 procurement record for the 3-litre lunar purchase (the single most concrete public commitment) —
currently only traceable through press and Belfer citations.
