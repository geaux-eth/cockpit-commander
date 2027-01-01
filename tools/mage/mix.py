import subprocess,json
A='/home/claude/cockpit-commander/audio/';S=A+'sfx/sfx_';P=A+'sfx/power/';t=json.load(open('tl.json'));A0,C0,E=t['A0'],t['C0'],t['END'];L=[A0+l['t'] for l in t['TL']]
SU='/home/claude/audio/music_src/suspense.mp3'
SR='/home/claude/audio/sfx/src/'; W_=.55; LT=[3.05,3.65,4.15,4.55,4.85]
# the deployment: quiet first, every sound a real one, and dead silence before the stone lights
D=[(SR+'toggle.mp3',C0+t,.38,.75,0,1,0,.1) for t in (.55,.81,1.07)]+[(P+'zhum.mp3',C0+.5,.30,.5,0,1.5,.05,1.2),
 (A+'sfx/gloom/deep.mp3',C0+1.5,.20,.8,0,8.0,1.4,.9)]
D+=[(SR+'stamp.mp3',C0+t+.1,.34+.12*i,.62,0,1,0,.2) for i,t in enumerate(LT)]+[(SR+'crash_metal.mp3',C0+t+.13,.06+.03*i,.7,0,.9,0,.5) for i,t in enumerate(LT)]
D+=[(A+'sfx/canyon/hiss.mp3',C0+5.2,.22,.8,0,2.2,0,1.2),(S+'crashS.mp3',C0+5.18,.45,.6,0,1.6,0,.4),(SR+'ratchet_b.mp3',C0+5.35,.09,.5,4,1.65,.15,.05),(S+'thud.mp3',C0+6.98,.8,.6,0,1.5,0,.4),(SR+'ratchet_b.mp3',C0+7.45,.11,.55,12,1.9,.1,.05),(SR+'eng_steam.mp3',C0+5.9,.28,.7,0,3.4,.5,.6),(SR+'cannon.mp3',C0+9.33,.26,.5,0,1.9,0,1.3),(S+'crashB.mp3',C0+9.35,.28,.6,0,2,0,.8),
 (SR+'ratchet_b.mp3',C0+9.9,.03,.4,30,1.55,.3,.05),(S+'thud.mp3',C0+11.48,.6,.7,0,.6,0,.25),
 (P+'zhum.mp3',C0+12.13,.16,.7,0,1.5,.02,.3),(P+'zap2.mp3',C0+12.58,.4,.7,0,1,0,.2),(P+'horn.mp3',C0+12.58,.75,.42,0,1.5,0,.6),
 (S+'ratchet.mp3',C0+13.5,.35,.6,0,.7,0,.1),(P+'fire.mp3',C0+13.72,.42,.75,0,3.2,.1,.6),(P+'ray.mp3',C0+13.75,.50,.6,0,3.2,.6,.6),
 (SR+'exp_huge.mp3',C0+14.45,.8,.9,0,2.5,0,.8),(S+'bossDie.mp3',C0+14.5,.45,1,0,2.4,0,.5),(A+'mission7.mp3',C0+14.5,.45,1,0,2.5,.02,.2),(A+'boss_alarm/B-back-and-forth.mp3',C0+15.5,.45,1,0,1.5,.01,.1)]
# file, at, loudness, speed, from, how long, fade in, fade out
ev=[(SU,0,.30,1,20,C0,1.2,.25),(A+'eng_fighter.mp3',0,.30,1,0,A0+.1,.1,.3),(P+'zap1.mp3',A0-.45,.55,.8,0,2,0,.2),(P+'horn.mp3',A0-.05,.55,.7,0,2.4,0,.6),(S+'bomb.mp3',A0+.05,.5,.7,0,3,0,.5),(P+'fire.mp3',A0,.20,.8,0,L[2]-A0,.2,.05),(P+'zhum.mp3',L[1],.34,.8,0,L[2]-L[1]-.02,.9,.01),(P+'fire.mp3',L[3]-.05,.26,.85,0,L[4]-L[3],.05,.05),(P+'zap2.mp3',L[3]-.05,.35,.9,0,1,0,.2),(S+'thud.mp3',L[5]-.05,1.0,.7,0,1,0,.2),(P+'fire.mp3',L[5]-.05,.22,.7,0,L[6]-L[5]-.6,.05,.1),
 (S+'ratchet.mp3',L[6]-.6,.35,1.3,0,.4,0,.1),(S+'radioOn.mp3',L[6]-.38,.9,1,0,1,0,.1),(S+'static.mp3',L[6]-.3,.25,1,0,C0-L[6]-.3,.05,.1),(S+'radioOff.mp3',C0-.75,.8,1,0,1,0,.1),
 *D]
I=[];F=[]
for k,(f,at,g,r,a,d,fi,fo) in enumerate(ev): I+=['-i',f]; F.append(f'[{k+1}:a]atrim={a}:{a+d*r},asetpts=PTS-STARTPTS,aresample=44100,asetrate={int(44100*r)},aresample=44100,aformat=channel_layouts=stereo,afade=t=in:d={max(fi,.004)},afade=t=out:st={max(0,d-fo)}:d={max(fo,.01)},volume={g},adelay={int(at*1000)}|{int(at*1000)}[s{k}]')
F=';'.join(F)+';'+''.join(f'[s{k}]' for k in range(len(ev)))+f'amix=inputs={len(ev)}:normalize=0:duration=longest,atrim=0:{E},afade=t=out:st={E-.15}:d=0.15,alimiter=limit=0.9[a]'
print(subprocess.run(['ffmpeg','-y','-v','error','-i','v.mp4',*I,'-filter_complex',F,'-map','0:v','-map','[a]','-c:v','libx264','-crf','21','-preset','medium','-pix_fmt','yuv420p','-c:a','aac','-b:a','160k','-shortest','-movflags','+faststart','/home/claude/The Dark Mage arrives.mp4'],capture_output=True,text=True).stderr[:600])
