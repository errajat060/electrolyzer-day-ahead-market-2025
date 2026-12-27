"""Creates every number and figure of the paper (about two minutes)."""
import json
from model import *; from style import *
d = load(); pr = d.price_eur_mwh.values; H = np.arange(1000, 8751, 250)
s = lambda r: {k: float(v) for k, v in r.items() if k not in ('p', 's')}
sel = np.r_[24*14:24*21, 24*175:24*182]
out = dict(mean=float(pr.mean()), neg=int((pr < 0).sum()), pmin=float(pr.min()), pmax=float(pr.max()), two_weeks=s(constant_supply(pr[sel], scale=8760/336)))
off = {int(h): annual_offtake(pr, h) for h in H}; out['offtake'] = off; hb = min(off, key=lambda h: off[h]['lcoh']); out['best_flh'] = hb
opt = constant_supply(pr); out['optimum'] = s(opt); out['no_tank'] = s(constant_supply(pr, tank=0.0))
out['cheap_capex'] = s(constant_supply(pr, a=dict(A, capex=1100.0))); out['adder20'] = s(constant_supply(pr, a=dict(A, adder=20.0)))
res = ((d.wind_onshore_mwh + d.solar_mwh)/d.load_mwh).values; out['res_mean'] = float(res.mean()); out['res_used'] = float((res*opt['p']).sum()/opt['p'].sum())
json.dump(out, open(HERE/'results/results.json', 'w'), indent=1); print(json.dumps({k: v for k, v in out.items() if k != 'offtake'}), off[hb], off[8750])
pd.DataFrame(off).T.to_csv(HERE/'results/python_offtake.csv', index_label='flh')
fig, ax = plt.subplots(); ax.plot(H, [off[h]['lcoh'] for h in off], color=BLUE, label='Total cost'); ax.plot(H, [off[h]['energy'] for h in off], color=ORANGE, label='Electricity only'); ax.plot(hb, off[hb]['lcoh'], 'o', color=BLUE)
ax.set(xlabel='Equivalent full-load hours per year', ylabel='EUR per kg H$_2$', ylim=(0, 14)); ax.legend(); fig.tight_layout(); fig.savefig(HERE/'figures/fig1_offtake.png')
k = slice(24*172, 24*179); fig, (a, b) = plt.subplots(2, 1, sharex=True, figsize=(3.5, 2.9)); t = np.arange(168)/24
a.plot(t, pr[k], color=ORANGE, lw=1.5); a.set(ylabel='Price, EUR/MWh'); b.step(t, opt['p'][k], color=BLUE, lw=1.5, where='post'); b.set(ylabel='Power, MW', xlabel='Days from 22 June 2025'); fig.tight_layout(); fig.savefig(HERE/'figures/fig2_week.png')
