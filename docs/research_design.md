# Research design

## Motivation

Each day of delay before shipment reduces trade by more than 1% (Djankov, Freund and Pham 2010), and a day in transit is worth 0.6 to 2.1% of a good's value (Hummels and Schaur 2013). For landlocked countries the unpredictability of transit drives much of this cost (Marteau, Arvis and Raballand 2007). Border posts are a common response, and they are often justified by the development they are expected to bring to the gateway town.

Evaluations of a single facility usually measure outcomes in a radius around the gate. That radius contains the facility, which is a large lit and built object, along with the surrounding town and its own public works. The gain from lower border time also reaches every importer and every user of imported inputs, wherever they are located. Transport research finds that infrastructure often reorganises activity across places rather than adding to it (Redding and Turner 2015). This project measures each of these parts separately for one gateway.

## Estimands

1. **Timing.** The date the terminal began operating, from daily radiance, compared with the administrative opening.
2. **Reallocation within the gateway.** The change in the new-route share of Birgunj's establishments and persons engaged between census rounds, compared with the old route and other wards.
3. **Net local change.** Surrounding activity relative to untreated crossings and inland towns.
4. **National incidence.** Price and cost changes by industry and final use for stated scenarios of uptake, days saved and value of time.

## Identification

**Ward groups from road geometry.** Routes are traced from OpenStreetMap roads between each gate and the NH41 junction at Parwanipur. A ward is on a route when at least 5 points of the sampled route line fall inside it. A 250 m buffer rule is the sensitivity check. Census totals for some wards had been viewed before the grouping was fixed, so results are also reported under rules that use distance alone. Dated route lines and the sampling code are being documented for release.

**Baseline before freight moved.** The 2018 census round (reference date 14 April 2018) was enumerated within days of the inauguration, before most freight moved to the new terminal.

**Inference with few units.** The ward comparison uses exact permutation over all sets of wards of the same size and leave-one-ward-out checks. The light comparison uses synthetic difference-in-differences, a demeaned synthetic control (Ferman and Pinto 2021) and placebo-in-space confidence sets.

**Measurement.** Light enters as a measurement object for timing and facility lighting. Economic outcomes come from the census and from building counts.

## Threats

| Threat | Response |
|---|---|
| Facility lighting inside the catchment | Terminal core and surrounding rings estimated separately, terminal coordinates verified |
| Municipal LED streetlight programme, 2021 to 2022 | Dated from local records, windows reported separately |
| Main Road widening and demolitions, July 2025 and April to September 2026, overlapping census fieldwork | Demolition-adjusted census comparison planned |
| Staged freight adoption | Windows before and after majority adoption |
| Provincial capital designation at Biratnagar, 2019 | Terminal and town centre dated separately |
| Preliminary second-round census figures (enumerated 2026) | Reported as preliminary, to be updated with final tables |
| Calibrated incidence | Scenario grid over uptake, days saved and value of time, with a zero-saving case |

## References

Arkhangelsky, D., Athey, S., Hirshberg, D. A., Imbens, G. W. and Wager, S. (2021). Synthetic difference-in-differences. *American Economic Review* 111(12), 4088 to 4118.

Djankov, S., Freund, C. and Pham, C. S. (2010). Trading on time. *Review of Economics and Statistics* 92(1), 166 to 173.

Ferman, B. and Pinto, C. (2021). Synthetic controls with imperfect pretreatment fit. *Quantitative Economics* 12(4), 1197 to 1221.

Firpo, S. and Possebom, V. (2018). Synthetic control method. Inference, sensitivity analysis and confidence sets. *Journal of Causal Inference* 6(2).

Hummels, D. L. and Schaur, G. (2013). Time as a trade barrier. *American Economic Review* 103(7), 2935 to 2959.

Marteau, J.-F., Arvis, J.-F. and Raballand, G. (2007). *The cost of being landlocked. Logistics costs and supply chain reliability*. World Bank.

Redding, S. J. and Turner, M. A. (2015). Transportation costs and the spatial organization of economic activity. In *Handbook of Regional and Urban Economics*, Vol. 5, 1339 to 1398.
