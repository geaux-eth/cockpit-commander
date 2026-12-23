import numpy as np, subprocess
SR=44100; A='/home/claude/cockpit-commander/audio/'; S='/home/claude/audio/sfx/src/'
def L(f,ss=0,af=None): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-ss',str(ss),'-i',f]+(['-af',af] if af else [])+['-f','f32le','-ac','2','-ar',str(SR),'-'],capture_output=True).stdout,np.float32).reshape(-1,2).copy()
m=np.zeros((int(42.3*SR),2),np.float32)
def add(y,at,d,g,fi=.02,fo=.1):
    n=min(int(d*SR),len(y),len(m)-int(at*SR)); y=y[:n].copy(); y/=max(1e-6,np.sqrt((y**2).mean())); a,b=int(fi*SR),int(fo*SR); y[:a]*=np.linspace(0,1,a)[:,None]; y[-b:]*=np.linspace(1,0,b)[:,None]; i=int(at*SR); m[i:i+n]+=y*g
G=14.3
add(L(A+'radio.mp3'),.1,12.7,.07,.3,2.2)                                             # the march on a radio, going out over the map
add(L(A+'sfx/sfx_radioOn.mp3'),7.35,.25,.05,.002,.05); add(L(A+'sfx/sfx_static.mp3'),7.5,5.2,.016,.3,.8)
add(L(S+'radio_chatter.mp3',28),8.0,4.4,.055,.4,.9)                                    # word travelling
lo=L(A+'eng_bomber.mp3',0,'asetrate=15000,aresample=44100,lowpass=f=420'); add(lo,12.6,4.0,.085,.5,.9)      # the far corner: a low turning rumble
add(L(S+'radio_chatter.mp3',28,'lowpass=f=1500'),12.4,2.0,.035,.1,1.5); w=L(S+'whoosh.mp3',124.2,'atrim=0:1.6')[::-1].copy(); add(w,13.6,1.7,.05,.5,.05)   # the news pulled in and swallowed
add(L(A+'sfx/sfx_radioOff.mp3'),15.35,.2,.05,.002,.05)
add(L(A+'sfx/sfx_thud.mp3'),16.45,.8,.15,.002,.4); add(L(A+'eng_bomber.mp3',0,'asetrate=30000,aresample=44100'),16.5,3.6,.045,1.0,.8)
bom=L(A+'eng_bomber.mp3'); add(bom,G+4.4,7.1,.09,1.6,1.6); add(bom,G+9.6,7.4,.035,1.2,2.2)
add(L(S+'fly2.mp3',3.5),G+5.0,5.6,.10,.8,1.2); add(L(S+'fly3.mp3',4.5,'asetrate=36000,aresample=44100'),G+6.6,5.2,.10,.8,1.6)
add(L(S+'paper.mp3',12.2),G+12.9,1.0,.07,.02,.3); add(L(A+'sfx/sfx_thud.mp3'),G+14.5,.8,.13,.002,.3)
add(L(S+'siren.mp3',0,'atempo=1.6'),G+15.4,7.0,.085,.6,1.6); add(L(A+'sfx/sfx_static.mp3'),G+19.6,3.1,.014,.5,.3); add(L(A+'sfx/sfx_radioOff.mp3'),G+22.7,.2,.05,.002,.05)
add(L(A+'hangar.mp3'),G+23.3,4.7,.16,.02,1.2); m=np.tanh(m*1.15)
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ac','2','-ar',str(SR),'-i','-','-i','v.mp4','-map','1:v','-map','0:a','-c:v','libx264','-crf','29','-preset','medium','-pix_fmt','yuv420p','-c:a','aac','-b:a','160k','-movflags','+faststart','Cockpit Commander opening - rough 4.mp4'],input=m.astype(np.float32).tobytes())
w=int(.5*SR); print([round(float(20*np.log10(np.sqrt((m[i:i+w]**2).mean())+1e-6))) for i in range(0,len(m)-w,w)])
