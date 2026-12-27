# What is a flexible electrolyzer worth on the German electricity market of 2025?

**Rajat Kumar**, M.Sc. student in Power Engineering, BTU Cottbus-Senftenberg

[Read the paper (PDF)](paper/paper.pdf) · [Open the notebook](notebook.ipynb)

The question comes from the public thesis topics of the Chair of Energy Economics at BTU Cottbus-Senftenberg: *Modellierung von Energiemärkten* ([list of topics](https://www.b-tu.de/energiewirtschaft/lehre/abschlussarbeiten)). This is an independent working paper. It is not peer reviewed, and it is not a publication of the university or the chair.

## Results

- Constant supply costs 6.24 EUR/kg without and 5.84 EUR/kg with the best tank and electrolyzer size
- The flexible plant pays 71.8 instead of 89.3 EUR/MWh
- If hydrogen can be sold any time, 5750 full-load hours are best (5.60 EUR/kg)

![Main result](figures/fig1_offtake.png)

## The same model in three programs

| Program | File | Job |
|---|---|---|
| Python (NumPy, SciPy with HiGHS, pandas) | [python/model.py](python/model.py) | main model, all figures |
| MATLAB R2026b | [matlab/model.m](matlab/model.m) | independent calculation, own figure |
| GAMS 55 | [gams/model.gms](gams/model.gms) | optimization |
| Jupyter | [notebook.ipynb](notebook.ipynb) | short guided tour |

The tests compare the results of all three programs.

## Run it

```bash
pip install -r requirements.txt
python python/run_all.py
python -m pytest tests
```

In MATLAB run `matlab/model.m`. In GAMS open the folder `gams` and run `model.gms`; the free demo licence is enough.

## Work from BTU Cottbus-Senftenberg that this study builds on or relates to

- W. Antweiler and F. Muesgens, "The new merit order: The viability of energy-only electricity markets with only intermittent renewable energy sources and grid-scale storage," *Energy Economics*, vol. 145, Art. no. 108439, 2025, doi: 10.1016/j.eneco.2025.108439. https://doi.org/10.1016/j.eneco.2025.108439
- M. Bernecker, S. Sgarciu, X. Kan, M. Anvari, I. Riepin, and F. Müsgens, "Adaptive robust optimization for European electricity system planning considering regional Dunkelflaute events," *Applied Energy*, vol. 412, Art. no. 127671, 2026, doi: 10.1016/j.apenergy.2026.127671. https://doi.org/10.1016/j.apenergy.2026.127671
- K. Danila, P. Kunz, and L. Röntzsch, "Dynamic Operation of Low‐Temperature Electrolyzer Systems in Modular Large‐Scale Chemical Plants," *Chemie Ingenieur Technik*, vol. 97, pp. 525–535, 2025, doi: 10.1002/cite.202400140. https://doi.org/10.1002/cite.202400140

## Other sources

- BTU Cottbus-Senftenberg, Chair of Energy Economics (2026). Topics for theses, page dated 12.10.2026. https://www.b-tu.de/energiewirtschaft/lehre/abschlussarbeiten
- G. Glenk and S. Reichelstein, "Economics of converting renewable power to hydrogen," *Nature Energy*, vol. 4, pp. 216–222, 2019, doi: 10.1038/s41560-019-0326-1. https://doi.org/10.1038/s41560-019-0326-1
- O. Ruhnau and J. Schiele, "Flexible green hydrogen: The effect of relaxing simultaneity requirements on project design, economics, and power sector emissions," *Energy Policy*, vol. 182, Art. no. 113763, 2023, doi: 10.1016/j.enpol.2023.113763. https://doi.org/10.1016/j.enpol.2023.113763
- E. Zeyen, I. Riepin, and T. Brown, "Temporal regulation of renewable supply for electrolytic hydrogen," *Environmental Research Letters*, vol. 19, Art. no. 024034, 2024, doi: 10.1088/1748-9326/ad2239. https://doi.org/10.1088/1748-9326/ad2239
- L. Cammann, A. Perera, V. Alstad, and J. Jäschke, "An Advanced Regulatory Control Structure for the Flexible Operation of Alkaline Water Electrolyzers in the Day-Ahead Electricity Market," *Industrial & Engineering Chemistry Research*, vol. 65, pp. 7635–7649, 2026, doi: 10.1021/acs.iecr.5c04232. https://doi.org/10.1021/acs.iecr.5c04232
- M.-K. Senk, H. Jorschick, M. Schmid, M. Apitzsch-Delavault, and M. Schmidt, "Projected levelized cost of hydrogen for on-site supply technologies in Germany," *International Journal of Hydrogen Energy*, vol. 256, Art. no. 156089, 2026, doi: 10.1016/j.ijhydene.2026.156089. https://doi.org/10.1016/j.ijhydene.2026.156089
- Bundesnetzagentur, SMARD.de. Electricity market data 2025, licence CC BY 4.0. Downloaded 27.12.2026. https://www.smard.de
- PyPSA technology-data. Compilation of techno-economic assumptions, file costs_2030.csv; original sources (mainly the Danish Energy Agency) are named per value. Accessed 27.12.2026. https://github.com/PyPSA/technology-data

## Limits

See the section *Limitations* in the paper. Assumed inputs are marked as assumed in its tables.

## Licence

Code, text and figures: [MIT](LICENSE). Data in `data/`: Bundesnetzagentur, SMARD.de, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
