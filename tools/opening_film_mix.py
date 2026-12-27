import numpy as np, subprocess
SR=44100; A='/home/claude/cockpit-commander/audio/'; S='/home/claude/audio/sfx/src/'
def L(f,ss=0,af=None): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-ss',str(ss),'-i',f]+(['-af',af] if af else [])+['-f','f32le','-ac','2','-ar',str(SR),'-'],capture_output=True).stdout,np.float32).reshape(-1,2).copy()
D=2.6   # Dec 27: "Apples make gnome magic possible." is back in, so everything after it moves 2.6 s later
m=np.zeros((int((51.5+D)*SR),2),np.float32)
def add(y,at,d,g,fi=.02,fo=.1):
    if at>29.7: at+=D
    n=min(int(d*SR),len(y),len(m)-int(at*SR)); y=y[:n].copy(); y/=max(1e-6,np.sqrt((y**2).mean())); a,b=int(fi*SR),int(fo*SR); y[:a]*=np.linspace(0,1,a)[:,None]; y[-b:]*=np.linspace(1,0,b)[:,None]; i=int(at*SR); m[i:i+n]+=y*g
# scene starts: Franky 0 | map 6.0 | apple 24.4 | gnome 27.1 (lights out 29.8) | far corner 32.2 | army 35.5 | fleet 39.2 | circled tree 44.1 | room 47.9
add(L(A+'radio.mp3'),.1,12.4,.07,.3,4.2)                                                 # the march on a radio, left behind as the news travels
add(L(S+'radio_chatter.mp3',28),6.6,9.0,.042,1.0,3.0); add(L(S+'radio_chatter.mp3',12,'lowpass=f=2200'),14.4,9.2,.03,2.0,2.6)   # word of it, passed along, further and further off
st=L(A+'sfx/sfx_static.mp3'); st=np.tile(st,(8,1)); add(st,6.4,18.0,.011,.6,1.6); add(st,24.4,7.6+D,.0045,.4,.6)
for t_,g_ in [(9.7,.04),(12.6,.03),(14.9,.04),(17.4,.04),(20.9,.045)]: add(L(S+'paper.mp3',12.2),t_,1.0,g_,.05,.5)       # the map itself
thud=L(A+'sfx/sfx_thud.mp3'); add(thud,27.15,.8,.13,.002,.4)
hum=L(A+'eng_bomber.mp3',0,'asetrate=15000,aresample=44100,lowpass=f=420'); add(hum,27.2,2.65+D,.075,.8,.03); add(L(A+'sfx/sfx_radioOff.mp3'),29.8,.2,.07,.002,.05)   # power, then none
add(hum,31.9,3.9,.095,.6,.5); w=L(S+'whoosh.mp3',124.2,'atrim=0:1.6')[::-1].copy(); add(w,33.7,1.7,.055,.5,.05)              # something pulls
low=L(A+'sfx/sfx_thud.mp3',0,'lowpass=f=300')
for k in range(9): add(low,35.6+k*.46,.4,.05+.006*k,.002,.2)                                                              # boots
bom=L(A+'eng_bomber.mp3'); add(bom,35.8,4.6,.035,2.0,.8); add(bom,38.7,6.6,.09,1.0,1.8)
add(L(S+'fly2.mp3',3.5),39.0,5.4,.10,.7,1.4); add(L(S+'fly3.mp3',4.5,'asetrate=36000,aresample=44100'),40.6,4.6,.10,.8,1.6)
add(L(S+'paper.mp3',12.2),44.5,1.0,.07,.02,.3); add(thud,45.05,.9,.14,.002,.4)
add(st,44.2,3.8,.0045,.3,.3); add(L(A+'hangar.mp3'),48.05,3.4,.16,.02,1.0); m=np.tanh(m*1.15)
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ac','2','-ar',str(SR),'-i','-','-i','v.mp4','-map','1:v','-map','0:a','-c:v','copy','-c:a','aac','-b:a','160k','-movflags','+faststart','Cockpit Commander opening.mp4'],input=m.astype(np.float32).tobytes())
w=int(.5*SR); print([round(float(20*np.log10(np.sqrt((m[i:i+w]**2).mean())+1e-6))) for i in range(0,len(m)-w,w)])
