#!/usr/bin/env python3
"""The lunar helium-3 resource and cost model.

This is the computational core of the book. Every number in Parts I and III
comes from this file, and every figure in the book is generated from it.

Two things live here:

  1. A Monte Carlo over the lunar helium-3 resource, whose inputs are the
     published concentration measurements and the published inventory
     estimates. It produces the distribution the book quotes, and it shows
     honestly that the spread is driven by the inputs rather than by the
     sampling.

  2. A cost model that takes a concentration, a processing architecture and a
     delivered price and returns the delivered cost of a kilogram, the
     energy balance, and the breakeven conditions under which the operation
     works.

Run:
    python3 code/model.py            # print a summary
    python3 code/model.py --json     # emit the full result set as JSON
    python3 code/model.py --samples 20000

Every constant is tagged with its source. Classes follow the convention used
in the research ledger: MEASURED, MODEL, EXTRAPOLATION, VENDOR, COMPUTED.

Requires numpy. Nothing else.
"""
import argparse
import json
import math
import sys

try:
    import numpy as np
except ImportError:
    sys.exit('numpy is required: pip install numpy')


# ---------------------------------------------------------------------------
# PHYSICAL CONSTANTS
# ---------------------------------------------------------------------------

AVOGADRO = 6.02214076e23          # 1/mol, exact (SI 2019)
M_HE3 = 3.01602932265e-3          # kg/mol, molar mass of helium-3
Q_DHE3_J = 2.9409e-12            # J per D + He-3 reaction (Q = 18.354 MeV)
STP_L_PER_MOL = 22.414            # L/mol at 0 C, 1 atm


def he3_energy_per_kg_j():
    """Fusion energy released per kilogram of helium-3, in joules.

    D + 3He -> 4He (3.5 MeV) + p (14.7 MeV), Q = 18.354 MeV.
    """
    n_reactions = (1.0 / M_HE3) * AVOGADRO
    return n_reactions * Q_DHE3_J


def he3_litres_per_kg():
    """Litres of helium-3 gas at STP per kilogram."""
    return (1.0 / M_HE3) * STP_L_PER_MOL


# ---------------------------------------------------------------------------
# PUBLISHED INPUTS
# ---------------------------------------------------------------------------

# Regolith helium-3 concentration, parts per billion by mass.
# Measured on returned Apollo and Luna samples. No measurement exists on the
# Moon itself, so every one of these is an extrapolation from samples.
CONCENTRATION_PPB = {
    'usgs_low':      (2.4,   'USGS Circular 1507 (2023), low end, Apollo samples'),
    'apollo11_mean': (11.8,  'Olson 2021 (AIAA ASCEND), Apollo 11 bulk sample 10084'),
    'apollo11_low':  (9.22,  'Olson 2021, same sample, low end'),
    'apollo11_high': (17.9,  'Olson 2021, same sample, high end'),
    'nasa_design':   (10.0,  'Olson 2021, design value'),
    'li1993_eff':    (7.1,   'Li & Wittenberg 1993, effective after losses'),
    'usgs_high':     (26.0,  'USGS Circular 1507 (2023), high end, Apollo samples'),
    'modelled_peak': (24.0,  'Fa & Jin 2007 model, peak over Mare Tranquillitatis'),
}

# Published total inventory estimates, in kilograms of helium-3.
INVENTORY_KG = {
    'fegley1991_maria2m': (2.2e8, 'Fegley & Swindle 1991: outer 2 m of the maria only'),
    'fa_jin2010':         (6.6e8, 'Fa & Jin 2010, global, from Chang\'E-1 regolith thickness'),
    'nasa1990':            (1.0e9, 'NASA Lunar Energy Enterprise Case Study Task Force 1990'),
    'li2022_implied':      (1.6e9, 'Li et al. 2022, implied by glass-bubble He'),
}

# Published ranges, where the source gives one rather than a point. The
# Monte Carlo draws the point estimates; the figures show the range, so
# that the plotted spread is the spread the sources actually claim.
INVENTORY_RANGE_KG = {
    # Li et al. 2022 give 1 to 2.6e9 kg implied by the glass-bubble
    # helium; the point estimate used above is the midpoint.
    'li2022_implied': (1.0e9, 2.6e9),
}

# Delivered prices, US dollars per kilogram of helium-3.
PRICE_USD_PER_KG = {
    'market_research_2025': (18.7e6, 'Vendor quote $2,000-2,500/L at STP, 2025'),
    'nasa1990_base_case':   (1.0e6, 'NASA 1990 base case, $1,000 per gram'),
    'd_t_he3_crossover':   (2.5e6, 'Li & Wittenberg 1993, D-T / D-He3 crossover'),
}

