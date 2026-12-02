"""Build the public geography maps or selected preliminary results figures.

From the repository root:
    python3 code/python/figures.py             # maps 0 and 1, using included data
    python3 code/python/figures.py 0 1         # explicit selection
    python3 code/python/figures.py --all       # all six; requires the external files
See data/README.md for the external inputs used in figures 2 through 5.
"""
import argparse
import json
import pathlib
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
from matplotlib.patches import Polygon, Patch
from matplotlib.lines import Line2D

ROOT = pathlib.Path(__file__).resolve().parents[2]
PATHS = {
    'nepal': ROOT / 'data/derived/nepal_boundary_geoboundaries_simplified.geojson',
    'sites': ROOT / 'data/derived/study_sites.csv',
    'wards': ROOT / 'data/derived/birgunj_ward_polygons_osm_simplified.geojson',
    'groups': ROOT / 'data/derived/birgunj_ward_route_classification.csv',
    'census': ROOT / 'data/external/birgunj_ward_comparison_2075_2082.csv',
    'blackmarble': ROOT / 'data/external/blackmarble_daily_verified_terminals_flags.csv',
    'io_central': ROOT / 'data/external/io_price_by_sector_central.csv',
    'io_bounds': ROOT / 'data/external/io_price_by_sector_v3_central.csv',
    'out': ROOT / 'figures',
}

# ---------- shared style ----------
W = 7.09                                   # 180 mm
ORANGE, BLUE, PINK, LIGHT, MID = '#D55E00', '#0072B2', '#CC79A7', '#DADADA', '#8C8C8C'
GROUP_COL = {'new': ORANGE, 'old': BLUE, 'both': PINK, 'other': LIGHT}
NOTE = dict(fontsize=7, color='0.30', ha='left', va='top', linespacing=1.35)
plt.rcParams.update({
    'font.family': 'sans-serif', 'font.sans-serif': ['Liberation Sans', 'Arial', 'Helvetica', 'DejaVu Sans'],
    'font.size': 8, 'axes.labelsize': 8, 'xtick.labelsize': 7.5, 'ytick.labelsize': 7.5, 'legend.fontsize': 7.5,
    'axes.linewidth': 0.6, 'xtick.major.width': 0.6, 'ytick.major.width': 0.6, 'xtick.major.size': 3, 'ytick.major.size': 3,
    'axes.spines.top': False, 'axes.spines.right': False, 'legend.frameon': False,
    'savefig.dpi': 400, 'pdf.fonttype': 42, 'ps.fonttype': 42,
})


def _bottom(fig, items):
    fig.canvas.draw()
    r = fig.canvas.get_renderer()
    return min(it.get_tightbbox(r).y0 for it in items) / fig.bbox.height


def _centre(ax):
    p = ax.get_position()
    return (p.x0 + p.x1) / 2, p.y1


def title_over(fig, ax, text, pad=0.025):
    """Bold title (or panel label) centred above an axes."""
    fig.canvas.draw()
    cx, top = _centre(ax)
    fig.text(cx, top + pad, text, ha='center', va='bottom', fontsize=9, fontweight='bold')


def legend_under(fig, items, handles, ncol, cx=0.5, gap=0.025, **kw):
    """Legend centred under the lowest of `items` (axes with their tick labels and axis titles)."""
    top = _bottom(fig, items) - gap
    return fig.legend(handles=handles, loc='upper center', bbox_to_anchor=(cx, top), ncol=ncol,
                      borderaxespad=0, columnspacing=1.6, handletextpad=0.5, **kw)


def note_under(fig, leg, x0, text, gap=0.02):
    fig.canvas.draw()
    y = leg.get_window_extent(fig.canvas.get_renderer()).y0 / fig.bbox.height - gap
    fig.text(x0, y, text, **NOTE)


def save(fig, name):
    PATHS['out'].mkdir(exist_ok=True)
    fig.savefig(PATHS['out'] / name, bbox_inches='tight', pad_inches=0.05)
    plt.close(fig)


