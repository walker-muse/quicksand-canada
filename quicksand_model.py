import numpy as np, json, pathlib
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
rng=np.random.default_rng(20261222); N=400000
def ln(med,lo,hi):
    s=(np.log(hi)-np.log(lo))/(2*1.645); return rng.lognormal(np.log(med),s,N)
pop=41.859936e6
outdoor_days=ln(70,25,160)
susceptible_share=ln(0.001,0.0002,0.005)
encounter_per_susceptible_day=ln(1e-5,1e-6,1e-4)
season=ln(0.85,0.6,1.0)
annual_events=pop*outdoor_days*susceptible_share*encounter_per_susceptible_day*season
per_person=annual_events/pop
lifetime=1-np.exp(-per_person*80)
def q(x): return {str(p):float(np.percentile(x,p)) for p in [5,50,95]}
res={'annual_events':q(annual_events),'per_person_year':q(per_person),'lifetime80':q(lifetime),
'one_in_per_year':q(1/per_person),'inputs':{'population':pop}}
pathlib.Path(__file__).with_name('results.json').write_text(json.dumps(res,indent=2))
macros=[rf"\newcommand{{\AnnualEvents}}{{{np.median(annual_events):.0f}}}",
rf"\newcommand{{\AnnualLo}}{{{np.percentile(annual_events,5):.0f}}}",
rf"\newcommand{{\AnnualHi}}{{{np.percentile(annual_events,95):.0f}}}",
rf"\newcommand{{\OneInYear}}{{{1/np.median(per_person):,.0f}}}",
rf"\newcommand{{\OneInLifetime}}{{{1/np.median(lifetime):,.0f}}}"]
pathlib.Path(__file__).with_name('macros.tex').write_text("\n".join(macros)+"\n")
# variance shares log
vars_={'Encounter rate per susceptible day':np.var(np.log(encounter_per_susceptible_day)),
'Susceptible terrain share':np.var(np.log(susceptible_share)),
'Outdoor days':np.var(np.log(outdoor_days)),'Season visibility':np.var(np.log(season))}
tot=sum(vars_.values())
fig,ax=plt.subplots(figsize=(7,3.2)); ax.barh(list(vars_.keys())[::-1],[100*v/tot for v in vars_.values()][::-1]); ax.set_xlabel('Share of variance of log annual events (%)'); fig.tight_layout(); fig.savefig(pathlib.Path(__file__).parent/'figures/fig_variance.pdf'); fig.savefig(pathlib.Path(__file__).parent/'figures/fig_variance.png',dpi=220); plt.close(fig)
# stress
labels=['Central','Encounter rate x10','Susceptible share x5','Outdoor days x2','All generous','Encounter rate /10']
vals=[np.median(annual_events),np.median(annual_events)*10,np.median(annual_events)*5,np.median(annual_events)*2,np.median(annual_events)*100,np.median(annual_events)/10]
fig,ax=plt.subplots(figsize=(7,3.4)); ax.barh(labels[::-1],vals[::-1]); ax.set_xscale('log'); ax.set_xlabel('Encounters per year in Canada, median'); fig.tight_layout(); fig.savefig(pathlib.Path(__file__).parent/'figures/fig_stress.pdf'); fig.savefig(pathlib.Path(__file__).parent/'figures/fig_stress.png',dpi=220); plt.close(fig)
print(res)
