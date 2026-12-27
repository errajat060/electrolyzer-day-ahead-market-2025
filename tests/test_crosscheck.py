import sys; from pathlib import Path; H = Path(__file__).resolve().parent.parent; sys.path.insert(0, str(H/'python'))
import numpy as np, pandas as pd; from model import *
pr = load().price_eur_mwh.values
def test_matlab():
    for r in pd.read_csv(H/'results/matlab_offtake.csv').itertuples(): assert np.isclose(annual_offtake(pr, r.H)['lcoh'], r.lcoh, rtol=1e-8)
def test_gams():
    g = pd.read_csv(H/'results/gams_two_weeks.csv').iloc[0]; r = constant_supply(pr[np.r_[336:504, 4200:4368]], scale=8760/336)
    assert np.isclose(r['lcoh'], g.lcoh, atol=1e-5) and np.isclose(r['cap'], g.cap_MW, atol=1e-3)
def test_data(): assert len(pr) == 8760 and not np.isnan(pr).any()
