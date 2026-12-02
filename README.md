# Where do the gains from a border post go?

**Freight rerouting, local economic activity and national incidence at Nepal's Birgunj gateway**

Lila Ballav Bhusal · Graduate School of International Social Sciences, Yokohama National University · [ORCID 0000-0002-8934-8841](https://orcid.org/0000-0002-8934-8841)

*Work in progress. The figures below are preliminary and the repository shares the research design, selected code and descriptive evidence. Full estimates, the manuscript and restricted inputs are held back until publication.*

---

## Research question

Landlocked economies trade through a few land gateways, so time at the border is a large trade cost. In April 2018 Nepal opened an integrated check post (ICP) at Birgunj, its main gateway to India, and freight moved from the old road gate to a new approach over the following year. This project asks three questions.

1. When did freight and activity move to the new terminal, and how does a satellite record of the terminal compare with the administrative opening date?
2. Did the rerouting move firms and jobs from the old approach corridor to the new one, or raise activity in the gateway town as a whole?
3. How is the border-time saving distributed across industries and final buyers through Nepal's production network?

The design separates three objects that a single catchment estimate around a gate would combine. These are the terminal itself, the surrounding town and the national production network.

## Setting

| Gateway | Facility | Opening |
|---|---|---|
| Birgunj (Parsa) | Road ICP beside the Sirsiya rail dry port | 7 April 2018 |
| Biratnagar (Morang) | Road ICP | 21 January 2020 (partial use from October 2018) |
| Nepalgunj (Banke) | Road ICP | Operations from May 2024 |

![Study sites along Nepal's southern border](figures/fig0_study_sites_nepal.png)

The comparison set covers 2 other main gateways, 8 minor border crossings and 10 inland towns. Data depth differs by site type, as the figure note sets out. Birgunj carries the ward-level census and building analysis.

## Approach

**Terminal timing.** Daily NASA Black Marble radiance dates when each terminal lit up, with quality flags kept separate. A single-break search compares the satellite date with the opening record.

**Local activity by freight approach.** Birgunj's 32 wards are assigned to the old route, the new route or neither from OpenStreetMap road geometry. Outcomes are establishments and persons engaged from two rounds of the National Economic Census (enumerated April to June 2018 and April to June 2026, the second still preliminary) and building counts from Google Open Buildings Temporal. Inference uses exact permutation over ward sets and distance-adjusted comparisons.

**Surrounding light as a measurement check.** Monthly VIIRS radiance in distance rings around each terminal is compared with 20 untreated crossings and inland towns, using synthetic difference-in-differences (Arkhangelsky et al. 2021) with placebo-in-space inference and test-inversion confidence sets (Firpo and Possebom 2018).

**National incidence.** A Leontief cost-push price model traces a calibrated fall in landed import prices through the Asian Development Bank input-output table for Nepal. Results are reported as conditional scenarios for stated uptake, days saved and value of time (Hummels and Schaur 2013).

## Preliminary evidence

### Ward groups by freight approach

![Birgunj wards grouped by freight approach](figures/fig1_ward_route_groups.png)

Five wards lie on the new route from the ICP to the national highway, 10 lie on the old Main Road route and 16 lie on neither. The grouping follows road geometry, and alternative rules based on distance alone are part of the robustness checks.

### Terminal timing at Birgunj

![Daily radiance at the new and old gates](figures/fig2_daily_switch_on_birgunj.png)

Radiance at the new terminal rises in late March 2018, about two weeks before the inauguration, with no matching change at the old gate. Terminal lighting forms most of the light change near the gateway, so a catchment light measure largely records the facility.

### Ward growth in firms and jobs

![Ward growth against distance from the old gate](figures/fig3_ward_growth_by_distance.png)

Establishments and persons engaged grew across Birgunj between the 2018 and 2026 census rounds. Establishment growth rises with distance from the old centre, and new-route wards do not stand apart from other wards at similar distances in the preliminary comparison.

### Timing at a second terminal

![Biratnagar terminal and town centre](figures/fig4_biratnagar_break_timing.png)

At Biratnagar the terminal core brightens at the January 2020 opening, while the surrounding town changes around its designation as provincial capital in 2019. The comparison shows why terminal location and local events need to be dated separately.

### Network incidence

![Producer price falls by sector](figures/fig5_io_sector_price_falls.png)

Under a one-day saving for 30% of non-petroleum imports, import-intensive manufacturing gains most and trade services least. About a quarter of the manufacturing price fall reaches producers through domestic suppliers.

## Data sources

| Source | Use in this project | Link |
|---|---|---|
| NASA Black Marble VNP46A2, daily gap-filled nighttime lights, 500 m (Román et al. 2018) | Terminal timing, quality flags 0 and 1 kept separate | [Earth Engine catalog](https://developers.google.com/earth-engine/datasets/catalog/NASA_VIIRS_002_VNP46A2) · [doi:10.5067/VIIRS/VNP46A2.002](https://doi.org/10.5067/VIIRS/VNP46A2.002) |
| VIIRS DNB monthly composites, stray-light corrected (VCMSLCFG) and uncorrected (VCMCFG), Earth Observation Group, Colorado School of Mines | Distance-ring radiance, 2014 to 2026 | [VCMSLCFG](https://developers.google.com/earth-engine/datasets/catalog/NOAA_VIIRS_DNB_MONTHLY_V1_VCMSLCFG) · [VCMCFG](https://developers.google.com/earth-engine/datasets/catalog/NOAA_VIIRS_DNB_MONTHLY_V1_VCMCFG) · [EOG](https://eogdata.mines.edu/products/vnl/) |
| Google Open Buildings 2.5D Temporal V1 (Sirko et al. 2023) | Building counts on a 500 m grid, 2016 to 2023 | [Earth Engine catalog](https://developers.google.com/earth-engine/datasets/catalog/GOOGLE_Research_open-buildings-temporal_v1) · [arXiv:2310.11622](https://arxiv.org/abs/2310.11622) |
| National Statistics Office (formerly Central Bureau of Statistics), National Economic Census 2018, and the second census district tables (preliminary) | Establishments and persons engaged by ward, Parsa district | [NEC 2018 catalogue](https://microdata.nsonepal.gov.np/index.php/catalog/92) · [NSO](https://nsonepal.gov.np) |
| Asian Development Bank, Nepal input-output tables (35 sectors, current US$) and ADB MRIO tables | Leontief cost-push price model | [Nepal input-output indicators](https://data.adb.org/node/808) · [ADB MRIO](https://kidb.adb.org/globalization/current) |
| Hummels and Schaur (2013), *Time as a Trade Barrier*, replication files | Ad valorem value of a day in transit | [openICPSR 112686](https://doi.org/10.3886/E112686V1) |
| Department of Customs, Nepal, Foreign Trade Statistics | Customs-office and petroleum import shares for calibration | [customs.gov.np](https://www.customs.gov.np) |
| OpenStreetMap | Ward boundaries, roads, terminal locations | [© OpenStreetMap contributors, ODbL](https://www.openstreetmap.org/copyright) |
| geoBoundaries ADM0 (Runfola et al. 2020) | Nepal boundary in Figure 0 | [geoboundaries.org](https://www.geoboundaries.org) |

Processing is done in Google Earth Engine and Python. File-level details and how to obtain inputs that are not redistributed are in [data/README.md](data/README.md).

### Data references

Hummels, D. L. and Schaur, G. (2013). Time as a trade barrier. *American Economic Review* 103(7), 2935–2959.

Román, M. O. et al. (2018). NASA's Black Marble nighttime lights product suite. *Remote Sensing of Environment* 210, 113–143. https://doi.org/10.1016/j.rse.2018.03.017

Runfola, D. et al. (2020). geoBoundaries. A global database of political administrative boundaries. *PLoS ONE* 15(4), e0231866.

Sirko, W. et al. (2023). High-resolution building and road detection from Sentinel-2. arXiv:2310.11622.

## Repository structure

```
├── code/
│   ├── earth_engine/export_rings_daily_buildings.js   satellite exports (rings, daily terminals, 500 m building grid)
│   └── python/
│       ├── ward_route_analysis.py    ward assignment, census and building comparisons, permutation test
│       ├── sdid_placebo.py           synthetic DiD with placebo-in-space inference
│       ├── io_cost_push.py           Leontief cost-push price model
│       └── figures.py                all figures, one function per figure
├── data/
│   ├── derived/                      ward polygons, route groups, study sites, Nepal boundary
│   └── README.md                     sources and how to obtain restricted or large inputs
├── docs/research_design.md           design, identification and threats
└── figures/                          figures shown above
```

## Reproducing the figures

```bash
pip install -r requirements.txt
python3 code/python/figures.py        # needs the inputs listed in data/README.md under data/external/
```

## Status

Analysis is ongoing. Planned extensions are gate-level freight records as a first stage, a demolition-adjusted census comparison for the 2025 to 2026 road widening, and re-centred terminal rings for Biratnagar and Nepalgunj.

## Citation

Please cite as Bhusal, L. B. (2026). *Where do the gains from a border post go? Freight rerouting, local economic activity and national incidence at Nepal's Birgunj gateway*. Work in progress. See [CITATION.cff](CITATION.cff).

## License

Code is released under the MIT License. Figures and text are © the author and may be shown with attribution. Derived OpenStreetMap files are available under the ODbL.

## Contact

Lila Ballav Bhusal · bhusal-ballav-kd@ynu.jp