# ---------- data ----------
def wards_and_panel(include_census=False):
    gj = json.load(open(PATHS['wards']))
    wards = {f['properties']['ward']: np.array(f['geometry']['coordinates'][0]) for f in gj['features']}
    d = pd.read_csv(PATHS['groups']).set_index('ward')
    if include_census:
        c = pd.read_csv(PATHS['census'])
        c = c.pivot_table(index='ward', columns='census', values=['establishments', 'persons_engaged'], aggfunc='sum')
        c.columns = [f'{a[:3]}_{b[:4]}' for a, b in c.columns]
        d = d.join(c)
        d['dlog_est'] = np.log(d.est_2082 / d.est_2075)
        d['dlog_per'] = np.log(d.per_2082 / d.per_2075)
    return wards, d


def blackmarble(window, rings, sites):
    b = pd.read_csv(PATHS['blackmarble'])
    b = b[(b.window == window) & b.ring_outer_km.isin(rings)]
    s = b.groupby(['site', 'date'])[['area_total_m2', 'area_flag0_m2', 'ntl_x_area_flag0',
                                     'area_flag1_m2', 'ntl_x_area_flag1']].sum().reset_index()
    a = s.area_flag0_m2 + s.area_flag1_m2
    s['r'] = np.where(a / s.area_total_m2 >= 0.95, (s.ntl_x_area_flag0 + s.ntl_x_area_flag1) / a.replace(0, np.nan), np.nan)
    P = s.pivot_table(index='date', columns='site', values='r')
    P.index = pd.to_datetime(P.index)
    return P[[c for c in sites if c in P]]


# ---------- Figure 0 ----------
def fig0():
    ring = np.array(json.load(open(PATHS['nepal']))['features'][0]['geometry']['coordinates'][0])
    S = pd.read_csv(PATHS['sites'])
    fig, ax = plt.subplots(figsize=(W, 4.2))
    fig.subplots_adjust(left=0.07, right=0.98, top=0.92, bottom=0.12)
    ax.fill(ring[:, 0], ring[:, 1], color='#F2F2F2', lw=0, zorder=0)
    ax.plot(ring[:, 0], ring[:, 1], color='0.35', lw=0.7, zorder=1)
    style = {  # role: (label, marker, face, size)
        'icp': ('Road check post (3)', '*', ORANGE, 150),
        'gateway_other': ('Other main gateway (2)', 's', BLUE, 38),
        'minor_crossing': ('Other border crossing (8)', '^', '#56B4E9', 30),
        'inland': ('Inland comparison town (10)', 'o', MID, 22),
        'birgunj_corridor': ('Pathlaiya corridor site (1)', 'D', 'white', 22),
    }
    S['grp'] = np.where(S.role.str.startswith('gateway_icp'), 'icp', S.role)
    for grp, (lab, mk, fc, sz) in style.items():
        s = S[S.grp == grp]
        ax.scatter(s.lon, s.lat, marker=mk, s=sz, c=fc, ec='black' if grp in ('icp', 'birgunj_corridor') else 'white',
                   lw=0.6, zorder=4 if grp == 'icp' else 3, label=lab)
    names = {'birgunj_icp': ('Birgunj ICP\n(April 2018)', (-9, 0), 'right'), 'biratnagar_icp': ('Biratnagar ICP\n(January 2020)', (0, -10), 'center'),
             'nepalgunj_icp': ('Nepalgunj ICP\n(May 2024)', (0, -16), 'center'), 'bhairahawa': ('Bhairahawa', (0, -9), 'center'),
             'kakarbhitta': ('Kakarbhitta', (6, 6), 'left')}
    for site, (t, off, ha) in names.items():
        r = S[S.site == site].iloc[0]
        ax.annotate(t, (r.lon, r.lat), xytext=off, textcoords='offset points', ha=ha,
                    va='top' if off[1] < 0 else ('bottom' if off[1] > 0 else 'center'),
                    fontsize=7, color='0.15', linespacing=1.1)
    ax.text(86.3, 29.6, 'CHINA', fontsize=8, color='0.55', ha='center', style='italic')
    ax.text(82.6, 26.9, 'INDIA', fontsize=8, color='0.55', ha='center', style='italic')
    km = 1 / (111.32 * np.cos(np.radians(28.2)))
    ax.plot([80.3, 80.3 + 100 * km], [26.75] * 2, color='black', lw=2, solid_capstyle='butt')
    ax.text(80.3 + 50 * km, 26.80, '100 km', ha='center', va='bottom', fontsize=7)
    ax.annotate('N', xy=(80.45, 27.55), xytext=(80.45, 27.15), ha='center', va='center', fontsize=8, fontweight='bold',
                arrowprops=dict(arrowstyle='-|>', lw=0.8, color='black'))
    ax.set_xlim(79.9, 89.12); ax.set_ylim(25.68, 30.60); ax.set_aspect(1 / np.cos(np.radians(28.2)))
    ax.set_xlabel('Longitude (°E)'); ax.set_ylabel('Latitude (°N)')
    ax.apply_aspect()
    title_over(fig, ax, "Freight gateways and comparison sites in Nepal")
    h, l = ax.get_legend_handles_labels()
    leg = legend_under(fig, [ax], h, ncol=3, cx=_centre(ax)[0], scatterpoints=1)
    note_under(fig, leg, 0.02,
               'Stars mark road integrated check posts (ICPs). Monthly satellite coverage spans the study sites. Daily series cover selected gateway windows.\n'
               'Birgunj also has ward-level economic census counts. Building estimates are available for selected corridors.\n'
               'Boundary: geoBoundaries (CC BY 4.0). Locations: study coordinates and © OpenStreetMap contributors (ODbL).')
    save(fig, 'fig0_study_sites_nepal.png')


