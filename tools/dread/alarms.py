# GEAUX's two alarms (Dec 27) mixed four ways, timed to the three messages: a klaxon beat every 1.089 s; WARNING on beats 0-1, INCOMING on 2-4, DREADNOUGHT on beat 5
import numpy as np,subprocess,glob,os
SR=44100; O='/home/claude/r3/alarms/'; os.makedirs(O,exist_ok=True); U='/mnt/user-data/uploads/'
def rd(f,af=None): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f]+(['-af',af] if af else [])+['-ac','2','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32).reshape(-1,2).copy()
def filt(x,af): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-af',af,'-f','f32le','-'],input=x.astype(np.float32).tobytes(),capture_output=True).stdout,np.float32).reshape(-1,2).copy()
K=rd(glob.glob(U+'93ebb6be*')[0]); W=rd(glob.glob(U+'c764af3a*')[0]); K/=np.abs(K).max(); W/=np.abs(W).max()
def onsets(x,gap):
    e=np.abs(x).max(1); h=441; e=e[:len(e)//h*h].reshape(-1,h).max(1); on=[]; hi=False
    for i,v in enumerate(e):
        if v>.45 and (not on or i*h/SR-on[-1]>gap) : on.append(i*h/SR)
    return on
ko=onsets(K,.95); wo=onsets(W,2.9); BP=(ko[-2]-ko[2])/(len(ko)-4); print('klaxon beat',round(BP,4),'wail every',round((wo[-2]-wo[1])/(len(wo)-3),4)); BP=1.089
def fade(x,i=.004,o=.15): x=x.copy(); a,b=int(i*SR),int(o*SR); x[:a]*=np.linspace(0,1,a)[:,None]; x[-b:]*=np.linspace(1,0,b)[:,None]; return x
k=lambda n:fade(K[int((ko[n+2]-.012)*SR):int((ko[n+2]+1.05)*SR)],.003,.2)
w0=W[int((wo[1]-.01)*SR):int((wo[1]+2.95)*SR)]; TUNE=369.0/350.2   # the wail raised to sit on the klaxon's own note
w=fade(filt(w0,f'asetrate={int(SR*TUNE)},aresample={SR}'),.004,.3); wlow=fade(filt(w0,f'asetrate={int(SR*TUNE/2)},aresample={SR}')[:int(2.6*SR)],.01,.7)
def mix(parts,secs=7.6):
    m=np.zeros((int(secs*SR),2),np.float32)
    for s,b,g in parts: i=int(b*BP*SR); s=s[:len(m)-i]; m[i:i+len(s)]+=s*g
    return m
boom=rd('/home/claude/audio/sfx/src/exp_large.mp3')[:int(2.6*SR)]; boom=fade(boom/np.abs(boom).max(),.002,1.2)
end=fade(w[:int(1.9*SR)],.004,.9)
A=mix([(k(i),i,.62) for i in range(6)]+[(w,0,.5),(w,3,.5)])
B=mix([(k(0),0,.85),(k(1),1,.85),(w,2,.72),(k(2),4,.85),(end,5,.72),(k(3),5,.4)])
C=mix([(k(0),0,.7),(k(1),1,.78),(k(2),2,.6),(k(3),3,.6),(k(4),4,.6),(w,2,.3),(w[:int(1.0*SR)],4,.4),(k(5),5,.6),(end,5,.5),(wlow,5,.45),(boom,5,.7)])
low=lambda x,st:filt(x,f'asetrate={int(SR*2**(st/12))},aresample={SR},atempo={2**(-st/12):.5f}')
D=low(C,-4)[:len(C)]; D=filt(D/np.abs(D).max(),'highpass=f=190,lowpass=f=3300,acompressor=threshold=0.3:ratio=3,aecho=0.8:0.6:85|230:0.32|0.2')[:len(C)]
b2=boom*.45; i=int(5*BP*SR); D[i:i+len(b2)]+=b2[:len(D)-i]
for n,x in (('A-together',A),('B-back-and-forth',B),('C-build',C),('D-build-deep-loudspeaker',D)):
    x=fade(np.tanh(x*1.15),.003,.6); rms=np.sqrt((x**2).mean()); x*=.17/rms; x=np.tanh(x/.95)*.95 if np.abs(x).max()>.95 else x; print(n,'peak',round(float(np.abs(x).max()),2),'rms',round(float(np.sqrt((x**2).mean())),3),len(x)/SR)
    subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-b:a','160k',O+n+'.mp3'],input=x.astype(np.float32).tobytes())
    subprocess.run(['ffmpeg','-v','error','-y','-i',O+n+'.mp3','-lavfi','showspectrumpic=s=700x200:legend=0:stop=5000',O+n+'.png'])
