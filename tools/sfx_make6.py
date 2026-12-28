# The last three sounds from GEAUX's own files (Dec 28): swiping between Hangar bays, an enemy fighter diving in, the whole squad arriving.  -> art/sfx_new/*.mp3
import numpy as np, subprocess, os
S='/home/claude/audio/sfx/src/'; O=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/art/sfx_new/'; SR=44100
def load(f,a,d): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-ss',str(a),'-t',str(d),'-i',S+f,'-af','highpass=f=50','-f','f32le','-ac','1','-ar',str(SR),'-'],capture_output=True).stdout,np.float32).copy()
def speed(x,r0,r1): p=np.cumsum(np.linspace(r0,r1,int(len(x)/((r0+r1)/2)))); p=p[p<len(x)-1]; return np.interp(p,np.arange(len(x)),x)   # pitch slides from r0 to r1, the way a passing plane's does
def fade(x,i,o): x=x.copy(); a,b=int(i*SR),int(o*SR); x[:a]*=np.linspace(0,1,a); x[-b:]*=np.linspace(1,0,b)**1.5; return x
norm=lambda x,p: x/np.abs(x).max()*p
def save(x,k): subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ac','1','-ar',str(SR),'-i','-','-b:a','96k',O+k+'.mp3'],input=x.astype(np.float32).tobytes(),check=True); print(k,round(len(x)/SR,2),'s',round(float(np.sqrt((x**2).mean())),3))
save(norm(fade(load('whoosh.mp3',20.33,.52),.03,.14),.8),'swipe')
save(norm(fade(speed(load('fly3.mp3',4.9,2.9),1.75,1.3),.25,.7),.85),'dive')
a,b=speed(load('fly2.mp3',2.2,4.4),1.04,.98),speed(load('fly3.mp3',4.6,4.4),1.0,.93); n=min(len(a),len(b)); save(norm(fade(a[:n]*1.1+b[:n],.5,1.8),.88),'form')
