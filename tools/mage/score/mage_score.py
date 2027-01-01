# The Dark Mage's opening, scored to the picture (times from tools/mage/film.py and roofscene.js). D minor; his motif = D, E flat, D, and the A flat under it. Writes score.wav and fx.wav
from orch import *; import json
T=json.load(open('/home/claude/mage/tl.json')); A0,C0,END=T['A0'],T['C0'],T['END']; L=[A0+q['t'] for q in T['TL']]; E_=[A0+q['e'] for q in T['TL']]
hn=I('Brass/F Horn/sus/*',12,-.35,.6,.45,.9); hns=I('Brass/F Horn/stac/*',12,-.35,.6,.45,.9); tb=I('Brass/Tenor Trombone/sus/*',12,.3,.6,.35); tbs=I('Brass/Tenor Trombone/stac/*',12,.3,.6,.35); tu=I('Brass/Tuba/sus/*',12,.15,.6,.35); tus=I('Brass/Tuba/stac/*',12,.15,.6,.35)
vn=I('Strings/Violin Section/Trem/*',12,-.5,.9,.4,.8); va=I('Strings/Viola Section/trem/*',12,.2,.9,.4,.8); vc=I('Strings/Cello Section/trem/*',12,.45,.9,.35,.9); vcs=I('Strings/Cello Section/spic/*',12,.4,.8,.3,1.,.02); vas=I('Strings/Viola Section/spic/*',12,-.1,.8,.3,.8,.02)
vcv=I('Strings/Cello Section/susvib/*',12,.4,.9,.35); cb=I('Strings/Solo Contrabass/SusVib/*',12,.55,.5,.25,1.1); bn=I('Woodwinds/Bassoon/sus/*',12,-.1,.4,.35,.8)
G='VSCO 1 Percussion/varMetal/Gong/'; CY='VSCO 1 Percussion/varMetal/Cymbals/'; BD='VSCO 1 Percussion/drums/bass/'; GI='VSCO 1 Percussion/drums/other/ethnic/giant/'; M1='Miscellania Raw/Misc 1/'; PC='Percussion/'
m=Mix(END+.05); D1,D2,D3,D4,D5=26,38,50,62,74
def org(k,t,d,g,ped=False,att=.08,rel=.35,swell=None):   # the church organ: file 1 is the C at 24, every third note after it
    i=min((round((k-24)/3)*3+1),31 if ped else 61); i=max(1,i); r=2**((k-23-i)/12); a=one(f"Keys/Organ/Loud/Rode_{'Pedal' if ped else 'Man3Open'}_{i:02d}.wav",rate=r); a=a/rms(a)*.1; a=long(a,int((d+rel)*SR)).copy(); n=len(a); e=np.ones(n); x=int(att*SR); e[:x]=np.linspace(0,1,x); q=int(d*SR); e[q:]*=np.linspace(1,0,n-q)**1.5
    if swell: z=np.linspace(0,1,q); e[:q]*=swell[0]+(swell[1]-swell[0])*z**2; e[q:]*=swell[1]
    m.put((a*e[:,None]).astype(np.float32),t,g,0,1.,.5)
def timp(t,pc,v,g=1.):   # pc: 0 = D, 6 = A flat
    k,r=((3,.7),(5,2.))[pc==6]; m.put(one(f'{PC}Timpani/Timpani{k}_Hit_v{4 if v>.6 else 3 if v>.3 else 1}_rr{1+int(t*7)%2}_Sum.wav',rate=2**(r/12)),t,g*v*1.1,-.15,.6,.35)
def roll(t,d,g0,g1,pc=0):
    k,r=((3,.7),(5,2.))[pc==6]; a=one(f'{PC}Timpani/Rolls/Timpani{k}_Roll_v{5 if k==3 else 4}_rr1_Sum.wav',d+.1,2**(r/12),.08); m.put(a*np.linspace(g0**.5,g1**.5,len(a))[:,None].astype(np.float32)**2,t,1.,-.15,.6,.35)
def swell(t,d,g):   # a cymbal rolled up to a point: ends exactly at t+d
    a=one(CY+'susp/susp_hit_softmall_roll4_fff_long.wav',d,1.,.05); m.put(a*(np.linspace(0,1,len(a))**2.4)[:,None].astype(np.float32),t,g,.2,.9,.4)
