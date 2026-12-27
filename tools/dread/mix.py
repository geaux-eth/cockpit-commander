# rebuilds the sound of a film from the game's own list of plays: name, time, volume, speed
import json,base64,subprocess,numpy as np
SR=44100
def dec(b,ext='mp3'):
    r=subprocess.run(['ffmpeg','-v','error','-i','-','-ac','2','-ar',str(SR),'-f','f32le','-'],input=b,capture_output=True).stdout; return np.frombuffer(r,np.float32).reshape(-1,2).copy()
def f(p,af=None):
    r=subprocess.run(['ffmpeg','-v','error','-i',p]+(['-af',af] if af else [])+['-ac','2','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout; return np.frombuffer(r,np.float32).reshape(-1,2).copy()
S='/home/claude/audio/sfx/src/'
def norm(a,p=.8): return a*(p/max(1e-6,np.abs(a).max()))
def fade(a,i=.004,o=.08):
    a=a.copy(); n=int(i*SR); m=int(o*SR); a[:n]*=np.linspace(0,1,n)[:,None]; a[-m:]*=np.linspace(1,0,m)[:,None]; return a
def trim(a,th=.02):
    e=np.abs(a).max(1); k=np.argmax(e>th*e.max()); return a[max(0,k-200):]
XS={'lock':lambda:fade(norm(trim(f(S+'toggle.mp3'))[:int(.22*SR)],.7),.001,.1),'launch':lambda:fade(norm(trim(f(S+'whoosh.mp3','asetrate=35000,aresample=44100'))[:int(1.0*SR)],.7),.01,.5),'batt':lambda:fade(norm(trim(f(S+'cannon.mp3'))[:int(1.3*SR)],.85),.002,.7),'ripp':lambda:fade(norm(trim(f(S+'wood_boom.mp3'))[:int(.9*SR)],.7),.002,.4)}
def mix(out,secs,t0,log,sfx,mus,layers,vid):
    N=int((secs+.0)*SR); B=np.zeros((N+SR*8,2),np.float32); C={}
    for t,n,g,rate in log:
        if n not in C: C[n]=XS[n]() if n in XS else dec(base64.b64decode(sfx[n].split(',')[1]))
        a=C[n]; 
        if abs(rate-1)>.004: L=int(len(a)/rate); x=np.arange(L)*rate; i=np.minimum(x.astype(int),len(a)-2); fr=(x-i)[:,None]; a=a[i]*(1-fr)+a[i+1]*fr
        k=int((t-t0)*SR)
        if k<0: a=a[-k:]; k=0
        if k>=N: continue
        a=a[:len(B)-k]; B[k:k+len(a)]+=a*g*.8
    for name,at,off,env,loop in layers:   # env: [(t,gain)...] in film seconds
        a=dec(base64.b64decode(mus[name].split(',')[1])); 
        if loop: s0,e0=int(loop[0]*SR),min(len(a),int(loop[1]*SR)); idx=np.arange(N-int(at*SR))+int(off*SR); idx=np.where(idx<e0,idx,s0+(idx-s0)%(e0-s0)); a=a[idx]
        else: a=a[int(off*SR):]
        k=int(at*SR); a=a[:N-k]; tt=np.arange(len(a))/SR+at; B[k:k+len(a)]+=a*np.interp(tt,[q[0] for q in env],[q[1] for q in env])[:,None].astype(np.float32)
    B=B[:N]; m=int(.35*SR); B[-m:]*=np.linspace(1,0,m)[:,None]; B=np.tanh(B*1.0/1.25)*1.12; pk=np.abs(B).max(); B*=min(1,.95/pk); print('peak',round(float(pk),2),'plays',len(log))
    subprocess.run(['ffmpeg','-v','error','-y','-i',vid,'-f','f32le','-ar',str(SR),'-ac','2','-i','-','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','160k','-shortest','-movflags','+faststart',out],input=B.astype(np.float32).tobytes(),check=True)
