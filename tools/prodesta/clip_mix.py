import subprocess,json
A='/home/claude/cockpit-commander/audio/'; S=A+'sfx/sfx_'; st=json.load(open('/tmp/steps.json')); E=16.0
ev=[(A+'mission7.mp3',0,.42,1),(A+'eng_fighter.mp3',0,.17,1)]+[(S+'eFire1.mp3',x*.55+.35,.38,1) for x in range(4)]
ev+=[(S+'whiz2.mp3',2.35,.7,1),(S+'crashB.mp3',4.3,.8,1),(S+'bossDie.mp3',4.33,.4,1),(S+'bomb.mp3',10.6,.7,1),(S+'bossDie.mp3',10.62,.45,1),(S+'ratchet.mp3',13.8,.7,1),(S+'canL.mp3',15.7,.8,1)]
ev+=[(S+'canL.mp3',t+i*.13,.42,1) for t in (5.9,7.5,9.0) for i in range(3)]+[(S+'eFire3.mp3',8.25+i*.08,.28,1) for i in range(7)]+[(S+'canS.mp3',t+i*.17,.42,1) for t in (11.5,12.9) for i in range(4)]
ev+=[(S+'gunF1.mp3',.2+i*.27,.12,1) for i in range(57) if not(2.3<.2+i*.27<4.9 or 10.5<.2+i*.27<11.2)]
seen=set()
for t,k in st:   # every footfall lands with its own thump
    if t in seen or t>15.9: continue
    seen.add(t); ev+=[(S+'thud.mp3',t,1.5 if k==1 else .9,.62 if k==1 else .85)]+([(S+'crashB.mp3',t,.20,.7)] if k==1 else [])
I=[];F=[]
for k,(f,t,g,r) in enumerate(ev): I+=['-i',f]; F.append(f'[{k+1}:a]aresample=44100,asetrate={int(44100*r)},aresample=44100,aformat=channel_layouts=stereo,volume={g},adelay={int(t*1000)}|{int(t*1000)}[s{k}]')
F=';'.join(F)+';'+''.join(f'[s{k}]' for k in range(len(ev)))+f'amix=inputs={len(ev)}:normalize=0:duration=longest,atrim=0:{E},afade=t=out:st={E-.2}:d=0.2,alimiter=limit=0.9[a]'
print(subprocess.run(['ffmpeg','-y','-v','error','-i','/tmp/v.mp4',*I,'-filter_complex',F,'-map','0:v','-map','[a]','-c:v','libx264','-crf','24','-preset','medium','-pix_fmt','yuv420p','-c:a','aac','-b:a','160k','-movflags','+faststart','/home/claude/Prodesta from behind.mp4'],capture_output=True,text=True).stderr[:500])
