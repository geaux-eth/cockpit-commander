# Briefing Room sounds (Dec 27), cut from GEAUX's own recordings: a typewriter key, a lamp switch, a sheet of paper. Replaces the code-made beeps.
import subprocess,numpy as np,os
S='/home/claude/audio/sfx/src/'; O='/home/claude/cockpit-commander/art/sfx_new/'; SR=44100
def f(n,ss,d,af): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-ss',str(ss),'-t',str(d),'-i',S+n,'-af',af,'-f','f32le','-ac','1','-ar',str(SR),'-'],capture_output=True).stdout,np.float32).copy()
def cut(x,d,dec):   # start on the strike itself, so the sound lands with the letter
    i=int(np.argmax(np.abs(x)>np.abs(x).max()*.3)); x=x[max(0,i-40):][:int(d*SR)]; x=x*np.exp(-np.arange(len(x))/(dec*SR)); x[-200:]*=np.linspace(1,0,200); return x/np.abs(x).max()
def mix(a,b,g): n=max(len(a),len(b)); o=np.zeros(n); o[:len(a)]+=a; o[:len(b)]+=b*g; return o/np.abs(o).max()
def save(x,n,g):
    subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ac','1','-ar',str(SR),'-i','-','-c:a','libmp3lame','-b:a','96k',O+n+'.mp3'],input=(x*g).astype(np.float32).tobytes(),check=True); print(n,round(len(x)/SR,3),'s')
body=lambda r,lp,d,dec: cut(f('stamp.mp3',.54,.3,f'asetrate={int(44100*r)},aresample=44100,lowpass=f={lp}'),d,dec)
for k,(ss,r,lp) in enumerate([(0.0,.74,2600),(.2,.70,2300),(0.0,.80,2800),(.2,.77,2500)]):
    save(mix(cut(f('toggle.mp3',ss,.18,f'asetrate={int(44100*r)},aresample=44100,lowpass=f={lp},highpass=f=180'),.07,.016),body(1.1,420,.07,.02),.55),f'key{k+1}',.8)
save(mix(cut(f('toggle.mp3',0,.2,'asetrate=26000,aresample=44100,lowpass=f=3200'),.22,.05),body(.8,300,.22,.06),.8),'lamp',.85)
x=f('paper.mp3',12.2,.5,'lowpass=f=5000,highpass=f=200'); x=x[:int(.34*SR)]; e=np.minimum(1,np.arange(len(x))/600)*np.minimum(1,(len(x)-np.arange(len(x)))/5000); x=x*e; save(x/np.abs(x).max(),'sheet',.7)
