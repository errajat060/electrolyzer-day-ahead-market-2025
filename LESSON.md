# Lesson: Buying power at the right hour

By Rajat Kumar. For readers who know school physics and a little Python. About 20 minutes.

Open a terminal in the folder `python`, start `python` and type the blocks one after the other. The outputs below come from running exactly this code.

**What you will be able to do:** decide how large a flexible plant should be when prices change every hour.

## 1. Look at the data first

```python
from model import *

pr = load().price_eur_mwh.values
print('hours', len(pr), '| mean', round(pr.mean(), 1), '| lowest', pr.min(), '| highest', pr.max(), 'EUR/MWh')
print('hours below zero:', int((pr < 0).sum()))
```

Output:

```text
hours 8760 | mean 89.3 | lowest -250.32 | highest 583.4 EUR/MWh
hours below zero: 573
```

Never start a model before you know your data.

## 2. Two costs that pull apart

If the plant runs only in the cheapest hours, its power is cheap, but the expensive machine stands still most of the year. If it runs all the time, the machine is well used, but the power is expensive. The best point lies in between.

```python
for h in (2000, 4000, 5750, 8750):
    r = annual_offtake(pr, h)
    print(f'{h} h: power {r["energy"]:.2f} + plant {r["lcoh"] - r["energy"]:.2f} = {r["lcoh"]:.2f} EUR/kg')
```

Output:

```text
2000 h: power 1.01 + plant 6.36 = 7.37 EUR/kg
4000 h: power 2.60 + plant 3.18 = 5.78 EUR/kg
5750 h: power 3.38 + plant 2.21 = 5.60 EUR/kg
8750 h: power 4.77 + plant 1.45 = 6.22 EUR/kg
```

## 3. A customer who needs hydrogen every hour

Now the plant needs a tank to pause. The program chooses the size of both and the operation in every hour. Two weeks are enough to see the idea.

```python
two = pr[np.r_[336:504, 4200:4368]]
for t, n in ((0.0, 'without tank'), (None, 'with best tank')):
    r = constant_supply(two, scale=8760/336, tank=t)
    print(f'{n}: {r["lcoh"]:.2f} EUR/kg, electrolyzer {r["cap"]:.1f} MW, tank {r["tank"]:.0f} kg')
```

Output:

```text
without tank: 8.27 EUR/kg, electrolyzer 5.4 MW, tank 0 kg
with best tank: 7.08 EUR/kg, electrolyzer 7.9 MW, tank 3518 kg
```

## 4. What the model does not know

It sees all prices in advance. A real operator does not, so the real saving is smaller. Say this whenever you show the result.

## Exercise

Electrolyzers may become cheaper. Use `a=dict(A, capex=1000.0)` in section 3. Will the plant become larger or smaller? Decide first, then run it.

## Continue

The full story with sources is in the [paper](paper/paper.pdf). To install the programs see the [setup guide](SETUP.md). Text and code: [MIT licence](LICENSE).
