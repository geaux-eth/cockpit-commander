# spin.py out.mp4 : his three pilots turning together
import sys,asyncio; from look import *
import cv2,numpy as np
J=[('Cock',1358,3590,'Cock Pilot Hat'),('Bear',1189,1510,'Bear Pilot Hat'),('Raccoon',1654,3125,'Raccoon Pilot Hat')]
Y=[45+i*5 for i in range(72)]
R=asyncio.run(run([dict(k=k,art=get(n),bare=get(b),extra=json.dumps(h),yaws=Y) for k,n,b,h in J],480))
import subprocess
p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s','1440x480','-r','20','-i','-','-c:v','libx264','-crf','18','-pix_fmt','yuv420p','-movflags','+faststart',sys.argv[1]],stdin=subprocess.PIPE)
F=[np.hstack([np.array(R[j][i]) for j in range(3)]) for i in range(72)]
for rep in range(2):
    for i in range(72): 
        for _ in range(8 if i==0 else 1): p.stdin.write(F[i].tobytes())
p.stdin.close(); p.wait()
Image.fromarray(np.vstack([np.hstack([F[i][:, :] for i in r]) for r in ((0,9),(18,27),(36,45),(54,63))])).resize((1920,1280)).save('v2.png')