# ---------- Figure 1 ----------
def fig1():
    wards, d = wards_and_panel()
    fig, ax = plt.subplots(figsize=(W, 4.6))
    fig.subplots_adjust(left=0.08, right=0.98, top=0.92, bottom=0.12)
    for k, r in wards.items():
        g = d.loc[k, 'route_primary']
        polygon = Polygon(r, closed=True, fc=GROUP_COL[g], ec='white', lw=0.7)
        ax.add_patch(polygon)
        if d.loc[k, 'area_km2'] >= 0.9:
            cx, cy = d.loc[k, ['centroid_lon', 'centroid_lat']]
            if 84.817 < cx < 84.943 and 26.987 < cy < 27.097 and polygon.get_path().contains_point((cx, cy)):
                ax.text(cx, cy, str(k), ha='center', va='center', fontsize=7,
                        color='white' if g != 'other' else '0.25', clip_on=True)
    marks = {'Road ICP (opened April 2018)': (84.842770, 27.016610, '^'), 'Sirsiya rail dry port': (84.849889, 27.020028, 's'),
             'Old customs gate': (84.8595, 26.99331, 'o'), 'NH41 junction, Parwanipur': (84.92136, 27.07968, 'D')}
    for n, (x, y, mk) in marks.items():
        ax.plot(x, y, mk, ms=6.5, mfc='black', mec='white', mew=1.0, zorder=5)
    km = 1 / (111.32 * np.cos(np.radians(27.05)))
    ax.plot([84.915, 84.915 + 2 * km], [26.989] * 2, color='black', lw=2, solid_capstyle='butt')
    ax.text(84.915 + km, 26.9905, '2 km', ha='center', va='bottom', fontsize=7)
    ax.annotate('N', xy=(84.938, 27.003), xytext=(84.938, 26.991), ha='center', va='center', fontsize=8,
                fontweight='bold', arrowprops=dict(arrowstyle='-|>', lw=0.8, color='black'))
    ax.set_xlim(84.815, 84.945); ax.set_ylim(26.984, 27.10); ax.set_aspect(1 / np.cos(np.radians(27.05)))
    ax.set_xlabel('Longitude (°E)'); ax.set_ylabel('Latitude (°N)')
    ax.apply_aspect()
    title_over(fig, ax, 'Birgunj wards grouped by freight approach')
    h = [Patch(fc=ORANGE, label='New approach (5 wards)'), Patch(fc=BLUE, label='Old approach (10 wards)'),
         Patch(fc=PINK, label='Both approaches (1 ward)'), Patch(fc=LIGHT, label='Other wards (16)')]
    h += [Line2D([], [], ls='', marker=mk, mfc='black', mec='white', ms=6.5, label=n) for n, (x, y, mk) in marks.items()]
    leg = legend_under(fig, [ax], h, ncol=4, cx=_centre(ax)[0], handlelength=1.2)
    note_under(fig, leg, 0.02,
               'Colours identify wards in the saved study groups. Numbers identify selected wards. The map shows the southern part of the municipality.\n'
               'Ward boundaries: © OpenStreetMap contributors (ODbL). Terminal and junction markers: study location data.')
    save(fig, 'fig1_ward_route_groups.png')


