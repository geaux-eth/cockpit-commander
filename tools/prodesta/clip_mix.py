import subprocess
A='/home/claude/cockpit-commander/audio/'; S=A+'sfx/sfx_'
ev=[(A+'mission7.mp3',0,.55),(A+'eng_fighter.mp3',0,.22)]+[(S+'eFire1.mp3',x*.55+.35,.5) for x in range(4)]
ev+=[(S+'whiz2.mp3',2.35,.9),(S+'crashB.mp3',4.3,1.0),(S+'bossDie.mp3',4.33,.5),(S+'bomb.mp3',9.0,.9),(S+'bossDie.mp3',9.02,.6),(S+'ratchet.mp3',9.9,.9),(S+'canL.mp3',11.98,1.)]
ev+=[(S+'canL.mp3',t,.6) for t in (5.3,5.43,5.56,6.4,6.53,6.66,7.4,7.53,7.66,7.79)]+[(S+'eFire3.mp3',8+i*.08,.35) for i in range(8)]+[(S+'canS.mp3',9.75+i*.2,.6) for i in range(4)]
ev+=[(S+'gunF1.mp3',.2+i*.27,.16) for i in range(44) if not(2.3<.2+i*.27<4.9 or 8.95<.2+i*.27<9.6)]
I=[];F=[]
for k,(f,t,g) in enumerate(ev): I+=['-i',f]; F.append(f'[{k+1}:a]aresample=44100,aformat=channel_layouts=stereo,volume={g*.75:.3f},adelay={int(t*1000)}|{int(t*1000)}[s{k}]')
F=';'.join(F)+';'+''.join(f'[s{k}]' for k in range(len(ev)))+f'amix=inputs={len(ev)}:normalize=0:duration=longest,atrim=0:12.2,afade=t=out:st=12.0:d=0.2,alimiter=limit=0.9[a]'
print(subprocess.run(['ffmpeg','-y','-v','error','-i','/tmp/v.mp4',*I,'-filter_complex',F,'-map','0:v','-map','[a]','-c:v','libx264','-crf','24','-preset','medium','-pix_fmt','yuv420p','-c:a','aac','-b:a','160k','-movflags','+faststart','/home/claude/Prodesta from behind.mp4'],capture_output=True,text=True).stderr[:600])
