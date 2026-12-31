"""Builds docs/index.html: price landscape in 3D (Plotly) and a calculator that solves all 8760 hours in the browser."""
import json, translate, plotly, plotly.graph_objects as go
from model import *; from page import export
d = load(); pr = d.price_eur_mwh
heat = pr.groupby([pr.index.hour, pr.index.day_of_year]).mean().unstack().round(1)
days = pd.date_range('2025-01-01', periods=365).strftime('%d %b')
fig = go.Figure(go.Surface(z=heat.values, x=list(days), y=list(range(24)), colorscale='RdYlBu', reversescale=True, cmin=-50, cmax=230, colorbar=dict(title='EUR/MWh', len=.7),
                           hovertemplate='%{x}, %{y}:00 UTC<br>%{z} EUR/MWh<extra></extra>'))
fig.update_layout(margin=dict(l=0, r=0, t=0, b=0), height=560, font=dict(family='Arial', size=13), scene=dict(xaxis=dict(title='Day', nticks=8), yaxis_title='Hour (UTC)', zaxis_title='EUR/MWh', aspectratio=dict(x=2, y=1, z=.6), camera=dict(eye=dict(x=1.45, y=-1.75, z=1.0), center=dict(x=0, y=0, z=-.25))))
land = fig.to_html(full_html=False, include_plotlyjs=False, div_id='land', config=dict(responsive=True, displaylogo=False))
js = plotly.offline.get_plotlyjs_version()
REPO = 'https://github.com/errajat060/electrolyzer-day-ahead-market-2025/blob/main/'
tools = [('Python', 'NumPy, SciPy, pandas', 'main model', 'python/model.py'), ('Matplotlib', 'figures and animation', 'one graphic from all programs', 'python/all_tools.py'), ('Plotly', 'interactive', 'this page', 'python/web_page.py'),
         ('GAMS', 'linear program', 'size and operation', 'gams/model.gms'), ('MATLAB', 'own solver', 'full year, no toolbox', 'matlab/lp_ipm.m'), ('Excel', 'formulas and charts', 'price dashboard', 'results/dashboard.xlsx'),
         ('PowerPoint', 'editable charts', 'seven slides', 'docs/slides.pptx'), ('Jupyter', 'guided tour', 'runs online', 'notebook.ipynb'), ('LaTeX', 'two columns', 'the paper', 'paper/paper.pdf'), ('VS Code', 'one click', 'runs every program', '.vscode/tasks.json')]