# ---------- Figure 2 ----------
def fig2():
    P = blackmarble('birgunj_2018_flags', [1.5], ['birgunj_icp', 'birgunj_old_customs'])
    fig, ax = plt.subplots(figsize=(W, 3.1))
    fig.subplots_adjust(left=0.09, right=0.98, top=0.88, bottom=0.22)
    h = []
    for k, c, lab in [('birgunj_icp', ORANGE, 'New road ICP'), ('birgunj_old_customs', BLUE, 'Old customs gate')]:
        y = P[k].dropna()
        ax.plot(y.index, y.values, 'o', ms=2.3, color=c, alpha=0.3, mec='none')
        rm = y.rolling('15D', center=True, min_periods=3).median()
        gaps = rm.index.to_series().diff().dt.days > 12
        rm = pd.concat([rm, pd.Series(np.nan, index=rm.index[gaps] - pd.Timedelta(days=1))]).sort_index()
        ax.plot(rm.index, rm.values, '-', lw=1.7, color=c)
        h += [Line2D([], [], color=c, lw=1.7, marker='o', ms=3, mfc=c, mec='none', label=f'{lab}, 0 to 1.5 km')]
    for dt in ['2018-03-23', '2018-04-07']:
        ax.axvline(pd.Timestamp(dt), color='0.45', lw=0.7, ls=(0, (3, 2)))
    kw = dict(fontsize=7, color='0.25', va='center', arrowprops=dict(arrowstyle='-', lw=0.5, color='0.45'))
    ax.annotate('Light break\n23 Mar 2018', xy=(pd.Timestamp('2018-03-23'), 31), xytext=(pd.Timestamp('2018-02-20'), 31), ha='right', **kw)
    ax.annotate('Inauguration\n7 Apr 2018', xy=(pd.Timestamp('2018-04-07'), 31), xytext=(pd.Timestamp('2018-05-05'), 31), ha='left', **kw)
    ax.set_ylabel('Radiance (nW cm$^{-2}$ sr$^{-1}$)'); ax.set_ylim(0, 35)
    ax.xaxis.set_major_locator(mdates.MonthLocator()); ax.xaxis.set_major_formatter(mdates.DateFormatter('%b\n%Y'))
    title_over(fig, ax, 'Daily night-time radiance at the new and old Birgunj gates, October 2017 to June 2018')
    leg = legend_under(fig, [ax], h, ncol=2, cx=_centre(ax)[0])
    note_under(fig, leg, 0.02,
               'Note: Points are daily area-weighted means within 1.5 km of each gate, clipped to Nepal, on days with at least 95% valid coverage\n'
               '(quality flags 0 and 1). Lines are centred 15-day medians, broken across gaps longer than 12 days. Source: NASA Black Marble VNP46A2.')
    save(fig, 'fig2_daily_switch_on_birgunj.png')


# ---------- Figure 3 ----------
def fig3():
    wards, d = wards_and_panel(include_census=True)
    fig, axs = plt.subplots(1, 2, figsize=(W, 3.3))
    fig.subplots_adjust(left=0.08, right=0.98, top=0.88, bottom=0.25, wspace=0.32)
    lab = {'other': 'Other wards', 'old': 'Old route', 'new': 'New route', 'both': 'Both routes'}
    for ax, (v, yl, base), title in zip(axs, [('dlog_est', 'establishments', 'est_2075'), ('dlog_per', 'persons engaged', 'per_2075')],
                                        ['3a  Establishments', '3b  Persons engaged']):
        for g in ['other', 'old', 'new', 'both']:
            s = d[d.route_primary == g]
            ax.scatter(s.dist_oldgate_km, s[v], s=10 + np.sqrt(s[base]) * 1.5, c=GROUP_COL[g] if g != 'other' else MID,
                       ec='white', lw=0.5, zorder=3)
        ax.axhline(0, color='0.6', lw=0.6, zorder=1)
        ax.set_xscale('log'); ax.set_xticks([1, 2, 5, 10, 20]); ax.set_xticklabels(['1', '2', '5', '10', '20']); ax.minorticks_off()
        ax.set_xlabel('Distance to old customs gate (km, log scale)'); ax.set_ylabel(f'Change in log {yl}, 2075 to 2082')
        title_over(fig, ax, title)
    h = [Line2D([], [], ls='', marker='o', ms=6, mfc=GROUP_COL[g] if g != 'other' else MID, mec='white', label=lab[g])
         for g in ['new', 'old', 'both', 'other']]
    leg = legend_under(fig, list(axs), h, ncol=4)
    note_under(fig, leg, 0.02,
               'Note: Each point is one of 32 wards. Marker area scales with the 2075 count. Rounds 2075 and 2082 (Bikram Sambat) were enumerated in\n'
               'April to June 2018 and 2026; the second round is preliminary. Source: National Statistics Office, National Economic Census, Parsa district ward tables (Table 5).')
    save(fig, 'fig3_ward_growth_by_distance.png')


