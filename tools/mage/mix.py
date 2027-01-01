import subprocess,json
A='/home/claude/cockpit-commander/audio/';S=A+'sfx/sfx_';P=A+'sfx/power/';t=json.load(open('tl.json'));A0,C0,E=t['A0'],t['C0'],t['END'];L=[A0+l['t'] for l in t['TL']]
SU='/home/claude/audio/music_src/suspense.mp3'
# file, at, loudness, speed, from, how long, fade in, fade out
ev=[(SU,0,.30,1,20,C0,1.2,.25),(A+'eng_fighter.mp3',0,.30,1,0,A0+.1,.1,.3),(P+'zap1.mp3',A0-.45,.55,.8,0,2,0,.2),(P+'horn.mp3',A0-.05,.55,.7,0,2.4,0,.6),(S+'bomb.mp3',A0+.05,.5,.7,0,3,0,.5),(P+'fire.mp3',A0,.20,.8,0,L[2]-A0,.2,.05),(P+'zhum.mp3',L[1],.34,.8,0,L[2]-L[1]-.02,.9,.01),(P+'fire.mp3',L[3]-.05,.26,.85,0,L[4]-L[3],.05,.05),(P+'zap2.mp3',L[3]-.05,.35,.9,0,1,0,.2),(S+'thud.mp3',L[5]-.05,1.0,.7,0,1,0,.2),(P+'fire.mp3',L[5]-.05,.22,.7,0,L[6]-L[5]-.6,.05,.1),
 (S+'ratchet.mp3',L[6]-.6,.35,1.3,0,.4,0,.1),(S+'radioOn.mp3',L[6]-.38,.9,1,0,1,0,.1),(S+'static.mp3',L[6]-.3,.25,1,0,C0-L[6]+.3,.05,.1),(S+'radioOff.mp3',C0-.3,.8,1,0,1,0,.1),
 (S+'crashB.mp3',C0+.05,.25,.6,0,.6,.3,.1),(S+'bomb.mp3',C0+.5,.9,.85,0,3,0,.4),(S+'crashB.mp3',C0+.52,.9,1,0,3,0,.4),(S+'bossDie.mp3',C0+.55,.5,1,0,3,0,.4),(P+'ray.mp3',C0+.6,.45,.6,0,2.1,.1,.3),(A+'mission7.mp3',C0+.5,.45,1,0,3,.02,.2),(A+'boss_alarm/B-back-and-forth.mp3',C0+1.8,.45,1,0,1,.01,.1)]
I=[];F=[]
for k,(f,at,g,r,a,d,fi,fo) in enumerate(ev): I+=['-i',f]; F.append(f'[{k+1}:a]atrim={a}:{a+d*r},asetpts=PTS-STARTPTS,aresample=44100,asetrate={int(44100*r)},aresample=44100,aformat=channel_layouts=stereo,afade=t=in:d={max(fi,.004)},afade=t=out:st={max(0,d-fo)}:d={max(fo,.01)},volume={g},adelay={int(at*1000)}|{int(at*1000)}[s{k}]')
F=';'.join(F)+';'+''.join(f'[s{k}]' for k in range(len(ev)))+f'amix=inputs={len(ev)}:normalize=0:duration=longest,atrim=0:{E},afade=t=out:st={E-.15}:d=0.15,alimiter=limit=0.9[a]'
print(subprocess.run(['ffmpeg','-y','-v','error','-i','v.mp4',*I,'-filter_complex',F,'-map','0:v','-map','[a]','-c:v','libx264','-crf','21','-preset','medium','-pix_fmt','yuv420p','-c:a','aac','-b:a','160k','-shortest','-movflags','+faststart','/home/claude/The Dark Mage arrives.mp4'],capture_output=True,text=True).stderr[:600])
