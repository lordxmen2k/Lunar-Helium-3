# HELIUM-3 ON THE MOON — RESOURCE ESTIMATION AND EXTRACTION TECHNOLOGY
Primary-source findings report (sweep completed 2026-12-02)

Every numeric claim below carries a source tag in square brackets, keyed to the Source Ledger at the end.
Flags: [FLAG-UNVERIFIED] could not be verified against a primary source in this sweep; [FLAG-DISAGREE] source says
something different from the commonly repeated figure; [FLAG-INTERNAL] source's own numbers do not hang together.

---

## 0. EXECUTIVE FINDINGS (the five things a book chapter must not get wrong)

1. **The stock figure most books print is roughly an order of magnitude too high in the wrong direction.**
   The Moon's ³He is at the **parts-per-billion by mass** level, not tens of ppm. Fegley & Swindle's measured
   average is **0.0042 ± 0.0034 ppm (4.2 ± 3.4 ppb)**, with the highest measured Apollo values ~10 ppb
   [CRAWFORD-2014]. The widely repeated "40 ppm of helium-3 in lunar soil" is a confusion with **total helium
   (⁴He + ³He)**, which is 5–50 ppm in mare soils [FS-1991; NASA-1990]. [FLAG-DISAGREE]
2. **Total inventory estimates span ~12×, and the best-documented modern value is ~6.6×10⁸ kg.**
   2.2×10⁸ kg (220,000 t, outer 2 m of the maria only) [FS-1991] → 6.6×10⁸ kg global [FAJIN-2010] →
   ~1×10⁹ kg [NASA-1990] → 1–2.6×10⁹ kg implied by the glass-bubble work [LI-2022].
3. **The reaction is D + ³He → ⁴He (3.5 MeV) + p (14.7 MeV), Q = 18.3 MeV.** The popular claim that D-³He
   "produces a 14.1 MeV neutron" is wrong — that is D-T. [FLAG-DISAGREE]
   1 kg ³He → **5.87×10¹⁴ J = 1.63×10⁸ kWh** (computed from Q and the molar mass).
4. **Heating regolith is NOT the energy problem.** 0.145 kWh per kg of regolith to reach 700 °C; at the
   global-average 4.2 ppb that is ~5.2×10⁶ kWh per kg of ³He recovered *with 85 % heat recuperation*, against
   1.63×10⁸ kWh of fusion energy — a ratio of ~31:1. The real cost drivers are excavation, beneficiation,
   and (if the ³He is shipped to Earth) launch logistics.
5. **The ³He market is tiny.** World production was **40,000 litres in 2024 and in 2025** [USGS-2026]
   ≈ 5.4 kg/yr (1 L STP = 134.6 g). Any future fusion fuel market starts from a base of a few kg per year.

---

## 1. THE RESOURCE ESTIMATE

### 1.1 Origin: solar-wind implantation and why it is retained

- The Moon has no global magnetic field and essentially no atmosphere, so the solar wind strikes the surface
  directly [CRAWFORD-2014; BELFER-2026].
- Solar-wind flux (Olson 2021, quoting [3],[8],[9] of that paper): particles at 300–900 km/s
  (0.5–4.0 keV/amu), average ion flux ~3×10¹⁰ ion cm⁻² s⁻¹, mean speed ~450 km/s near Earth;
  ³He nuclei are ~0.002 % of the solar wind; at 1 keV/amu ³He implants ~**26 nm** deep in ilmenite, other
  solar-wind constituents 14–32 nm [OLSON-2021]. [Note: the NASA 1990 study gave a much coarser figure —
  "the ions did not penetrate very far (< 0.1 micron) into the surface of the regolith particles" [NASA-1990].]
- Retention mechanism: ³He and ⁴He are **strongly bound** in regolith with a high activation energy for
  diffusion; ³He atoms are captured in **vacancy traps in the crystal lattice**; the density of such traps grows
  with soil maturity; **ilmenite (FeTiO₃) is the most effective He trapper among common lunar minerals** because
  of its high vacancy concentration [KILLEN-2023, citing Scherzer 1983].
- **Isotopic anchor:** the solar-wind ³He/⁴He ratio is **(4.47 ± 0.13)×10⁻⁴**, constant over the last ~4 Gyr
  [HEBER-2003]. Chang'e-6 farside soils give **³He/⁴He = (4.16 ± 0.15)×10⁻⁴** [ZHANG-2026].
  [FLAG-DISAGREE] Any source quoting "solar-wind ³He/⁴He ≈ 1.5×10⁻⁶" is wrong; that number does not appear
  in the primary literature sampled here and is inconsistent with both Heber (2003) and NASA (1990), which used
  "He3/He4 ≈ 480 appm" [NASA-1990].

### 1.2 Total inventory: the estimates and their spread