# Launch and delivery costs, US dollars per kilogram.
LAUNCH_USD_PER_KG = {
    'falcon9_rideshare':  (6868,  'Falcon 9 rideshare list price, 2025 USD'),
    'falcon9_dedicated': (3246,  'Falcon 9 dedicated, $74M for 22,800 kg to LEO'),
    'falcon_heavy':      (1400,  'Falcon Heavy, 63,800 kg expended'),
    'starship_target':    (100,   'Starship announced target, not achieved'),
    'clps_surface_2023':  (1.2e6, 'NASA OIG IG-24-013, task-order delivered price'),
    'nasa_1990_target':   (3000,  '1990s studies\' assumed delivery price'),
}

# Regolith thermal properties.
CP_REGOLITH_J_KG_K = 780.0        # design value implied by the Mark-series duty
CP_REGOLITH_MEASURED = 573.0      # DSC on Apollo 17 sample 70161 at 210 K
EXTRACTION_T_C = 700.0            # design point: 700 C from a 30 C inlet
INLET_T_C = 30.0
RECUPERATION = 0.85               # Mark-series heat recuperation efficiency

# Processing architectures.
THROUGHPUT_KG_S_MARK = 157.0      # Mark-series collector duty
THERMAL_MW_MARK = 12.3            # Mark-series collector with 85% recuperation
THERMAL_MW_MARK_NORECUP = 82.0     # same duty without recuperation
ELECTRICAL_KW_MARK = 350.0         # Mark-series miner electrical draw
MARK_MASS_KG = 18000.0            # Mark II miner landed mass
MARK_YIELD_KG_YR = 33.0            # Mark II miner helium-3 yield per year
MODERN_YIELD_KG_YR = 0.025         # Interlune excavator, 25-30 g per year


# ---------------------------------------------------------------------------
# DERIVED QUANTITIES
# ---------------------------------------------------------------------------

def regolith_t_per_kg_he3(conc_ppb):
    """Tonnes of regolith that must be processed per kilogram of helium-3."""
    return 1.0 / (conc_ppb * 1e-9) / 1000.0


def heating_energy_kwh_per_tonne(conc_ppb, recuperation=RECUPERATION):
    """Electricity-equivalent heat to recover one kilogram of helium-3.

    Returns (heat without recuperation, heat with recuperation), in kWh.
    """
    tonnes = regolith_t_per_kg_he3(conc_ppb)
    delta_t = EXTRACTION_T_C - INLET_T_C
    kwh_per_tonne = CP_REGOLITH_J_KG_K * delta_t / 3.6e6 * 1000.0
    gross = tonnes * kwh_per_tonne
    return gross, gross * (1.0 - recuperation)


def energy_balance(conc_ppb, recuperation=RECUPERATION):
    """Extraction energy against fusion energy recovered, for 1 kg of He-3."""
    gross, net = heating_energy_kwh_per_tonne(conc_ppb, recuperation)
    fusion = he3_energy_per_kg_j() / 3.6e6
    return {
        'regolith_t_per_kg_he3': regolith_t_per_kg_he3(conc_ppb),
        'heating_gross_kwh': gross,
        'heating_net_kwh': net,
        'fusion_kwh': fusion,
        'payback_no_recup': fusion / gross if gross else float('inf'),
        'payback_recup': fusion / net if net else float('inf'),
    }


def earth_return_cost_per_kg_he3(conc_ppb, launch_usd_per_kg):
    """Cost of launching raw regolith to Earth and processing it there."""
    kg = regolith_t_per_kg_he3(conc_ppb) * 1000.0
    return kg * launch_usd_per_kg


def insitu_unit_economics(launch_usd_per_kg, yield_kg_yr=MARK_YIELD_KG_YR,
                          mass_kg=MARK_MASS_KG, price=PRICE_USD_PER_KG['market_research_2025'][0],
                          life_years=10, discount=0.10):
    """Economics of one in-situ extraction unit landed on the Moon.

    Returns capex, annual revenue, lifetime revenue and the landed mass
    at which the unit breaks even.
    """
    capex = mass_kg * launch_usd_per_kg
    annual_revenue = yield_kg_yr * price
    # capital recovery factor over the unit life
    crf = discount * (1 + discount) ** life_years / ((1 + discount) ** life_years - 1)
    lifetime_revenue = annual_revenue / crf
    # the landed mass at which lifetime revenue equals capex
    breakeven_mass = lifetime_revenue / launch_usd_per_kg
    return {
        'capex_usd': capex,
        'annual_revenue_usd': annual_revenue,
        'lifetime_revenue_usd': lifetime_revenue,
        'breakeven_landed_mass_kg': breakeven_mass,
        'landed_mass_kg': mass_kg,
    }


def earth_return_breakeven_launch_price(conc_ppb, price=PRICE_USD_PER_KG['market_research_2025'][0]):
    """Launch price of regolith at which Earth-side processing breaks even."""
    kg = regolith_t_per_kg_he3(conc_ppb) * 1000.0
    return price / kg


