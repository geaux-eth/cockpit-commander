import numpy as np, subprocess, shutil
SR=44100; A='/home/claude/cockpit-commander/audio/'; X=A+'sfx/sfx_'
def L(f): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-f','f32le','-ac','1','-ar',str(SR),'-'],capture_output=True).stdout,np.float32)
def S(n,parts,br='96k'):
    m=np.zeros(max(int(o*SR)+len(y) for y,o,g in parts),np.float32)
    for y,o,g in parts: i=int(o*SR); m[i:i+len(y)]+=y*g
    m*=min(1,.95/max(1e-6,np.abs(m).max())); subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ac','1','-ar',str(SR),'-i','-','-b:a',br,f'snd/{n}.mp3'],input=m.astype(np.float32).tobytes()); print(n,round(len(m)/SR,1))
def burst(n,ks,ev,sec): y=[L(X+k+'.mp3') for k in ks]; S(n,[(y[i%len(y)],i*ev,.7) for i in range(int(sec/ev))])
def seq(n,ks,gap): 
    at,p=0,[]
    for k in ks: y=L(X+k+'.mp3'); p.append((y,at,.9)); at+=len(y)/SR+gap
    S(n,p)
burst('gunF',['gunF1','gunF2','gunF3'],.08,1.8); burst('gunB',['gunB1','gunB2','gunB3'],.16,1.8); burst('gunH',['gunH1','gunH2','gunH3'],.10,1.8)
burst('canS',['canS'],.10,1.8); burst('canL',['canL'],.20,1.8)
seq('cas',['cas1','cas2','cas3'],.15); seq('hitE',['hitE1','hitE2','hitE3'],.2); seq('hitP',['hitP1','hitP2','hitP3'],.35); seq('pop',['popA','popB'],.3)
seq('eFire',['eFire1','eFire2','eFire3','eFire4'],.1); seq('whiz',['whiz1','whiz2','whiz3','whiz4'],.3); seq('cough',['cough1','cough2','cough3'],.5)
h,d=L(X+'hitP2.mp3'),L(X+'deflect.mp3'); S('armor-clang',[(h,0,.7),(d,0,.4),(h,1.1,.7),(d,1.1,.55),(h,2.2,.7),(d,2.2,.7)])
on,st,off=L(X+'radioOn.mp3'),L(X+'static.mp3'),L(X+'radioOff.mp3'); b=st[:int(2*SR)]; S('radio',[(on,0,.6),(b,.15,.25),(off,2.1,.6)])
S('workshop',[(L(X+'ratchet.mp3'),0,.55),(L(X+'stamp.mp3'),.42,.7)])
for n in ['hitBig','deflect','boom','bossDie','bomb','thud','splashS','splashB','crashS','crashB','chute','engDie','alarm','chatter','lowHp','equip','shieldUp','collect','ratchet','hat','click','paper','shock']: shutil.copy(X+n+'.mp3',f'snd/{n}.mp3')
for n in ['bear_pick','bear_ok','cock_pick','cock_ok','rac_pick','rac_ok']: shutil.copy(A+f'vo/vo_{n}.mp3',f'snd/vo_{n}.mp3')
for a,n in [('title','title'),('hangar','hangar'),('radio','office-radio'),('mission1','m1'),('finale','finale'),('sfx/mus_win','won-sting'),('sfx/mus_fail','failed-taps'),('dread_in','dreadIn'),('dread_loop','dreadLoop'),('sfx/siren_short','siren')]: shutil.copy(A+a+'.mp3',f'snd/{n}.mp3')
for a,n in [('eng_fighter','engF'),('eng_bomber','engB'),('eng_heli','engR')]:
    y=L(A+a+'.mp3')[:int(7*SR)].copy(); y[-SR//2:]*=np.linspace(1,0,SR//2); S(n,[(y,0,1)])
y=L('/home/claude/audio/sfx/src/eng_steam.mp3')[:7*SR].copy(); S('steam',[(y,0,1)])
