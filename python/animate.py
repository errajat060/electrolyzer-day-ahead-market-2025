"""Animation: the electrolyzer runs when power is cheap and the tank bridges the expensive hours."""
import numpy as np
from matplotlib.animation import FuncAnimation, PillowWriter
from model import *; from style import *
from pathlib import Path
H = Path(__file__).resolve().parent.parent
plt.rcParams.update({"font.size": 11, "legend.fontsize": 9, "lines.linewidth": 2})
def save(fig, draw, frames, fps=15): FuncAnimation(fig, draw, frames=frames, blit=False).save(H/"figures/animation.gif", writer=PillowWriter(fps=fps), dpi=90)
pr = load().price_eur_mwh.values; o = constant_supply(pr); t0 = 24*172; n = 24*7; j = slice(t0, t0 + n); t = np.arange(n)/24
fig, (a, b, c) = plt.subplots(3, 1, figsize=(9, 5.6), sharex=True); frames = np.r_[np.arange(2, n + 1, 2), np.full(12, n)]
def draw(f):
    k = frames[f]; [z.clear() for z in (a, b, c)]
    a.plot(t, pr[j], color='#ecd9c4', lw=1.5); a.plot(t[:k], pr[j][:k], color=ORANGE); a.axhline(0, color='k', lw=.8); a.set(ylabel='EUR per MWh', title=f'Power price now: {pr[j][k - 1]:.0f} EUR per MWh')
    b.fill_between(t[:k], o['p'][j][:k], step='post', color=BLUE); b.set(ylim=(0, 8), ylabel='Electrolyzer, MW')
    c.fill_between(t[:k], o['s'][j][:k], color=GREEN); c.set(xlim=(0, 7), ylim=(0, 1400), ylabel='Tank, kg', xlabel='Days from 22 June 2025'); fig.tight_layout()
save(fig, draw, len(frames), 12)