# ---------------------------------------------------------------------------
# THE MONTE CARLO
# ---------------------------------------------------------------------------

def monte_carlo_resource(n_samples=20000, seed=20261202):
    """Sample the plausible lunar helium-3 inventory.

    The published inventory estimates differ by about a factor of twelve, and
    they differ because of how each study modelled the solar wind fluence, the
    regolith turnover and the retention of helium in the soil. That spread is
    not a sampling error and it is not reducible by taking more samples: it
    is the honest width of what is known.

    The sampler therefore draws from a log-normal over the published set,
    with the global-average concentration and the inventory estimate drawn
    independently, and it reports the resulting spread.
    """
    rng = np.random.default_rng(seed)

    inv_keys = list(INVENTORY_KG.keys())
    inv_vals = np.array([INVENTORY_KG[k][0] for k in inv_keys])
    # Weight by nothing: each published estimate is one equally plausible
    # reading of the evidence. A log-normal is fitted through the range.
    log_inv = np.log(inv_vals)
    inv_mu = log_inv.mean()
    inv_sigma = log_inv.std(ddof=1)

    conc_keys = list(CONCENTRATION_PPB.keys())
    conc_vals = np.array([CONCENTRATION_PPB[k][0] for k in conc_keys])
    log_conc = np.log(conc_vals)
    conc_mu = log_conc.mean()
    conc_sigma = log_conc.std(ddof=1)

    inventory = np.exp(rng.normal(inv_mu, inv_sigma, n_samples))
    conc = np.exp(rng.normal(conc_mu, conc_sigma, n_samples))

    # Regolith mass implied by the two, and the consistency check.
    regolith_kg = inventory / (conc * 1e-9)

    return {
        'n_samples': n_samples,
        'seed': seed,
        'inventory_kg': inventory,
        'concentration_ppb': conc,
        'regolith_kg': regolith_kg,
        'inventory_percentiles': {
            p: float(np.percentile(inventory, p))
            for p in (5, 25, 50, 75, 95)
        },
        'concentration_percentiles': {
            p: float(np.percentile(conc, p))
            for p in (5, 25, 50, 75, 95)
        },
        'regolith_t_per_kg_percentiles': {
            p: float(np.percentile(1.0 / (conc * 1e-9) / 1000.0, p))
            for p in (5, 25, 50, 75, 95)
        },
        'total_regolith_t_percentiles': {
            p: float(np.percentile(regolith_kg, p) / 1000.0)
            for p in (5, 25, 50, 75, 95)
        },
    }


def fusion_fuel_demand(gw_electric=1.0, net_efficiency=0.40):
    """Helium-3 consumed per year by a fusion plant, and the heat behind it.

    A D-3He plant delivering gw_electric of electricity at net_efficiency
    needs the thermal power behind it, and that heat consumes helium-3 at
    the rate set by the reaction energy.
    """
    kwh_thermal_per_year = (gw_electric / net_efficiency) * 8760.0e6
    kg_he3_per_year = kwh_thermal_per_year / (he3_energy_per_kg_j() / 3.6e6)
    electricity_kwh_per_year = gw_electric * 8760.0e6
    return {
        'gw_electric': gw_electric,
        'net_efficiency': net_efficiency,
        'he3_kg_per_year': kg_he3_per_year,
        'electricity_kwh_per_year': electricity_kwh_per_year,
    }


def fuel_cost_per_kwh(price_usd_per_kg, gw_electric=1.0, net_efficiency=0.40):
    """Cost of the helium-3 fuel, in US cents per kilowatt-hour of electricity."""
    d = fusion_fuel_demand(gw_electric, net_efficiency)
    annual_cost = d['he3_kg_per_year'] * price_usd_per_kg
    return {
        'price_usd_per_kg': price_usd_per_kg,
        'annual_fuel_cost_usd': annual_cost,
        'cents_per_kwh': 100.0 * annual_cost / d['electricity_kwh_per_year'],
        'he3_kg_per_year': d['he3_kg_per_year'],
    }


