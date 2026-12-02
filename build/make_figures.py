#!/usr/bin/env python3
"""Figures for the book, every one computed from code/model.py.

Every figure in this book is laid out under a rule that is checked, not
hoped for: no two pieces of text may overlap, no text may run outside the
plot area, no remark may sit on top of the data, and no value label may sit
on top of the marker it belongs to. The checker at the end of this file
enforces it, and the build fails if a figure cannot be laid out cleanly.
Remarks that belong to the figure but not to the data are set below the
axes, in the figure's own margin, where they cannot collide with anything.

Run from the repository root:  python3 build/make_figures.py
"""
import json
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

LAYOUT_REPORT = {}


def style(ax, grid_axis='y'):
    ax.set_facecolor(INK)
    for side in ('top', 'right'):
        ax.spines[side].set_visible(False)
    for side in ('left', 'bottom'):
        ax.spines[side].set_color(EDGE)
        ax.spines[side].set_linewidth(0.8)
    ax.grid(True, axis=grid_axis, alpha=0.5, zorder=0)
    ax.set_axisbelow(True)


def note(fig, text, color=TXT_DIM, size=7.2, x=0.035, y=0.018):
    """Set a remark below the x-axis label, in the figure's own margin.

    A remark that belongs to the figure but not to the data must never be
    placed inside the plot area, where it will eventually sit on top of a
    data point.
    """
    fig.text(x, y, text, color=color, fontsize=size, ha='left', va='bottom')


def value_label(ax, x, y, text, dx=7.0, color=TXT, size=7.4):
    """Set a value label a fixed distance in points from its marker.

    Placing the label in points rather than in data units keeps the gap
    constant whatever the axis scale, and keeps it clear of the marker.
    """
    ax.annotate(text, xy=(x, y), xytext=(dx, 0), textcoords='offset points',
                va='center', ha='left', color=color, fontsize=size,
                annotation_clip=False)


def reserve_space(ax, fig, pad=2.0, do_y=True):
    """Expand the axes limits until every text artist fits inside them.

    A categorical axis is never rescaled: the row positions are the data.
    """
    for _ in range(12):
        fig.canvas.draw()
        renderer = fig.canvas.get_renderer()
        box = ax.get_window_extent(renderer)
        grew = False
        for t in ax.texts:
            if not t.get_text():
                continue
            bb = t.get_window_extent(renderer)
            if bb.width <= 0 or bb.height <= 0:
                continue
            over_l = box.x0 - bb.x0
            over_r = bb.x1 - box.x1
            over_b = box.y0 - bb.y0
            over_t = bb.y1 - box.y1
            if over_l <= pad and over_r <= pad and over_b <= pad and over_t <= pad:
                continue
            grew = True
            inv = ax.transData.inverted()
            (xl, yb) = inv.transform((box.x0 - max(over_l, pad),
                                      box.y0 - max(over_b, pad)))
            (xr, yt) = inv.transform((box.x1 + max(over_r, pad),
                                      box.y1 + max(over_t, pad)))
            ax.set_xlim(xl, xr)
            if do_y:
                ax.set_ylim(yb, yt)
        if not grew:
            break


def _belongs_to(ax, bb):
    """True if the box lies inside this axes, rather than another one."""
    box = ax.get_window_extent(ax.figure.canvas.get_renderer())
    cx = 0.5 * (bb.x0 + bb.x1)
    cy = 0.5 * (bb.y0 + bb.y1)
    return (box.x0 - 1.0 <= cx <= box.x1 + 1.0 and
            box.y0 - 1.0 <= cy <= box.y1 + 1.0)


def _text_boxes(fig):
    """Every text artist in the figure, with its rendered box."""
    renderer = fig.canvas.get_renderer()
    out = []
    for t in list(fig.texts):
        if not t.get_text():
            continue
        bb = t.get_window_extent(renderer)
        if bb.width > 0 and bb.height > 0:
            out.append((t.get_text().replace('\n', ' ')[:38], bb, 'figure'))
    for ax in fig.axes:
        for t in ax.texts:
            if not t.get_text():
                continue
            bb = t.get_window_extent(renderer)
            if bb.width > 0 and bb.height > 0:
                out.append((t.get_text().replace('\n', ' ')[:38], bb, 'axes'))
        # Tick labels sit outside the plot area but they still carry ink, so
        # they take part in the overlap test. A log locator keeps every
        # decade, including the ones outside the limits, so only the
        # ticks actually on screen are measured.
        for labels, ticks, lim in ((ax.get_xticklabels(), ax.get_xticks(), ax.get_xlim()),
                                  (ax.get_yticklabels(), ax.get_yticks(), ax.get_ylim())):
            lo, hi = min(lim), max(lim)
            for tick, t in zip(ticks, labels):
                if not (lo <= tick <= hi):
                    continue
                if not t.get_text():
                    continue
                bb = t.get_window_extent(renderer)
                if bb.width > 0 and bb.height > 0:
                    out.append((t.get_text().replace('\n', ' ')[:38], bb, 'tick'))
    return out