# ---------- Figure 4 ----------
def fig4():
    P = blackmarble('biratnagar_2018_2020', [1.5], ['biratnagar_icp', 'biratnagar', 'bhairahawa', 'kakarbhitta'])
    ctrl = np.log(P[['bhairahawa', 'kakarbhitta']]).mean(axis=1)
    fig, ax = plt.subplots(figsize=(W, 3.1))
    fig.subplots_adjust(left=0.10, right=0.98, top=0.88, bottom=0.22)
    h = []
    for site, c, lab in [('biratnagar_icp', ORANGE, 'ICP terminal, 0 to 1.5 km'), ('biratnagar', '0.40', 'Dry-port reference, 0 to 1.5 km')]:
        dd = (np.log(P[site]) - ctrl).dropna()
        m = dd.groupby(dd.index.to_period('M')).agg(['mean', 'count'])
        m = m.loc[m['count'] >= 3, 'mean']
        full = m.reindex(pd.period_range(m.index.min(), m.index.max(), freq='M'))
        m.index = m.index.to_timestamp() + pd.Timedelta(days=14)
        full.index = full.index.to_timestamp() + pd.Timedelta(days=14)
        ax.plot(full.index, full.values, '-', lw=1.3, color=c)
        ax.plot(m.index, m.values, 'o', ms=3.6, color=c, mec='white', mew=0.5)
        h += [Line2D([], [], color=c, lw=1.3, marker='o', ms=3.6, mec='white', label=lab)]
    for dt, t in [('2018-10-01', 'Partial use\nOct 2018'), ('2019-05-06', 'Provincial capital\nMay 2019'), ('2020-01-21', 'ICP opening\nJan 2020')]:
        ax.axvline(pd.Timestamp(dt), color='0.45', lw=0.7, ls=(0, (3, 2)))
        ax.text(pd.Timestamp(dt) + pd.Timedelta(days=8), -0.62, t, ha='left', va='bottom', fontsize=7, color='0.25')
    ax.axhline(0, color='0.7', lw=0.5)
    ax.set_ylabel('Log radiance relative to\ncontrol gateways'); ax.set_ylim(-0.65, 1.55)
    ax.xaxis.set_major_formatter(mdates.DateFormatter('%b\n%Y'))
    title_over(fig, ax, 'Biratnagar road terminal and dry-port reference, 2018 to 2020')
    leg = legend_under(fig, [ax], h, ncol=2, cx=_centre(ax)[0])
    note_under(fig, leg, 0.02,
               'Daily log radiance within 1.5 km of each point is compared with the same-day mean at the available Bhairahawa and Kakarbhitta sites.\n'
               'Monthly means require at least three matched days. Quality flags 0 and 1 are included. Source: NASA Black Marble VNP46A2.')
    save(fig, 'fig4_biratnagar_break_timing.png')


# ---------- Figure 5 ----------
SHORT = {'c1': 'Agriculture', 'c2': 'Mining', 'c3': 'Food and beverages', 'c4': 'Textiles', 'c5': 'Leather and footwear',
         'c6': 'Wood products', 'c7': 'Paper and printing', 'c8': 'Refined petroleum', 'c9': 'Chemicals', 'c10': 'Rubber and plastics',
         'c11': 'Non-metallic minerals', 'c12': 'Basic and fabricated metals', 'c13': 'Machinery', 'c14': 'Electrical and optical',
         'c15': 'Transport equipment', 'c16': 'Other manufacturing', 'c17': 'Electricity, gas, water', 'c18': 'Construction',
         'c19': 'Motor vehicle trade', 'c20': 'Wholesale trade', 'c21': 'Retail trade', 'c22': 'Hotels and restaurants',
         'c23': 'Inland transport', 'c25': 'Air transport', 'c26': 'Transport services', 'c27': 'Post and telecom', 'c28': 'Finance',
         'c29': 'Real estate', 'c30': 'Business services', 'c31': 'Public administration', 'c32': 'Education', 'c33': 'Health',
         'c34': 'Other services'}


