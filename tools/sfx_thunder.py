import sys; sys.path.insert(0,'/home/claude/score'); from bosses import *; from mage_fx import up,ga,bp,lp,n1,sm,noise; import soundfile as sf
def th(seed,f1,f2,c):
    np.random.seed(seed); N=int(3.6*SR); o=np.zeros((N,2),np.float32)
    def add(x,t,g): i=int(t*SR); k=min(len(x),N-i); o[i:i+k]+=x[:k]*g
    add(lp(one(up('huge-explosion'),3.6,f1,1.8),420),.05,1.4); add(lp(one(up('large-explosion'),3.,f2,1.4),260),.22,1.3)
    z=np.arange(int(.9*SR))/SR; en=sum(gg*np.minimum(1,np.clip(z-t0,0,9)/.004)*np.exp(-np.clip(z-t0,0,9)*k)*(z>=t0) for t0,gg,k in c); add(n1(bp(noise(.9),500,5000))*en[:,None],0,.16)
    o*=(1-sm(2.4,3.6,np.arange(N)/SR))[:,None]; o/=abs(o).max()/.9; return o
sf.write('/tmp/thun1.wav',th(1,.42,.36,((0,1.,16),(.055,.6,13),(.13,.75,9),(.27,.35,6))),SR); sf.write('/tmp/thun2.wav',th(2,.34,.30,((.02,.4,9),(.16,.5,7))),SR)