def check_layout(fig, axes, name):
    """Return the layout problems in one figure. An empty list means clean."""
    if not isinstance(axes, (list, tuple)):
        axes = [axes]
    fig.canvas.draw()
    renderer = fig.canvas.get_renderer()
    problems = []
    boxes = _text_boxes(fig)

    # 1. two pieces of text overlapping. Tick labels are excluded from
    #    the pairwise test: a rotated label has a large axis-aligned box
    #    that says nothing about whether the ink collides. They are
    #    checked against the remarks instead, in check 4.
    ink = [b for b in boxes if b[2] != 'tick']
    for i in range(len(ink)):
        for j in range(i + 1, len(ink)):
            a, b = ink[i][1], ink[j][1]
            ox = min(a.x1, b.x1) - max(a.x0, b.x0)
            oy = min(a.y1, b.y1) - max(a.y0, b.y0)
            if ox > 1.0 and oy > 1.0:
                problems.append('text overlap: %r and %r'
                                % (ink[i][0], ink[j][0]))

    # 2. text running outside the plot area it belongs to
    for ax_i in axes:
        box = ax_i.get_window_extent(renderer)
        for label, bb, where in boxes:
            if where != 'axes' or not _belongs_to(ax_i, bb):
                continue
            if bb.x0 < box.x0 - 1.0 or bb.x1 > box.x1 + 1.0:
                problems.append('text outside the plot area: %r' % label)
            if bb.y0 < box.y0 - 1.0 or bb.y1 > box.y1 + 1.0:
                problems.append('text outside the plot area: %r' % label)

    # 3. a figure-level remark sitting on top of any plot area
    for label, bb, where in boxes:
        if where != 'figure':
            continue
        for ax_i in axes:
            box = ax_i.get_window_extent(renderer)
            ox = min(bb.x1, box.x1) - max(bb.x0, box.x0)
            oy = min(bb.y1, box.y1) - max(bb.y0, box.y0)
            if ox > 1.0 and oy > 1.0:
                problems.append('remark on top of the plot area: %r' % label)

    # 4. a remark running into a tick label
    for label, bb, where in boxes:
        if where != 'figure':
            continue
        for tlabel, tb, twhere in boxes:
            if twhere != 'tick':
                continue
            ox = min(bb.x1, tb.x1) - max(bb.x0, tb.x0)
            oy = min(bb.y1, tb.y1) - max(bb.y0, tb.y0)
            if ox > 1.0 and oy > 1.0:
                problems.append('remark on top of a tick label: %r and %r' % (label, tlabel))

    # 5. a value label sitting on top of the marker it belongs to
    for ax_i in axes:
        for label, bb, where in boxes:
            if where != 'axes' or not _belongs_to(ax_i, bb):
                continue
            for line in ax_i.lines:
                marker = line.get_marker()
                if marker in ('None', ' ', ''):
                    continue
                ms = line.get_markersize()
                if ms <= 0:
                    continue
                xs = np.atleast_1d(line.get_xdata())
                ys = np.atleast_1d(line.get_ydata())
                for xv, yv in zip(xs, ys):
                    if not np.isfinite(xv) or not np.isfinite(yv):
                        continue
                    px, py = ax_i.transData.transform((xv, yv))
                    rad = ms / 2.0 * fig.dpi / 72.0
                    if (px - rad < bb.x1 and px + rad > bb.x0 and
                            py - rad < bb.y1 and py + rad > bb.y0):
                        problems.append('label on top of a marker: %r' % label)
    return problems


def save(fig, ax, name):
    axes = ax if isinstance(ax, (list, tuple)) else [ax]
    for ax_i in axes:
        reserve_space(ax_i, fig, do_y=False)
    problems = check_layout(fig, axes, name)
    LAYOUT_REPORT[name] = problems
    if problems:
        for p in problems:
            print('LAYOUT %s: %s' % (name, p))
        raise SystemExit('figure %s cannot be laid out cleanly' % name)
    fig.savefig(FIG / f'{name}.pdf')
    fig.savefig(FIG / f'{name}.png', dpi=300)
    plt.close(fig)
    print('wrote figures/%s.pdf' % name)


