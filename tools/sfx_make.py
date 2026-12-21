"""Engine loops (fighter, bomber, helicopter), the Dreadnought's arrival (two flybys layered, a little slower and lower) and its
drone loop, and the full victory fanfare for beating the game. Loops have a 0.6 s crossfade baked in before the loop end."""
import numpy as np, subprocess, os
SR=44100; os.makedirs('out',exist_ok=True)
def load(f,rate=1.0):
    af=[] if rate==1 else ['-af',f'asetrate={int(SR*rate)},aresample={SR}']
    raw=subprocess.run(['ffmpeg','-v','error','-i',f]+af+['-f','f32le','-ac','2','-ar',str(SR),'-'],capture_output=True).stdout
    return np.frombuffer(raw,np.float32).reshape(-1,2).copy()
def save(x,name,br='80k',mono=True):
    x=np.clip(x,-1,1).astype(np.float32)
    subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ac','2','-ar',str(SR),'-i','-']+(['-ac','1'] if mono else [])+['-b:a',br,'out/'+name],input=x.tobytes())
    print(name,round(len(x)/SR,2),'s',os.path.getsize('out/'+name)//1024,'KB')
def loop(x,a,b,xf=.6):
    A,B,n=int(a*SR),int(b*SR),int(xf*SR); y=x[A-n:B].copy(); w=np.linspace(0,1,n)[:,None]
    # the clip starts with the crossfade pad; its last n samples blend into its first n, then the clip is trimmed so B meets A
    y[-n:]=y[-n:]*(1-w)+y[:n]*w; return y[n:]
def norm(x,peak=.9): return x*(peak/max(1e-6,np.abs(x).max()))
f=load('src/fighter.mp3'); save(norm(loop(f,10,34)),'eng_fighter.mp3')
b=load('src/bomber.mp3'); save(norm(loop(b,1.5,21.5)),'eng_bomber.mp3')
h=load('src/heli.mp3'); save(norm(loop(h,3.6,10.4)),'eng_heli.mp3')
# Dreadnought: line the two flybys up on their loudest moment, slow them to 0.82 (bigger, lower), layer
r=.82; a=load('src/fly2.mp3',r); c=load('src/fly3.mp3',r)
pa=np.argmax(np.convolve(np.abs(a[:,0]),np.ones(4410),'same')); pc=np.argmax(np.convolve(np.abs(c[:,0]),np.ones(4410),'same'))
off=pc-pa; L=max(len(a)+max(0,off),len(c)); m=np.zeros((L,2),np.float32)
m[max(0,off):max(0,off)+len(a)]+=a*.8; m[max(0,-off):max(0,-off)+len(c)]+=c*.8
save(norm(m,.95),'dread_in.mp3',br='96k',mono=False)
# drone: the loudest 4 s around the peak, slowed further, looped
pk=max(pa,pc)+max(0,off)//2; d=load('src/fly3.mp3',.7); p2=int(np.argmax(np.convolve(np.abs(d[:,0]),np.ones(4410),'same')))
dr=loop(d,p2/SR-2.0,p2/SR+2.4,.8); save(norm(dr,.8),'dread_loop.mp3')
v=load('/home/claude/audio/src/victory.mp3'); fi=int(.02*SR); save(v,'finale.mp3',br='96k',mono=False)