def hit(t,v=1.,gong=.5,crash=.5,ch=None):   # everybody
    m.put(one(BD+'bdrum_fff_1.wav'),t,1.15*v,0,.5,.35); m.put(one(GI+'mallet/EthnicLargeMallet_hit_ff_1.wav'),t,.8*v,.1,.6,.4); timp(t,0,.9*v,.9)
    if gong: m.put(one(G+'gong_hit_ff.wav',5,1.,2.5),t,gong*v,-.3,.9,.4)
    if crash: m.put(one(CY+'clash/crash_hit_fff_loose.wav',3.5,1.,2),t,crash*v,.35,.9,.4)
# ---- 0: our fighter over the works: low strings running, something waking under them
q=.2083; i=0; t=.12
while t<A0-.1:
    u=t/A0; k=[D2,D2,D2+1,D2,D2,D2+3,D2+1,D2][i%8]; m.note(vcs,t,k,.16,.25+.55*u,g=.55+.5*u); m.note(vas,t,k+12,.14,.2+.5*u,g=.3+.45*u); i+=1; t+=q
m.note(cb,0,D1+12,A0-.05,.5,(.25,1.),att=.5,g=.9); m.chord(vc,.9,[D2,D2+6],A0-1.0,.6,swell=(.05,1.),g=.55); m.note(hn,1.55,D3,.75,.45,g=.5); m.note(hn,2.38,D3+1,.95,.7,swell=(.4,1.1),g=.6); swell(A0-2.1,2.1,.55); roll(1.3,A0-1.3,.02,.5)
# ---- the burst, and him in it
hit(A0,1.,.6,.5); m.chord(tb,A0,[D2,D2+6,D3],1.0,.95,rel=.5,g=.75); m.chord(hn,A0,[D3,D3+6,D4],1.0,.95,rel=.5,g=.6); m.note(tu,A0,D1+6,1.1,.95,rel=.4,g=.9)
org(D1,A0,1.3,.9,True); [org(k,A0,1.15,.42) for k in (D2,D3,D3+3,D3+6,D4)]
# his tune, under "So this is the famous..."
org(D1,A0+1.2,L[1]-A0-1.15,.42,True,.4); [org(k,A0+1.25,L[1]-A0-1.2,.13,att=.6) for k in (D3,D3+3)]
for t,k,d in ((A0+1.28,D2,.52),(A0+1.82,D2+1,.40),(A0+2.24,D2,.48),(A0+2.74,D2-6,.72)): m.note(bn,t,k,d,.7,g=.7,rel=.15); m.note(vcv,t,k,d,.6,g=.6,rel=.2); m.note(cb,t,k-12,d,.6,g=.55)
m.note(vn,A0+1.3,D5+6,L[1]-A0-1.4,.3,(.3,.9),att=.6,g=.20)
# "I am..." - it all climbs toward a name
t,e=L[1],L[2]-.07; d=e-t
for s in range(4): u=s*d/4; m.chord(tb,t+u,[D2+[0,1,3,5][s],D3+[0,1,3,5][s]-5],d/4,.45+.15*s,rel=.06,g=.30+.16*s); m.note(hn,t+u,D3+[0,1,3,5][s],d/4,.4+.17*s,rel=.06,g=.35+.17*s); m.note(tu,t+u,D1+12+[0,1,3,5][s],d/4,.6,rel=.06,g=.45+.1*s)
m.chord(vn,t,[D4+3,D4+10,D5+3],d,.8,swell=(.1,1.15),att=.2,g=.40); m.chord(va,t,[D3+3,D3+10],d,.8,swell=(.1,1.1),att=.2,g=.45); [org(k,t,d,.50,rel=.03,swell=(.15,1.15)) for k in (D2+3,D3+3,D3+7,D4)]; org(D1+5,t,d,.9,True,rel=.03,swell=(.3,1.)); swell(t,d,.75); roll(t,d,.03,.75)
m.cut(L[2]-.06,.045); CUT=[(L[2]-.02,.16)]
# "Unimpressed." - nothing. one low string
m.put(one('Strings/Cello Section/pizzT/'+sorted(glob.glob(V+'Strings/Cello Section/pizzT/*D1*') or glob.glob(V+'Strings/Cello Section/pizzT/*'))[0].split('/')[-1]),L[2]+1.38,.6,.3,.5,.45)
m.note(cb,L[2]+1.5,D1+12,L[3]-L[2]-1.5,.3,(.3,.8),att=.5,g=.5)
# "Every clan I sent..." - his temper comes up
t0,t1=L[3],L[4]; q=.1875; n=int((t1-t0-.25)/q)
for i in range(n):
    u=i/n; k=[0,0,1,0,0,3,1,0][i%8]; t=t0+i*q; m.note(vcs,t,D2+k,.14,.35+.6*u,g=.55+.6*u); m.note(vas,t,D3+k,.12,.3+.6*u,g=.35+.55*u)
    if i%4==0: m.note(cb,t,D1+12,.3,.6,g=.5+.4*u); m.put(one(GI+'sticks/EthnicLargeSticks_hit_mf_1.wav'),t,.22+.45*u,0,.6,.35)
