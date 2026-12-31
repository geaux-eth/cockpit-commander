# Sounds for Crying Sun Canyon (Dec 30): steam is only air, so it's made here -> audio/sfx/canyon/*.mp3
import re; src=open('/home/claude/cockpit-commander/tools/sfx_power.py').read(); src=src[:src.index('shock=load')].replace('sfx/power/','sfx/canyon/'); exec(src)
# a jet of steam let go: a hard bite, then a long tearing rush that falls away
t=T(1.95); n=flt(R.standard_normal(len(t)),'band',[1500,9000]); lo=flt(R.standard_normal(len(t)),'band',[180,900]); g=flt(R.standard_normal(len(t)),'low',18); g=1+.3*g/np.abs(g).max(); e=np.interp(t,[0,.03,.2,1.5,1.95],[0,1.25,.95,.75,0]); save(env(np.tanh((n/n.std()*.5+lo/lo.std()*.32)*e*g*1.1),.004,.35),'hiss',.8)
# the valve lifting: pressure building behind it
t=T(.85); f=np.interp(t,[0,.85],[1500,3300]); wh=np.sin(2*np.pi*np.cumsum(f*(1+.004*np.sin(2*np.pi*31*t)))/SR)*.16; n=flt(R.standard_normal(len(t)),'band',[2200,8000]); save(env((n/n.std()*.35+wh)*np.linspace(.1,1,len(t))**1.6,.03,.05),'valve',.7)
# a steam whistle, two short pulls: three pipes and the breath in them
def pull(d,v): t=T(d); a=np.interp(t,[0,.05,.12,d-.12,d],[.93,.985,1,1,.95]); x=sum(np.sin(2*np.pi*np.cumsum(h*a*(1+.003*np.sin(2*np.pi*6*t)))/SR)*g for h,g in [(554,1),(659,.8),(831,.6),(1108,.25),(1318,.16)]); b=flt(R.standard_normal(len(t)),'band',[700,5000]); return env(np.tanh(x*.7+b/b.std()*.22),.05,.14)*v
save(np.concatenate([pull(.34,.8),np.zeros(int(.07*SR)),pull(.8,1)]),'toot',.7)
