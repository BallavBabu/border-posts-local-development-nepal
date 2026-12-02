"""Birgunj ward analysis: census establishments and persons engaged (2075 vs 2082) and
Open Buildings counts (2016, 2017, 2018, 2023) by pre-specified route group (2 Dec 2026).

Usage (from the repository root):
  python3 code/python/ward_route_analysis.py data/derived <open_buildings_grid500m_csv> <census_ward_csv>
Inputs in data/derived: birgunj_ward_polygons_osm_simplified.geojson, birgunj_ward_route_classification.csv
The building grid comes from code/earth_engine/export_rings_daily_buildings.js and the census file is described in data/README.md.
Outputs in data/derived: birgunj_grid500m_ward_weights.csv, T10a_birgunj_ward_panel_census_buildings.csv,
  T10b_census_buildings_shares_by_route_group.csv, T10c_ward_regressions_route_distance.csv

Cells are 500 m squares (UTM 45N). Each cell is split across wards by the share of a 20 x 20 point
lattice inside each ward polygon, so buildings are assumed uniform within a cell.
"""
import sys, json, itertools, numpy as np, pandas as pd
from matplotlib.path import Path

RES, GRID, CEN = sys.argv[1], sys.argv[2], sys.argv[3]
gj = json.load(open(f'{RES}/birgunj_ward_polygons_osm_simplified.geojson'))
wards = {f['properties']['ward']: np.array(f['geometry']['coordinates'][0]) for f in gj['features']}
cls = pd.read_csv(f'{RES}/birgunj_ward_route_classification.csv')

g = pd.read_csv(GRID); g = g[g.corridor == 'birgunj_bara']
allp = np.vstack(list(wards.values())); lo0, la0 = allp.min(0) - 0.01; lo1, la1 = allp.max(0) + 0.01
cells = g[['cell_lon', 'cell_lat']].drop_duplicates()
cells = cells[cells.cell_lon.between(lo0, lo1) & cells.cell_lat.between(la0, la1)]
paths = {k: Path(v) for k, v in wards.items()}
n = 20; off = (np.arange(n) + 0.5) / n - 0.5
dlon = 0.5 / (111.32 * np.cos(np.radians(27.05))); dlat = 0.5 / 110.57
W = []
for cx, cy in zip(cells.cell_lon, cells.cell_lat):
    xx, yy = np.meshgrid(cx + off * dlon, cy + off * dlat); P = np.c_[xx.ravel(), yy.ravel()]
    for k, p in paths.items():
        f = p.contains_points(P).mean()
        if f > 0: W.append((cx, cy, k, f))
W = pd.DataFrame(W, columns=['cell_lon', 'cell_lat', 'ward', 'frac']); W.to_csv(f'{RES}/birgunj_grid500m_ward_weights.csv', index=False)
gb = g.merge(W, on=['cell_lon', 'cell_lat']); gb['b'] = gb.buildings * gb.frac
wy = gb.pivot_table(index='ward', columns='year', values='b', aggfunc='sum'); wy.columns = [int(c) for c in wy.columns]

cen = pd.read_csv(CEN)
c = cen.pivot_table(index='ward', columns='census', values=['establishments', 'persons_engaged'], aggfunc='sum')
c.columns = [f'{a[:3]}_{b[:4]}' for a, b in c.columns]; c.index = c.index.astype(int)
d = cls.set_index('ward')[['route_primary', 'route_buffer250', 'area_km2', 'dist_icp_km', 'dist_oldgate_km']].join(c).join(wy[[2016, 2017, 2018, 2023]])
d['dlog_est'] = np.log(d.est_2082 / d.est_2075); d['dlog_per'] = np.log(d.per_2082 / d.per_2075)
d['g_pre'] = np.log(d[2018] / d[2016]); d['g_post'] = np.log(d[2023] / d[2018]); d['accel'] = d.g_post - d.g_pre
d.reset_index().to_csv(f'{RES}/T10a_birgunj_ward_panel_census_buildings.csv', index=False)


def grp_table(col):
    t = d.groupby(col)[['est_2075', 'est_2082', 'per_2075', 'per_2082', 2016, 2018, 2023]].sum(); T = t.sum()
    o = pd.DataFrame({'wards': d.groupby(col).size()})
    for v, a, b in [('est', 'est_2075', 'est_2082'), ('per', 'per_2075', 'per_2082')]:
        o[f'{v}_2075'] = t[a]; o[f'{v}_2082'] = t[b]; o[f'{v}_add'] = t[b] - t[a]
        o[f'{v}_growth%'] = 100 * (t[b] / t[a] - 1)
        o[f'{v}_sh75'] = 100 * t[a] / T[a]; o[f'{v}_sh82'] = 100 * t[b] / T[b]; o[f'{v}_dsh_pp'] = o[f'{v}_sh82'] - o[f'{v}_sh75']
        o[f'{v}_addshare%'] = 100 * (t[b] - t[a]) / (T[b] - T[a])
    for y in (2016, 2018, 2023): o[f'bld_{y}'] = t[y]
    o['bld_add_16_18'] = t[2018] - t[2016]; o['bld_add_18_23'] = t[2023] - t[2018]
    o['bld_g%_16_18'] = 100 * (t[2018] / t[2016] - 1); o['bld_g%_18_23'] = 100 * (t[2023] / t[2018] - 1)
    o['bld_sh18'] = 100 * t[2018] / T[2018]; o['bld_sh23'] = 100 * t[2023] / T[2023]
    return o.round(2)


pd.concat({'primary': grp_table('route_primary'), 'buffer250': grp_table('route_buffer250')}).to_csv(f'{RES}/T10b_census_buildings_shares_by_route_group.csv')


def ols(y, X, names):
    X = np.c_[np.ones(len(y)), X]; b = np.linalg.lstsq(X, y, rcond=None)[0]; e = y - X @ b; n, k = X.shape
    iv = np.linalg.inv(X.T @ X); V = iv @ (X.T * e ** 2) @ X @ iv * n / (n - k)  # HC1
    return pd.DataFrame({'b': b, 'se': np.sqrt(np.diag(V))}, index=['const'] + names)


rows = []
for y in ['dlog_est', 'dlog_per', 'accel']:
    r = ols(d[y].values, np.c_[(d.route_primary == 'new').astype(float), (d.route_primary == 'old').astype(float), np.log(d.dist_oldgate_km)], ['new', 'old', 'log_dist_oldgate'])
    r['outcome'] = y; rows.append(r)
pd.concat(rows).round(3).reset_index().rename(columns={'index': 'term'}).to_csv(f'{RES}/T10c_ward_regressions_route_distance.csv', index=False)

# Exact permutation over all 5-ward sets for the new-route share change
idx = {w: i for i, w in enumerate(d.index)}; new = [17, 20, 22, 24, 25]
for v, a, b in [('est', 'est_2075', 'est_2082'), ('per', 'per_2075', 'per_2082')]:
    ds = (100 * (d[b] / d[b].sum() - d[a] / d[a].sum())).values
    obs = ds[[idx[w] for w in new]].sum()
    allc = np.array([ds[list(c)].sum() for c in itertools.combinations(range(len(ds)), 5)])
    print(v, 'new-route share change (pp)', round(obs, 2), 'permutation p', round((allc >= obs).mean(), 3))