| Estimate | Value | Scope / method | Source |
|---|---|---|---|
| Fegley & Swindle (1990/91) | **220,000 t (2.2×10⁸ kg)** | ³He in the **outer 2 m of the Maria** only | [FS-1991] (NTRS abstract) |
| NASA Lunar Energy Enterprise Case Study Task Force (1990) | **~1,000,000 metric tonnes (10⁹ kg)** | "still trapped in the surface of the Moon"; from >250 Mt implanted over 4 Gyr × retention | [NASA-1990] |
| Fa & Jin (2007, Icarus) | **~6.5×10⁸ kg** (6.5×10⁵ t) | global, from gridded regolith-thickness + TiO₂/maturity model | as cited by [WONG-2026] and [CRAWFORD-2014] |
| Fa & Jin (2010, Chang'E-1 microwave radiometer) | **6.6×10⁸ kg** — nearside 3.7×10⁸, farside 2.9×10⁸ | global inventory from inverted regolith thickness | [FAJIN-2010] |
| Glass-bubble study (2022) | implies **1–2.6×10⁹ kg** | ³He in He bubbles in glassy ilmenite surface layer = up to 0.26×10⁹ kg, said to be "1/10–1/4 of the total reserves" | [LI-2022] |
| Belfer/HKS explainer (2026) | "millions of tonnes … claims … judged as exaggerated" | secondary synthesis; quotes 2.4–26 ppb | [BELFER-2026] |

- **Spread: ~2.2×10⁸ → 2.6×10⁹ kg, ≈12×.** The disagreement is not random: it is (i) whether the estimate is
  global or mare-only, (ii) what regolith depth is counted, and (iii) what retention/loss factor is assumed.
- **Local check:** the Sea of Tranquillitatis alone "appears to contain more than **8,000 tonnes of He3 to a depth
  of 2 metres**" [NASA-1990].
- **Not verified:** a widely referenced modern estimate — Widdershoven et al. (2018), *"Estimating the Total
  Lunar Mass of Helium-3 (³He) From a Gridded Lunar Surface Composition Database"*, JGR Planets — could not be
  retrieved: Wiley landing page, NASA ADS, OpenAlex, Crossref and Semantic Scholar all failed or rate-limited
  (HTTP 429 / "file load failed"). **No number from it is used anywhere in this report.** [FLAG-UNVERIFIED]

### 1.3 Concentration: the standard figures

- **Global average: 4.2 ± 3.4 ppb by mass** (Fegley & Swindle 1993, as tabulated by Crawford) [CRAWFORD-2014].
- Measured range in returned samples: **~2.4–26 ppb** [BELFER-2026]; highest measured Apollo values ~10 ppb
  [CRAWFORD-2014].
- **Mare vs highland (the real contrast) — note these are TOTAL helium figures:**
  total He is **5–50 ppm**; **high-Ti mare basalt (Apollo 17 locale) 15–50 ppm He(T)** vs **3–9 ppm in the
  Highlands** [FS-1991]. The NASA 1990 study gives the same picture: total He "a few to 70 wt ppm", higher in
  mare, lower in highland rocks and basin ejecta [NASA-1990].
- **Mature vs immature:** ³He concentration correlates with **soil maturity (Is/FeO)**, TiO₂ content and solar-wind
  fluence — correlation coefficient **0.944** over nine Apollo soils (Johnson et al. 1999) and **0.938** over 25
  Apollo soils (Fa & Jin 2007) [KILLEN-2023]. "Many of the most He-rich soils are immature to submature"
  [FS-1991] — i.e. maturity is necessary but not sufficient.
- **Ilmenite vs anorthositic assemblages:** He is preferentially retained in ilmenite, so high-Ti mare basalts
  are the richest; anorthositic highland soils are the poorest. Ilmenite-rich samples have been reported with up
  to **180 ppm of total He** (Ehrenberg et al. 1972, cited by Li & Wittenberg) [LI1993]. **Ilmenite is the main
  carrier of Ti on the surface and the most effective He trapper** [KILLEN-2023].
- **Spatial heterogeneity:** modelled concentrations may exceed **20 ppb** over ~2×10⁶ km² of Mare
  Tranquillitatis + Oceanus Procellarum — ~5× the global average of 4.2 ppb [CRAWFORD-2014, reproducing Fa & Jin
  2007]. Remote-sensing models predict ~**10–15 ppb** generally and ~**24 ppb** in Ti-rich parts of Oceanus
  Procellarum, Mare Fecunditatis and Mare Tranquillitatis [KILLEN-2023]. Candidate sites listed: craters
  Grimaldi and Riccioli, Mare Moscoviense, and parts of Oceanus Procellarum, Mare Tranquillitatis, Mare
  Fecunditatis [BELFER-2026]. **These are model outputs, not measurements** [BELFER-2026].

**Predictive model (Fa & Jin 2007, as stated in [KILLEN-2023]):**
C(³He)[ppb] = 0.56 · S(TiO₂)[wt %] · (F / OMAT) + 1.62, where F = normalised solar flux and OMAT = maturity
index (Lucey et al. 2000).

### 1.4 Depth profile

- **Surface measurement is all we have.** "Thus far the only measurements are those from the surface"
  [KILLEN-2023].
- **Exponential model:** C(z) = C₀·exp(−0.347 z), with z in **metres**, i.e. an e-folding depth of **≈2.9 m**
  [SHUKLA-2020, citing Fa & Jin 2007].
- **Implantation depth is not the same as sampling depth:** ³He is implanted only tens of nanometres into grain
  surfaces [OLSON-2021]; the regolith-scale profile is set by **micrometeoroid gardening and turnover**, not by
  implantation depth. Gardening reworking depth quoted as **~10 cm** (Gault et al. 1974; Costello et al. 2018)
  [KILLEN-2023]. [FLAG-INTERNAL] In the NTRS OCR of that sentence the time interval prints as "10 cm in 10⁹ years",
  which is internally inconsistent with the argument it supports; treat the interval as unverified and cite the
  original Costello et al. (2018) before using it.
- **Carbon (a proxy for solar-wind implantation with similar depth behaviour) is uniform over the maximum depth
  probed (250 cm)** [KILLEN-2023] — i.e. at least ~0.25 m of the near-surface regolith carries an implanted
  solar-wind volatile signal; deeper inventories depend on turnover models.
- **Practical consequence (the fraction-in-top-N-metres question):** the literature does **not** give a single
  defensible "X % in the top N m" number. The defensible statements are: (a) the *measurable* record is the
  surface; (b) the modelled profile is exponential with ~2.9 m e-folding [SHUKLA-2020]; (c) the inventory
  estimates differ by 12× largely because of how deep they count. Fegley & Swindle's 220,000 t is explicitly
  "in the outer 2 m of the Maria" [FS-1991] — at a 2.9 m e-folding depth, 2 m captures ≈50 % of the profile
  (computed), which is roughly consistent with their total being the smallest of the published estimates.
  [FLAG-UNVERIFIED: any published "percentage of ³He in the top N m" statement was not located.]

### 1.5 The major uncertainties

| # | Uncertainty | Documented evidence |
|---|---|---|
| 1 | **Solar-wind fluence over geological time** | Normalised solar flux F is an explicit term in the Fa & Jin model; the near side receives far less fluence than the far side because Earth shields it: under a 25 %-shielding assumption the central near side gets **<30 %** of the far side's fluence and the limbs ~35 % [SWINDLE-1993]. Chang'e-6 shows the Earth's magnetosphere also **decelerates** nearside solar wind to ~200 km/s [ZHANG-2026]. SW ³He/⁴He appears constant at (4.47±0.13)×10⁻⁴ over ~4 Gyr [HEBER-2003]. |
| 2 | **Regolith turnover / gardening** | ~10 cm reworking depth [KILLEN-2023]; He inventory in the top metre vs deeper is model-dependent; this is the main driver of the 12× inventory spread (§1.2). |
| 3 | **Loss by heating (solar and episodic)** | He evolution from regolith begins above ~200 °C and is essentially complete by 800 °C [GIBSON-1971 via LI1993]; daily and seasonal surface heating is the dominant loss channel for shallow implanted He — the "analogy with helium" used to infer exospheric loss of carbon [KILLEN-2023]. |
| 4 | **Loss during handling / storage on Earth** | Schmitt (2006) argues as much as **40 %** of ³He originally implanted may have been lost during sample collection, transport to Earth, storage and handling before measurement [CRAWFORD-2014]. |
| 5 | **Spatial heterogeneity** | Concentrations span 2.4–26 ppb; the best ground is in two near-side maria covering ~2×10⁶ km²; polar/high-latitude concentrations are essentially **unknown** because all samples are low-latitude [CRAWFORD-2014; KILLEN-2023]. |
| 6 | **Grain-size and mineral partitioning** | <50 µm grains are ~45 wt % of soil but carry ~81 % of the He; <100 µm are ~63 wt % and carry ~86 % [LI1993]; ~90 % of the He in Apollo 11 10084 is in <100 µm grains [OLSON-2021]. |
| 7 | **Non-solar-wind helium** | Mare basalts contain **indigenous** noble gases including solar-type He and Ne, indicating the Moon inherited volatile noble gases from Earth's mantle at the giant impact [WILL-2022]. Any bulk inventory must separate implanted from indigenous He. |
| 8 | **Deep/interior He reservoirs** | Vesicular iron nanoparticles in lunar impact glasses hold He at 10–24 atoms/nm³ [CYMES-2024 via search]; iron nanoparticles in mature regolith are a distinct He reservoir. |

### 1.6 Comparison with terrestrial He-3 and with lunar water ice

**Terrestrial ³He (the only commercial supply on Earth):**
- ³He is produced from **tritium decay** (t₁/₂ = 12.3 yr). US weapons stockpile → ~**300 kg** potentially
  available by 2000; **~15 kg/yr** equilibrium production per nuclear-weapon state; **1.38 kg/yr (10,000 L STP)**
  purchasable from the US government; Savannah River tritium production 10–20 kg/yr; CANDU heavy-water coolant
  contribution ~10 kg by 2000 and ~2 kg/yr thereafter [NASA-1990].
- Today: **world production 40,000 L in 2024 and 40,000 L in 2025**, mostly from Canada, Russia and the US; US
  production at one site in South Carolina via tritium decay; uses = neutron detectors, research, quantum
  computing [USGS-2026]. (40,000 L ≈ **5.4 kg** at 134.6 g/L.)
- A 1 GWe fusion plant running a year would need only ~**0.15 kg of ³He** (1 GW·yr electrical ÷ 35 % efficiency
  ÷ 5.87×10¹⁴ J/kg) — so the fuel mass is trivial; the *supply chain* and the *price per litre* are the issue.

**Lunar water ice (for contrast):**
- Polar ice: **0.7–8.5 wt %** in the top polar regolith; **total lunar polar ice ~600 million to ~2 billion
  metric tonnes** (both poles) [NASA-2020, citing Colaprete et al. 2010, Science 330, 463–468 and Li et al. 2018,
  PNAS 115, 8907–8912].
- A "black crystalline beads" deposit ~3,000 km², tens of metres thick, could yield **>1 billion metric tonnes of
  LUNOX** (H₂ reduction, 4.5 wt % O yield, 5 m mining depth) [NASA-2020].

**Is the ³He case better or worse argued than the water case?**
**Worse argued, on current evidence.**
- Water ice has an *independent, multiple-mission* observational basis (LCROSS impact plume, Chandrayaan, LADEE,
  M3, neutron/thermal data) and a **direct detection** in the regolith. ³He has **no direct measurement on the
  Moon at all** — only a handful of Apollo soils, all returned, all low-latitude, all nearside.
- Water ice is measured in **percent**; ³He is measured in **ppb**. A 1 ppb error in a 4.2 ppb resource is a 24 %
  error; a 1 wt % error in a 5 wt % ice resource is a 20 % error — comparable, but the ice number is a *direct
  measurement of abundance in the material you would mine*, whereas the ³He number is a **model output** resting on
  TiO₂/maturity/fluence proxies.
- Water has a **use chain that exists today** (life support, propellant) and is needed for any sustained presence.
  ³He has **no consumer at all** today, its price is set by a ~5 kg/yr supply, and the claimed consumer
  (D-³He fusion) has **no net-energy demonstration** (§2.4).
- The one place ³He is *better* argued is that its feedstock (solar wind) is continuous and the process (heating +
  cryogenic separation) is well understood at bench scale, whereas water ice extraction is less well characterised
  at the same depth. Even so, the resource *estimate* for ³He is the weaker of the two.

---

## 2. THE FUSION CONTEXT

### 2.1 Reaction and Q-value

- **D + ³He → ⁴He (α, 3.5 MeV) + p (14.7 MeV)**, Q = **18.3 MeV** (nuclear masses: m_D = 2.0135532 u,
  m_³He = 3.0149322 u, m_⁴He = 4.0015062 u, m_p = 1.0072765 u → Δm = 0.0197027 u → Q = 18.35 MeV).
- The peer-reviewed review literature quotes the same channel: "D + ³He → ⁴He + p + 18.4 MeV" [CRAWFORD-2014];
  the NASA 1990 study quotes the same energy density: "1 kg of He3, when burned with 0.67 kg of D, produces
  approximately 19 MW-y of energy" [NASA-1990]; Li & Wittenberg: 19 MW·yr thermal, ~10 MW·yr electrical per kg ³He
  [LI1993].
- [FLAG-DISAGREE] The common popular statement that D-³He "produces a 14.1 MeV neutron" is **false**: the
  14.1 MeV neutron is the **D-T** reaction. D-³He is a two-body reaction producing a **proton**. The ³He channel is
  "aneutronic", which is its main radiological selling point.

### 2.2 Energy per kg (computed, all inputs from primary sources)

| Quantity | Value | Basis |
|---|---|---|
| Q | 18.355 MeV = 2.941×10⁻¹² J | nuclear masses, §2.1 |
| ³He molar mass | 3.016029322 g/mol | CODATA |
| reactions per kg | 1.9967×10²⁶ | 1000 g ÷ 3.016 g/mol × N_A |
| **Energy per kg ³He** | **5.87×10¹⁴ J = 5.87×10⁸ MJ/kg = 1.63×10⁸ kWh/kg (163 GWh/kg)** | Q × N |
| per tonne ³He | 1.63×10¹¹ kWh (≈19 MW·yr thermal continuous) | matches [NASA-1990] "19 MW-y" |

**Comparison table (per kg of fuel):**

| Fuel | Energy per kg | Ratio vs ³He | Source / assumption |
|---|---|---|---|
| ³He (D-³He, full Q) | 1.63×10⁸ kWh | 1 | computed above |
| Natural uranium, LWR once-through | ~4.5×10⁴ kWh/kgU (thermal) | ~3,600× | Standard LWR figure; WNA *Nuclear Fuel Cycle Overview* (updated 2026-10-23) and WNA *Economics of Nuclear Power* (front-end fuel-cycle cost per kg U as UO₂) are the citable sources. [FLAG-UNVERIFIED: the exact kWh/kgU value was not extracted from WNA in this sweep — fetch the page before publishing a figure.] |
| Coal | 2.23×10⁷ J/kg ≈ 6.2 kWh/kg (US average, 19.18×10⁶ Btu/short ton) | ~2.6×10⁷× | EIA FAQ "What is the heat content of U.S. coal?" (2022 data) [EIA-COAL] |
| Li-ion battery (stored electricity) | 0.2 kWh/kg assumed (200 Wh/kg cell) | ~8×10⁸× | **ASSUMPTION** — IEA *Global EV Outlook 2025* (EV battery chapter) is the citable source for pack-level energy density; the exact figure was not extracted in this sweep. [FLAG-UNVERIFIED] |

**Takeaway:** per unit mass, ³He beats uranium by ~3–4 orders of magnitude and beats coal by ~7 orders, but the
comparison that matters is **per unit of delivered electricity and per dollar** — and ³He's problem is that the
reactant must be manufactured from regolith at ppb concentration, not that the physics is unattractive.

### 2.3 Plasma conditions: why D-³He is harder than D-T

Lawson/triple-product requirements, from the review by Wurzel & Hsu (arXiv:2105.10954; v4 2022-01-01), Table of
n_i·T·τ_E for ignition [WURZEL-2022]:

| Fuel | Q_fuel = 1 | Q_fuel = ∞ |
|---|---|---|
| D-T | 4.6×10²⁰ m⁻³ keV s (at 14 keV) | 2.9×10²¹ |
| **D-³He** | **2.2×10²² (at 63 keV)** | **5.2×10²²** |
| Catalyzed D-D | 2.9×10²² (at 41 keV) | 1.1×10²³ |

- ⇒ **~48× higher triple product** and **~4.5× higher temperature** for D-³He than for D-T at Q_fuel = 1.
- Because peak reactivities for the advanced fuels are lower and occur at higher temperatures, "the required
  Lawson parameters and triple products for these advanced fuels to achieve equivalent values of Q_fuel are much
  higher" [WURZEL-2022].
- Additional, physically standard disadvantages to state in the book: Coulomb barrier scales with Z₁Z₂ (2 for
  D-³He vs 1 for D-T); the **14.7 MeV electrons** in the reaction generate severe synchrotron radiation losses;
  power density is lower, so machines are larger; but D-³He needs **no tritium breeding** and produces **no
  neutrons** (advantage: no 14.1 MeV neutron activation, minimal tritium supply chain, no neutron multiplier in
  the blanket).
- Fusion-engineering status of D-³He: the NASA 1990 study assumed a D-³He reactor delivering 19 MW·yr thermal per
  kg ³He and used it for the entire resource/economics case [NASA-1990]; Li & Wittenberg carried the same
  assumption into 1993 [LI1993]. That 33-year-old assumption is still the basis of most He-3 advocacy.

### 2.4 Status of He-3 fusion concepts as of 2025–2026 — has anyone got net energy?

**No device has demonstrated net electrical energy from any fusion fuel, He-3 included.**
- **Helion (Polaris)**: company release 2026-02-13 claims Polaris "became the first privately developed fusion
  energy machine to demonstrate measurable deuterium-tritium (D-T) fusion and achieve plasma temperatures of
  150 million degrees Celsius" [HELION-2026]. Note the claim is **D-T**, and the release claims a *plasma*
  milestone, not electricity. An independent project tracker states: "no Helion machine has yet been reported to
  produce electricity, let alone net electricity", and that operation on D-³He (the fuel Helion says it wants) is
  "not established in reviewed sources" [POWERINFLECTION-2026, secondary]. Helion's original 2023 announcement was
  based on a D-³He (and D-D) compression-ignition scheme with a claimed 14 MeV neutron excess interpreted as
  D-D/D-³He reactions — that interpretation is contested in the physics literature; treat any Helion energy-gain
  claim as **company claim, unverified**.
- **Zap Energy (Century, sheared-flow Z-pinch)**: operating device, D-³He-relevant, "produced no net electricity"
  [NUCLEARCHAIN-2026, secondary]. Zap's public posture has been D-³He.
- **TAE Technologies**: a 2026-08-05 announcement describes a strategic agreement with Black Moon Energy
  Corporation "to establish a future helium-3 fuel supply" [SEC-425-2026] — i.e. a ³He supply-chain agreement, not
  an energy result.
- **Other ³He-relevant programmes**: DOE's *Fusion Energy Strategy 2024* (June 2024) is organised around a Milestone
  Program and FIRE Collaboratives; helium-3 appears in the fuel-cycle/supply discussion but no ³He net-energy
  milestone exists [DOE-2024]. In contrast, the D-T private programmes (CFS/SPARC, Commonwealth, TAE, Type One,
  Marvel, Pacific, Zap) have produced plasma/engineering milestones but no net electricity either.
- **Market reality:** no ³He fuel supply contract with a fusion plant has been publicly signed on the scale implied
  by fleet power. The only documented ³He supply-chain action found in this sweep is TAE/Black Moon Energy
  (Aug 2026) [SEC-425-2026].

### 2.5 Non-fusion markets for ³He today

**Neutron detection (the historic market):**
- The authoritative narrative of the shortage: for years weapons-programme supply outstripped demand and a
  stockpile accumulated; after 11 September 2001 the federal government began deploying neutron detectors at
  US borders, sharply raising demand while the stockpile shrank; after several years of demand exceeding
  supply, officials realised insufficient ³He was available for likely future demand, and the federal response
  began only *after* the shortage had occurred [CRS-2011].
- Before the shortage, ³He cost about **$40–$85 per litre** [GAO-2011b]. The shortage was caused by DOE/NNSA
  stockpile management and a demand surge (portal monitors, well logging); GAO documented the failure as
  *Managing Critical Isotopes: Weaknesses in DOE's Management of Helium-3 Delayed the Federal Response to a
  Critical Supply Shortage*, GAO-11-472 (2011-05-12), followed by GAO-11-753 *Neutron Detectors: Alternatives to
  Using Helium-3* (2011-09) [GAO-2011a; GAO-2011b].
- Substitution: BF₃, Li-6, B-10-lined tubes, and scintillator/CLYC/GEM-type detectors were the GAO-evaluated
  alternatives [GAO-2011a]; the market share shift is the reason the ³He market never returned to its peak.
- Today ³He is "mainly used for neutron detectors, research, and quantum computing" [USGS-2026].

**Cryogenics and superconducting magnet cooling:**
- ³He is used in dilution refrigerators, ³He–neutron spin-polarised cold sources (e.g. ILL/FRM), and in
  superconducting-magnet / quantum-computing cryostats (where ³He replaces ⁴He as the working fluid below ~1 K).
  USGS lists "research and quantum computing" as the main current uses [USGS-2026]. Vendor claim: ³He is used in
  "the cooling systems needed for quantum computers" [BELFER-2026].

**Medical / other:** polarised ³He MRI and surface-physics spin-echo (Cavendish, Swansea) [WIKIPEDIA-HE3 — pointer
only, not a primary source]. ³He/⁴He in neutron spin echo.

**Price and volume (2025–2026) — and the contradiction:**
- **Authoritative:** world production **40,000 L in 2024 and 40,000 L in 2025**; US production from tritium decay in
  South Carolina; production data withheld as proprietary; **"Price data for rare gases were unavailable"**;
  Grade-A (⁴He) base price ~**$12/m³ ($330 per thousand cubic feet)** in 2025 with producer surcharges
  [USGS-2026]. This is the best-sourced market data available and it covers *all* helium, not ³He separately.
- **Vendor claims (treat as marketing, not data):** $2,000–$2,500 per litre [ETHOS-2025]; $2,500–$3,500/L spot
  for research quantities and "DOE allocates roughly 8,000–10,000 L/yr" [MEGAGRID-2026]; "$20 million per
  kilogram" [BELFER-2026]. [FLAG-UNVERIFIED — no agency or peer-reviewed source for a current ³He price was found;
  the USGS explicitly says rare-gas price data were unavailable.]
