"""One graphic from all programs: Python lines, MATLAB and GAMS points, and the operation of the plant (about 20 s)."""
import numpy as np, pandas as pd
from model import *; from style import *
from matplotlib.animation import FuncAnimation, PillowWriter
plt.rcParams.update({'font.family': 'sans-serif', 'font.sans-serif': ['Helvetica', 'Arial', 'DejaVu Sans'], 'mathtext.fontset': 'dejavusans', 'font.size': 12, 'legend.fontsize': 11, 'axes.titlesize': 13, 'axes.titleweight': 'bold', 'axes.titlelocation': 'left'})
R = HERE/'results'; read = lambda f: pd.read_csv(R/f)
d = load(); pr = d.price_eur_mwh; two = pr.values[np.r_[24*14:24*21, 24*175:24*182]]
py, ml, gc, mc = read('python_offtake.csv'), read('matlab_offtake.csv'), read('gams_capex.csv'), read('matlab_capex.csv')
cx = np.linspace(gc.capex.min(), gc.capex.max(), 15); lc = [constant_supply(two, scale=8760/336, a=dict(A, capex=c))['lcoh'] for c in cx]
week = constant_supply(two, scale=8760/336); price, share = two[168:], week['p'][168:]/week['cap']; t = np.arange(168)/24
heat = pr.groupby([pr.index.hour, pr.index.day_of_year]).mean().unstack().values
fig, ax = plt.subplots(2, 2, figsize=(13, 8), layout='constrained'); a, b, c, e = ax.flat
fig.suptitle('One plant on the 2025 power market: Python, MATLAB and GAMS agree', fontsize=17, fontweight='bold')
a.set(title='Best running time, hydrogen sold any time', xlabel='Full-load hours per year', ylabel='EUR per kg H$_2$', xlim=(800, 8950), ylim=(4, 13)); l1, = a.plot([], [], color=BLUE, lw=2.5, label='Python'); m1, = a.plot([], [], 'o', color=ORANGE, ms=8, mec='white', label='MATLAB'); a.legend()
b.set(title='Price of the electrolyzer, two weeks of data', xlabel='EUR per kW', ylabel='EUR per kg H$_2$', xlim=(500, 2400), ylim=(4.7, 7.9)); l2, = b.plot([], [], color=BLUE, lw=2.5, label='Python'); m2, = b.plot([], [], 'o', color='none', ms=13, mec=ORANGE, mew=2, label='MATLAB'); g2, = b.plot([], [], 'o', color=GREEN, ms=6, label='GAMS'); b.legend(loc='lower right')
c.grid(False); im = c.imshow(heat, aspect='auto', origin='lower', cmap='RdYlBu_r', vmin=-50, vmax=230, extent=(1, 366, 0, 24)); c.set(title='Power price in every hour of 2025', xlabel='Day of the year', ylabel='Hour (UTC)', yticks=[0, 6, 12, 18, 24]); fig.colorbar(im, ax=c, label='EUR/MWh', extend='both')
e.set(title='One summer week: the plant runs when power is cheap', xlabel='Days from 25 June 2025', ylabel='EUR/MWh', xlim=(0, 7), ylim=(price.min() - 15, price.max() + 35)); l4, = e.step([], [], where='post', color=ORANGE, lw=2, label='Power price')
bars = e.bar(t, np.ptp(e.get_ylim()), width=1/24, bottom=e.get_ylim()[0], align='edge', color=BLUE, lw=0); [r.set_alpha(0) for r in bars]
e.legend([l4, plt.Rectangle((0, 0), 1, 1, color=BLUE, alpha=.35)], ['Power price', 'Plant running (darker = more power)'], loc='upper left', ncols=2)
N = 40
def draw(f):
    s = min(1, (f + 1)/N); cut = lambda x: x <= x.min() + s*np.ptp(x) + 1e-9
    k = cut(py.flh.values); l1.set_data(py.flh[k], py.lcoh[k]); q = ml.H.values % 500 == 0; k = cut(ml.H.values) & q; m1.set_data(ml.H[k], ml.lcoh[k])
    k = cut(cx); l2.set_data(cx[k], np.array(lc)[k]); k = cut(gc.capex.values); m2.set_data(mc.capex[k], mc.lcoh[k]); g2.set_data(gc.capex[k], gc.lcoh[k])
    h = heat.copy(); h[:, int(round(s*h.shape[1])):] = np.nan; im.set_data(h); n = int(round(s*168)); l4.set_data(t[:n], price[:n]); [r.set_alpha(.4*share[i] if i < n else 0) for i, r in enumerate(bars)]
if __name__ == '__main__':
    print('largest difference in EUR/kg: MATLAB', f'{abs(py.lcoh - ml.lcoh).max():.1e}', '| GAMS', f'{abs(gc.lcoh - mc.lcoh).max():.1e}')
    draw(N); fig.savefig(HERE/'figures/all_tools.png', dpi=110); FuncAnimation(fig, draw, frames=N + 15).save(HERE/'figures/all_tools.gif', writer=PillowWriter(fps=10), dpi=70)