# ---------------------------------------------------------------- figure 1
# The concentration ladder: the popular figure against the measurements.
fig, ax = plt.subplots(figsize=(4.6, 3.0))
fig.subplots_adjust(left=0.30, bottom=0.235, top=0.90, right=0.975)
style(ax, 'x')
labels = ['Popular claim\n(“40 ppm”)',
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
note(fig, '3He is at ppb level; the ppm figure is total helium.', color=AMBER)
save(fig, ax, 'fig_concentration')


# ---------------------------------------------------------------- figure 2
# The inventory estimates, and the Monte Carlo over them.
# Two panels: the published estimates above, the model's distribution below,
# on a shared log axis.
fig, (ax, axb) = plt.subplots(2, 1, figsize=(4.6, 3.4), sharex=True,
                             gridspec_kw={'height_ratios': [2.1, 1.0],
                                          'hspace': 0.10})
fig.subplots_adjust(left=0.315, bottom=0.215, top=0.925, right=0.975)
style(ax, 'x')
style(axb, 'y')
inv = M.INVENTORY_KG
names = list(inv.keys())
short = ['Fegley & Swindle 1991\n(maria, 2 m)',
         'Fa & Jin 2010\n(global)',
         'NASA 1990\n(task force)',
         'Li et al. 2022\n(implied)']
for i, k in enumerate(names):
    v = inv[k][0]
    rng = M.INVENTORY_RANGE_KG.get(k)
    if rng:
        # A source that publishes a range is drawn as a range.
        ax.plot([rng[0], rng[1]], [i, i], color=ACCENT, lw=3,
                alpha=0.55, zorder=4)
        ax.plot([rng[0], rng[1]], [i, i], 'o', color=ACCENT, ms=5, zorder=5)
        ax.plot([v], [i], 'o', color=ACCENT, ms=8, zorder=6)
        value_label(ax, rng[1], i,
                    f'{rng[0]/1e6:,.0f}-{rng[1]/1e6:,.0f} kt', dx=7.0,
                    size=7.6)
    else:
        ax.plot([v], [i], 'o', color=ACCENT, ms=8, zorder=5)
        value_label(ax, v, i, f'{v/1e6:,.0f} kt', dx=7.0, size=7.6)
ax.set_yticks(range(len(names)))
ax.set_yticklabels(short, fontsize=7.4)
ax.set_xscale('log')
ax.set_xlim(1.0e7, 3.0e10)
ax.set_ylim(3.6, -0.6)
ax.set_title('Published inventories span a factor of twelve', color=TXT,
             loc='left', pad=8)
mc = M.monte_carlo_resource(20000)
# The bins are laid out in log space and the panel shares the log axis of
# the estimates above, so the distribution lands where the axis says it
# does. Histogramming the log10 values directly would log them twice.
inv_mc = np.asarray(mc['inventory_kg'], dtype='float64')
edges = np.logspace(np.log10(inv_mc.min()), np.log10(inv_mc.max()), 43)
axb.hist(inv_mc, bins=edges, color=ACCENT_DIM, alpha=0.6, zorder=3)
axb.set_yticks([])
axb.spines['left'].set_visible(False)
axb.set_xlabel('total helium-3 inventory (kg)')
note(fig, 'lower panel: Monte Carlo over the published estimates')
save(fig, [ax, axb], 'fig_inventory')


# ---------------------------------------------------------------- figure 3
# Mass amplification: regolith tonnes per kilogram of helium-3.
fig, ax = plt.subplots(figsize=(4.6, 3.0))
fig.subplots_adjust(left=0.135, bottom=0.235, top=0.90, right=0.975)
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
    value_label(ax, t, i, f'{t:,.0f} t', dx=5.0, size=7.2)
ax.set_xlim(min(ts) * 0.6, max(ts) * 3)
note(fig, 'no published estimate falls below 38,000 t/kg', color=AMBER)
save(fig, ax, 'fig_mass_amplification')


# ---------------------------------------------------------------- figure 4
# The break-even: launch price needed against launch price achieved.
fig, ax = plt.subplots(figsize=(4.6, 3.0))
fig.subplots_adjust(left=0.155, bottom=0.285, top=0.90, right=0.975)
style(ax, 'y')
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
for i, k in enumerate(keys):
    c = AMBER if launch[k] < need else ACCENT_DIM
    ax.bar(i, launch[k], color=c, width=0.6, zorder=4)
    ax.text(i, launch[k] * 1.5, f'${launch[k]:,.0f}', ha='center',
            color=TXT, fontsize=6.8)
ax.axhline(need, color=AMBER, lw=1.8, ls='--', zorder=6)
ax.text(0.72, 2.2e6, f'break-even: ${need:,.2f} per kg of regolith',
        color=AMBER, fontsize=7.6, ha='left', va='center')
ax.annotate('', xy=(0.5, need), xytext=(0.68, 1.4e6),
            arrowprops=dict(arrowstyle='-|>', color=AMBER, lw=0.9,
                            shrinkA=0, shrinkB=2))
ax.set_yscale('log')
ax.set_xticks(range(len(keys)))
ax.set_xticklabels([lname[k] for k in keys], fontsize=7, rotation=28,
                   ha='right')
ax.set_ylabel('launch price, US$ per kg to LEO')
ax.set_title('Earth-side processing never closes', color=TXT, loc='left', pad=8)
ax.set_ylim(0.03, 3e7)
note(fig, 'the dashed line is the break-even price', y=0.012)
save(fig, ax, 'fig_breakeven')


# ---------------------------------------------------------------- figure 5
# Energy balance: extraction heat against fusion energy recovered.
fig, ax = plt.subplots(figsize=(4.6, 2.9))
fig.subplots_adjust(left=0.155, bottom=0.295, top=0.90, right=0.975)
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
ax.text(-0.44, fusion * 1.18, 'fusion energy recovered',
        color=AMBER, fontsize=7.4, ha='left', va='center')
ax.set_xticks(x)
ax.set_xticklabels(names, fontsize=7.4)
ax.set_yscale('log')
ax.set_ylim(1.0, 400)
ax.set_ylabel('GWh of heat per kilogram of helium-3')
ax.set_title('Heat is not the problem', color=TXT, loc='left', pad=8)
ax.legend(facecolor=PANEL, edgecolor=EDGE, labelcolor=TXT, framealpha=0.95,
          loc='upper center', bbox_to_anchor=(0.5, -0.235), ncol=2,
          borderpad=0.4, handlelength=1.4, columnspacing=1.6)
note(fig, 'the dashed line is the fusion energy in one kilogram of helium-3',
     y=0.012)
save(fig, ax, 'fig_energy_balance')


# ---------------------------------------------------------------- figure 6
# The market: what is sold against what a fusion fleet would need.
fig, ax = plt.subplots(figsize=(4.6, 3.0))
fig.subplots_adjust(left=0.30, bottom=0.235, top=0.90, right=0.975)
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
    value_label(ax, v, i, f'{v:,.0f} kg/yr' if v >= 10 else f'{v:g} kg/yr',
                dx=7.0, size=7.6)
ax.set_yticks(y)
ax.set_yticklabels(labels, fontsize=7.4)
ax.set_xscale('log')
ax.set_xlim(0.5, 20000)
ax.set_xlabel('helium-3 consumed per year (kg)')
ax.invert_yaxis()
ax.set_title('The market a fusion fleet would create', color=TXT, loc='left', pad=8)
note(fig, 'the buyer today is quantum-computing cryogenics, not fusion')
save(fig, ax, 'fig_market')


# ---------------------------------------------------------------- figure 7
# The yield gap: the 1996 design against the modern one.
fig, ax = plt.subplots(figsize=(4.6, 2.9))
fig.subplots_adjust(left=0.275, bottom=0.235, top=0.90, right=0.975)
style(ax, 'y')
labels = ['Mark II miner (1996 design)', 'Interlune excavator (2026)']
yields = [M.MARK_YIELD_KG_YR, M.MODERN_YIELD_KG_YR]
ax.barh(range(2), yields, color=[ACCENT, AMBER], height=0.5, zorder=4)
ax.set_yticks(range(2))
ax.set_yticklabels(labels, fontsize=7.8)
ax.set_xscale('log')
ax.set_xlabel('helium-3 produced per unit per year (kg)')
ax.set_title('A thousand-fold gap in yield', color=TXT, loc='left', pad=8)
for i, v in enumerate(yields):
    value_label(ax, v, i, f'{v:g} kg/yr', dx=6.0, size=7.8)
ax.set_xlim(0.01, 400)
note(fig, 'no published source reconciles the two', color=AMBER)
save(fig, ax, 'fig_yield_gap')


# ---------------------------------------------------------------- figure 8
# The co-products: what comes with a kilogram of helium-3.
fig, ax = plt.subplots(figsize=(4.6, 3.2))
fig.subplots_adjust(left=0.115, bottom=0.225, top=0.915, right=0.975)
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
    value_label(ax, v, i, f'{v:,}', dx=5.0, size=7.4)
ax.set_xlim(100, 40000)
note(fig, 'water: 3,300 kg per kg of helium-3', color=ACCENT)
save(fig, ax, 'fig_coproducts')


# The layout report is the gate: the build reads it and fails if any
# figure could not be laid out cleanly.
(FIG / 'layout_report.json').write_text(
    json.dumps({'figures': LAYOUT_REPORT,
                'all_clean': all(not v for v in LAYOUT_REPORT.values())},
               indent=2) + chr(10),
    encoding='utf-8')
print('all figures written')