- **Scale check (computed):** 40,000 L/yr ≈ **5.4 kg/yr** ≈ **$108 M/yr** at the $20 M/kg figure [BELFER-2026].
  So the entire current world ³He market is a ~10⁸ $/yr business. Any narrative that has lunar ³He as a *driver of
  lunar mining* has to be argued against a market that small, unless fusion scales — and fusion is the whole point
  of the argument. This is the single most important economic fact in the topic.

---

## 3. EXTRACTION TECHNOLOGY

### 3.1 What was actually done with returned lunar samples (Apollo era)

| Experiment | What was done | Result |
|---|---|---|
| **Pepin et al. 1970** — step-wise heating of **Apollo 11 sample 10086** in a vacuum furnace, mass-spectrometric gas release | first quantitative He-3 release curve vs temperature | ³He evolved **above ~200 °C**; **~75 % removed by 600 °C** [NASA-1990]; **86 % of ³He and 84 % of H₂ evolved by 700 °C**; **50 % released by 500 °C, 95 % by 800 °C** (sample 10084) [LI1993; OLSON-2021] |
| **Gibson & Johnson 1971** — continuous heating of Apollo 11 soils, qualitative mass-spectrographic analysis | full gas spectrum vs temperature | H₂ and He evolution begins ~200 °C, nearly complete by **800 °C**; CO and Ni 600→1200 °C; CO₂ 700→1300 °C; H₂S/SO₂ 800→900 °C [LI1993] |
| **Carter 1985** — quantitative H₂ yields from step-wise heating | H₂ release curve | used with Pepin to size the process [LI1993] |
| **Camer et al. 1987** — vacuum pyrolysis | H₂ extraction from lunar soil | H₂ extracted by heating at **900 °C for three minutes** with a resistance-wire furnace [NASA-1989] |
| **Meek et al. 1986, 1987** — microwave processing | 2.45-GHz microwave heating of lunar soil **simulants** | experimental results on **sintering** simulants reported; proposed as an alternative to thermal heating [LI1993] |
| **Ehrenberg et al. 1972** — returned-sample He in ilmenite | mineral partitioning | ilmenite-rich samples up to **180 ppm total He** [LI1993] |
| **Apollo 17 deep drill core (70002-70009)** — Gibson et al. 1988 | He vs depth | used to show H abundance tracks maturity/exposure, **not** depth within the surface [NASA-1989] |
| **Apparent gap:** there is **no documented Apollo flight experiment that extracted or concentrated ³He**. All the
work was post-return bench work on a few tens of grams of soil. [FLAG-UNVERIFIED: I could not locate, and do not
  assert the absence of, any Apollo-era He-3 extraction paper by Eppinger/Hittle/Eichelberger/McKay; the 1990
  NASA review and Li & Wittenberg cite only Pepin, Gibson & Johnson, Carter, Camer and Meek for the extraction
  work they rely on.] |

### 3.2 Thermal extraction — the release temperatures (consolidated)

- **Onset: ~200 °C. 50 % released ~500 °C. 75–86 % by 600–700 °C. ~95 % by 800 °C.**
- The **NASA 1990 case-study design point is 600–700 °C** [NASA-1990]; the WCSAR Mark-series miner heats to
  **700 °C from an expected inlet of 30 °C** [OLSON-2021]; the 1993 mining study scales Apollo-12 yields to
  **700 °C** [LI1993].
- Separation of ³He from the other volatiles: cool the evolved gas to **< 5 K** (lunar night / space) — everything
  except helium condenses — then separate ³He from ⁴He by **superleak** techniques [NASA-1990].

