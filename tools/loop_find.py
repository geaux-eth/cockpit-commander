"""Find a seamless loop A..B on beats: the 8 beats after B must sound like the 8 beats after A (chroma + timbre).
Usage: loop_find.py file a0 a1 b0 b1"""
import sys, numpy as np, librosa
f=sys.argv[1]; a0,a1,b0,b1=map(float,sys.argv[2:6])
y,sr=librosa.load(f,sr=22050,mono=True)
tempo,beats=librosa.beat.beat_track(y=y,sr=sr,units='frames'); bt=librosa.frames_to_time(beats,sr=sr)
ch=librosa.feature.chroma_cqt(y=y,sr=sr); mf=librosa.feature.mfcc(y=y,sr=sr,n_mfcc=13); rms=librosa.feature.rms(y=y)
F=np.vstack([librosa.util.normalize(ch,axis=0)*1.0, librosa.util.normalize(mf[1:],axis=0)*.6, rms/ (rms.max()+1e-9)*2])
B=librosa.util.sync(F,beats,aggregate=np.mean)
best=[]
for i,ta in enumerate(bt):
    if not (a0<=ta<=a1): continue
    for j,tb in enumerate(bt):
        if not (b0<=tb<=b1) or j+8>=B.shape[1] or i+8>=B.shape[1]: continue
        if (j-i)%4: continue   # keep whole bars
        d=np.linalg.norm(B[:,i:i+8]-B[:,j:j+8])+.5*np.linalg.norm(B[:,i-4:i]-B[:,j-4:j]) if i>=4 else np.linalg.norm(B[:,i:i+8]-B[:,j:j+8])
        best.append((d,ta,tb))
best.sort(); print(f,'tempo',np.round(tempo,1))
for d,ta,tb in best[:5]: print('  A %.3f  B %.3f  len %.1f  score %.3f'%(ta,tb,tb-ta,d))