for a,k,d in ((0,D3,.72),(.75,D3+1,.72),(1.5,D3,.55),(2.05,D3-6,.45),(2.5,D3+6,.62)): m.note(hn,t0+.3+a,k,d,.5+.15*a,g=.35+.16*a,rel=.1); m.note(tb,t0+.3+a,k-12,d,.45+.18*a,g=.25+.17*a,rel=.1)
swell(t1-1.5,1.35,.4); m.chord(tbs,t1-.34,[D2,D2+6],.2,.95,g=.8); m.note(tus,t1-.34,D1+12,.2,.95,g=.9); timp(t1-.34,0,.8); m.cut(t1-.06,.05); CUT.append((t1,.25))
# "No matter." "I'm done sending clans." - cold
for t,k,d in ((t1+.25,D2+3,.45),(t1+.72,D2+1,.5),(t1+1.3,D2,.42),(t1+1.75,D2-1,.55)): m.note(bn,t,k,d,.5,g=.5); m.note(tu,t,k-12,d,.35,g=.5)
m.note(vn,t1+.3,D5+1,L[5]-t1-.45,.3,(.25,1.),att=.5,g=.22); roll(L[5]-.9,.85,.01,.25)
# "Time to deal with you myself!"
t=L[5]-.05; hit(t,1.,.45,.55); m.chord(tb,t,[D2,D2+6,D3+1],.95,1.,rel=.25,g=.75); m.chord(hn,t,[D3+1,D3+6,D4],.95,1.,rel=.25,g=.65); m.note(tu,t,D1+12,1.,1.,rel=.3,g=.9); org(D1,t,1.5,.95,True); [org(k,t,1.4,.36) for k in (D2,D3,D3+1,D3+6,D4+1)]
for s,k in enumerate((D2,D2+1,D2,D2-6)): m.chord(tbs,t+1.0+s*.2,[k,k+12],.16,.9,g=.7); m.note(tus,t+1.0+s*.2,k-12,.16,.9,g=.8); timp(t+1.0+s*.2,6 if s==3 else 0,.7)
# the radio: one held breath, climbing a half step at a time until he lets go of it
t2=L[6]; e=C0-.74; m.note(vn,t+1.9,D5,e-t-1.9,.5,(.35,1.1),g=.26); m.note(vn,t+1.9,D5+1,e-t-1.9,.5,(.35,1.1),g=.26); m.note(vc,t+1.9,D2,t2-t-1.9,.5,g=.4); N=5
for s in range(N): u=(e-t2)/N; m.chord(tb,t2+s*u,[D2+s,D2+s+6],u,.5+.12*s,rel=.03,g=.28+.13*s); m.note(tu,t2+s*u,D1+12+s,u,.6+.09*s,rel=.03,g=.45+.1*s); m.chord(vc,t2+s*u,[D2+s,D3+s],u,.7,rel=.04,g=.35+.1*s); m.note(hn,t2+s*u,D3+s,u,.5+.12*s,rel=.03,g=.25+.13*s)
swell(t2,e-t2,.6); roll(t2,e-t2,.04,.6); m.cut(e,.03); CUT.append((e+.02,.5))
# ==== THE ROOF. lights out: low strings fall away one at a time
at=lambda x:C0+x
for x,k in ((.55,D2),(.81,D2-3),(1.07,D2-6)): m.note(cb,at(x),k-12+12,.5,.35,g=.42,rel=.5); m.put(one(BD+'bdrum_mp_1.wav'),at(x),.45,0,.5,.4)
# a heart under the ground, quicker and quicker
m.note(cb,at(1.5),D1+2,3.6,.35,(.3,1.),att=.9,g=.75); m.note(cb,at(1.5),D1+12,3.6,.3,(.2,.9),att=.9,g=.5); m.note(vn,at(2.6),D5+6,2.55,.3,(.15,1.),att=.8,g=.22)
for x,g in ((1.7,.3),(1.95,.2),(2.55,.4),(2.8,.27)): m.put(one(GI+'mallet/EthnicLargeMallet_hit_mf_1.wav'),at(x),g*2.1,0,.5,.4)
for i,x in enumerate((3.05,3.65,4.15,4.55,4.85)):   # the latches, each one a step higher
    x+=.14; k=D2+[0,1,3,5,6][i]; g=.45+.13*i; m.chord(vcs,at(x),[k,k+12],.2,.5+.1*i,g=g*1.3); m.note(tbs,at(x),k,.2,.4+.13*i,g=g*.9); m.note(tus,at(x),k-12,.2,.5+.1*i,g=g); timp(at(x),6 if i==4 else 0,.35+.13*i); m.put(one(BD+'bdrum_f_1.wav'),at(x),g*.9,0,.5,.35); m.put(one(PC+'Anvil_Hit1_v2_Sum.wav',1.4,.72,.6),at(x),g*.42,.25,.6,.4)