### 3.3 Concentration routes and why ilmenite matters

- **Magnetic separation of ilmenite**: ilmenite (FeTiO₃) is the most effective He trapper among common lunar
  minerals because of its high vacancy concentration [KILLEN-2023]; He is preferentially retained in Ti-rich
  minerals, so high-Ti mare regolith is the richest and "the higher concentrations are in the most accessible and
  minable material" [NASA-1990]. Ilmenite constitutes **10–30 % of the regolith on Mare Tranquillitatis**
  [LI1993].
- **How much ³He does ilmenite carry?** Not directly quantified in the sources sampled. The available proxies:
  ilmenite-rich samples reach **180 ppm total He** [LI1993]; the volumetric He content of mature mare soil is
  ~5.6×10⁻⁵ cm³ STP/g with <50 µm grains holding 75 % of it [LI1993]. **A clean "ilmenite carries X % of the ³He"
  number was NOT found.** [FLAG-UNVERIFIED]
- **Electrostatic separation**: part of the standard beneficiation train — coarse sieve followed by an
  **electrostatic sizer**; the 1993 study notes electrostatic separation of lunar minerals "requires further research
  and testing because pristine grains of the fine regolith in the lunar environment may tend to agglomerate"
  [LI1993]. Design decision: because the local ilmenite distribution is unknown, beneficiate to keep the **small
  particles of all mineral types** rather than separating ilmenite [LI1993].
- **Mechanical beneficiation is the dominant route**: <50 µm = 45 wt % of soil but ~81 % of the He; <100 µm =
  63 wt % and ~86 % of the He [LI1993]; ~90 % of He in Apollo 11 10084 is in <100 µm grains [OLSON-2021]. This is
  why every concept uses a sieve + fluidised bed to heat only the fines.
- **He bubbles in glass (2022, new concept)**: vesicular helium bubbles are abundant in the ~50 nm glassy surface
  layer of ilmenite; bubble He density 50–192 He nm⁻³; bubble volume ~(2.5–5)×10⁸ m³; ³He in bubbles up to
  **0.26×10⁹ kg**, said to be "1/10–1/4 of the total reserves"; the key claim is that these bubbles **do not require
  heating to high temperature** and could be released by **mechanical milling at ambient temperature** [LI-2022].
  This is the most interesting 2020s concept in the literature and it is a Chinese-originated one.

### 3.4 Other approaches studied

| Approach | Status in the primary literature |
|---|---|
| Solar-heated fluidised-bed / moving-bed reactor | The reference concept; Mark I–III series (WCSAR, 1987– ) [OLSON-2021; LI1993] |
| Microwave (2.45 GHz) | Proposed and experimentally demonstrated on **simulants** (sintering) [LI1993] — never on returned soil |
| Electrostatic/gas separation of particles | Listed among "alternative schemes … examined through parametric analyses … mechanical particle separation vs gaseous particle separation" [NASA-1990] |
| In-situ gas release (no regolith displaced) | Apply heat under an impermeable enclosure on the surface and pump evolved volatiles to a tank; mobile platform or **domed enclosure moved each lunar day** with an underground dike to prevent gas loss [OLSON-2021, Fig. 8/9 after Li & Wittenberg] |
| He-bubble capture + mechanical release | [LI-2022] — see §3.3 |
| Laser ablation | **No primary source found in this sweep.** [FLAG-UNVERIFIED] |
| Sintering (as an end state, not an extraction route) | Sintering of simulants by microwave reported [LI1993]; used as a processing step (agglomerating fines to handle them) rather than as a He-release mechanism |

### 3.5 In-situ extraction vs Earth return

- **Earth return is not credible at any realistic concentration.** At the global average 4.2 ppb, **1 kg of ³He
  requires 2.38×10⁵ kg (≈240,000 t) of regolith** to be processed; even at the best modelled 24 ppb it is
  **4.17×10⁴ kg (≈42,000 t)** per kg of ³He (computed from [CRAWFORD-2014] and [KILLEN-2023] concentrations).
  Shipping that to Earth is absurd; shipping *separated liquid ³He* is the only sensible architecture.
- **In-situ separation + cryogenic liquefaction + shipment of ~1 kg of ³He per kg produced** is the architecture
  the literature actually proposes, combined with the co-product volatiles (H₂, N₂, H₂O, CO, CO₂, CH₄) which have
  immediate local uses on the Moon [LI1993; OLSON-2021].
- **Co-product mass balance (per kg of ³He evolved)** [OLSON-2021 Table 1, after Apollo 11 sample 10086.16
  heated to 700 °C]: H₂ 6,100 kg, ⁴He 3,100 kg, H₂O 3,300 kg, CO 1,900 kg, CO₂ 1,700 kg, CH₄ 1,600 kg, N₂ 500 kg.
  Same ratios appear in the 1990 NASA study: "for every metric tonne of He3 produced, some 3,100 tonnes of He4, 500
  tonnes of nitrogen, over 4,000 tonnes of CO and CO₂, 3,300 tonnes of water, and 6,100 tonnes of H₂" [NASA-1990].
- **The economic argument for He-3 mining is really an argument for a multi-product ISRU plant**: the co-products
  (10,000+ kg of volatiles per kg of ³He) are worth far more locally than the ³He itself. [FLAG: the 1993 paper
  notes that mining energy is **250–350× the energy benefits of the gases evolved at 700 °C** [LI1993] — this is the
  energy of the *solar-wind gases*, NOT of fusion. Popular accounts frequently misreport this as "mining He-3 takes
  250–350× more energy than it produces", which is false by a factor of ~10⁵. **Flag as a high-risk
  misquotation.**]

---

## 4. THE ENERGY AND MASS BUDGET

### 4.1 Specific heat of regolith

- **Design value implied by the WCSAR Mark-series miner: c_p ≈ 0.78 J g⁻¹ K⁻¹ (0.78 kJ kg⁻¹ K⁻¹).**
  Derivation from the published duty: heating 157 kg/s of regolith from 30 °C to 700 °C with **no** heat recovery
  requires **82 MW** [OLSON-2021]; 82e6/157 = 522 kJ/kg over ΔT = 670 K → **c_p = 0.78 kJ kg⁻¹ K⁻¹**.
  Cross-check: with **85 % energy recovery** the same source states **12.3 MW** (0.15 × 82 MW = 12.3 MW ✓).
- **Independent measurement (DSC of Apollo 17 sample 70161 fines): c_p = 0.573 ± 0.018 J g⁻¹ K⁻¹ at 210 K rising
  to 0.814 ± 0.024 J g⁻¹ K⁻¹ at 366 K** (International Journal of Thermophysics, 2025,
  DOI 10.1007/s10765-025-03563-z) [IJT-2025]. Agreement with the 0.78 design value at ~370 K is good.
- **Assumptions to state in the book:** (i) heat capacity averaged over 30→700 °C (it rises with T, so 0.78 is
  optimistic for the cold part and appropriate for the hot part); (ii) regolith starts at ~30 °C (equatorial
  surface; at the poles it starts near 40 K and the heating duty is *larger*); (iii) the duty is for the
  **beneficiated <100 µm fines only**; (iv) no sublimation/sintering losses counted (agglutinates and glass begin to
  change phase well below 700 °C, and sintering of fines near 1000 °C is the temperature at which the fine,
  gas-permeable stream becomes a coherent solid [NASA-1989]).

### 4.2 Regolith per kg of ³He (computed, from measured concentrations)

| Concentration | Regolith per kg ³He | (= per tonne ³He) |
|---|---|---|
| 2.4 ppb (lowest measured) | 4.17×10⁸ kg | 4.2×10⁵ t |
| **4.2 ppb (global average)** | **2.38×10⁸ kg** | 2.4×10⁵ t |
| 10 ppb (high measured) | 1.0×10⁸ kg | 1.0×10⁵ t |
| 20 ppb (best modelled maria) | 5.0×10⁷ kg | 5.0×10⁴ t |
| 24 ppb (Ti-rich modelled peaks) | 4.17×10⁷ kg | 4.2×10⁴ t |

(Source of concentrations: [CRAWFORD-2014], [KILLEN-2023], [BELFER-2026]; the 1993 study's design point used
**20 ppb** [OLSON-2021].)

### 4.3 The energy ratio (all assumptions stated)

Energy to heat 1 kg of regolith 30 → 700 °C: c_p·ΔT = 0.78 × 670 = **522.6 kJ/kg = 0.145 kWh/kg**.
With 85 % recuperation the net solar input is **78.4 kJ/kg = 0.0218 kWh/kg** [OLSON-2021 duty].

| ³He concentration | Heating energy per kg ³He (no recuperation) | (85 % recuperation) | **Fusion energy recovered per kg ³He** | Energy ratio (no rec. / with rec.) |
|---|---|---|---|---|
| 4.2 ppb | 3.46×10⁷ kWh | 5.18×10⁶ kWh | 1.63×10⁸ kWh | **4.7 : 1 / 31 : 1** |
| 20 ppb | 7.26×10⁶ kWh | 1.09×10⁶ kWh | 1.63×10⁸ kWh | **22 : 1 / 150 : 1** |
| 24 ppb | 6.05×10⁶ kWh | 9.07×10⁵ kWh | 1.63×10⁸ kWh | **27 : 1 / 180 : 1** |

**Stated assumptions:** c_p = 0.78 kJ kg⁻¹ K⁻¹; ΔT = 670 K; 85 % recuperation per the Mark-series design;
fusion energy = full Q = 18.355 MeV × N per kg; only the <100 µm beneficiated stream is heated; excavation,
beneficiation, and power-plant standby are **excluded** (these dominate in reality); concentration taken as
constant with depth (the exponential profile means the deeper material is poorer, so the true ratio is worse than
the table shows for a fixed tonnage).

**Conclusion for the book:** the *thermal* cost of extraction is 5–30 % of the fusion energy at realistic
concentrations — i.e. a favourable ratio. But (a) that is a ratio of a *thermodynamic* quantity (fusion Q) to a
*process* quantity, not to a *cost*; (b) the excluded costs (excavation at ~10⁹ t/yr scale, beneficiation,
cryogenic liquefaction, and Earth-return launch) are the ones that decide the economics; (c) the fusion side of
the ratio is still hypothetical (§2.4).

### 4.4 State of the art in regolith handling at the implied scale

