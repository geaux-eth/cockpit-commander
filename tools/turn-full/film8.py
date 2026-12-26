import sys; from hatlook import *; import subprocess
T={t['id']:t for t in csv.DictReader(open('/home/claude/tokens.csv'))}; L=[T[i] for i in ['1358','1189','1654','230','171','201','139','36']]; e=lambda x:.5*(1-np.cos(np.pi*x)); Y=[45-360*e(i/90) for i in range(90)]; J=[]
for t in L:
    d=donor(t); h={'1358':3590,'1189':1510,'1654':3125}.get(t['id'],d); J.append(dict(k=t['Character'],art=get(t['id']),bare=get(h) if h else None,extra=json.dumps(t['Accessory']),tr=t,yaws=Y))
R=asyncio.run(run(J,360)); p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s','1440x720','-r','20','-i','-','-c:v','libx264','-crf','18','-pix_fmt','yuv420p','-movflags','+faststart','out/all-eight-kinds-turning.mp4'],stdin=subprocess.PIPE)
F=[np.vstack([np.hstack([np.array(R[r*4+c][i]) for c in range(4)]) for r in range(2)]) for i in range(90)]
for i in range(90):
    for _ in range(16 if i==0 else 1): p.stdin.write(F[i].tobytes())
p.stdin.close(); p.wait(); Image.fromarray(np.vstack([np.hstack([F[25],F[45]]),np.hstack([F[62],F[0]])])).resize((1920,960)).save('v2.png')
