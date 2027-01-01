# One theme per boss, each built from what that boss is, played by the same orchestra as the Dark Mage's opening. Every one loops without a seam. bosses.py [name ...] -> out/<name>.wav + .mp3
import sys,os; from orch import *; os.makedirs('out',exist_ok=True)
hn=I('Brass/F Horn/sus/*',12,-.35,.6,.45,.9); hns=I('Brass/F Horn/stac/*',12,-.35,.6,.45,.9); tb=I('Brass/Tenor Trombone/sus/*',12,.3,.6,.35); tbs=I('Brass/Tenor Trombone/stac/*',12,.3,.6,.35); tu=I('Brass/Tuba/sus/*',12,.15,.6,.35); tus=I('Brass/Tuba/stac/*',12,.15,.6,.35); tp=I('Brass/Trumpet/sus/*',12,.1,.5,.45,.7); tps=I('Brass/Trumpet/stac/*',12,.1,.5,.45,.7)
vn=I('Strings/Violin Section/Trem/*',12,-.5,.9,.4,.8); va=I('Strings/Viola Section/trem/*',12,.2,.9,.4,.8); vc=I('Strings/Cello Section/trem/*',12,.45,.9,.35,.9); vcs=I('Strings/Cello Section/spic/*',12,.4,.8,.3,1.,.02); vas=I('Strings/Viola Section/spic/*',12,-.1,.8,.3,.8,.02); vns=I('Strings/Violin Section/Spic/*',12,-.5,.8,.3,.7,.02); vnv=I('Strings/Violin Section/susVib/*',12,-.5,.9,.4,.85)
vcv=I('Strings/Cello Section/susvib/*',12,.4,.9,.35); vcp=I('Strings/Cello Section/pizzT/*',12,.4,.7,.35); cb=I('Strings/Solo Contrabass/SusVib/*',12,.55,.5,.25,1.1); cbs=I('Strings/Solo Contrabass/Spic/*',12,.55,.5,.25,1.1,.02); bn=I('Woodwinds/Bassoon/sus/*',12,-.1,.4,.35,.8); bns=I('Woodwinds/Bassoon/stac/*',12,-.1,.4,.35,.8); cl=I('Woodwinds/Clarinet/susLong/*',12,-.2,.4,.4,.7); hp=I('Strings/Harp/*',0,-.6,.6,.45,.7)
G='VSCO 1 Percussion/varMetal/Gong/'; CY='VSCO 1 Percussion/varMetal/Cymbals/'; BDR='VSCO 1 Percussion/drums/bass/'; GI='VSCO 1 Percussion/drums/other/ethnic/giant/'; M1='Miscellania Raw/Misc 1/'; PC='Percussion/'
NM={'C':0,'D':2,'E':4,'F':5,'G':7,'A':9,'B':11}
def P(s):   # "D3" -> 50, flats as b, sharps as #
    return NM[s[0]]+12*(int(s[-1])+1)+(1 if '#' in s else -1 if 'b' in s[1:] else 0)