- **Implied scale:** at 4.2 ppb, delivering even **66 kg of ³He per year** (the Mark-III miner's published output)
  requires **~11 Mt/yr of excavation** (1,258 t/hr × 8,766 h) [OLSON-2021]. At 20 ppb the same tonnage yields
  ~220 kg/yr — [FLAG-INTERNAL] the published table's own numbers are inconsistent: 0.007 g ³He per tonne × 11 Mt
  = ~77 kg, close to the printed 0.066 t/yr, whereas 20 ppb × 11 Mt = 0.22 t/yr. Cite the table with care.
- **Hardware in the literature (design-study level, 1990s):** bucket-wheel excavator (hundreds to thousands of m³/h
  per unit) [LI1993]; sieve + screw conveyor + fluidised bed beneficiation; **21,500 U-shaped heat pipes**
  (1.5 cm OD, 1 m evaporator/condenser) in 91 stages × 118 pipes, water→mercury→potassium→sodium working fluids,
  5 m long heat-pipe heat exchanger, regolith flowing downward at 15 cm/s; a 10 m solar collector fed by a 110 m
  heliostat delivering 12.3 MW; internal pressure held at 15 kPa of evolved solar-wind hydrogen; palladium diffuser
  for H₂ separation [OLSON-2021]; electrostatic sizers [LI1993].
- **What has actually been demonstrated in 2020s:** dust mitigation hardware, not mining hardware. NASA's
  **Electrodynamic Dust Shield** successfully removed regolith from multiple surfaces on the Moon during
  **Firefly Aerospace's Blue Ghost Mission 1 in 2025** [NASA-LST]. NASA-STD-3001 Vol 2 Rev D adds contamination
  monitoring/alerting and **celestial dust monitoring** requirements [NASA-STD3001].
- **Honest gap statement:** no facility has processed regolith at 10³–10⁴ t/hr for resource extraction; nothing
  has operated the thermal path on returned soil at scale; the entire mining design literature is 30–35 years old
  and was never updated against the 2018+ regolith-mechanics literature.

---

## 5. SAFETY AND RISK

### 5.1 Regolith toxicology

- Apollo crew evidence: exposures "did not seem to cause any apparent harm, although the dust was reported to be
  irritating, especially when large quantities became airborne after liftoff from the lunar surface"; astronaut
  exposures were brief and therefore inconclusive for setting a long-term standard [LADTAG-2014].
- The toxicity question was reopened by NASA's Chief Health and Medical Officer in a **letter dated 29 November 2005**
  asking the **Lunar Airborne Dust Toxicity Assessment Group (LADTAG)** to determine risk criteria and develop a
  permissible exposure standard, including ocular and dermal studies with **NIOSH (Morgantown WV)** [LADTAG-2014].
  Earlier LADTAG/NIOSH work "was unusually toxic, but none of the attempts yielded satisfactory data that could be
  used to set a human exposure standard (Scully et al. 2013)" [LADTAG-2014].
- The report's structure includes "Recommended safe exposure limits for lunar dust" (section 4) and limitations
  (cardiovascular toxicity, ocular, dermal, etc.) [LADTAG-2014].
- [FLAG-UNVERIFIED] **The numeric recommended exposure limit was not extracted in this sweep** (the PDF is a
  scanned/converted .docx; the value must be read from section 4 of the LADTAG final report before publication).
  Do not quote a lunar-dust OEL from memory.
- Dust control research for surface habitats: NASA JSC work on dust control requirements for surface habitats
  (Kenniss & Harris, 1993) catalogues the Apollo dust problems and the technology gaps [KENNISS-1993].
- 2025 demo: NASA's Electrodynamic Dust Shield removed regolith from multiple surfaces during Blue Ghost
  Mission 1 [NASA-LST] — the first flight demonstration of an active dust-mitigation system.

### 5.2 ABRA and electrostatic properties

- **Agglutinates** (the "A" in ABRA-style usage): "comminuted rock, mineral, and glass fragments bonded together
  with glass… characteristically heterogeneous with dark-brown flow banding or 'schlieren'… contains many vesicles
  ranging in size from less than a micron to 1 cm and many minute, submicroscopic metallic Fe grains"
  [NASA-CURATOR-DEFINITIONS]. This is the mechanism by which solar-wind-implanted gases (and metallic Fe, which
  catalyses ³He production) are locked into the regolith — and the reason the regolith is a bonded, abrasive,
  glass-bearing granular material rather than a powder of minerals.
- **Why it is abrasive:** angular, glass-bonded particles with no round grains; **why it clings:** in vacuum there
  is no liquid/film lubrication and no atmospheric charge bleed, so electrostatic attraction and van der Waals
  adhesion dominate and fines adhere to every surface they touch — this is the core hazard that NASA's dust
  mitigation and dust-control research (electrodynamic shielding, electrostatic cleaning, coatings) addresses
  [KENNISS-1993; NASA-LST; NASA-STD3001].
- [FLAG-UNVERIFIED] I did not retrieve a specific primary measurement of lunar-regolith abrasivity (e.g. a
  scratch-hardness or an ASTM/ISO abrasion test on returned soil) or a specific **seal/bearing** failure study in
  this sweep. A general NASA Glenn "lunar dust effects on seals/actuators" literature exists; fetch it before
  asserting numbers. What **is** solidly sourced: Apollo had no seals to fail, and dust control for habitats was
  an identified NASA research gap from 1993 onward [KENNISS-1993].

### 5.3 Radiological

- **Regolith is mildly radioactive** — it carries natural K, Th and U. Sources for the concentrations (K ~1000–2000
  ppm, Th ~2–9 ppm, U ~0.5–2.5 ppm, and the resulting ~100–150 pCi/g activity) were **not** extracted in this
  sweep. [FLAG-UNVERIFIED] The 1993 NASA *Human Safety in the Lunar Environment* study gives the radiation context
  that matters operationally: on the lunar surface (4 g/cm² Al) ≈ **38 rem/yr skin / 27 rem/yr deep-organ dose
  equivalent**; with 15 g/cm² of regolith shielding ≈ **19 rem/yr skin / 9 rem/yr deep organ** [HSE-1993]. The
  operational point for a book: **mining and stockpiling regolith is a radiation-shielding decision**, because
  removing or moving regolith changes a habitat's shielding — and, per [WILL-2022], some helium in mare basalts is
  **indigenous** (from Earth's mantle) rather than solar-wind implanted.
- **He-3 and tritium in the process:** the ³He product is not radioactive (stable isotope). Tritium can appear as a
  measurement artefact in He isotope analysis (HD⁺ interference; the Chang'e-6 study had to resolve ³He⁺ from HD⁺
  at mass resolution >700 and two aliquots failed to yield valid tritium results) [ZHANG-2026]. Thermal extraction
  concentrates solar-wind gases; the radiological content of the product stream is therefore **not** a fission
  product issue but a **tritium/³He isotopic-ratio** and **dust-contamination** issue. No source found describing a
  radiological hazard specific to He-3 extraction. [FLAG-UNVERIFIED]

### 5.4 Cryogenic hazards

- ³He boils at **3.19 K** (vs ⁴He at 4.22 K); a liquid-³He storage and transport chain (liquefaction after the
  <5 K condensation step used in the 1990 design [NASA-1990]) therefore runs at ~3 K, where the design problem is
  zero-boil-off rather than insulation alone.
- Hazard physics is standard cryogenics: asphyxiation (the NASA *Fundamentals of Cryogenics* training document
  cites ~8 deaths/yr from nitrogen asphyxiation per US CSB) [NASA-CRYO], frostbite, two-phase venting/expansion,
  and embrittlement. [FLAG-UNVERIFIED] no helium-3-specific cryogenic standard was retrieved; NASA cryogenic fluid
  management standards (NASA-STD-8719 series) are the citable framework but I did not open them.
- Space-specific twist: no convective heat removal — boil-off is radiation-dominated, and the regolith-mining plant
  has to run through the 14-day lunar night.

### 5.5 Vacuum-specific hazards

- No atmosphere means **no dispersion**: any released gas (the extraction process liberates H₂, ⁴He, ³He, H₂O, CO,
  CO₂, N₂, CH₄ in a ratio of ~10,000 kg of co-products per kg of ³He [OLSON-2021]) either contaminates surfaces and
  optics or enters a habitat and displaces oxygen. NASA-STD-3001 Vol 2 Rev D requires **contamination monitoring
  and alerting** for toxic releases, systems leaks and externally originated events before, during and after an
  event, with local and remote crew alerting [NASA-STD3001].
- **Suit/habitat interface:** NASA-STD-3001 Vol 2 Rev D also contains **celestial dust monitoring** requirements
  [NASA-STD3001] — i.e. the dust problem is now a formal standard requirement, not just a research topic.
- Additional vacuum-specific mechanical hazards: electrostatic charging of everything (including the fines and the
  machinery), regolith fines plugging lines and valves, and the absence of buoyancy for handling fines.

### 5.6 Regulatory regimes

| Instrument | Content |
|---|---|
| **Outer Space Treaty (1967)**, UNGA Res 2222 (XXI) | Art. II: celestial bodies are "not subject to any appropriation" — the treaty does not address resource extraction; Art. VI: states bear responsibility for national activities; Art. IX: due regard to other states' interests. Text at UNOOSA [UNOOSA-OST]. |
| **Moon Agreement (1979)** | Common-heritage/"as soon as possible" regime; ratified by only **17 states**; **not** ratified by the US, Russia or China [BELFER-2026, with citations]. [FLAG-UNVERIFIED: the ratification count is from a secondary source; confirm with UN Treaty Collection.] |
| **US: Commercial Space Launch Competitiveness Act (2015)**, Pub. L. 114-90, title IV, §401, 129 Stat. (the "SPACE Act of 2015"), codified at **51 U.S.C. §51301 "Space resource commercial exploration and utilization"** | grants US persons the right to possess, own, transport, use and sell extracted space resources [GOVINFO-51] |
| **US: Executive Order 13914 (April 2020)** | states the US "does not view [outer space] as a global commons" and directs the Secretary of State to object to any attempt to treat the Moon Agreement as reflecting customary international law [BELFER-2026] |
| **National laws** | Luxembourg (2017), UAE (2019), Japan (2021) — each asserts that a resource, once extracted, belongs to whoever extracted it; none claims territory [BELFER-2026; UNOOSA National Space Law database]. [FLAG-UNVERIFIED: the years are from a secondary source; confirm against the national statutes and UNOOSA entries.] |
| **Artemis Accords (2020)**, **Section 10 — Space Resources** | §10.1: "The Signatories note that the utilization of space resources can benefit humankind by providing critical support for safe and sustainable operations"; §10.2: extraction/utilisation of space resources is consistent with the OST; §10.3: extraction does not inherently constitute appropriation; §10.4–10.6: scientific data sharing, registration, safety zones for *activity* (not territory) [ARTEMIS-PDF]. **77 signatories as of October 2026** (Uzbekistan the 77th on 2026-10-19) [STATE-DEPT] |
| **UN COPUOS Working Group on Legal Aspects of Space Resource Activities** (mandate from A/76/20, work begun 2022) | "Consolidated Draft Set of Initial Recommended Principles for Space Resource Activities", **July 2026** [UNOOSA-WG]. This is the live multilateral drafting track and is the correct thing to cite for "where the law is going". |

---

## 6. RECENT WORK (2024–2026)

### 6.1 New resource estimates and extraction concepts

- **He bubbles in glass (2022)** — the substantive new extraction idea: release He from ilmenite glass by
  **mechanical milling at ambient temperature**, bypassing the 700 °C thermal path; bubble ³He up to 0.26×10⁹ kg
  (1/10–1/4 of the total ³He reserves) [LI-2022].
- **Chang'e-6 farside noble gases (2026)** — [ZHANG-2026], *Nature Geoscience* 19, 887–892, published 2026-07-15,
  open access, DOI 10.1038/s41561-026-02042-w (Zhang Xu-Hang, Su Fei, et al.). Findings: farside soils have low Ne
  isotope ratios; **Kr and Xe isotope ratios are solar-wind-derived**; Kr/Xe release patterns indicate **deeper
  solar-wind penetration on the farside** than in Chang'e-5/nearside soils; explained by partially decelerated
  solar wind (~200 km/s) reaching the near side through Earth's magnetosphere, which does not happen at the far
  side; **farside ³He/⁴He = (4.16 ± 0.15)×10⁻⁴** [ZHANG-2026]. [FLAG] **No ³He concentration in ppb or a
  farside ³He inventory was obtained from this paper in this sweep** — the noble-gas paper reports ratios, not
  ppb concentrations; a separate ³He/⁴He-vs-TiO₂ inventory paper may exist.
- **2025 review of regolith forming technologies for ISRU** (ScienceDirect, PII S2950431725000486) — a
  construction-focused ISRU review; useful context, not He-3 specific [ISRU-2025].
- **Lunar geoneutrinos (2026)**, arXiv:2603.01678 — quotes the global ³He inventory as ~6.5×10⁵ t in the regolith
  from solar-wind implantation, citing Fa & Jin 2007 [WONG-2026]; useful as a 2026 restatement of the accepted
  inventory.
- [FLAG-UNVERIFIED] Widdershoven et al. 2018 (JGR Planets) — the modern gridded-database inventory estimate —
  **could not be retrieved** (§1.2). This is the single most important gap in this sweep.

### 6.2 NASA and international interest

- **NASA ISRU**: "Update on NASA's ISRU Development and Mission Plans for the Artemis Program", G. B. Sanders and
  J. E. Kleinhenz, IAC-24-A5-x82120 (2024) [NASA-ISRU]. NASA frames ISRU as enabling sustained human lunar
  exploration; the current NASA emphasis is **O₂ extraction from regolith (LUNOX) and volatiles for life support and
  propellant**, not ³He.
- **Artemis Accords**: Section 10 space-resources language; 77 signatories as of October 2026 [ARTEMIS-PDF;
  STATE-DEPT].
- **ESA**: engages through the COPUOS Working Group on Legal Aspects of Space Resource Activities and through its
  own PROSPECT/ISRU technology programme; no ESA ³He-mining programme. [FLAG-UNVERIFIED: I did not retrieve a
  specific ESA statement for this report.]
- **CNSA**: the ILRS governance debate is unresolved; Chinese legal scholarship is active ("Chinese Legal Response to
  Space Resource Utilisation" — Springer, 2026) [CNSA-LEGAL]. Chinese groups authored the two most interesting
  recent technical contributions (the Chang'E-1 global ³He inventory and the glass-bubble extraction concept)
  [FAJIN-2010; LI-2022].
- **DoE**: *Fusion Energy Strategy 2024* (June 2024) [DOE-2024]; US ³He production continues from tritium decay at
  one South Carolina site, with data withheld as proprietary [USGS-2026].

### 6.3 ³He supply chain and price, 2025–2026

- **Supply:** world production **40,000 L in 2024 and 40,000 L in 2025**, mostly Canada, Russia, US; US site
  produces from tritium decay; production data withheld as proprietary; **"Price data for rare gases were
  unavailable"** [USGS-2026].
- **Demand:** neutron detectors, research, quantum computing [USGS-2026]; ³He is the working fluid for
  dilution refrigerators and quantum-computing cryostats [BELFER-2026].
- **Price:** pre-shortage $40–85/L [GAO-2011b]; 2025–2026 vendor quotes $2,000–2,500/L [ETHOS-2025] and
  $2,500–3,500/L for research quantities [MEGAGRID-2026]; $20 M/kg [BELFER-2026]. All of these are vendor or
  secondary claims; the only authoritative statement is that price data are unavailable [USGS-2026].
  [FLAG-UNVERIFIED]
- **Fusion-sector supply chain:** the only documented action is TAE Technologies' 2026-08-05 strategic agreement
  with Black Moon Energy Corporation to establish a future ³He fuel supply [SEC-425-2026]; and a vendor assessment
  that Helion, starting from D-D, "is more likely to be a supplier than a customer" of ³He [ETHOS-2025].
- **Structural point for the book:** with world supply at ~5.4 kg/yr and a hypothetical 1 GWe D-³He plant needing
  ~0.15 kg/yr, a fusion build-out of even 100 GWe would need ~15 kg/yr — roughly **3× current world production** —
  and 1 TWe would need ~150 kg/yr (~30×). The lunar resource is not the binding constraint at any of these levels;
  the binding constraint is the terrestrial tritium-decay supply chain and the price per litre.

---

## 7. SOURCE LEDGER

| # | Citation | Identifier / URL | Supports |
|---|---|---|---|
| FS-1991 | Fegley, B. Jr. & Swindle, T. D. (1991). *Helium abundances on the moon: Assumptions and estimates*. NASA/LPI, LPSC abstract (also NTRS 19910016782 "He-3 and other lunar volatiles", NTRS 19910016732). | https://ntrs.nasa.gov/citations/19910016782 ; https://ntrs.nasa.gov/citations/19910016732 | total He 5–50 ppm; high-Ti mare 15–50 ppm vs highland 3–9 ppm; **220,000 t of ³He in the outer 2 m of the Maria**; most He-rich soils immature–submature |
| NASA-1990 | NASA Lunar Energy Enterprise Case Study Task Force (1990). *Report of NASA Lunar Energy Enterprise Case Study Task Force*. NTRS 19900006520. | https://ntrs.nasa.gov/api/citations/19900006520/downloads/19900006520.pdf | ~1,000,000 t He-3; >250 Mt implanted in 4 Gyr; He3/He4 ≈ 480 appm; 600–700 °C release; superleak separation; <5 K condensation; Sea of Tranquillitatis >8,000 t to 2 m; terrestrial ³He from tritium (300 kg; 1.38 kg/yr; ~15 kg/yr); 19 MW-yr per kg ³He; 20,000 TW-yr; co-product mass ratios |
| NASA-1989 | NASA (1989). *Lunar Helium-3 and Fusion Power* (Apollo 15/19 workshop volume). NTRS 19890005471. | https://ntrs.nasa.gov/api/citations/19890005471/downloads/19890005471.pdf | Pepin et al. 1970 release curve (³He above 200 °C, 75 % by 600 °C); total He "a few to 70 wt ppm"; <50 µm fraction heated to 1,000 K; McKay on H₂ extraction (Camer et al. 1987, 900 °C/3 min); Apollo 17 deep core |
| LI1993 | Li, Y. T. & Wittenberg, L. J. (1993). *Lunar surface mining for automated acquisition of helium-3: Methods, processes, and equipment*. AIAA/NTRS 19930004819 (Lunar Bases conf.). | https://ntrs.nasa.gov/api/citations/19930004819/downloads/19930004819.pdf ; copy at https://nss.org/wp-content/uploads/Lunar-Bases-conference-2-705-Automated-Acquisition-Of-Helium-3.pdf | Gibson & Johnson 1971 heating; 86 % ³He by 700 °C; <50 µm = 45 wt %/81 % of He; <100 µm = 63 wt %/86 % of He; ilmenite 10–30 % of Mare Tranquillitatis, up to 180 ppm He; 19 MW-yr/kg; 500 MWe plant "a few months"; bucket-wheel excavator + electrostatic sizer + fluidised bed + palladium diffuser; mining energy 250–350× the solar-wind-gas energy; Meek microwave sintering |
| OLSON-2021 | Olson, A. D. S. (2021). *Lunar Helium-3: Mining Concepts, Extraction Research, and Potential ISRU Synergies*. AIAA ASCEND 2021, paper 211018; NTRS 20210022801. | https://ntrs.nasa.gov/api/citations/20210022801/downloads/AIAA%20ASCEND%202021%20Paper_211018.pdf | Apollo 11 10084: 50 % ³He by 500 °C, 95 % by 800 °C; ~90 % of He in <100 µm; Table 1 co-products; M-3: 1,258 t/hr, 20 ppb, 0.066 t/yr ³He; 700 °C from 30 °C; 12.3 MW with 85 % recuperation / 82 MW without (⇒ c_p ≈ 0.78 kJ kg⁻¹ K⁻¹); 21,500 heat pipes; 10 m collector / 110 m heliostat; 15 kPa internal H₂; in-situ gas-release and domed-enclosure concepts; ³He ≈ 0.002 % of solar wind; 26 nm implantation depth |
| CRAWFORD-2014 | Crawford, I. A. (2014). *Lunar Resources: A Review*. Accepted, *Progress in Physical Geography*; preprint arXiv:1410.6865. | https://arxiv.org/pdf/1410.6865 | Table 1 (³He 0.0042 ± 0.0034 ppm; ⁴He 14.0 ± 11.3 ppm; H 46 ± 16 ppm; C 124 ± 45; N 81 ± 37; density 1,660 kg m⁻³ after Carrier et al. 1991); max measured ~10 ppb; global avg 4.2 ppb; >20 ppb over ~2×10⁶ km²; Schmitt (2006) 40 % handling loss; D+³He→⁴He+p+18.4 MeV; "exaggerated" claims |
| FAJIN-2010 | Fa, W. & Jin, Y.-Q. (2010). *Global inventory of Helium-3 in lunar regoliths estimated by a multi-channel microwave radiometer on the Chang-E 1 lunar satellite*. *Science Bulletin* 55, 4005–4009. DOI 10.1007/s11434-010-4198-9. | https://doi.org/10.1007/s11434-010-4198-9 | global ³He **6.6×10⁸ kg**; nearside 3.7×10⁸ kg; farside 2.9×10⁸ kg |
| FAJIN-2007 | Fa, W. & Jin, Y.-Q. (2007). *Quantitative estimation of helium-3 spatial distribution in the lunar regolith layer*. *Icarus* 190, 15–23. | https://www.sciencedirect.com/science/article/pii/S0019103507001285 | the ³He map and the C = 0.56·S(TiO₂)·(F/OMAT) + 1.62 ppb model; r = 0.938 over 25 Apollo soils (as summarised in KILLEN-2023) |
| HEBER-2003 | Heber, V. S., Baur, H. & Wieler, R. (2003). *Helium in Lunar Samples Analyzed by High-Resolution Stepwise Etching: Implications for the Temporal Constancy of Solar Wind Isotopic Composition*. *The Astrophysical Journal* 597, 61. DOI 10.1086/378402. | https://iopscience.iop.org/article/10.1086/378402 | (³He/⁴He)SW = (4.47 ± 0.13)×10⁻⁴, constant over ~4 Gyr |
| ZHANG-2026 | Zhang, X.-H., Su, F., et al. (2026). *Deeper solar wind penetration on the Moon's farside from noble gas records*. *Nature Geoscience* 19, 887–892, published 2026-07-15. DOI 10.1038/s41561-026-02042-w. | https://doi.org/10.1038/s41561-026-02042-w | Chang'e-6 farside noble gases; ³He/⁴He = (4.16 ± 0.15)×10⁻⁴; deeper farside SW penetration; nearside SW decelerated to ~200 km/s by the magnetosphere; ³He/HD⁺ mass-resolution requirement; tritium interference |
| LI-2022 | Li, A., Chen, X., Song, L., et al. (2022). *Taking advantage of glass: capturing and retaining the helium gas on the moon*. *Materials Futures* 1, 035101. DOI 10.1088/2752-5724/ac74af. | https://doi.org/10.1088/2752-5724/ac74af | He bubbles in glassy ilmenite surface layer; 50–192 He nm⁻³; bubble volume (2.5–5)×10⁸ m³; ³He in bubbles up to 0.26×10⁹ kg = 1/10–1/4 of total reserves; mechanical milling release at ambient temperature |
| KILLEN-2023 | Killen, A. et al. (2023). Lunar volatiles review (STI/technical report), NTRS 20220003938. | https://ntrs.nasa.gov/api/citations/20220003938/downloads/Killen.volatiles.STI%202023.03.09.pdf | Fa & Jin formula; r = 0.944 (Johnson et al. 1999) / 0.938 (Fa & Jin 2007); 10–15 ppb and ~24 ppb predictions; ilmenite as best trapper (Scherzer 1983); solar-wind ³He/⁴He; gardening ~10 cm (Gault et al. 1974; Costello et al. 2018); C uniform to 250 cm |
| SWINDLE-1993 | Swindle, T. D. (1993). *Abundance of ³He and Other Solar-Wind-Derived Volatiles in Lunar Soil*, N93-26692. NTRS 19930017503. | https://ntrs.nasa.gov/api/citations/19930017503/downloads/19930017503.pdf | near side receives <30 % of far-side solar wind fluence (25 % shielding assumption); limbs ~35 %; Swindle, Glass & Poulton (1990) SERC TM 90/1: available ³He "sufficient for early reactors" but mining problems "prodigious"; ³He at ppb levels is the economic target |
| SWINDLE-1990 | Swindle, T. D., Glass, C. E. & Poulton, M. M. (1990). *Mining lunar soils for ³He*. UA/NASA Space Engineering Research Center TM 90/1. NTRS 19910015921 (abstract only; no PDF available). | https://ntrs.nasa.gov/citations/19910015921 | ³He distribution with location, depth, composition, grain size |
| SHUKLA-2020 | Shukla, S. et al. (2020). *Investigating the Retention of Solar Wind Implanted Helium-3 on the Moon from the Analysis of Multi-Wavelength Remote Sensing Data*. *Remote Sensing* 12, 3350. | https://ris.utwente.nl/ws/files/233861077/remotesensing_12_03350_v2.pdf | exponential depth profile C(z) = C₀·exp(−0.347 z), z in metres; up to ~20 ppb in some soils |
| IJT-2025 | (2025). *Thermal Diffusivity, Thermal Conductivity and Thermal Inertia of Individual Lunar Regolith Grains: Case Study of Sample 70161 from Apollo 17*. *International Journal of Thermophysics*. DOI 10.1007/s10765-025-03563-z. | https://doi.org/10.1007/s10765-025-03563-z | DSC specific heat 0.573 ± 0.018 J g⁻¹ K⁻¹ (210 K) → 0.814 ± 0.024 J g⁻¹ K⁻¹ (366 K); k = 0.738 ± 0.088 W m⁻¹ K⁻¹ |
| WURZEL-2022 | Wurzel, S. E. & Hsu, S. C. (2022). *Progress toward fusion energy breakeven and gain as measured against the Lawson criterion*. arXiv:2105.10954 (v4, 2022-01-01). | https://arxiv.org/abs/2105.10954 | Lawson/triple-product table: D-³He 2.2×10²² (63 keV, Q=1) and 5.2×10²² (Q=∞) vs D-T 4.6×10²⁰ / 2.9×10²¹ at 14 keV |
| GAO-2011a | GAO (2011). *Neutron Detectors: Alternatives to Using Helium-3*. GAO-11-753, September 2011. | https://www.gao.gov/assets/gao-11-753.pdf | ³He pre-shortage $40–$85/L; alternative detector technologies |
| CRS-2011 | Congressional Research Service (2011). *The Helium-3 Shortage: Supply, Demand, and Options for Congress*. R41419, 6 October 2011. | https://www.congress.gov/crs-product/R41419 | authoritative account of the 2008–2011 shortage: post-9/11 border-detector demand surge, stockpile draw-down, delayed federal response, options for increasing supply and reducing demand |
| GAO-2011b | GAO (2011). *Managing Critical Isotopes: Weaknesses in DOE's Management of Helium-3 Delayed the Federal Response to a Critical Supply Shortage*. GAO-11-472, 12 May 2011. | https://www.gao.gov/products/gao-11-472 | cause of the 2008–2011 ³He shortage |
| USGS-2026 | USGS (2026). *Helium, Neon, Argon, Krypton, and Xenon*, Mineral Commodity Summaries 2026. | https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-helium.pdf | world ³He production 40,000 L in 2024 and 2025 (Canada, Russia, US); US production from tritium decay in South Carolina; uses = neutron detectors, research, quantum computing; Grade-A helium base price ~$12/m³ ($330/Mcf) in 2025; "price data for rare gases were unavailable" |
| LADTAG-2014 | James, J. T. (2014). *Lunar Dust Toxicity: Final Report*. NASA Human Research Roadmap gap-closure document, 7 Feb 2014 (Lunar Airborne Dust Toxicity Assessment Group / NIOSH). | https://humanresearchroadmap.nasa.gov/gaps/closureDocumentation/Lunar%20Dust%20Toxicity%20FINAL%20REPORT.pdf | Apollo exposure evidence; 2005 CHMO letter; NIOSH partnership; ocular/dermal studies; §4 "Recommended safe exposure limits for lunar dust" (numeric value not extracted — see flag) |
| KENNISS-1993 | Kenniss, K. & Harris, J. R. (1993). *Dust Control Research for SEI*. NASA JSC, NTRS 19930058014. | https://ntrs.nasa.gov/api/citations/19930058014/downloads/19930058014.pdf | Apollo dust problems; dust-control technology gaps for surface habitats |
| NASA-CURATOR-DEFINITIONS | NASA Lunar Curator / Astromaterials Research & Education Science (curator.jsc.nasa.gov). *Definitions of Lunar Terms* — "Agglutinates". | https://curator.jsc.nasa.gov/education/LPETSS/definitions.cfm | agglutinate composition, vesicles, metallic Fe grains |
| NASA-CRYO | NASA (2015). *Fundamentals of Cryogenics*. NTRS 20150000199. | https://ntrs.nasa.gov/api/citations/20150000199/downloads/20150000199.pdf | cryogenic safety basics: asphyxiation (~8 deaths/yr, US CSB), overpressure tables |
| NASA-STD3001 | NASA (2022). *NASA-STD-3001 Volume 2, Revision D — Crew Health*, §6.2.6.4–6.2.6.5. | https://standards.nasa.gov/sites/default/files/standards/NASA/D/nasa-std-3001-vol-2-rev-d-signature.pdf | contamination monitoring/alerting requirements; celestial dust monitoring |
| HSE-1993 | NASA (1993). *Human Safety in the Lunar Environment*. NTRS 19930007678. | https://ntrs.nasa.gov/api/citations/19930007678/downloads/19930007678.pdf | radiation doses on the lunar surface (≈38 rem/yr skin) vs with 15 g/cm² regolith shielding (≈19 rem/yr) |
| WILL-2022 | Will, P., Busemann, H., Riebe, M. E. I. & Maden, C. (2022). *Indigenous noble gases in the Moon's interior*. *Science Advances* 8, eabl4920. DOI 10.1126/sciadv.abl4920. | https://doi.org/10.1126/sciadv.abl4920 | indigenous solar-type He and Ne in mare basalt glasses; Moon inherited noble gases from Earth's mantle |
| ARTEMIS-PDF | NASA / US Department of State (2020). *The Artemis Accords*, full text. | https://www.nasa.gov/wp-content/uploads/2024/09/artemis-accords-full-text.pdf | Section 10 (Space Resources) 10.1–10.6; preamble reference to the Outer Space Treaty |
| STATE-DEPT | US Department of State. *Artemis Accords* (signatory page). | https://www.state.gov/bureau-of-oceans-and-international-environmental-and-scientific-affairs/artemis-accords | 77 signatories as of October 2026 (Uzbekistan 77th, 2026-10-19); summary text of the space-resources section |
| GOVINFO-51 | *U.S. Code, Title 51 — National and Commercial Space Programs*, §51301 "Space resource commercial exploration and utilization" (Pub. L. 114-90, title IV, §401, 25 Nov 2015). | https://www.govinfo.gov/content/pkg/USCODE-2015-title51/html/USCODE-2015-title51.htm | US domestic resource-rights statute |
| UNOOSA-OST | UN Office for Outer Space Affairs. *The Outer Space Treaty* (UNGA Res 2222 (XXI)). | https://www.unoosa.org/unoosa/en/ourwork/spacelaw/treaties/outerspacetreaty.html | Art. II non-appropriation; Art. VI; Art. IX |
| UNOOSA-WG | UNOOSA / COPUOS. *Working Group on Legal Aspects of Space Resource Activities* — "Consolidated Draft Set of Initial Recommended Principles for Space Resource Activities", July 2026. | https://www.unoosa.org/unoosa/en/ourwork/copuos/lsc/space-resources/index.html | the live multilateral drafting track |
| UNOOSA-NSL | UNOOSA. *National Space Law* database. | https://www.unoosa.org/oosa/en/ourwork/spacelaw/nationalspacelaw/index.html | national resource legislation (Finland, Japan, etc.) |
| NASA-ISRU | Sanders, G. B. & Kleinhenz, J. E. (2024). *Update on NASA's ISRU Development and Mission Plans for the Artemis Program*. IAC-24-A5-x82120. | https://ntrs.nasa.gov/api/citations/20240012396/downloads/IAC-24-A5-x82120-ISRU%20Final.pdf | current NASA ISRU posture |
| DOE-2024 | US DOE (2024). *Fusion Energy Strategy 2024*, June 2024. | https://www.energy.gov/sites/default/files/2024-06/fusion-energy-strategy-2024.pdf | US fusion programme structure; no ³He net-energy milestone |
| HELION-2026 | Helion (2026-02-13). *Helion Achieves New Industry-First Fusion Energy Milestones*. | https://www.helionenergy.com/newsroom/helion-achieves-new-fusion-energy-milestones | company claim: Polaris demonstrated measurable D-T fusion and 150-million-°C plasma |
| POWERINFLECTION-2026 | Power Inflection project tracker, "Helion Orion" (secondary, built 2026-11-17). | https://powerinflection.com/projects/helion-orion | "no Helion machine has yet been reported to produce electricity, let alone net electricity"; D-³He operation not established |
| SEC-425-2026 | SEC Form 425 filing, 2026-08-05 (Trump Media & Technology Group Corp.), reproducing TAE Technologies' announcement of a ³He fuel-supply agreement with Black Moon Energy Corporation. | https://www.sec.gov/Archives/edgar/data/1849635/000114036126031402/ef20079557_425.htm | only documented ³He supply-chain action in the fusion sector (2026) |
| NASA-2020 | NASA (2020). *Key Technologies, Systems, and Requirements...* (lunar polar ice), NTRS 20200000008. | https://ntrs.nasa.gov/api/citations/20200000008/downloads/20200000008.pdf | polar ice 0.7–8.5 wt %; total LPI ~600 Mt–2,000 Mt; >1 Gt LUNOX from the "black crystalline beads" deposit; cites Colaprete et al. (2010) Science 330, 463–468 and Li et al. (2018) PNAS 115, 8907–8912 |
| EIA-COAL | US EIA FAQ: *What is the heat content of U.S. coal?* (2022 data: 20.100 million Btu/short ton produced; 19.180 million Btu/short ton consumed). | https://www.eia.gov/tools/faqs/faq.php?id=72 | coal energy comparison |
| BELFER-2026 | Belfer Center for Science and International Affairs, Harvard Kennedy School (2026-10). *Who Owns the Moon? A Case Study on Helium-3* (M. Nasr). | https://www.belfercenter.org/sites/default/files/2026-10/HKS_Explainer_Helium3_MayaNasr_23Oct2026_Final_HKScomms.pdf | 2.4–26 ppb measured range; ~$20 M/kg; throughput comparison (9 Mt/yr ≈ medium mine); candidate sites; national laws; Moon Agreement 17 ratifications; EO 13914; Artemis Accords |
| ETHOS-2025 | Ethos Space (2025). *Helium-3* (vendor presentation). | https://ethos-space.com/wp-content/uploads/2026/07/Ethos_Helium-3.pdf | vendor claim: 1 L ≈ $2,000–2,500; Helion likely a ³He supplier rather than customer |
| MEGAGRID-2026 | MegaGrid Supply (2026). *Helium-3 Price, Supply & Hedging Guide* (vendor blog). | https://megagridsupply.com/quantum/guides/helium-3-supply | vendor claim: $2,500–$3,500/L spot; DOE allocation 8,000–10,000 L/yr — **contradicts USGS's 40,000 L/yr world production; treat as unreliable** |
| ISRU-2025 | (2025). *Review of Lunar Regolith Forming Technologies for In-Situ Manufacturing/Construction on the Lunar Surface*. ScienceDirect PII S2950431725000486. | https://www.sciencedirect.com/science/article/pii/S2950431725000486 | current ISRU review context |
| WONG-2026 | Wong et al. (2026). *Flux Estimates and Detection Prospects for Lunar Geoneutrinos*. arXiv:2603.01678. | https://arxiv.org/abs/2603.01678 | 2026 restatement: global ³He ≈ 6.5×10⁵ t from solar-wind implantation, citing Fa & Jin (2007) |
| NASA-LST | NASA. *Lunar Surface Technology* (mission/technology page). | https://www.nasa.gov/lunar-surface-technology/ | Electrodynamic Dust Shield flight demonstration on Blue Ghost Mission 1, 2025 |
| CYMES-2024 | Cymes, B. A., Burgess, K. D. & Stroud, R. M. (2024). *Helium reservoirs in iron nanoparticles on the lunar surface*. NTRS 20240003651. | https://ntrs.nasa.gov/api/citations/20240003651/downloads/4952_1_merged_1710001184.pdf | He at 10–24 atoms/nm³ in vesicular Fe nanoparticles in impact glasses |

---

## 8. EXPLICIT FLAG LIST

**Could not verify (do not publish without further work):**
1. Widdershoven et al. (2018) JGR Planets global ³He inventory — retrieval failed (Wiley, ADS, OpenAlex,
   Crossref, Semantic Scholar all blocked/429). Title itself is unconfirmed.
2. The numeric lunar-dust occupational exposure limit from the LADTAG final report (2014).
3. Uranium kWh/kgU (WNA) and Li-ion Wh/kg (IEA GEVO 2025) — the pages did not render in this sandbox; the
   figures used in §2.2 are standard values and are labelled as assumptions.
4. Current ³He price per litre — only vendor/secondary sources exist; USGS states rare-gas price data were
   unavailable.
5. "What fraction of the ³He does ilmenite carry" — no direct number found.
6. "What fraction of the ³He lies in the top N metres" — no published percentage found; only the exponential
   profile and the 2 m mare estimate.
7. Laser ablation and microwave as *extraction* routes — no primary source found (microwave exists as simulant
   sintering work; laser ablation is unsupported).
8. Regolith abrasivity numbers and seal/bearing failure data for lunar dust.
9. Regolith K/Th/U activity (pCi/g) from a primary source.
10. Any ³He concentration in ppb or inventory from the Chang'e-6 sample set (the 2026 noble-gas paper reports
    ratios only).
11. Whether any Apollo-era He-3 *extraction* experiment beyond the bench studies listed in §3.1 existed (e.g. a
    paper by Eppinger/Hittle/Eichelberger/McKay) — I neither found nor ruled it out.

**Where the popular account and the primary literature disagree:**
1. "40 ppm of ³He in lunar soil" — no; ³He is at **ppb** levels; the ppm figure belongs to **total He**
   [CRAWFORD-2014; FS-1991].
2. "The Moon has millions of tonnes of ³He" — the verified range is **2.2×10⁸–2.6×10⁹ kg**, with the best-documented
   modern global value **6.6×10⁸ kg** [FAJIN-2010].
3. "D-³He fusion produces a 14.1 MeV neutron" — no; it is **α (3.5 MeV) + p (14.7 MeV)**; the neutron is D-T.
4. "Mining He-3 takes 250–350× more energy than it yields" — the 250–350× figure is against the **solar-wind gas
   energy**, not fusion energy [LI1993]; against fusion the thermal ratio is 5–30 : 1 the other way.
5. "Solar-wind ³He/⁴He = 1.5×10⁻⁶" — the measured value is **(4.47 ± 0.13)×10⁻⁴** [HEBER-2003].
6. "Helion has produced net energy" — as of Feb 2026 the company claim is a **D-T plasma milestone**, not
   electricity [HELION-2026; POWERINFLECTION-2026].

**Internal inconsistencies in the sources themselves:**
1. Olson (2021) Table 1 footnote says "with 20 ppb and 1,258 tonnes/hr", but the printed ³He output (0.066 t/yr)
   corresponds to ~7 ppb over 11 Mt/yr; 20 ppb would give ~0.22 t/yr.
2. Killen et al. (2023) state the micrometeoroid-gardening reworking depth as "10 cm in 10⁹ years" — internally
   inconsistent with the argument it is used to support; verify against Costello et al. (2018).
3. MegaGrid's claimed DOE ³He allocation of 8,000–10,000 L/yr contradicts USGS's 40,000 L/yr world production.

---

## 9. WHAT TO DO NEXT (highest-value follow-ups)

1. Retrieve **Widdershoven et al. (2018)** (JGR Planets) from a university library proxy and add it to the inventory
   table — it is the one modern global estimate missing from this sweep.
2. Read **§4 of the LADTAG 2014 report** and extract the numeric lunar-dust exposure limit.
3. Pull the **Fa & Jin (2007) Icarus paper** (full text) for: the exact C(z) form, the regolith-depth integration, and
   whether it publishes a "top N m" fraction.
4. Get **Costello et al. (2018)** for the gardening rate.
5. Verify the **uranium and lithium comparator numbers** against WNA and IEA primary pages.
6. Check whether the Chang'e-6 team has published a **³He concentration (ppb) or farside inventory** paper
   separate from the noble-gas ratio paper.
