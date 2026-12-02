# Data

## Included

| File | Description |
|---|---|
| `derived/birgunj_ward_polygons_osm_simplified.geojson` | Birgunj Metropolitan City wards 1 to 32 from OpenStreetMap relations, simplified with Douglas–Peucker (0.0004°) |
| `derived/birgunj_ward_route_classification.csv` | Route group per ward (primary rule and 250 m buffer rule), area, centroid and distances to the road ICP and old customs gate |

| `derived/study_sites.csv` | Study sites with role (treated ICP, other gateway, minor crossing, inland town, corridor) and coordinates |
| `derived/nepal_boundary_geoboundaries_simplified.geojson` | Nepal national boundary from geoBoundaries ADM0 (Runfola et al. 2020), simplified with Douglas–Peucker (0.005°), CC BY 4.0 |

The ward files derive from OpenStreetMap data (© OpenStreetMap contributors) and are available under the Open Database License (ODbL). The boundary file is redistributed under CC BY 4.0 with attribution to geoBoundaries.

## Not included

Place these files in `data/external/` to rebuild the figures.

| File | Source | How to obtain |
|---|---|---|
| `blackmarble_daily_verified_terminals_flags.csv` | NASA Black Marble VNP46A2 | Run `code/earth_engine/export_rings_daily_buildings.js` in Google Earth Engine |
| `open_buildings_grid500m_corridors_2016_2023.csv` | Google Open Buildings 2.5D Temporal | Same script |
| `birgunj_ward_comparison_2075_2082.csv` | National Statistics Office, National Economic Census, Parsa district ward tables (Table 5) | Published district tables; ward rows transcribed by the author |
| `io_price_by_sector_central.csv`, `io_price_by_sector_v3_central.csv` | Asian Development Bank, Nepal input-output tables; Hummels and Schaur (2013), openICPSR 112686 | Output of the author's price model, whose method is in `code/python/io_cost_push.py` |

Customs transaction records and administrative freight data used elsewhere in the project are not shared.

## Conventions

Census rounds carry Bikram Sambat labels. Round 2075 was enumerated from 14 April to 14 June 2018. Round 2082 was enumerated from April to June 2026, and its district tables are preliminary. Radiance is in nW cm⁻² sr⁻¹. Distance rings are clipped to Nepal's boundary.