class Song:
    def __init__(s,bpm,beats,tail=3.5): s.q=60/bpm; s.n=beats; s.L=beats*s.q; s.m=Mix(s.L+tail); s.tail=tail
    def t(s,b): return b*s.q
    def one(s,f,b,g,pan=0,w=.6,wet=.35,d=None,r=1.,fade=.4): s.m.put(one(f,d,r,fade),s.t(b),g,pan,w,wet)
    # a line: "D3:1 F3+A3:.5 -:2"  (+ = together, - = rest, ' after the length = accent, ~ = joined to the next)
    def line(s,ins,b,txt,v=.7,g=.6,o=0,gate=.92,rep=1,swell=None,att=.01,rel=.12):
        for _ in range(rep):
            for w in txt.split():
                k,d=w.split(':'); acc="'" in d; leg='~' in d; d=float(eval(d.strip("'~")))
                if k!='-':
                    for n in k.split('+'): s.m.note(ins,s.t(b),P(n)+12*o,s.t(d)*(1.02 if leg else gate),min(1,v*(1.25 if acc else 1)),g=g*(1.3 if acc else 1),swell=swell,att=att,rel=rel)
                b+=d
        return b
    def org(s,b,notes,d,g,ped=False,att=.06,swell=None):
        for n in notes.split('+'):
            k=P(n); i=max(1,min(round((k-24)/3)*3+1,31 if ped else 61)); r=2**((k-23-i)/12); a=one(f"Keys/Organ/Loud/Rode_{'Pedal' if ped else 'Man3Open'}_{i:02d}.wav",rate=r); a=a/rms(a)*.1; D=s.t(d); a=long(a,int((D+.35)*SR)).copy(); N=len(a); e=np.ones(N); x=int(att*SR); e[:x]=np.linspace(0,1,x); q=int(D*SR); e[q:]*=np.linspace(1,0,N-q)**1.5
            if swell: e[:q]*=swell[0]+(swell[1]-swell[0])*np.linspace(0,1,q)**2; e[q:]*=swell[1]
            s.m.put((a*e[:,None]).astype(np.float32),s.t(b),g,0,1.,.5)
    def timp(s,b,n,v=.8,g=1.):   # any note: the nearest drum, tuned to it. recorded pitch classes: 2 = 10.5, 3 = 1.3, 4 = 4, 5 = 6.1
        pc=P(n+'2' if len(n)<3 and not n[-1].isdigit() else n)%12; k,r=min(((k,((pc-p+6)%12)-6) for k,p in ((2,10.5),(3,1.3),(4,4.),(5,6.1))),key=lambda z:abs(z[1])); s.m.put(one(f'{PC}Timpani/Timpani{k}_Hit_v{4 if v>.6 else 3 if v>.3 else 1}_rr{1+int(b*4)%2}_Sum.wav',rate=2**(r/12)),s.t(b),g*v*1.1,-.15,.6,.35)
    def roll(s,b,d,n,g0,g1):
        pc=P(n+'2')%12; k,r=min(((k,((pc-p+6)%12)-6) for k,p in ((2,10.5),(3,1.3),(4,4.),(5,6.1))),key=lambda z:abs(z[1])); a=one(f'{PC}Timpani/Rolls/Timpani{k}_Roll_v{4 if k==5 else 5}_rr1_Sum.wav',s.t(d)+.1,2**(r/12),.08); s.m.put(a*np.linspace(g0**.5,g1**.5,len(a))[:,None].astype(np.float32)**2,s.t(b),1.,-.15,.6,.35)
    def cym(s,b,d,g): a=one(CY+'susp/susp_hit_softmall_roll4_fff_long.wav',s.t(d),1.,.05); s.m.put(a*(np.linspace(0,1,len(a))**2.4)[:,None].astype(np.float32),s.t(b),g,.2,.9,.4)
    def crash(s,b,g=.5): s.one(CY+'clash/crash_hit_fff_loose.wav',b,g,.35,.9,.4,3.2,1.,2)
    def bd(s,b,g=.9): s.one(BDR+('bdrum_fff_1.wav' if g>.8 else 'bdrum_ff_1.wav'),b,g,0,.5,.3)
    def big(s,b,g=.7,soft=False): s.one(GI+('mallet/EthnicLargeMallet_hit_mf_1.wav' if soft else 'sticks/EthnicLargeSticks_hit_fff_1.wav'),b,g,.1,.6,.4)
    def sn(s,b,g=.3): s.one(PC+f'Snare2-HitSN_v5_rr{1+int(b*4)%2}_Sum.wav',b,g,-.15,.5,.28,.6)
    def snr(s,b,d,g0,g1): a=one(PC+'Snare2-rollSN_v5_rr1_Sum.wav',s.t(d),1.,.04); s.m.put(a*np.linspace(g0,g1,len(a))[:,None].astype(np.float32),s.t(b),1.,-.15,.5,.3)
    def iron(s,b,g=.3,r=.62,k=None): s.one(f'{M1}metal_hit{k}.wav' if k else PC+'Anvil_Hit1_v3_Sum.wav',b,g,.3,.6,.4,1.6,r,.8)
    def log(s,b,lo=True,g=.5,v=3): s.one(PC+f"LogDrum{'Lo' if lo else 'Hi'}_MedM_v{v}_rr{1+int(b*4)%2}_Sum.wav",b,g,-.3 if lo else .35,.6,.35)
    def done(s,name,T=2.2,drive=1.,wet=.9,lo=30):
        s.m.N=s.m.N; x=s.m.hall((),T=T,g=wet); n=int(s.L*SR); y=x[:n].copy(); z=x[n:n*2]; y[:len(z)]+=z   # the last bar rings on into the first
        y=np.concatenate([y[-SR:],y,y[:SR]]); y=sosfilt(butter(2,lo,'high',fs=SR,output='sos'),y,axis=0); p=sosfilt(butter(2,180,'high',fs=SR,output='sos'),y,axis=0); r=np.sqrt((p**2).mean()); y=master(y*(10**(-17/20)/r)*drive,.92); y=y[SR:SR+n]
        pre,post=y[-int(.25*SR):],y[:int(.35*SR)]; f=np.concatenate([pre,y,post]); sf.write(f'out/{name}.wav',f,SR); os.system(f'ffmpeg -y -v error -i out/{name}.wav -b:a 160k out/{name}.mp3'); e=[round(20*np.log10(np.sqrt((y[int(i*n/8):int((i+1)*n/8)]**2).mean())+1e-9),1) for i in range(8)]; print(f'{name:13s} loop .25 to {.25+n/SR:.3f}  {e}  seam jump {np.abs(y[0]-y[-1]).max():.3f}')

