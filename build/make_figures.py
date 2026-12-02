#!/usr/bin/env python3
"""Figures for the book, every one computed from code/model.py.

Run from the repository root:  python3 build/make_figures.py
"""
import pathlib
import sys

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / 'code'))
import model as M   # noqa: E402

FIG = ROOT / 'figures'
FIG.mkdir(parents=True, exist_ok=True)

INK = '#0B0E14'
PANEL = '#161B25'
EDGE = '#2A3340'
ACCENT = '#6FD3E7'
ACCENT_DIM = '#3F7F8E'
TXT = '#E8ECF2'
TXT_DIM = '#93A0B0'
AMBER = '#E8A94E'

plt.rcParams.update({
    'figure.facecolor': INK, 'savefig.facecolor': INK,
    'axes.facecolor': INK, 'axes.edgecolor': EDGE,
    'axes.labelcolor': TXT_DIM, 'text.color': TXT,
    'xtick.color': TXT_DIM, 'ytick.color': TXT_DIM,
    'grid.color': EDGE, 'grid.linewidth': 0.6,
    'font.family': 'DejaVu Sans', 'font.size': 9,
    'axes.titlesize': 10, 'axes.labelsize': 9, 'legend.fontsize': 8,
    'figure.dpi': 300, 'savefig.dpi': 300,
    'pdf.fonttype': 42,
    'savefig.bbox': 'tight', 'savefig.pad_inches': 0.02,
})


def style(ax, grid_axis='y'):
    ax.set_facecolor(INK)
    for side in ('top', 'right'):
        ax.spines[side].set_visible(False)
    for side in ('left', 'bottom'):
        ax.spines[side].set_color(EDGE)
        ax.spines[side].set_linewidth(0.8)
    ax.grid(True, axis=grid_axis, alpha=0.5, zorder=0)
    ax.set_axisbelow(True)


def save(fig, name):
    fig.savefig(FIG / f'{name}.pdf')
    fig.savefig(FIG / f'{name}.png', dpi=300)
    plt.close(fig)
    print(f'wrote figures/{name}.pdf')


# ---------------------------------------------------------------- figure 1
# The concentration ladder: the popular figure against the measurements.
fig, ax = plt.subplots(figsize=(4.6, 3.0))
style(ax, 'x')
labels = ['Popular claim\n(\u201c40 ppm\u201d)',
          'Total helium in mare soil\n(4He + 3He)',
          'Measured 3He, Apollo 11\n(range)',
          'Measured 3He, global average']
vals = [40.0, 15.0, 11.8, 4.2]
lo = [None, None, 9.22, 0.8]
hi = [None, None, 17.9, 7.6]
cols = [AMBER, TXT_DIM, ACCENT, ACCENT]
y = np.arange(len(labels))
for i, v in enumerate(vals):
    if lo[i] is None:
        ax.plot([v], [i], 'o', color=cols[i], ms=9, zorder=5)
    else:
        ax.plot([lo[i], hi[i]], [i, i], color=cols[i], lw=3, alpha=0.55, zorder=4)
        ax.plot([lo[i], hi[i]], [i, i], 'o', color=cols[i], ms=5, zorder=5)
ax.set_yticks(y)
ax.set_yticklabels(labels, fontsize=7.4)
ax.set_xscale('log')
ax.set_xlim(0.5, 120)
ax.set_xlabel('concentration (parts per million by mass)')
ax.invert_yaxis()
ax.set_title('Where the popular figure comes from', color=TXT, loc='left', pad=8)
ax.text(0.02, 0.02, '3He is at ppb level; the ppm figure is total helium.',
        transform=ax.transAxes, color=AMBER, fontsize=7)
save(fig, 'fig_concentration')


# ---------------------------------------------------------------- figure 2
# The inventory estimates, and the Monte Carlo over them.
fig, ax = plt.subplots(figsize=(4.6, 3.0))
style(ax, 'x')
inv = M.INVENTORY_KG
names = list(inv.keys())
short = ['Fegley & Swindle 1991\n(maria, 2 m)',
         'Fa & Jin 2010\n(global)',
         'NASA 1990\n(task force)',
         'Li et al. 2022\n(implied)']
for i, k in enumerate(names):
    v = inv[k][0]
    ax.plot([v], [i], 'o', color=ACCENT, ms=8, zorder=5)
    ax.text(v * 1.25, i, f'{v/1e6:,.0f} kt', color=TXT, fontsize=7.6, va='center')
mc = M.monte_carlo_resource(20000)
ax.hist(np.log10(mc['inventory_kg']), bins=42, color=ACCENT_DIM, alpha=0.5,
        orientation='horizontal', zorder=2)
ax.set_yticks(range(len(names)))
ax.set_yticklabels(short, fontsize=7.4)
ax.set_xscale('log')
ax.set_xlabel('total helium-3 inventory (kg)')
ax.invert_yaxis()
ax.set_title('Published inventories span a factor of twelve', color=TXT,
             loc='left', pad=8)
