"""Cut the game's music: seamless loops with a 1 s crossfade baked in before each loop end, the win sting, and the
office radio (the hangar march through an old radio). Writes out/*.mp3."""
import numpy as np, subprocess, soundfile as sf, os
os.makedirs('out',exist_ok=True)
def load(f):
    raw=subprocess.run(['ffmpeg','-v','error','-i',f,'-f','f32le','-ac','2','-ar','44100','-'],capture_output=True).stdout
    return np.frombuffer(raw,np.float32).reshape(-1,2).copy()
def save(x,name,br='96k',mono=False):
    x=np.clip(x,-1,1).astype(np.float32)
    p=subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ac','2','-ar','44100','-i','-']+(['-ac','1'] if mono else [])+['-b:a',br,'out/'+name],input=x.tobytes())
    print(name, round(len(x)/44100,2),'s', os.path.getsize('out/'+name)//1024,'KB')
SR=44100; XF=1.0
def loop(src,a,b,name,lead=True,**kw):
    x=load(src); A,B,n=int(a*SR),int(b*SR),int(XF*SR)
    y=x[:B].copy(); w=np.linspace(0,1,n)[:,None]
    y[B-n:B]=x[B-n:B]*(1-w)+x[A-n:A]*w      # the last second blends into the second before A, so B -> A is seamless
    save(y,name,**kw); return y
loop('src/hangar.mp3',1.695,141.897,'hangar.mp3')
loop('src/level1.mp3',1.161,69.335,'mission1.mp3')
loop('/home/claude/audio/music_src/canyon.mp3',44.327,152.996,'mission4.mp3')   # Crying Sun Canyon: nickpanek, Special Forces Tribute (GEAUX, Dec 27)
loop('src/victory.mp3',49.482,100.171,'title.mp3')
v=load('src/victory.mp3'); s=v[int(128.3*SR):].copy(); fi=int(.08*SR); s[:fi]*=np.linspace(0,1,fi)[:,None]; save(s,'win.mp3')
# office radio: the same hangar loop, band-limited like a 1940s set, a little overdriven, with a faint wobble and hiss
subprocess.run(['ffmpeg','-v','error','-y','-i','out/hangar.mp3','-filter_complex',
 '[0:a]aformat=channel_layouts=mono,highpass=f=380,lowpass=f=3000,volume=2.2,asoftclip=type=tanh,vibrato=f=0.7:d=0.06,equalizer=f=1400:t=q:w=1.2:g=5,volume=0.8[m];'
 'anoisesrc=color=pink:amplitude=0.035:r=44100:d=141,highpass=f=800,lowpass=f=5000[n];'
 '[m][n]amix=inputs=2:duration=first:weights=1 0.6:normalize=0[o]','-map','[o]','-ac','1','-b:a','64k','out/radio.mp3'])
print('radio.mp3', os.path.getsize('out/radio.mp3')//1024,'KB')
