# Input data and where it comes from

## Files

| File | Content | Source and licence |
|---|---|---|
| [smard_2025_hourly.csv](smard_2025_hourly.csv) | 8760 hours of 2025 in UTC: day-ahead price (DE-LU, EUR/MWh), onshore wind, solar and load in Germany (MWh) | Bundesnetzagentur, [SMARD.de](https://www.smard.de), CC BY 4.0, downloaded 27.12.2026 |
| [get_smard.py](get_smard.py) | downloads the file above again | own code, MIT |
| [../gams/prices_two_weeks.csv](../gams/prices_two_weeks.csv) | 336 prices from 15 to 21 January and 25 June to 1 July 2025, cut from the file above for the GAMS demo licence | Bundesnetzagentur, SMARD.de, CC BY 4.0 |

## Values in the model

They stand at the top of [python/model.py](../python/model.py). Costs are for 2030 and come from the file `costs_2030.csv` of [PyPSA technology-data](https://github.com/PyPSA/technology-data), accessed 27.12.2026. The last column names the source given there.

| Value | Number | Entry in technology-data | Source named there |
|---|---|---|---|
| Electrolyzer price | 1886 EUR/kW | electrolysis, investment | private communications; [IEA, The Role of E-fuels in Decarbonising Transport](https://iea.blob.core.windows.net/assets/9e0c82d4-06d2-496b-9542-f184ba803645/TheRoleofE-fuelsinDecarbonisingTransport.pdf) |
| Yearly fixed cost | 4 % of the price | electrolysis, FOM | Danish Energy Agency |
| Lifetime | 25 years | electrolysis, lifetime | Danish Energy Agency |
| Efficiency at full load | 62.17 % (LHV), 53.6 kWh/kg | electrolysis, efficiency | Danish Energy Agency |
| Tank price | 450 EUR/kg | hydrogen storage tank type 1 | based on [Stöckl et al. (2021)](https://doi.org/10.48550/arXiv.2005.03464), table SI.9 |
| Tank fixed cost and lifetime | 2 % a year, 20 years | hydrogen storage tank type 1 | based on Stöckl et al. (2021), table SI.9 |
| Better efficiency at half load | 10.3 % | none | own result of the [alkaline plant study](https://github.com/errajat060/alkaline-electrolysis-plant-balance) |
| Interest rate | 7 % | none | own assumption |
| Customer | 100 kg of hydrogen per hour | none | own assumption |

All references of the study are in the [README](../README.md#thanks-to-the-authors-this-work-relies-on) and in the [paper](../paper/paper.pdf).