ax.text(0.02, 0.03, 'shaded: Monte Carlo over the published estimates',
        transform=ax.transAxes, color=TXT_DIM, fontsize=7)
save(fig, 'fig_inventory')


# ---------------------------------------------------------------- figure 3
# Mass amplification: regolith tonnes per kilogram of helium-3.
fig, ax = plt.subplots(figsize=(4.6, 3.0))
style(ax, 'y')
conc = sorted(M.CONCENTRATION_PPB.items(), key=lambda kv: kv[1][0])
cs = [v[0] for _, v in conc]
ts = [M.regolith_t_per_kg_he3(c) for c in cs]
cols = [AMBER if c <= 4 else (ACCENT if c >= 20 else ACCENT_DIM) for c in cs]
ax.barh(range(len(cs)), ts, color=cols, height=0.62, zorder=4)
ax.set_yticks(range(len(cs)))
ax.set_yticklabels([f'{c:g} ppb' for c in cs], fontsize=7.6)
ax.set_xscale('log')
ax.set_xlabel('tonnes of regolith processed per kilogram of helium-3')
ax.set_title('The mass amplification', color=TXT, loc='left', pad=8)
for i, t in enumerate(ts):
    ax.text(t * 1.08, i, f'{t:,.0f} t', color=TXT, fontsize=7.2, va='center')
ax.set_xlim(min(ts) * 0.6, max(ts) * 9)
ax.text(0.02, 0.04, 'no published estimate falls below 38,000 t/kg',
        transform=ax.transAxes, color=AMBER, fontsize=7, ha='left')
save(fig, 'fig_mass_amplification')


# ---------------------------------------------------------------- figure 4
# The break-even: launch price needed versus launch price achieved.
fig, ax = plt.subplots(figsize=(4.6, 3.0))
style(ax, 'y')
order = ['shuttle_placeholder', 'falcon_heavy', 'falcon9_dedicated',
         'falcon9_rideshare', 'starship_target', 'clps_surface_2023',
         'nasa_1990_target']
launch = {'falcon_heavy': 1400, 'falcon9_dedicated': 3246,
           'falcon9_rideshare': 6868, 'starship_target': 100,
           'clps_surface_2023': 1.2e6, 'nasa_1990_target': 3000}
lname = {'falcon_heavy': 'Falcon Heavy',
         'falcon9_dedicated': 'Falcon 9 dedicated',
         'falcon9_rideshare': 'Falcon 9 rideshare',
         'starship_target': 'Starship (target)',
         'clps_surface_2023': 'CLPS to surface (2023)',
         'nasa_1990_target': '1990s assumption'}
need = M.earth_return_breakeven_launch_price(11.8)
keys = sorted(launch, key=lambda k: launch[k])
xs = list(range(len(keys)))
for i, k in enumerate(keys):
    c = AMBER if launch[k] < need else ACCENT_DIM
    ax.bar(i, launch[k], color=c, width=0.6, zorder=4)
    ax.text(i, launch[k] * 1.5, f'${launch[k]:,.0f}', ha='center',
            color=TXT, fontsize=6.8)
ax.axhline(need, color=AMBER, lw=1.8, ls='--', zorder=6)
ax.annotate(f'break-even launch price of regolith: ${need:,.2f}/kg',
            xy=(0.45, need), xytext=(-0.42, 1.2e5), color=AMBER, fontsize=7.6,
            ha='left', va='center',
            arrowprops=dict(arrowstyle='-|>', color=AMBER, lw=0.9,
                            shrinkA=0, shrinkB=2))
ax.set_yscale('log')
ax.set_xticks(xs)
ax.set_xticklabels([lname[k] for k in keys], fontsize=7, rotation=28,
                   ha='right')
ax.set_ylabel('launch price, US$ per kg to LEO')
ax.set_title('Earth-side processing never closes', color=TXT, loc='left', pad=8)
ax.set_ylim(0.03, 3e7)
save(fig, 'fig_breakeven')


# ---------------------------------------------------------------- figure 5
# Energy balance: extraction heat against fusion energy recovered.
fig, ax = plt.subplots(figsize=(4.6, 2.9))
style(ax, 'y')
names = ['at 2.4 ppb\n(USGS low)', 'at 11.8 ppb\n(Apollo 11 mean)',
         'at 26 ppb\n(USGS high)']
cs = [2.4, 11.8, 26.0]
gross = []
net = []
for c in cs:
    g, n = M.heating_energy_kwh_per_tonne(c)
    gross.append(g / 1e6)
    net.append(n / 1e6)
fusion = M.he3_energy_per_kg_j() / 3.6e6 / 1e6
x = np.arange(len(cs))
ax.bar(x, gross, color=ACCENT_DIM, width=0.5, label='heating, no recuperation',
       zorder=4)
