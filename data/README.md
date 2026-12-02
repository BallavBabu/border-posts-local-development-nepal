# Map inputs and research data

Both example maps can be rebuilt from the four files in `data/derived/`. After installing the packages in `requirements.txt`, run `python code/python/figures.py` from the repository root.

| Included file | Source and use |
| --- | --- |
| [study_sites.csv](derived/study_sites.csv) | Project locations and site roles for the Nepal map. Coordinates use longitude and latitude in decimal degrees. |
| [nepal_boundary_geoboundaries_simplified.geojson](derived/nepal_boundary_geoboundaries_simplified.geojson) | Nepal national outline simplified from geoBoundaries ADM0. [geoBoundaries](https://www.geoboundaries.org/) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) |
| [birgunj_ward_polygons_osm_simplified.geojson](derived/birgunj_ward_polygons_osm_simplified.geojson) | Simplified Birgunj ward boundaries from OpenStreetMap. © OpenStreetMap contributors. [ODbL attribution](https://www.openstreetmap.org/copyright) |
| [birgunj_ward_route_classification.csv](derived/birgunj_ward_route_classification.csv) | Project classifications of wards by freight approach, based on mapped roads and wards. [Classification and interpretation](../docs/research_design.md) · [OpenStreetMap attribution](https://www.openstreetmap.org/copyright) |

## Inputs for the four additional figures

All six PNGs can be viewed in the [figure gallery](../README.md). The map examples run on a fresh checkout. Rebuilding figures 2 to 5 also requires the corresponding files below in `data/external/`. For example, `python code/python/figures.py 3` selects figure 3.

| Figure | Additional input | What the plot uses |
| --- | --- | --- |
| [2. Birgunj daily lights](../figures/fig2_daily_switch_on_birgunj.png) | `blackmarble_daily_verified_terminals_flags.csv` | Birgunj daily radiance at the new and old road gates, from the project’s [Earth Engine export](../code/earth_engine/export_rings_daily_buildings.js). |
| [3. Birgunj workplace activity](../figures/fig3_ward_growth_by_distance.png) | `birgunj_ward_comparison_2075_2082.csv` | The project extract of district Table 5, with establishments and persons engaged by census round and ward. |
| [4. Biratnagar daily-light comparison](../figures/fig4_biratnagar_break_timing.png) | `blackmarble_daily_verified_terminals_flags.csv` | A different window from the same export, covering the new and earlier Biratnagar locations and Bhairahawa and Kakarbhitta. The plotting code computes monthly means from same-day log radiance differences. |
| [5. Sectoral price scenario](../figures/fig5_io_sector_price_falls.png) | `io_price_by_sector_central.csv` and `io_price_by_sector_v3_central.csv` | The author’s intermediate sector tables for the central simulation and alternative time valuations. The public ADB tables supply the underlying flows. |

## Sources for the wider study

| Measurement | Public source |
| --- | --- |
| Establishments and persons engaged by workplace | [Nepal National Economic Census 2018](https://nsonepal.gov.np/content/7451/7451-national-economic-census-2018/) · [Parsa district report, Table 5](https://scoparsa.nsonepal.gov.np/content/30/national-economic-census-2082-report/) |
| Daily terminal-area radiance and monthly surrounding radiance | [NASA Black Marble VNP46A2](https://developers.google.com/earth-engine/datasets/catalog/NASA_VIIRS_002_VNP46A2) · [VIIRS monthly VCMCFG](https://developers.google.com/earth-engine/datasets/catalog/NOAA_VIIRS_DNB_MONTHLY_V1_VCMCFG) · [VIIRS monthly VCMSLCFG](https://developers.google.com/earth-engine/datasets/catalog/NOAA_VIIRS_DNB_MONTHLY_V1_VCMSLCFG) |
| Annual building stock | [Google Open Buildings Temporal](https://developers.google.com/earth-engine/datasets/catalog/GOOGLE_Research_open-buildings-temporal_v1) |
| Border administration, input-output structure and time costs | [Nepal Customs, Bhansar Smarika 2075](https://nepalindata.com/media/resources/items/17/bBhansar_Smarika_2075_2019-01-31-09-36-06.pdf#page=160) · [ADB input-output tables](https://kidb.adb.org/globalization/current) · [Hummels and Schaur replication data](https://doi.org/10.3886/E112686V1) |
