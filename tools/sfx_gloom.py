# Sounds for Gloomwater (Dec 31): what you hear of DOOMTOOTH under the water, and the clan's smoke -> audio/sfx/gloom/*.mp3
src=open('/home/claude/cockpit-commander/tools/sfx_power.py').read(); src=src[:src.index('shock=load')].replace('sfx/power/','sfx/gloom/'); exec(src)
# passing underneath: a hull's deep drone, plates groaning under the weight of the water
t=T(9.2); n=flt(R.standard_normal(len(t)),'band',[34,120]); d=sum(np.sin(2*np.pi*np.cumsum(f*(1+.012*np.sin(2*np.pi*.31*t+p)))/SR)*a for f,a,p in [(41,1,0),(61.7,.6,1),(82.5,.45,2),(123,.18,.5)]); g=np.zeros(len(t))
for at,f0,f1,dur in [(1.6,150,96,1.5),(3.9,118,74,1.9),(6.3,138,88,1.4)]:
    k=int(at*SR); q=T(dur); f=np.interp(q,[0,dur],[f0,f1])*(1+.02*np.sin(2*np.pi*5.3*q)); x=np.tanh(sum(np.sin(2*np.pi*np.cumsum(f*h)/SR)*a for h,a in [(1,1),(2.02,.6),(3.05,.4),(4.4,.2)])*2.2)*np.sin(np.pi*q/dur)**1.4; g[k:k+len(x)]+=x*.5
e=np.interp(t,[0,1.3,3,6.2,9.2],[0,.6,1,.9,0]); save(np.tanh((n/n.std()*.42+d*.42+g)*e*.95),'deep',.92)
# coming up: the same drone climbing and getting nearer, then the water breaking
t=T(2.6); n=flt(R.standard_normal(len(t)),'band',[40,260]); f=np.interp(t,[0,1.5,2.6],[36,74,48]); d=np.tanh(sum(np.sin(2*np.pi*np.cumsum(f*h)/SR)*a for h,a in [(1,1),(2,.6),(3.02,.35)])*1.8); w=flt(R.standard_normal(len(t)),'band',[300,3800]); e=np.interp(t,[0,1.35,1.7,2.6],[.05,1,.85,0]); wv=np.interp(t,[0,1.25,1.42,2.6],[0,.1,1,0])**1.5; save(np.tanh((n/n.std()*.4+d*.6)*e+w/w.std()*wv*.34),'rise',.95)
# the clan's smoke going up: a soft, quick rush of air
t=T(.62); n=flt(R.standard_normal(len(t)),'band',[260,2600]); save(env(n/n.std()*np.exp(-t*6.5)*.6+np.sin(2*np.pi*np.cumsum(np.interp(t,[0,.3],[130,52]))/SR)*np.exp(-t*9)*.7,.008,.2),'puff',.7)
