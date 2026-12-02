# Border modernization and local economic activity in landlocked Nepal

**Lila Ballav Bhusal** · Yokohama National University · [ORCID](https://orcid.org/0000-0002-8934-8841)

*Research in progress. The six figures present preliminary evidence and one input-output scenario.*

When a landlocked economy opens a new freight terminal, do establishments and work concentrate along the new approach? Nepal and India inaugurated the Birgunj road terminal on 7 April 2018, next to an established rail dry port on Nepal’s southern plains. Around that time, the Birgunj crossing accounted for about half of Nepal’s overland goods trade. That share refers to the whole gateway. [World Bank, project appraisal, para. 12 and note 14](https://documents1.worldbank.org/curated/en/814981592100022780/pdf/Nepal-Strategic-Road-Connectivity-and-Trade-Improvement-Project.pdf#page=20)

I compare business establishments and persons engaged across Birgunj’s 32 wards, use satellite observations to date changes in terminal lighting, and model how an assumed reduction in border costs would reach industries elsewhere in Nepal. These measures distinguish what happens inside the freight facility, along its approaches and across the production network. [Research design](docs/research_design.md) · [Data sources and coverage](data/README.md)

## Study geography

**Figure 0. Nepal’s freight gateways and comparison sites**

![Map of three road terminals, other crossings, inland towns and the Birgunj industrial corridor](figures/fig0_study_sites_nepal.png)

Birgunj is the main case. Biratnagar and Nepalgunj provide additional terminal comparisons. The other gateways, minor crossings and inland towns provide candidate comparisons for the satellite analysis.

**Figure 1. The two freight approaches in Birgunj**

![Map of Birgunj wards grouped by the new freight approach, old approach, both or neither](figures/fig1_ward_route_groups.png)

The map distinguishes the new road terminal, the Sirsiya rail dry port and the old road customs gate. Five wards lie on the new approach, ten on the old approach, one on both and sixteen on neither under the primary classification.

## Preliminary evidence

**Figure 2. When did the new terminal light up?**

![Daily satellite radiance near Birgunj’s new and old road gates around inauguration](figures/fig2_daily_switch_on_birgunj.png)

Daily Black Marble observations show the new terminal area brightening in late March 2018, before the April inauguration. No comparable jump is visible at the old gate. The date measures illumination. Freight records are needed to date the transfer of shipments.

**Figure 3. Where did establishments and work grow?**

![Two scatterplots of ward-level changes in establishments and persons engaged against distance from the old gate](figures/fig3_ward_growth_by_distance.png)

Each point represents one ward. Establishment growth tends to be higher farther from the old gate. Wards on the new and old approaches overlap in the plot, particularly at similar distances from the gate. The census compares stocks at two dates and cannot track individual business moves. Its first reference day fell one week after inauguration, and the second-round district figures are preliminary.

**Figure 4. A second terminal at Biratnagar**

![Monthly log radiance at the Biratnagar road terminal and the dry-port reference point relative to comparison gateways](figures/fig4_biratnagar_break_timing.png)

The terminal area brightened around the January 2020 inauguration. The figure also marks earlier partial use and the city’s designation as permanent provincial capital. These dates help interpret the series. The comparison cannot isolate a capital-designation effect.

**Figure 5. How could a border-time saving reach domestic producers?**

![Sectoral producer-price reductions and their direct imported-input component under an assumed border-time saving](figures/fig5_io_sector_price_falls.png)

The price model applies an assumed saving to a share of non-petroleum imports. Industries buying those inputs directly face lower costs in the scenario. Domestic suppliers pass part of the saving to downstream purchasers. The figure reports simulated price changes using Nepal’s 2017 input-output table.

## Run a public example

From the repository root, the following commands rebuild the two maps from the included geographical data and run a two-sector example of the price model.

```bash
python3 -m pip install -r requirements.txt
python3 code/python/figures.py 0 1
python3 code/python/io_cost_push.py
```

The four other figures can be viewed above. Their figure-specific inputs and sources are listed in the [data guide](data/README.md). The project also includes the [Earth Engine exports](code/earth_engine/export_rings_daily_buildings.js), [ward analysis](code/python/ward_route_analysis.py) and [synthetic difference-in-differences estimator](code/python/sdid_placebo.py).

[Citation](CITATION.cff) · [Code and data licensing](LICENSE) · [Contact the author](mailto:bhusal-ballav-kd@ynu.jp)