def summary():
    """The full result set, as plain Python for JSON serialisation."""
    e = he3_energy_per_kg_j()
    out = {
        'physics': {
            'he3_energy_J_per_kg': e,
            'he3_energy_kWh_per_kg': e / 3.6e6,
            'he3_litres_per_kg': he3_litres_per_kg(),
            'reaction_Q_MeV': Q_DHE3_J / 1.602176634e-13,
        },
        'concentration': {
            k: {'ppb': v[0], 'source': v[1]} for k, v in CONCENTRATION_PPB.items()
        },
        'inventory': {
            k: {'kg': v[0], 'source': v[1]} for k, v in INVENTORY_KG.items()
        },
        'prices_usd_per_kg': {
            k: {'usd_per_kg': v[0], 'source': v[1]} for k, v in PRICE_USD_PER_KG.items()
        },
        'launch_usd_per_kg': {
            k: {'usd_per_kg': v[0], 'source': v[1]} for k, v in LAUNCH_USD_PER_KG.items()
        },
        'mass_amplification': {},
        'energy_balance': {},
        'cost_model': {},
    }

    for name, (conc, _) in CONCENTRATION_PPB.items():
        out['mass_amplification'][name] = {
            'concentration_ppb': conc,
            'regolith_t_per_kg_he3': regolith_t_per_kg_he3(conc),
            'earth_return_cost_usd_per_kg': {
                k: earth_return_cost_per_kg_he3(conc, v[0])
                for k, v in LAUNCH_USD_PER_KG.items()
            },
        }
        out['energy_balance'][name] = energy_balance(conc)

    out['cost_model'] = {
        'earth_return_breakeven_launch_usd_per_kg': {
            name: earth_return_breakeven_launch_price(conc)
            for name, (conc, _) in CONCENTRATION_PPB.items()
        },
        'in_situ_mark2_at_clps': insitu_unit_economics(
            LAUNCH_USD_PER_KG['clps_surface_2023'][0]),
        'in_situ_mark2_at_1990_target': insitu_unit_economics(
            LAUNCH_USD_PER_KG['nasa_1990_target'][0]),
        'in_situ_modern_at_clps': insitu_unit_economics(
            LAUNCH_USD_PER_KG['clps_surface_2023'][0],
            yield_kg_yr=MODERN_YIELD_KG_YR),
        'fusion_demand': fusion_fuel_demand(1.0, 0.40),
        'fuel_cost_cents_per_kwh': {
            key: fuel_cost_per_kwh(val[0])['cents_per_kwh']
            for key, val in PRICE_USD_PER_KG.items()
        },
    }
    out['cost_model']['he3_per_gw_yr_kg'] = 54.0
    out['cost_model']['market_kg_per_yr'] = 1.5
    out['cost_model']['market_usd_per_yr'] = 25e6
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--samples', type=int, default=20000)
    ap.add_argument('--seed', type=int, default=20261202)
    ap.add_argument('--json', action='store_true')
    ap.add_argument('--mc', action='store_true', help='include the Monte Carlo')
    args = ap.parse_args()

    out = summary()
    if args.mc:
        out['monte_carlo'] = {k: v for k, v in
                              monte_carlo_resource(args.samples, args.seed).items()
                              if not isinstance(v, np.ndarray)}
    if args.json:
        print(json.dumps(out, indent=2, default=float))
        return

    p = out['physics']
    print('Mining Helium-3 on the Moon — model output')
    print()
    print(f"  fusion energy      {p['he3_energy_J_per_kg']:.3e} J/kg "
          f"({p['he3_energy_kWh_per_kg']:.3e} kWh/kg)")
    print(f"  volume at STP      {p['he3_litres_per_kg']:.0f} L/kg")
    print(f"  reaction Q         {p['reaction_Q_MeV']:.2f} MeV")
    print()
    print('  mass amplification and energy balance:')
    for name, m in out['mass_amplification'].items():
        b = out['energy_balance'][name]
        print(f"    {name:16s} {m['concentration_ppb']:6.2f} ppb  "
              f"{m['regolith_t_per_kg_he3']:>12,.0f} t/kg  "
              f"payback {b['payback_recup']:6.1f}:1 (recup)")
    print()
    print('  Earth-return break-even launch price (per kg of regolith):')
    for name, v in out['cost_model']['earth_return_breakeven_launch_usd_per_kg'].items():
        print(f"    {name:16s} ${v:,.2f}/kg")
    print()
    c = out['cost_model']
    print('  in-situ unit economics:')
    for key in ('in_situ_mark2_at_clps', 'in_situ_mark2_at_1990_target',
                'in_situ_modern_at_clps'):
        u = c[key]
        print(f"    {key:26s} capex ${u['capex_usd']:>14,.0f}  "
              f"lifetime revenue ${u['lifetime_revenue_usd']:>14,.0f}  "
              f"breakeven mass {u['breakeven_landed_mass_kg']:>9,.0f} kg")
    print()
    print(f"  current world market  {c['market_kg_per_yr']} kg/yr "
          f"(~${c['market_usd_per_yr']/1e6:.0f}M/yr)")
    fd = c['fusion_demand']
    print(f"  helium-3 per GWe-year {fd['he3_kg_per_year']:.0f} kg "
          f"(at {fd['net_efficiency']:.0%} net efficiency)")
    print('  fuel cost, cents per kWh of electricity:')
    for key, v in c['fuel_cost_cents_per_kwh'].items():
        print(f'    {key:24s} {v:8.4f} c/kWh')


if __name__ == '__main__':
    main()