cards = ''.join(f'<a class="card" href="{REPO}{f}"><b>{a}</b><span>{b}</span><span>{c}</span></a>' for a, b, c, f in tools)
par = json.dumps(dict(k1=1000/A['sec1'], k2=1000/A['sec2'], crf=crf(A['rate'], A['life']), fom=A['fom']))
page = f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Flexible electrolyzer on the German power market 2025</title><meta name="description" content="Interactive results by Rajat Kumar: hydrogen cost on 8760 hourly power prices."><link rel="canonical" href="https://errajat060.github.io/electrolyzer-day-ahead-market-2025/"><meta property="og:type" content="article"><meta property="og:title" content="Flexible electrolyzer on the German power market 2025"><meta property="og:description" content="Interactive results by Rajat Kumar: hydrogen cost on 8760 hourly power prices."><meta property="og:url" content="https://errajat060.github.io/electrolyzer-day-ahead-market-2025/"><meta property="og:image" content="https://errajat060.github.io/energy-modelling-projects/previews/electrolyzer-day-ahead-market-2025.png"><meta name="twitter:card" content="summary_large_image">
<script src="https://cdn.plot.ly/plotly-{js}.min.js" charset="utf-8"></script>
<style>
body{{margin:0;font:17px/1.55 Arial,Helvetica,sans-serif;color:#1d2733;background:#fff}} main{{max-width:1120px;margin:0 auto;padding:40px 20px 60px}}
h1{{font-size:clamp(28px,4.5vw,44px);line-height:1.15;margin:0 0 12px;color:#1f5fa8;text-wrap:balance}} h2{{font-size:25px;margin:52px 0 6px}} p{{max-width:72ch;margin:8px 0 16px}} a{{color:#1f5fa8}}
.nums{{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:24px;margin:28px 0 0;border-top:2px solid #1f5fa8;padding-top:18px}} .nums b{{display:block;font-size:34px;line-height:1.2}} .nums span,small{{color:#52606d}}
.calc{{display:grid;grid-template-columns:minmax(240px,320px) minmax(0,1fr);gap:28px;align-items:start}} label{{display:block;margin:0 0 20px}} label output{{float:right;font-weight:bold}} input{{width:100%;accent-color:#1f5fa8}} #ans{{font-size:20px;border-left:4px solid #d9730d;padding-left:14px;margin:0}}
.cards{{display:grid;grid-template-columns:repeat(auto-fill,minmax(190px,1fr));gap:12px;margin-top:16px}} .card{{border:1px solid #ccd6e0;border-radius:6px;padding:14px;text-decoration:none;color:inherit}} .card:hover,.card:focus-visible{{border-color:#1f5fa8;background:#f3f7fb}} .card b{{display:block;color:#1f5fa8;font-size:19px}} .card span{{display:block;font-size:15px}}
@media(max-width:760px){{.calc{{grid-template-columns:1fr}}}}
button,.dock{{background:rgba(214,229,246,.45);-webkit-backdrop-filter:blur(16px) saturate(180%);backdrop-filter:blur(16px) saturate(180%);border:1px solid rgba(255,255,255,.8);box-shadow:inset 0 1px 1px #fff,0 0 0 1px rgba(31,95,168,.16),0 5px 18px rgba(31,95,168,.18);border-radius:999px}}
button{{min-height:44px;padding:8px 20px;font-weight:bold;color:#174a85;transition:transform .25s cubic-bezier(.3,1.6,.5,1),background .2s;touch-action:manipulation}}button:hover{{background:rgba(190,214,241,.6)}}button:active{{transform:scale(.94)}}
.dock{{position:fixed;z-index:9;left:50%;bottom:calc(14px + env(safe-area-inset-bottom));transform:translateX(-50%);display:flex;padding:5px}}.dock a{{position:relative;z-index:1;display:flex;align-items:center;min-height:44px;padding:0 17px;border-radius:999px;font-size:15px;font-weight:bold;color:#1d2733;text-decoration:none;white-space:nowrap}}.dock a[aria-current]{{color:#174a85}}
.dock i{{position:absolute;top:5px;bottom:5px;left:0;width:0;border-radius:999px;background:rgba(255,255,255,.75);box-shadow:0 1px 5px rgba(31,95,168,.25);transition:transform .4s cubic-bezier(.3,1.3,.5,1),width .4s}}
main{{padding-bottom:130px}}section{{scroll-margin-top:0}}a:focus-visible,button:focus-visible,input:focus-visible,summary:focus-visible{{outline:3px solid #d9730d;outline-offset:3px}}
input[type=range]{{height:44px;margin:0;touch-action:pan-y}}
@media (max-width:420px){{.dock a{{padding:0 13px;font-size:14px}}}}@media (prefers-reduced-transparency:reduce){{button,.dock{{background:#e6eff9;-webkit-backdrop-filter:none;backdrop-filter:none}}}}@media (prefers-reduced-motion:reduce){{button,.dock i{{transition:none}}}}@media print{{.dock{{display:none}}}}
</style></head><body><main>
<h1>What is a flexible electrolyzer worth on the German power market?</h1>
<p>An electrolyzer makes hydrogen from electricity. In 2025 the price of electricity changed every hour, so the plant should run when power is cheap. By <a href="https://github.com/errajat060">Rajat Kumar</a>, M.Sc. student in Power Engineering, BTU Cottbus-Senftenberg.</p>
<div class="nums"><div><b>{pr.mean():.0f} EUR/MWh</b><span>mean power price</span></div><div><b>{int((pr < 0).sum())} hours</b><span>with a price below zero</span></div><div><b>5.84 EUR/kg</b><span>hydrogen with the best tank and plant size</span></div><div><b>6.24 EUR/kg</b><span>hydrogen without a tank</span></div></div>
<h2>The price landscape of 2025</h2><p>Drag to turn it, scroll to zoom. The blue valley is the solar power around noon, and the red ridges are the evenings.</p>{land}
<h2>Try your own plant</h2><p>Here the hydrogen can be sold at any time. Your browser sorts all 8760 hours by price and finds the best number of running hours.</p>
<div class="calc"><div><label>Electrolyzer price <output id="o1"></output><input id="s1" type="range" min="600" max="2400" step="1" value="1886"></label><label>Extra charge on power <output id="o2"></output><input id="s2" type="range" min="0" max="60" step="1" value="0"></label><label>Interest rate <output id="o3"></output><input id="s3" type="range" min="2" max="12" step="0.5" value="7"></label><p id="ans" aria-live="polite"></p></div><div id="cost"></div></div>
<h2>One question, many programs</h2><p>Python, MATLAB and GAMS solve the same model and agree to better than 0.0001 EUR/kg. Each card opens the file.</p><div class="cards">{cards}</div>
<h2>Good to know</h2><p id="know">The model knows all prices in advance, so a real plant would save less. Grid fees, taxes, start-up time and ageing are not included. This is an independent working paper. It is not peer reviewed and not a publication of the university.</p>
<p><a href="{REPO}paper/paper.pdf">Paper</a> · <a href="https://github.com/errajat060/electrolyzer-day-ahead-market-2025">Code</a> · <a href="{REPO}README.md">Sources and thanks</a> · <a href="https://errajat060.github.io/energy-modelling-projects/">All projects and case studies</a> · <a href="https://www.linkedin.com/in/rajat-k-914028201/">LinkedIn</a> · <a href="https://www.researchgate.net/profile/Rajat-Kumar-88">ResearchGate</a> · <a href="https://orcid.org/0009-0009-8115-8099">ORCID</a></p>
<small>Prices: Bundesnetzagentur, SMARD.de, CC BY 4.0. Code and text: MIT licence.</small>
</main><script>
const price={json.dumps(pr.round(2).tolist(), separators=(',', ':'))}, Q={par};
function solve(capex,add,rate){{ // cheapest hours first; the plant needs less power per kg in the lower half of its load
  const r=rate/100, crf=r/(1-Math.pow(1+r,-25)), fix=1000*capex*(crf+Q.fom), n=price.length, item=[];
  for(const p of price){{item.push([(p+add)/Q.k1,Q.k1/2],[(p+add)/Q.k2,Q.k2/2]);}} item.sort((a,b)=>a[0]-b[0]);
  const full=(Q.k1+Q.k2)/2, H=[],T=[],E=[]; let kg=0,e=0,j=0;
  for(let h=1000;h<=8750;h+=250){{const goal=h*full; while(j<item.length&&kg+item[j][1]<=goal){{kg+=item[j][1];e+=item[j][0]*item[j][1];j++;}}
    const rest=j<item.length?(goal-kg)*item[j][0]:0; H.push(h);E.push((e+rest)/goal);T.push((e+rest+fix)/goal);}}
  return {{H,T,E}};}}
const $=i=>document.getElementById(i);
function draw(){{const c=+$('s1').value,a=+$('s2').value,r=+$('s3').value,s=solve(c,a,r),m=s.T.indexOf(Math.min(...s.T));
  $('o1').textContent=c+' EUR/kW';$('o2').textContent=a+' EUR/MWh';$('o3').textContent=r+' %';$('ans').innerHTML='Best: <b>'+s.H[m]+' hours</b> a year, <b>'+s.T[m].toFixed(2)+' EUR/kg</b>';
  Plotly.react('cost',[{{x:s.H,y:s.T,name:'Total cost',mode:'lines',line:{{color:'#1f5fa8',width:3}}}},{{x:s.H,y:s.E,name:'Electricity only',mode:'lines',line:{{color:'#d9730d',width:3}}}},{{x:[s.H[m]],y:[s.T[m]],name:'Best point',mode:'markers',marker:{{color:'#1f5fa8',size:13}}}}],
  {{height:400,margin:{{l:55,r:10,t:10,b:50}},font:{{family:'Arial',size:14}},legend:{{orientation:'h',y:1.12}},xaxis:{{title:{{text:'Full-load hours per year'}}}},yaxis:{{title:{{text:'EUR per kg H₂'}},range:[-1,16]}},hovermode:'x unified'}},{{responsive:true,displaylogo:false}});}}
['s1','s2','s3'].forEach(i=>$(i).addEventListener('input',draw));draw();
const narrow=matchMedia('(max-width:760px)');
function fitLand(){{ // phones: no colour bar and a camera further away, so the whole year stays visible
  const m=narrow.matches,k=m?Math.max(1.3,570/$('land').clientWidth):1,h=m?320:560; $('land').style.height=h+'px';
  Plotly.update('land',{{showscale:!m}},{{height:h,'font.size':m?11:13,'scene.zaxis.nticks':m?5:0,'scene.camera.eye':{{x:1.45*k,y:-1.75*k,z:k}}}});}}
if(narrow.matches)fitLand(); narrow.addEventListener('change',fitLand);
(()=>{{const calm=matchMedia('(prefers-reduced-motion: reduce)').matches,at=q=>{{const e=document.querySelector(q);if(!e)return;let h=e.closest('section')||e;if(h===e)while(h.parentElement&&h.parentElement.tagName!=='MAIN')h=h.parentElement;while(h.tagName!=='SECTION'&&h.tagName!=='H2'&&h.previousElementSibling)h=h.previousElementSibling;return h}};
const stops=[['Charts','#c0'],['Try it','#s0'],['3D','#c3'],['Sources','.wide'],['Prices','#land'],['Try it','#cost'],['Programs','.cards'],['Good to know','#know']].map(([n,q])=>[n,at(q)]).filter(q=>q[1]);
const dock=document.createElement('nav');dock.className='dock';dock.setAttribute('aria-label','Parts of this page');const pill=document.createElement('i');dock.append(pill);
const links=stops.map(([n,e],k)=>{{e.id=e.id||'part'+k;const a=document.createElement('a');a.href='#'+e.id;a.textContent=n;a.onclick=v=>{{v.preventDefault();e.scrollIntoView({{behavior:calm?'auto':'smooth'}});history.replaceState(null,'',a.href)}};dock.append(a);return a}});document.body.append(dock);
let now=-1;const mark=()=>{{let k=-1;stops.forEach((q,n)=>{{if(q[1].getBoundingClientRect().top<innerHeight*.45)k=n}});if(k===now)return;now=k;links.forEach((a,n)=>n===k?a.setAttribute('aria-current','true'):a.removeAttribute('aria-current'));pill.style.width=k<0?'0':links[k].offsetWidth+'px';if(k>=0)pill.style.transform=`translateX(${{links[k].offsetLeft}}px)`}};
addEventListener('scroll',mark,{{passive:true}});addEventListener('resize',()=>{{now=-2;mark()}});mark();
const ct=document.getElementById('ct'),s0=document.getElementById('s0');if(ct&&ct.on&&s0)ct.on('plotly_click',v=>{{const q=v.points.find(w=>w.curveNumber===0);if(q){{s0.value=q.pointIndex;s0.dispatchEvent(new Event('input',{{bubbles:true}}))}}}});}})();
</script></body></html>'''
translate.write(page, 'electrolyzer-day-ahead-market-2025', HERE/'docs'); export(); print('docs/index.html', round(len(page)/1e6, 2), 'MB')
