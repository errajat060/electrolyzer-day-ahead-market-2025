"""Extra study: electrolyzer price. HiGHS (Python), GAMS and the MATLAB interior point code."""
import sys; from pathlib import Path; H = Path(__file__).resolve().parent.parent; sys.path.insert(0, str(H/'python'))
import numpy as np, pandas as pd; from model import *
pr = load().price_eur_mwh.values
def test_capex():
    g, m = pd.read_csv(H/'results/gams_capex.csv'), pd.read_csv(H/'results/matlab_capex.csv'); assert np.allclose(g.lcoh, m.lcoh, atol=1e-4)
    for r in g.itertuples(): assert np.isclose(constant_supply(pr[np.r_[336:504, 4200:4368]], scale=8760/336, a=dict(A, capex=float(r.capex)))['lcoh'], r.lcoh, atol=1e-4)
def test_full_year(): assert np.isclose(constant_supply(pr)['lcoh'], pd.read_csv(H/'results/matlab_full_year.csv').lcoh[0], atol=1e-4)
