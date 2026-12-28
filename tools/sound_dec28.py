# GEAUX's sounds of Dec 28: music for places 2, 3, 5, 6, 7 and 8, the falling bomb, the takeoff, the level-up and the cork board's typewriter.  -> audio/mission*.mp3, art/sfx_new/*.mp3
import numpy as np, subprocess, os, re
S='/home/claude/audio/dec28/'; A='/home/claude/cockpit-commander/audio/'; F='/home/claude/cockpit-commander/art/sfx_new/'; SR=44100
def load(f,ss=0,d=None,af=None,ch=2):
    return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-ss',str(ss)]+(['-t',str(d)] if d else [])+['-i',S+f]+(['-af',af] if af else [])+['-f','f32le','-ac',str(ch),'-ar',str(SR),'-'],capture_output=True).stdout,np.float32).reshape(-1,ch).copy()
def save(x,out,br):
    x=np.clip(x,-1,1).astype(np.float32); subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ac',str(x.shape[1]),'-ar',str(SR),'-i','-','-b:a',br,out],input=x.tobytes(),check=True)
    I=re.findall(r'I:\s+(-?[\d.]+) LUFS',subprocess.run(['ffmpeg','-hide_banner','-i',out,'-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr)[-1]; print(os.path.basename(out),round(len(x)/SR,2),'s',os.path.getsize(out)//1024,'KB',I,'LUFS',flush=True); return float(I)
n=lambda t:int(round(t*SR))
def loop(k,src,a,b,start=0,splice=None):   # start = where the file begins; splice = [from, to] skips a lull on a matching beat; the last second fades into the second before a, so b -> a can't be heard
    x=load(src)/1.45; X=SR; w=np.linspace(0,1,X)[:,None]; tail=x[n(b)-X:n(b)]*(1-w)+x[n(a)-X:n(a)]*w
    if splice:
        p,q=splice; h=n(.03); v=np.linspace(0,1,2*h)[:,None]; y=np.concatenate([x[n(start):n(p)-h],x[n(p)-h:n(p)+h]*(1-v)+x[n(q)-h:n(q)+h]*v,x[n(q)+h:n(b)-X],tail]); la=a-start; lb=(p-start)+(b-q)
    else: y=np.concatenate([x[n(start):n(b)-X],tail]); la,lb=a-start,b-start
    f=n(.05 if start else .01); y[:f]*=np.linspace(0,1,f)[:,None]; I=save(y,A+f'mission{k}.mp3','96k'); g=10**((-15.85-I)/20); print(f'  m{k}: {{ a: {la:.3f}, b: {lb:.3f}, g: {g:.2f}, lvl: 1 }},')
loop(2,'timber.mp3',42.376,89.606,.93); loop(3,'daggers.mp3',18.599,143.964,2.85,[21.943,98.244]); loop(5,'aether.mp3',25.844,78.460,18.9); loop(6,'gloom.mp3',1.718,111.177); loop(7,'prodesta.mp3',1.509,106.556); loop(8,'vortex.mp3',48.483,98.685)
def fade(x,i,o): x=x.copy(); a,b=n(i),n(o); x[:a]*=np.linspace(0,1,a)[:,None]; x[-b:]*=np.linspace(1,0,b)[:,None]**1.5; return x
norm=lambda x,p=.9: x/np.abs(x).max()*p
# the third whistle, sped up to the .55 s a bomb takes to fall, and ending as it lands
w=load('whistle.mp3',17.78,1.22,'atempo=2.0,atempo=1.11',1); w=w[:n(.55)]; save(norm(fade(w,.03,.05),.8),F+'whistle.mp3','96k')
# the takeoff: the B-25 coughs into life, then the small plane's engine rises past you and away
e=load('b25.mp3',28.3,5.2,'highpass=f=45',1); e=norm(fade(e,.02,2.4),.62); p=load('flyby.mp3',0,8.2,'highpass=f=45',1); p=norm(fade(p,1.2,2.2),.85); T=np.zeros((n(7.4),1),np.float32); T[:len(e)]+=e; o=n(-1.35); q=p[-o:]; m=min(len(q),len(T)); T[:m]+=q[:m]*np.clip(np.linspace(-.25,3.2,m),0,1)[:,None]; save(norm(fade(T,.01,1.6),.9),F+'toff.mp3','96k')
save(norm(load('flyby.mp3',2.2,5.2,None,1)*np.concatenate([np.linspace(0,1,n(1.0)),np.ones(n(5.2)-n(3.4)),np.linspace(1,0,n(2.4))])[:len(load('flyby.mp3',2.2,5.2,None,1)),None],.85),F+'flyby.mp3','96k')
save(norm(load('tada.mp3',0,1.7,None,1),.85),F+'tada.mp3','96k')
# two seconds of typing from the middle, well clear of both bells
save(norm(fade(load('typew.mp3',2.72,2.1,'highpass=f=90,acompressor=threshold=-26dB:ratio=5:attack=2:release=40:makeup=8',1),.004,.12),.8),F+'tele.mp3','96k')
