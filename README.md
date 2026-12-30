# What is a flexible electrolyzer worth on the German electricity market of 2025?

**Rajat Kumar**, M.Sc. student in Power Engineering, BTU Cottbus-Senftenberg

**Portfolio and contact:** [Energy modelling projects](https://github.com/errajat060/energy-modelling-projects) · [LinkedIn](https://www.linkedin.com/in/rajat-k-914028201/) · [ResearchGate](https://www.researchgate.net/profile/Rajat-Kumar-88) · [ORCID](https://orcid.org/0009-0009-8115-8099)

[![Tests](https://github.com/errajat060/electrolyzer-day-ahead-market-2025/actions/workflows/tests.yml/badge.svg)](https://github.com/errajat060/electrolyzer-day-ahead-market-2025/actions/workflows/tests.yml)
[![Licence: MIT](https://img.shields.io/badge/licence-MIT-green)](LICENSE)
[![Animated page](https://img.shields.io/badge/open-animated%20page-d9730d)](https://errajat060.github.io/electrolyzer-day-ahead-market-2025/)
[![Cite this work](https://img.shields.io/badge/cite-CITATION.cff-blue)](CITATION.cff)
[![Paper](https://img.shields.io/badge/paper-PDF-b31b1b)](paper/paper.pdf)
[![ORCID](https://img.shields.io/badge/ORCID-0009--0009--8115--8099-A6CE39?logo=orcid&logoColor=white)](https://orcid.org/0009-0009-8115-8099)
[![Portfolio](https://img.shields.io/badge/portfolio-12%20projects-1f5fa8)](https://github.com/errajat060/energy-modelling-projects)

[![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)](python)
[![NumPy](https://img.shields.io/badge/NumPy-013243?logo=numpy&logoColor=white)](python)
[![SciPy](https://img.shields.io/badge/SciPy-8CAAE6?logo=scipy&logoColor=white)](python)
[![pandas](https://img.shields.io/badge/pandas-150458?logo=pandas&logoColor=white)](python)
[![Matplotlib](https://img.shields.io/badge/Matplotlib-11557c)](python)
[![MATLAB](https://img.shields.io/badge/MATLAB-e16737)](matlab)
[![GAMS](https://img.shields.io/badge/GAMS-1f4e79)](gams)
[![Solver: HiGHS](https://img.shields.io/badge/solver-HiGHS-2e7d32)](python/model.py)
[![Solver: CPLEX](https://img.shields.io/badge/solver-CPLEX-052FAD)](gams)
[![Excel](https://img.shields.io/badge/Excel-217346)](results/calculator.xlsx)
[![PowerPoint](https://img.shields.io/badge/PowerPoint-B7472A)](docs/slides.pptx)
[![Plotly](https://img.shields.io/badge/Plotly-3F4F75?logo=plotly&logoColor=white)](python/web_page.py)
[![VS Code](https://img.shields.io/badge/VS_Code-0078d4)](https://vscode.dev/github/errajat060/electrolyzer-day-ahead-market-2025)
[![Jupyter](https://img.shields.io/badge/Jupyter-F37626?logo=jupyter&logoColor=white)](notebook.ipynb)

**Run it in your browser and move the sliders:**
[![Launch on Binder](https://mybinder.org/badge_logo.svg)](https://mybinder.org/v2/gh/errajat060/electrolyzer-day-ahead-market-2025/main?urlpath=lab/tree/notebook.ipynb)
[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/errajat060/electrolyzer-day-ahead-market-2025/blob/main/notebook.ipynb)

Binder needs no account; the first start can take a few minutes. Colab needs a Google account.

[Read the paper (PDF)](paper/paper.pdf) · [Open the notebook](notebook.ipynb) · [Excel calculator](results/calculator.xlsx) · [Excel dashboard](results/dashboard.xlsx) · [Slides](https://github.com/errajat060/electrolyzer-day-ahead-market-2025/raw/main/docs/slides.pptx) · [Setup guide](SETUP.md) · [Lesson](LESSON.md) · [Slides on all five studies](https://github.com/errajat060/electrolyzer-day-ahead-market-2025/raw/main/docs/overview.pptx)

![Python, MATLAB and GAMS results drawn together](figures/all_tools.gif)

## New to the topic? Start here

Electricity prices change every hour, and in 2025 they were below zero in 573 hours. An electrolyzer with a tank can make hydrogen when power is cheap and rest when it is expensive. This study finds the best size of both for the real prices of 2025.

**[Open the animated page](https://errajat060.github.io/electrolyzer-day-ahead-market-2025/)**: charts, sliders and a 3D view in the browser, no installation.

**Guess first:** How much cheaper does the hydrogen get when the plant may follow the prices?

<details>
<summary>Show the answer</summary>

About 6 %: 5.84 instead of 6.24 EUR/kg. Power gets 20 % cheaper, but the plant has to be a third larger, and that eats up most of the gain.

</details>

Want to understand the calculation? The [lesson](LESSON.md) builds it up step by step.

## Results

- Constant supply costs 6.24 EUR/kg without and 5.84 EUR/kg with the best tank and electrolyzer size
- The flexible plant pays 71.8 instead of 89.3 EUR/MWh
- If hydrogen can be sold any time, 5750 full-load hours are best (5.60 EUR/kg)

![Main result](figures/fig1_offtake.png)

![Animation of one week of operation](figures/animation.gif)

## One question, several programs

| Program | File | Job |
|---|---|---|
| Python (NumPy, SciPy, pandas) | [python/model.py](python/model.py) | main model |
| Python (Matplotlib) | [python/run_all.py](python/run_all.py), [python/animate.py](python/animate.py) | figures and animation |
| Python (pandas, Matplotlib) | [python/all_tools.py](python/all_tools.py) | one animated graphic from the results of Python, MATLAB and GAMS |
| Python (Plotly) and JavaScript | [python/web_page.py](python/web_page.py), [open the page](https://errajat060.github.io/electrolyzer-day-ahead-market-2025/) | interactive page: prices in 3D and a calculator for all 8760 hours |
| MATLAB R2026b | [matlab/model.m](matlab/model.m) | independent calculation |
| MATLAB R2026b | [matlab/explore.m](matlab/explore.m) | the whole model in MATLAB, solved with my own LP solver [lp_ipm.m](matlab/lp_ipm.m), full year in a few seconds |
| GAMS 55 | [gams/model.gms](gams/model.gms) | optimization |
| GAMS 55 | [gams/explore.gms](gams/explore.gms) | six electrolyzer prices as linear programs |
| Excel | [results/calculator.xlsx](results/calculator.xlsx) | change an input, see the result, no code needed |
| Excel | [results/dashboard.xlsx](results/dashboard.xlsx) | price dashboard: AVERAGEIFS and COUNTIFS on 8760 rows, four charts |
| Excel | [results/all_results.xlsx](results/all_results.xlsx) | all result tables in one file |
| PowerPoint | [docs/slides.pptx](docs/slides.pptx) | seven slides with editable charts and speaker notes |
| VS Code | [.vscode/tasks.json](.vscode/tasks.json) | **Terminal > Run Task** starts Python, GAMS, MATLAB or the comparison |
| Jupyter | [notebook.ipynb](notebook.ipynb) | short guided tour |
| Input files | [data/README.md](data/README.md) | every input value with its source |
| Run logs | [logs](logs) | what Python, GAMS and MATLAB printed in the last run |
| Lesson | [LESSON.md](LESSON.md) | the idea explained step by step, with code and an exercise |
| LaTeX | [paper/paper.tex](paper/paper.tex) | paper |

### Same question, same answer

| Result | Python | MATLAB | GAMS | Excel |
|---|---|---|---|---|
| Full year, 8760 hours, EUR/kg | 5.84 | 5.84 |  | 5.84 |
| Two weeks, EUR/kg | 7.0822 | 7.0822 | 7.0822 |  |
| Two weeks, best electrolyzer, MW | 7.861 | 7.861 | 7.861 |  |

An empty field means that the program was not used for this number. The [tests](tests) compare the programs after every change, GitHub runs them on Linux and Windows, and I ran them on a Mac.

## Knowledge used in this project

**Engineering and economics:** electricity markets, linear programming, numerical methods, time series analysis, investment appraisal, flexible operation.

**Software:** Python, NumPy, SciPy, pandas, Matplotlib, Plotly, Jupyter, MATLAB, GAMS, Excel, PowerPoint, VS Code, LaTeX, Git and GitHub Actions.

## Data

The CSV and JSON files in `results/` were produced by the programs in this repository and may be reused under the MIT licence. Input values taken from other people are cited where they are used; my own assumptions are marked as assumed in the tables of the paper.

## Run it

```bash
pip install -r requirements.txt
python python/run_all.py
python python/animate.py
python python/all_tools.py
python python/web_page.py
python -m pytest tests
```

In MATLAB run `matlab/model.m` and `matlab/explore.m`; no toolbox is needed. In GAMS open the folder `gams` and run the two `.gms` files; the free demo licence is enough. New to these programs? The [setup guide](SETUP.md) explains every step.

## Where the question comes from

It is based on the public thesis topics of the Chair of Energy Economics at BTU Cottbus-Senftenberg: *Modellierung von Energiemärkten* ([list of topics](https://www.b-tu.de/energiewirtschaft/lehre/abschlussarbeiten)). This is an independent working paper. It is not peer reviewed, and it is not a publication of the university or the chair.

## Thanks to the authors this work relies on

### BTU Cottbus-Senftenberg

- W. Antweiler and F. Muesgens, "The new merit order: The viability of energy-only electricity markets with only intermittent renewable energy sources and grid-scale storage," *Energy Economics*, vol. 145, Art. no. 108439, 2025, doi: 10.1016/j.eneco.2025.108439. https://doi.org/10.1016/j.eneco.2025.108439
- M. Bernecker, S. Sgarciu, X. Kan, M. Anvari, I. Riepin, and F. Müsgens, "Adaptive robust optimization for European electricity system planning considering regional Dunkelflaute events," *Applied Energy*, vol. 412, Art. no. 127671, 2026, doi: 10.1016/j.apenergy.2026.127671. https://doi.org/10.1016/j.apenergy.2026.127671
- K. Danila, P. Kunz, and L. Röntzsch, "Dynamic Operation of Low‐Temperature Electrolyzer Systems in Modular Large‐Scale Chemical Plants," *Chemie Ingenieur Technik*, vol. 97, pp. 525–535, 2025, doi: 10.1002/cite.202400140. https://doi.org/10.1002/cite.202400140

### Other sources

- BTU Cottbus-Senftenberg, Chair of Energy Economics (2026). Topics for theses, page dated 12.10.2026. https://www.b-tu.de/energiewirtschaft/lehre/abschlussarbeiten
- G. Glenk and S. Reichelstein, "Economics of converting renewable power to hydrogen," *Nature Energy*, vol. 4, pp. 216–222, 2019, doi: 10.1038/s41560-019-0326-1. https://doi.org/10.1038/s41560-019-0326-1
- O. Ruhnau and J. Schiele, "Flexible green hydrogen: The effect of relaxing simultaneity requirements on project design, economics, and power sector emissions," *Energy Policy*, vol. 182, Art. no. 113763, 2023, doi: 10.1016/j.enpol.2023.113763. https://doi.org/10.1016/j.enpol.2023.113763
- E. Zeyen, I. Riepin, and T. Brown, "Temporal regulation of renewable supply for electrolytic hydrogen," *Environmental Research Letters*, vol. 19, Art. no. 024034, 2024, doi: 10.1088/1748-9326/ad2239. https://doi.org/10.1088/1748-9326/ad2239
- L. Cammann, A. Perera, V. Alstad, and J. Jäschke, "An Advanced Regulatory Control Structure for the Flexible Operation of Alkaline Water Electrolyzers in the Day-Ahead Electricity Market," *Industrial & Engineering Chemistry Research*, vol. 65, pp. 7635–7649, 2026, doi: 10.1021/acs.iecr.5c04232. https://doi.org/10.1021/acs.iecr.5c04232
- M.-K. Senk, H. Jorschick, M. Schmid, M. Apitzsch-Delavault, and M. Schmidt, "Projected levelized cost of hydrogen for on-site supply technologies in Germany," *International Journal of Hydrogen Energy*, vol. 256, Art. no. 156089, 2026, doi: 10.1016/j.ijhydene.2026.156089. https://doi.org/10.1016/j.ijhydene.2026.156089
- Bundesnetzagentur, SMARD.de. Electricity market data 2025, licence CC BY 4.0. Downloaded 27.12.2026. https://www.smard.de
- PyPSA technology-data. Compilation of techno-economic assumptions, file costs_2030.csv; original sources (mainly the Danish Energy Agency) are named per value. Accessed 27.12.2026. https://github.com/PyPSA/technology-data
- S. Mehrotra, "On the Implementation of a Primal-Dual Interior Point Method," *SIAM Journal on Optimization*, vol. 2, pp. 575–601, 1992, doi: 10.1137/0802028. https://doi.org/10.1137/0802028

## Limits

See the section *Limitations* in the paper.

## The other studies in this series

- [Mass and energy balance of a small alkaline electrolysis plant](https://github.com/errajat060/alkaline-electrolysis-plant-balance)
- [How much pressure should an AEM electrolysis stack deliver?](https://github.com/errajat060/high-pressure-aem-stack-design)
- [Which metal hydride pair compresses hydrogen best with low-grade heat?](https://github.com/errajat060/metal-hydride-compressor-screening)
- [Pipeline or on-site electrolysis? Hydrogen for a 100 MW consumer in south-west Germany](https://github.com/errajat060/hydrogen-pipeline-vs-onsite-germany)

## Licence

Code, text and figures: [MIT](LICENSE). Data in `data/`: Bundesnetzagentur, SMARD.de, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