def fig5():
    k = 0.30 / 0.5   # rescale stored runs (share 0.5) to the documented central share 0.30
    sc = pd.read_csv(PATHS['io_central']); sc = sc[(sc.year == 2017) & (~sc.keep_c8)].set_index('sector')
    v3 = pd.read_csv(PATHS['io_bounds'])
    sc['central'] = sc.price_fall_pct * k; sc['direct'] = sc.direct_part_pct * k
    sc['lo'] = v3[v3.spec == 'per_shipment'].set_index('sector').price_fall_pct * k
    sc['hi'] = v3[v3.spec == 'revenue'].set_index('sector').price_fall_pct * k
    sc = sc[sc.hi.notna()].sort_values('central')
    goods = sc.index.isin([f'c{i}' for i in range(1, 17)])
    col = np.where(goods, BLUE, '0.35')
    fig, ax = plt.subplots(figsize=(W, 5.6))
    fig.subplots_adjust(left=0.24, right=0.97, top=0.93, bottom=0.14)
    y = np.arange(len(sc))
    ax.hlines(y, sc.lo, sc.hi, color='#CFCFCF', lw=2.4, zorder=1)
    ax.scatter(sc.central, y, c=col, s=20, zorder=3, lw=0)
    ax.scatter(sc.direct, y, facecolors='white', edgecolors=col, s=16, zorder=2, lw=0.8)
    ax.set_yticks(y); ax.set_yticklabels([SHORT[s] for s in sc.index]); ax.tick_params(axis='y', length=0)
    ax.set_xlabel('Fall in producer price (%)'); ax.set_xlim(0, None); ax.margins(y=0.012)
    ax.grid(axis='x', color='0.92', lw=0.6); ax.set_axisbelow(True)
    title_over(fig, ax, 'Producer price falls by sector under a one-day border-time saving', pad=0.015)
    h = [Line2D([], [], marker='o', color=BLUE, ls='', ms=5, label='Goods sector, central case'),
         Line2D([], [], marker='o', color='0.35', ls='', ms=5, label='Service sector, central case'),
         Line2D([], [], marker='o', mfc='white', mec='0.35', ls='', ms=5, label='Direct part (own imported inputs)'),
         Line2D([], [], color='#CFCFCF', lw=2.4, label='Range across value-of-time estimates')]
    leg = legend_under(fig, [ax], h, ncol=2, cx=_centre(ax)[0])
    note_under(fig, leg, 0.02,
               'Note: Conditional scenario, not a realised effect. 30% of non-petroleum imports save 1 day at 0.8% of value per day. The range uses the\n'
               'Hummels and Schaur (2013) per-shipment and revenue estimates. Leontief cost-push price model, 2017 table.\n'
               'Source: Asian Development Bank, Nepal input-output table (35 sectors, current US$).')
    save(fig, 'fig5_io_sector_price_falls.png')


FIGURES = {0: fig0, 1: fig1, 2: fig2, 3: fig3, 4: fig4, 5: fig5}

def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument('numbers', metavar='N', nargs='*', type=int, help='figure numbers from 0 to 5')
    parser.add_argument('--all', action='store_true', help='generate all six figures')
    args = parser.parse_args()
    if args.all and args.numbers:
        parser.error('Choose either --all or individual figure numbers.')
    selected = list(FIGURES) if args.all else (args.numbers or [0, 1])
    if any(number not in FIGURES for number in selected):
        parser.error('Available figure numbers are 0, 1, 2, 3, 4 and 5.')

    external = {2: ['blackmarble'], 3: ['census'], 4: ['blackmarble'], 5: ['io_central', 'io_bounds']}
    required = {PATHS[key] for number in selected for key in external.get(number, [])}
    missing = sorted(path.relative_to(ROOT) for path in required if not path.is_file())
    if missing:
        names = '\n'.join(f'  {path}' for path in missing)
        parser.error(f'Missing external figure inputs:\n{names}\nSee data/README.md, or run without arguments for the two public maps.')
    for number in selected:
        FIGURES[number]()


if __name__ == '__main__':
    main()
