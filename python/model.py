"""Electrolyzer on the German day-ahead market 2025: LP for operation and sizing (HiGHS through SciPy)."""
from pathlib import Path
import numpy as np, pandas as pd, scipy.sparse as sp
from scipy.optimize import linprog

HERE = Path(__file__).resolve().parent.parent
crf = lambda r, n: r/(1 - (1 + r)**-n)
# Costs 2030: PyPSA technology-data (Danish Energy Agency and others); 7 % interest is an assumption
A = dict(capex=1886.0, fom=0.04, life=25, tank=450.0, tank_fom=0.02, tank_life=20, rate=0.07,
         sec1=48.05, sec2=60.6, adder=0.0)
# sec1/sec2: kWh/kg in the lower and the upper half of the load range. Full load 53.6 kWh/kg = 62.17 % (LHV);
# half load is 10.3 % better, the ratio found in the alkaline plant study of this series.
def load(): return pd.read_csv(HERE/'data/smard_2025_hourly.csv', parse_dates=['time_utc'], index_col=0)
def fixed(a): return 1000*a['capex']*(crf(a['rate'], a['life']) + a['fom'])            # EUR per MW and year
def fixed_tank(a): return a['tank']*(crf(a['rate'], a['tank_life']) + a['tank_fom'])    # EUR per kg and year

def constant_supply(price, demand=100.0, a=A, cap=None, scale=1.0, tank=None):
    """Constant hydrogen demand (kg/h). Chooses electrolyzer (MW) and tank (kg) unless given. scale: year/hours."""
    n = len(price); k1, k2 = 1000/a['sec1'], 1000/a['sec2']
    # x = p1(n) MW, p2(n) MW, s(n) kg, cap, tank
    c = np.r_[(price + a['adder'])*scale, (price + a['adder'])*scale, np.zeros(n), fixed(a), fixed_tank(a)]
    I = sp.identity(n, format='csr'); shift = sp.csr_matrix((np.ones(n), (np.arange(n), (np.arange(n) - 1) % n)), (n, n))
    Aeq = sp.hstack([-k1*I, -k2*I, I - shift, sp.csr_matrix((n, 2))], format='csr')
    one = np.ones((n, 1)); Z = sp.csr_matrix((n, n))
    Aub = sp.vstack([sp.hstack([I, Z, Z, sp.csr_matrix(-.5*one), sp.csr_matrix((n, 1))]),
                     sp.hstack([Z, I, Z, sp.csr_matrix(-.5*one), sp.csr_matrix((n, 1))]),
                     sp.hstack([Z, Z, I, sp.csr_matrix((n, 1)), sp.csr_matrix(-one)])], format='csr')
    b = [(0, None)]*(3*n) + [(0, None) if cap is None else (cap, cap), (0, None) if tank is None else (tank, tank)]
    r = linprog(c, Aub, np.zeros(3*n), Aeq, -demand*np.ones(n), b, method='highs')
    assert r.status == 0, r.message
    p = r.x[:n] + r.x[n:2*n]; h = demand*n*scale
    return dict(cost=r.fun, lcoh=r.fun/h, cap=r.x[-2], tank=r.x[-1], p=p, s=r.x[2*n:3*n], energy=float((price*p).sum()*scale)/h,
                flh=p.sum()*scale/r.x[-2], paid=float((price*p).sum()/p.sum()), sec=p.sum()*scale*1000/h)

def annual_offtake(price, flh_equiv, a=A):
    """1 MW, hydrogen can be sold in any hour, yearly amount fixed (kg of flh_equiv full-load hours). Greedy = optimal."""
    n = len(price); k1, k2 = 1000/a['sec1'], 1000/a['sec2']
    full = .5*(k1 + k2); target = flh_equiv*full
    cost_kg = np.r_[(price + a['adder'])/k1, (price + a['adder'])/k2]; kg = np.r_[np.full(n, .5*k1), np.full(n, .5*k2)]
    o = np.argsort(cost_kg, kind='stable'); cum = np.cumsum(kg[o]); use = np.clip(target - (cum - kg[o]), 0, kg[o])
    e = float((use*cost_kg[o]).sum())
    return dict(kg=target, energy=e/target, lcoh=(e + fixed(a))/target)