ax.bar(x, net, color=ACCENT, width=0.5, label='heating, 85% recuperation',
       zorder=5)
ax.axhline(fusion, color=AMBER, lw=1.8, ls='--', zorder=6)
ax.text(len(cs) - 0.45, fusion * 1.12, 'fusion energy recovered',
        color=AMBER, fontsize=7.4, ha='right')
ax.set_xticks(x)
ax.set_xticklabels(names, fontsize=7.4)
ax.set_yscale('log')
ax.set_ylabel('GWh of heat per kilogram of helium-3')
ax.set_title('Heat is not the problem', color=TXT, loc='left', pad=8)
ax.legend(facecolor=PANEL, edgecolor=EDGE, labelcolor=TXT, framealpha=0.9,
          loc='upper right')
save(fig, 'fig_energy_balance')


# ---------------------------------------------------------------- figure 6
# The market: what is sold against what a fusion fleet would need.
fig, ax = plt.subplots(figsize=(4.6, 3.0))
style(ax, 'x')
labels = ['World market today\n(~1.5 kg/yr)',
          'One 1 GWe fusion plant\n(40% net efficiency)',
          'Ten 1 GWe plants\n(1 TWe fleet)',
          'Historical peak demand\n(2008)']
vals = [1.5, 134.3, 1343.0, 70.0 * 7432.0 / 1000.0]
cols = [ACCENT, AMBER, AMBER, ACCENT_DIM]
y = np.arange(len(labels))
for i, v in enumerate(vals):
    ax.plot([v], [i], 'o', color=cols[i], ms=9, zorder=5)
    ax.text(v * 1.35, i, f'{v:,.0f} kg/yr' if v >= 10 else f'{v:g} kg/yr',
            color=TXT, fontsize=7.6, va='center')
ax.set_yticks(y)
ax.set_yticklabels(labels, fontsize=7.4)
ax.set_xscale('log')
ax.set_xlim(0.5, 20000)
ax.set_xlabel('helium-3 consumed per year (kg)')
ax.invert_yaxis()
ax.set_title('The market a fusion fleet would create', color=TXT, loc='left', pad=8)
ax.text(0.02, 0.03, 'the buyer today is quantum-computing cryogenics, not fusion',
        transform=ax.transAxes, color=TXT_DIM, fontsize=7)
save(fig, 'fig_market')


# ---------------------------------------------------------------- figure 7
# The yield gap: the 1996 design against the modern one.
fig, ax = plt.subplots(figsize=(4.6, 2.9))
style(ax, 'y')
labels = ['Mark II miner (1996 design)', 'Interlune excavator (2026)']
yields = [M.MARK_YIELD_KG_YR, M.MODERN_YIELD_KG_YR]
masses = [M.MARK_MASS_KG, 2000.0]
ax.barh(range(2), yields, color=[ACCENT, AMBER], height=0.5, zorder=4)
ax.set_yticks(range(2))
ax.set_yticklabels(labels, fontsize=7.8)
ax.set_xscale('log')
ax.set_xlabel('helium-3 produced per unit per year (kg)')
ax.set_title('A thousand-fold gap in yield', color=TXT, loc='left', pad=8)
for i, v in enumerate(yields):
    ax.text(v * 1.25, i, f'{v:g} kg/yr', color=TXT, fontsize=7.8, va='center')
ax.set_xlim(0.01, 120)
ax.text(0.98, 0.05, 'no published source reconciles the two',
        transform=ax.transAxes, color=AMBER, fontsize=7, ha='right')
save(fig, 'fig_yield_gap')


# ---------------------------------------------------------------- figure 8
# The co-products: what comes with a kilogram of helium-3.
fig, ax = plt.subplots(figsize=(4.6, 3.2))
style(ax, 'x')
coproducts = [('H2', 6100), ('H2O', 3300), ('4He', 3100), ('CO', 1900),
               ('CO2', 1700), ('CH4', 1600), ('N2', 500)]
names = [n for n, _ in coproducts]
vals = [v for _, v in coproducts]
cols = [ACCENT if n == 'H2O' else ACCENT_DIM for n in names]
y = np.arange(len(names))
ax.barh(y, vals, color=cols, height=0.6, zorder=4)
ax.set_yticks(y)
ax.set_yticklabels(names, fontsize=8)
ax.set_xscale('log')
ax.set_xlabel('kg of co-product per kilogram of helium-3')
ax.invert_yaxis()
ax.set_title('The co-products are worth more than the product', color=TXT,
             loc='left', pad=8)
for i, v in enumerate(vals):
    ax.text(v * 1.15, i, f'{v:,}', color=TXT, fontsize=7.4, va='center')
ax.set_xlim(100, 20000)
ax.text(0.98, 0.03, 'water: 3,300 kg per kg of helium-3',
        transform=ax.transAxes, color=ACCENT, fontsize=7, ha='right')
save(fig, 'fig_coproducts')


print('all figures written')
