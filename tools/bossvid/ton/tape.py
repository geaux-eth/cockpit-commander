import os,sys,cv2,subprocess,numpy as np; os.chdir('/home/claude/mage'); sys.path.insert(0,'/home/claude/mage'); sys.argv=['x','none']; import film as F; os.chdir('/home/claude/ton')
c=cv2.VideoCapture('../worlds/np/tnG.mp4'); p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s','720x1280','-framerate','30','-i','-','-c:v','libx264','-crf','16','-preset','fast','-pix_fmt','yuv420p','sG.mp4'],stdin=subprocess.PIPE)
for n in range(66):
    ok,f=c.read(); a=f[...,::-1].astype(np.float32); t=n/30; w=max(0,1-t/.28)**1.5; a=a*(1-w)+255*w; F.tape(a,t-.25); p.stdin.write(cv2.resize(a.clip(0,255).astype(np.uint8),(720,1280),interpolation=cv2.INTER_AREA).tobytes())
p.stdin.close(); p.wait()