# ---- THE DREADNOUGHT: a city block with engines. C minor, a slow boot-heavy march, tuba and low trombones stepping, horns calling over it
def dreadnought():
    s=Song(100,64); 
    for bar in range(16):
        b=bar*4; r=['C','C','Ab','G'][bar//1%4] if bar<8 else ['C','Eb','F','Ab','C','Db','G','G'][bar-8]; up={'C':'G','Ab':'Eb','G':'D','Eb':'Bb','F':'C','Db':'Ab'}[r]; lo=f'{r}2' if r in('C','D','Db','Eb','F') else f'{r}1'; hi=f'{up}2'
        s.line(tus,b,f"{lo}:1' {hi}:1 {lo}:.5 {lo}:.5 {hi}:1",.8,.75); s.line(cbs,b,f"{lo}:1' {hi}:1 {lo}:.5 {lo}:.5 {hi}:1",.8,.7); s.line(vcs,b,' '.join([f"{lo}:.5"]*8),.55,.5,1)
        s.bd(b,1.); s.bd(b+2,.7); s.timp(b,r,.8); s.timp(b+2.5,up,.5); s.timp(b+3,up,.65)
        for x in (1,1.5,1.75,3,3.25,3.5,3.75): s.sn(b+x,.20+.14*(x in(1,3)))
        if bar>=4: s.iron(b+1,.16); s.iron(b+3,.16)
        s.line(tbs,b,f"-:1 {lo}+{hi}:.5 -:1.5 {lo}+{hi}:.5 -:.5",.7,.5,1)
    th="C4:1.5' G3:.5 C4:1 D4:1 Eb4:2~ D4:1 C4:1 Ab3:1.5' C4:.5 Eb4:1 D4:1 B3:3~ -:1"
    s.line(hn,8,"C4:1.5' G3:.5 C4:1 D4:1 Eb4:2~ D4:1 C4:1",.7,.55); s.line(hn,16,th,.8,.62); s.line(tb,16,th,.6,.38,-1)
    th2="G4:1.5' C4:.5 G4:1 Ab4:1 G4:2~ F4:1 Eb4:1 F4:1.5' Ab4:.5 C5:1 Ab4:1 Ab4:2~ G4:1 F4:1 Eb4:1.5' C4:.5 Eb4:1 G4:1 F4:2 Ab4:1 F4:1 G4:3~ F4:1 D4:2' B3:2'"
    s.line(hn,32,th2,.95,.62); s.line(tp,32,th2,.8,.5); s.line(tb,32,th2,.85,.5,-1)
    for b,c in ((32,'C3+Eb3+G3'),(36,'Eb3+G3+Bb3'),(40,'F3+Ab3+C4'),(44,'Ab3+C4+Eb4'),(48,'C3+Eb3+G3'),(52,'Db3+F3+Ab3'),(56,'G3+B3+D4'),(60,'G3+B3+F4')): s.line(va,b,c+':4',.8,.38,att=.1); s.line(vn,b,c+':4',.8,.32,1,att=.1); s.org(b,c,4,.16)
    for b in (0,16,32,48): s.crash(b,.45 if b else .6)
    s.one(G+'gong_hit_ff.wav',0,.5,-.3,.9,.4,5,1.,2.5); s.cym(28,4,.6); s.roll(30,2,'G',.05,.6); s.cym(60,4,.7); s.snr(60,4,.05,.42); s.roll(60,4,'G',.05,.7); s.done('dreadnought')

# ---- TIMBERWATCH: the hunt. G minor in a galloping six, log drums under the trees, horns answering each other in fifths
def timberwatch():
    s=Song(184,96)   # six quick beats to the bar, 16 bars
    for bar in range(16):
        b=bar*6; r=['G','G','Eb','D','G','Bb','C','D'][bar%8]; lo=f'{r}2' if r in('C','D','Eb') else f'{r}1' if r!='Bb' else 'Bb1'; f={'G':'D','Eb':'Bb','D':'A','Bb':'F','C':'G'}[r]; hi=f'{f}{3 if r in("G","Bb","C") and f in("D","F") else 2 if f!="G" else 2}'
        s.line(cbs,b,f"{lo}:1' -:1 {lo}:1 {lo}:1' -:1 {hi[0]+hi[1:-1]}2:1",.8,.8); s.line(vcp,b,f"{lo}:1' -:1 {lo}:1 {lo}:1' -:1 {lo}:1",.8,.65,1)
        t3={'G':('G3','Bb3','D4'),'Eb':('G3','Bb3','Eb4'),'D':('F#3','A3','D4'),'Bb':('F3','Bb3','D4'),'C':('G3','C4','Eb4')}[r]; s.line(vas,b,' '.join(f'{t3[i%3]}:.5' for i in (0,1,2,1,0,1,2,1,0,1,2,1)),.5+.2*(bar>7),.42); bar>7 and s.line(vns,b,' '.join(f'{t3[i%3]}:.5' for i in (2,1,0,1,2,1,2,1,0,1,2,1)),.7,.38,1)
        for x,l,g in ((0,1,.75),(1,0,.3),(2,0,.42),(3,1,.65),(4,0,.3),(4.5,0,.34),(5,0,.5)): s.log(b+x,bool(l),g*.8)
        s.big(b,.5); s.timp(b,r,.7); s.timp(b+3,r,.5); bar%2 and s.timp(b+5,'D',.55)
        if bar>7: s.bd(b,.8); s.bd(b+3,.55); s.sn(b+2,.16); s.sn(b+5,.24)
    a="G3:2' D4:1 G4:3~ -:0 F4:1 D4:1 Bb3:1 C4:3~ Bb3:2' Eb4:1 G4:3~ F#4:1 D4:1 A3:1 D4:3~"; s.line(hns,24,"G3+D4:1' G3+D4:1 G3+D4:1 G3+D4:3'",.9,.5); s.line(hn,0,a,.7,.6); s.line(tb,26,"G2+D3:3 -:1",.5,.3)
    s.line(hn,30,"F4:2' D4:1 Bb3:3 G4:2' Eb4:1 C4:3 A4:1 G4:1 F#4:1 D4:3",.8,.6); c="G4:2' A4:1 Bb4:3~ A4:1 G4:1 F4:1 D4:3~ G4:2' Bb4:1 Eb5:3~ D5:1 C5:1 A4:1 F#4:3~ G4:2' D5:1 D5:3~ F5:1 D5:1 Bb4:1 F4:3 Eb5:2' D5:1 C5:1 Bb4:1 G4:1 A4:3' F#4:3'"
    s.line(tp,48,c,.8,.5); s.line(hn,48,c,.9,.55,-1) ; s.line(vnv,48,c,.7,.42,att=.05)
    for i,(ch) in enumerate(('G2+D3','G2+D3','Eb3+Bb3','D3+A3','G2+D3','Bb2+F3','C3+G3','D3+A3')): s.line(tbs,48+i*6,f"{ch}:1' -:1 {ch}:1 {ch}:2' -:1",.85,.5); s.line(tus,48+i*6,f"{ch.split('+')[0]}:1' -:2 {ch.split('+')[0]}:1 -:2",.9,.6,-1 if ch[0] in 'DEC' else 0)
    for b in (0,48): s.crash(b,.5); 
    s.crash(72,.35); s.cym(42,6,.6); s.roll(45,3,'D',.05,.6); s.cym(90,6,.6); s.roll(90,6,'D',.03,.65); s.done('timberwatch')

# ---- DRAKKEN: a longship the size of a battleship. D, bare fifths, the whole crew pulling on one oar stroke
def drakken():
    s=Song(92,64)
    for bar in range(16):
        b=bar*4; r,f={0:('D','A'),1:('D','A'),2:('C','G'),3:('D','A'),4:('F','C'),5:('G','D'),6:('A','E'),7:('D','A')}[bar%8] if bar>=8 else (('D','A') if bar%4!=2 else ('C','G')); lo=f'{r}2' if r in 'DCF' else f'{r}1'; fi=f'{f}2' if r in 'DC' or f in 'DE' else f'{f}3'
        s.line(cb,b,f'{lo}:4',.7,.6,att=.08); s.line(vcv,b,f'{lo}+{fi}:4',.7,.45,att=.08); s.line(tu,b,f"{lo}:1.5' -:.5 {lo}:1.5 -:.5",.8,.6)
        s.big(b,1.); s.bd(b,1.); s.big(b+1.5,.45); s.big(b+2,.8); s.bd(b+2,.6); s.big(b+3,.35); s.big(b+3.5,.5); s.timp(b,r,.75); s.timp(b+3.5,f,.5)
        s.one(M1+'chain_grind.wav',b+.02,.10,-.5,.7,.4,.6,.6,.3); s.iron(b+2,.13+.07*(bar>7),.5)
        s.line(tbs,b,f"{lo}+{fi}:.5' -:1.5 {lo}+{fi}:.5' -:1 {lo}+{fi}:.5",.9,.6)
        if bar>=4: s.line(vcs,b,' '.join([f"{lo}:.5" if i%4 else f"{lo}:.5'" for i in range(8)]),.6,.5,1); s.line(vas,b,' '.join([f"{fi}:.25"]*16),.5,.3,1)
    th="D4:1.5' E4:.5 F4:1 D4:1 A3:2~ C4:1 D4:1 E4:1.5' C4:.5 G3:1 C4:1 D4:3~ -:1"; s.line(hn,8,"D4:3~ C4:1 D4:3~ A3:1",.6,.5); s.line(hn,16,th,.85,.68); s.line(tb,16,th,.7,.42,-1)
    t2="A4:1.5' G4:.5 F4:1 E4:1 D4:2~ F4:1 A4:1 G4:1.5' E4:.5 C4:1 E4:1 D4:2~ E4:1 F4:1 A4:1.5' G4:.5 F4:1 C5:1 B4:2~ G4:1 D4:1 C#4:1.5' E4:.5 A4:1 G4:1 D4:3~' -:1"
    s.line(hn,32,t2,1.,.72); s.line(tp,32,t2,.8,.44); s.line(tb,32,t2,.9,.55,-1); s.line(vnv,32,t2,.8,.45,1,att=.05)
    for b,c in zip(range(32,64,4),('D3+A3+D4','D3+A3+F4','C3+G3+E4','D3+A3+D4','F3+C4+A4','G3+D4+B4','A2+E3+C#4','D3+A3+D4')): s.line(va,b,c+':4',.8,.34,att=.08); s.org(b,c,4,.15); s.org(b,c.split('+')[0].replace('3','2'),4,.4,True)
    for b in (0,32): s.crash(b,.55); s.one(G+'gong_hit_ff.wav',b,.5,-.3,.9,.4,5,.9,2.5)
    s.crash(48,.4); s.cym(28,4,.6); s.roll(28,4,'A',.03,.6); s.cym(61,3,.5); s.roll(61,3,'A',.03,.5); s.done('drakken')

# ---- WARPATH: a train that won't stop. E minor, sixteenth notes that never let up, hammers on the offbeat, its whistle in the brass
def warpath():
    s=Song(146,80)
    for bar in range(20):
        b=bar*4; r=['E','E','E','F','E','E','G','F#'][bar%8] if bar<12 else ['A','A','C','B','E','G','C','B'][bar-12]; lo={'E':'E2','F':'F2','G':'G2','F#':'F#2','A':'A1','C':'C2','B':'B1'}[r]; L=P(lo); N=lambda k:['C','C#','D','D#','E','F','F#','G','G#','A','A#','B'][k%12]+str(k//12-1); f,o,m3=N(L+7),N(L+12),N(L+(3 if r in 'EAF#' else 4))
        pat=[lo,lo,o,lo,lo,f,lo,o]*2; s.line(vcs,b,' '.join(f"{k}:.25{chr(39) if i%4==0 else ''}" for i,k in enumerate(pat)),.7,.55); s.line(vas,b,' '.join(f"{k}:.25" for k in pat),.6,.42,1); s.line(cbs,b,f"{lo}:.5' {lo}:.5 "*4,.85,.72); bar>=8 and s.line(vns,b,' '.join(f"{[o,f,m3,f][i%4]}:.25" for i in range(16)),.7,.36,2 if L<40 else 1)
        for x in range(4): s.bd(b+x,.75 if x%2==0 else .45); s.one(PC+'BrakeDrum1_Hammer_v3_Sum.wav',b+x+.5,.16+.06*(bar>7),.35,.5,.3,.8,.7,.4)
        for x in (.25,.75,1.25,1.75,2.25,2.75,3.25,3.75): s.sn(b+x,.08)
        s.sn(b+1,.3); s.sn(b+3,.34); s.timp(b,r,.7); s.timp(b+2.5,r,.5)
        if bar>=4: s.line(tbs,b,f"{lo}+{f}:.5' -:.25 {lo}+{f}:.25 -:.5 {lo}+{f}:.5 -:.5 {lo}+{f}:.5' -:1",.9,.62); s.line(tus,b,f"{lo}:.5' -:1 {lo}:.5 -:.5 {lo}:.5 -:1",.9,.7)
    w="E4+G4+C5+D5:1.5' -:.5 E4+G4+C5+D5:2.5~'"   # the whistle
    for b in (12,44): s.line(tp,b,w,.95,.34); s.line(hn,b,"E4+G4:1.5' -:.5 E4+G4:2.5'",.9,.34)
    a="E4:1' G4:.5 B4:1.5~ A4:.5 G4:.5 F#4:1' G4:.5 E4:2.5~ E4:1' G4:.5 B4:1.5~ C5:.5 B4:.5 C5:1.5' A4:.5 F4:2"; s.line(hn,16,a,.85,.58); s.line(tb,16,a,.7,.38,-1); s.line(hn,32,"B4:1' C5:.5 B4:1.5~ G4:.5 E4:.5 G4:1' A4:.5 F#4:2.5~ G4:1' B4:.5 D5:1.5~ B4:.5 G4:.5",.9,.56)
    c="A4:1.5' C5:.5 E5:1 C5:1 E5:3~ D5:1 C5:1.5' E5:.5 G5:1 E5:1 D#5:2~ B4:2 B4:1.5' E5:.5 G5:1 F#5:1 G5:2~ D5:2 E5:1.5' C5:.5 G4:1 C5:1 D#5:2' F#5:2'"; s.line(tp,48,c,.9,.55); s.line(hn,48,c,.95,.58,-1); s.line(vnv,48,c,.8,.45,att=.04)
    for b in (0,16,48,64): s.crash(b,.45)
    s.cym(44,4,.6); s.snr(46,2,.05,.4); s.roll(44,4,'B',.03,.6); s.cym(76,4,.6); s.snr(76,4,.04,.4); s.done('warpath',T=1.7)

# ---- TONITRUS: a cathedral with guns. B minor in three, the church organ on top of the clouds, thunder under it
def tonitrus():
    s=Song(126,96)
    H=[('B','D','F#'),('G','B','D'),('D','F#','A'),('A','C#','E'),('E','G','B'),('B','D','F#'),('C','E','G'),('F#','A#','C#')]
    for bar in range(32):
        b=bar*3; r,m,f=H[(bar//2)%8]; lo=r+('1' if r in('G','A','A#','B','F#') else '2'); 
        ar=[f'{r}{4 if r in("C","D","E","F#") else 3}',f'{m}4',f'{f}{4 if f not in("D","E","C#") or r in("C","D") else 5}']; s.line(vns,b,' '.join(f'{ar[i%3]}:.5' for i in (0,1,2,1,2,1)),.5+.25*(bar>15),.42,0 if bar<16 else 1); s.line(vas,b,' '.join(f'{ar[i%3]}:.5' for i in (2,1,0,1,0,1)),.5+.2*(bar>15),.36)
        s.line(cbs,b,f"{lo}:1' -:1 {lo}:1",.75,.65); s.line(vcp,b,f"{lo}:1' {lo}:1 {lo}:1",.7,.5,1)
        if bar%2==0: s.org(b,lo,6,.55+.25*(bar>15),True); s.org(b,f'{r}3+{m}{3 if r in("B","G","D","A","E") and m not in("D","C#","B") or m in("E","F#","G") else 3}+{f}3',6,.14+.10*(bar>15)); s.line(tu,b,f'{lo}:5.5',.7,.4+.2*(bar>15))
        s.timp(b,r,.7); bar%4==3 and s.roll(b,3,r,.04,.5)
        if bar>=8: s.bd(b,.8 if bar>15 else .5); s.big(b+2,.35)
        if bar%2==0 and bar<16: s.line(hp,b,f'{r}5:.5 {m}5:.5 {f}5:1 -:1',.6,.35)
        bar%4==0 and s.one(f'{PC}Triangle6-HitFM_v2_rr1_Sum.wav',b,.10,.5,.5,.6)
    th="F#4:2' B4:1 A4:3~ G4:2' B4:1 D5:3~ A4:2' D5:1 F#5:3~ E5:2 C#5:1 A4:3~ G4:2' B4:1 E5:3~ D5:2 C#5:1 B4:3~ G4:2' C5:1 E5:3~ C#5:3' A#4:3'"
    s.line(hn,0,"F#4:5~ -:1 G4:5~ -:1 A4:5~ -:1 E4:5~ -:1 G4:5~ -:1 F#4:5~ -:1 G4:5~ -:1 C#4:5~ -:1",.45,.34,att=.15); s.line(hn,24,"G4:2' B4:1 E5:3~ D5:2 C#5:1 B4:3~ G4:2' C5:1 E5:3~ C#5:3' A#4:3'",.75,.48,-1)
    s.line(tp,48,th,.9,.55); s.line(hn,48,th,1.,.66,-1); s.line(tb,48,th,.8,.42,-1); s.line(vnv,48,th,.9,.5,att=.05); s.line(vn,48,th,.8,.30,1)
    for i,(r,m,f) in enumerate(H): s.line(tbs,48+i*6,f"-:2 {r}{2 if r in('C','D','E','F#') else 2}+{f}3:1 {r}2+{f}3:1' -:1 {r}2+{f}3:1",.8,.36)
    for b in (0,48,72): s.crash(b,.5)
    s.one(G+'gong_hit_ff.wav',48,.5,-.3,.9,.4,6,.85,3); s.cym(42,6,.7); s.roll(42,6,'F#',.03,.7); s.cym(90,6,.6); s.roll(90,6,'F#',.03,.6); s.done('tonitrus',T=3.0,wet=1.05)

# ---- DOOMTOOTH: what's under you. F sharp, low and patient, long gaps where nothing moves, then all of it at once
def doomtooth():
    s=Song(84,64)
    lurk=["F#1:1.5~ C2:.5 B1:1 -:1","F#1:1.5~ C2:.5 D2:.5 B1:1 -:.5","F#1:1.5~ C2:.5 B1:1 A1:.5 -:.5","G1:2~ F#1:1' -:1"]
    for bar in range(8):
        b=bar*4; s.line(cb,b,lurk[bar%4],.7,.85,gate=.98); s.line(bn,b,lurk[bar%4],.7,.5,1,gate=.98); s.line(vcp,b,lurk[bar%4].replace('~',''),.6,.42,1); bar>=4 and (s.line(tu,b,lurk[bar%4],.7,.5,1), s.line(vc,b,'F#2+C3:4',.5,.26+.05*(bar-4),att=.3))
        s.big(b,.5,True); s.big(b+.5,.32,True); bar%2 and s.timp(b+3,'F#',.4); bar%2==0 and s.one(G+f'gong_scrape_{1+bar//2%3}.wav',b+2.4,.10,(-.7,.7)[bar//2%2],.9,.7,3,.6,1.6)
        s.line(vn,b,['F#5+G5:3.5','C6:3.5','F5+F#5:3.5','-:4'][bar%4],.3,.11,att=.6); s.one(f'{M1}metal_hit{(9,2,14,5)[bar%4]}.wav',b+1.5,.05,(.7,-.6)[bar%2],.7,.9,1.5,.5,1)
    s.line(cl,16,"F#3:1 A3:.5 C4:1.5~ B3:1 D4:1 C4:.5 A3:1.5~ -:1",.6,.4); s.line(cl,24,"F#3:1 A3:.5 C4:1.5~ Eb4:1 D4:1.5 B3:.5 G3:2",.7,.45)
    s.cym(28,4,.7); s.roll(28,4,'F#',.02,.75); s.line(tb,28,"F#2+C3:2 G2+C#3:2",.6,.45,swell=(.2,1.1))
    for bar in range(8):   # he comes up
        b=32+bar*4; r=['F#','F#','D','G','F#','A','C','G'][bar]; lo=r+('1' if r in('F#','G','A') else '2'); L=P(lo); N=lambda k:['C','C#','D','D#','E','F','F#','G','G#','A','A#','B'][k%12]+str(k//12-1); tt,o=N(L+6),N(L+12)
        for x in (0,.75,1.5,2,2.75,3.5): s.line(tus,b+x,f'{lo}:.4',.95,.8); s.line(tbs,b+x,f'{o}+{N(L+18)}:.4',.95,.6); s.bd(b+x,.85 if x in(0,2) else .55); s.timp(b+x,r,.75 if x in(0,2) else .5)
        s.line(vcs,b,' '.join(f"{[lo,lo,tt,lo][i%4]}:.25" for i in range(16)),.85,.55,1); s.line(vas,b,' '.join(f"{[lo,tt,lo,o][i%4]}:.25" for i in range(16)),.8,.42,2); s.line(cbs,b,' '.join([f"{lo}:.5"]*8),.9,.75); s.org(b,lo,4,.7,True); s.iron(b+1,.2,.5); s.iron(b+3,.24,.5); s.sn(b+1,.28); s.sn(b+3,.32)
    c="F#4:1.5~' C5:.5 B4:1 A4:1 C5:2.5~ B4:.5 A4:1 A4:1.5' D5:.5 F#5:1 D5:1 C#5:2~ B4:1 G4:1 F#4:1.5~' C5:.5 D5:1 C5:1 E5:2.5~ D#5:.5 C5:1 C5:1.5' E5:.5 G5:1 F#5:1 D5:2' B4:1 G4:1"; s.line(hn,32,c,1.,.7,-1); s.line(tp,32,c,.8,.44); s.line(tb,32,c,.9,.5,-1); s.line(vn,32,c,.9,.42,1)
    s.crash(32,.6); s.one(G+'gong_hit_fff.wav',32,.7,-.3,.9,.4,6,.8,3); s.crash(48,.45); s.one(G+'gong_hit_f.wav',62,.25,-.3,.9,.6,3,.7,2); s.done('doomtooth',T=2.8)

# ---- THE SECRET WEAPON: the Dark Mage's own four notes, made into a war machine. D minor, iron on every beat, no rest anywhere
def secretweapon():
    s=Song(150,96)
    rf=["D2:.5' D2:.25 D2:.25 D2:.5 F2:.5' E2:.25 E2:.25 D2:.5 Eb2:1'","D2:.5' D2:.25 D2:.25 D2:.5 Ab2:.5' G2:.25 G2:.25 F2:.5 Eb2:1'"]
    for bar in range(24):
        b=bar*4; sh=0 if bar<8 or bar>=20 else [0,0,3,3,0,0,-4,-1,0,0,3,3][bar-8]; r=NN_[(2+sh)%12]; x=rf[bar%2]; 
        mv=lambda t:' '.join((lambda k,d:(k if k=='-' else NN_[(P(k)+sh)%12]+str((P(k)+sh)//12-1))+':'+d)(*w.split(':')) for w in t.split())
        s.line(vcs,b,mv(x),.9,.65); s.line(vas,b,mv(x),.8,.42,1); s.line(cbs,b,mv(x),.9,.72); bar>=4 and (s.line(tbs,b,mv(x),.95,.6,1),s.line(tus,b,mv(x),.95,.7))
        for q in range(4): s.bd(b+q,.85 if q==0 else .5); s.iron(b+q+.5,.15+.06*(bar>=8),.7)
        s.iron(b+1,.30,.5); s.iron(b+3,.32,.5); s.sn(b+1,.34); s.sn(b+3,.36); [s.sn(b+q,.11) for q in (.5,1.5,1.75,2.5,3.5,3.75)]; s.timp(b,r,.8); s.timp(b+2.5,r,.55); s.timp(b+3.5,NN_[(8+sh)%12],.6)
        if bar>=8: s.line(vns,b,mv(' '.join(f"{['D4','F4','Ab4','F4'][i%4]}:.25" for i in range(16))),.75,.34,1)
    mo="D4:3~' Eb4:1 D4:3~' Ab3:1 D4:2~' F4:1 Eb4:1 D4:4~'"; s.line(hn,16,mo,.9,.66); s.line(tb,16,mo,.8,.42,-1); s.org(0,'D2',8,.5,True); s.org(16,'D2',16,.5,True)
    a="D5:3~' Eb5:1 D5:2~ C5:1 Ab4:1 F5:3~' Gb5:1 F5:2~ Eb5:1 B4:1 D5:3~' F5:1 Ab5:2~ G5:1 F5:1 Bb4:2' D5:1 F5:1 C#5:2' E5:2'"; s.line(tp,32,a,.9,.5); s.line(hn,32,a,1.,.66,-1); s.line(tb,32,a,.9,.45,-1); s.line(vn,32,a,.9,.36)
    for b,c in ((32,'D3+F3+Ab3+D4'),(40,'F3+Ab3+B3+F4'),(48,'D3+F3+Ab3+D4'),(56,'Bb2+D3+F3+Bb3'),(60,'A2+C#3+E3+A3')): d=8 if b<56 else 4; s.org(b,c,d,.20); s.org(b,c.split('+')[0].replace('3','2'),d,.6,True)
    u="D5:1' Eb5:1' D5:1' Ab4:1' D5:1' Eb5:1' F5:1' Ab5:1' F5:1' Gb5:1' F5:1' B4:1' F5:1' Gb5:1' Ab5:1' B5:1'"; s.line(tps,64,u,1.,.55); s.line(hns,64,u,1.,.66,-1); s.line(tbs,64,u,1.,.5,-1); s.line(vnv,64,u,1.,.42); s.org(64,'D3+Ab3+D4',8,.24); s.org(72,'F3+B3+F4',8,.24); s.org(64,'D2',8,.7,True); s.org(72,'F2',8,.7,True)
    s.line(hn,80,"D4+Ab4:4~' D4+Ab4:3~ -:1 D4+A4:4~' C#4+G4:4~'",.8,.45,att=.05); s.line(tb,80,"D3+Ab3:4~' D3+Ab3:3~ -:1 D3+A3:4~' C#3+G3:4~'",.8,.42)
    for b in (0,16,32,48,64,72,80): s.crash(b,.45)
    s.one(G+'gong_hit_ff.wav',32,.5,-.3,.9,.4,5,.9,2.5); s.cym(28,4,.7); s.snr(28,4,.04,.42); s.roll(28,4,'A',.03,.7); s.cym(92,4,.7); s.snr(92,4,.04,.42); s.roll(92,4,'A',.03,.7); s.done('secretweapon',T=1.8)
NN_=['C','C#','D','D#','E','F','F#','G','G#','A','A#','B']
ALL=[dreadnought,timberwatch,drakken,warpath,tonitrus,doomtooth,secretweapon]
if __name__=='__main__':
    for f in ALL:
        if len(sys.argv)<2 or f.__name__ in sys.argv[1:]: f()