# the split, and the two halves going up: the tune at half speed in the low brass, the strings climbing over it
m.put(one(G+'gong_scrape_3.wav',3.2,.75,1.2),at(5.15),.38,-.2,.9,.5); t=at(5.3)
def climb(a,b,k0,k1,g0,g1,n): 
    d=(b-a)/n
    for s in range(n): u=s/max(1,n-1); k=round(k0+(k1-k0)*u); g=g0+(g1-g0)*u; m.chord(va,at(a+s*d),[k,k+6],d,.6+.3*u,rel=.05,g=g*.6); m.note(vn,at(a+s*d),k+12,d,.6+.3*u,rel=.05,g=g*.55)
climb(5.3,7.0,D3,D3+5,.35,.7,4); climb(7.47,9.35,D3+6,D4+1,.6,1.1,6)
for x,k,d,g in ((5.3,D2,.62,.55),(5.93,D2+1,.5,.62),(6.45,D2,.52,.72),(7.47,D2-6,.55,.75),(8.02,D2,.45,.85),(8.47,D2+1,.43,.95),(8.9,D2+6,.45,1.1)): m.chord(tb,at(x),[k,k+12],d,.5+.35*g,rel=.08,g=g*.62); m.note(tu,at(x),k-12,d,.9,rel=.08,g=g*.8); m.note(hn,at(x),k+12,d,.4+.4*g,rel=.08,g=g*.5); org(k-12,at(x),d,g*.55,True,rel=.1)
for x in np.arange(5.3,6.95,.415): m.put(one(GI+'sticks/EthnicLargeSticks_hit_f_1.wav'),at(x),.45,0,.6,.35); m.put(one(PC+'BrakeDrum1_Hammer_v2_Sum.wav',1.2,.6,.5),at(x+.2),.13,.3,.6,.4)
for i,x in enumerate(np.arange(7.47,9.3,.31)): m.put(one(GI+'sticks/EthnicLargeSticks_hit_fff_1.wav'),at(x),.45+.06*i,0,.6,.35); m.put(one(PC+'BrakeDrum1_Hammer_v3_Sum.wav',1.2,.6,.5),at(x+.155),.14+.02*i,.3,.6,.4)
m.chord(tbs,at(7.0),[D2,D2+6],.2,.95,g=.8); timp(at(7.0),0,.9); m.put(one(BD+'bdrum_ff_1.wav'),at(7.0),.9,0,.5,.35)   # it catches
swell(at(7.5),1.85,.7); roll(at(7.47),1.85,.05,.8); hit(at(9.35),.9,.75,0); m.chord(tb,at(9.35),[D2,D2+6],.22,1.,rel=.5,g=.8); m.note(tu,at(9.35),D1+6,.25,1.,rel=.5,g=1.); org(D1,at(9.35),.2,1.,True,.02,.5)
# in the dark: one thread of sound, then not even that
m.note(vn,at(9.9),D5+11,1.75,.3,(.5,.25),att=.7,rel=.15,g=.13); m.note(cb,at(9.9),D1+2,1.7,.3,(.5,.3),att=.6,rel=.2,g=.5); [m.put(one(GI+'mallet/EthnicLargeMallet_hit_pp_1.wav'),at(x),.5,0,.5,.45) for x in (10.2,10.45,11.0,11.25)]
m.put(one('Percussion/Glock/glock_medium_G5.wav',2.2,2**(1/12),1.4),at(12.15),.24,-.2,.5,.9); m.put(one('VSCO 1 Percussion/varMetal/various/Fing_Cymb.wav',2.5,.7,1.6),at(12.15),.12,.3,.5,.9)   # the stone
t=at(12.6); m.chord(vn,t,[D4+6,D4+7,D5+1],.18,1.,rel=.8,g=.75); m.chord(va,t,[D3+6,D3+7,D4],.18,1.,rel=.8,g=.7); m.chord(tb,t,[D2-6,D2,D2+1],.55,1.,rel=.5,g=.85); m.note(tu,t,D1+6,.6,1.,rel=.5,g=1.); m.chord(hn,t,[D3,D3+1],.3,1.,rel=.5,g=.7); m.put(one(BD+'bdrum_fff_2.wav'),t,1.1,0,.5,.4); m.put(one(G+'gong_smack_low_1.wav',3,.8,1.5),t,.5,0,.8,.5)   # the eyes
# the engines
t=at(13.35); d=1.13; m.chord(vc,t-.3,[D2-6,D2],d+.3,.8,swell=(.2,1.2),att=.2,g=.7); m.chord(vn,t,[D4,D4+6],d,.9,swell=(.1,1.2),g=.5); roll(t-.2,d+.2,.04,1.); swell(t-.2,d+.2,.9)
for s in range(5): m.chord(tb,t+s*d/5,[D2-6+s*1.5//1,D2+s*1.5//1],d/5,.6+.1*s,rel=.03,g=.4+.14*s); m.note(hn,t+s*d/5,D3+s*1.5//1,d/5,.6+.1*s,rel=.03,g=.35+.13*s)
a=one(PC+'Snare2-rollNS_v5_rr1_Sum.wav',d,1.,.04); m.put(a*(np.linspace(.1,1,len(a))**2)[:,None].astype(np.float32),t,.5,-.1,.5,.3)
# away: his machine's own march
t=at(14.5); q=.4167; hit(t,1.15,.5,.8)
for b,k,d,c in ((0,D2,.42,1),(.5,D2,.2,0),(1,D2,.42,0),(1.5,D2+3,.42,0),(2,D2+1,.85,1),(3,D2,.42,0),(3.5,D2-1,.42,0),(4,D2-6,.9,1),(5,D2,1.0,1)):
    x=t+b*q; m.chord(tb,x,[k,k+6 if k!=D2-6 else k+12],d*q*1.0,1.,rel=.1,g=.72); m.chord(hn,x,[k+12,k+18 if c else k+15],d*q,1.,rel=.12,g=.62); m.note(tu,x,k-12,d*q,1.,rel=.1,g=.95); org(k-12,x,d*q,.5,True,.02,.12); timp(x,6 if k==D2-6 else 0,.95); m.put(one(BD+'bdrum_ff_1.wav'),x,.8,0,.5,.3)
    if c and b: m.put(one(CY+'clash/crash_hit_ff_loose.wav',2.5,1.,1.5),x,.5,.35,.9,.4)
for i in range(24): m.chord(vcs,t+i*q/4,[D2+[0,0,1,0][i%4],D3+[0,0,1,0][i%4]],.09,.95,g=.6); m.note(vas,t+i*q/4,D4+[0,3,1,0][i%4],.09,.95,g=.6); i%2==0 and m.put(one(PC+'Snare2-HitSN_v5_rr1_Sum.wav',.5),t+i*q/4,.16+.2*(i%8==0),-.1,.5,.25)
m.chord(vn,t,[D4,D4+6,D5],2.5,1.,g=.5)
if __name__=='__main__':
    x=m.hall(CUT); x=sosfilt(butter(2,28,'high',fs=SR,output='sos'),x,axis=0); x=master(x*.80,.92); sf.write('score.wav',x,SR); e=lambda a,b:20*np.log10(np.sqrt((x[int(a*SR):int(b*SR)]**2).mean())+1e-9)
    for n,a,b in (('over the works',0,A0),('burst',A0,A0+1),('his tune',A0+1.3,L[1]),('I am',L[1],L[2]-.1),('Unimpressed',L[2]+.1,L[2]+1.3),('every clan',L[3],L[4]-.1),('no matter',L[4]+.2,L[5]-.1),('time to',L[5],L[5]+1.8),('send out',L[6],C0-.8),('radio off',C0-.3,C0+.5),('lights',C0+.5,C0+1.5),('latches',C0+3.1,C0+5.1),('roof',C0+5.3,C0+7),('roof 2',C0+7.5,C0+9.3),('dark',C0+10.2,C0+11.5),('silence',C0+11.85,C0+12.1),('stone',C0+12.15,C0+12.55),('eyes',C0+12.6,C0+13.1),('engines',C0+13.5,C0+14.4),('away',C0+14.5,END)): print(f'{n:16s}{e(a,b):6.1f}')
