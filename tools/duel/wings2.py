# Agarica's and Gloomwater's wings, drawn at the same size and line weight as the other four -> art/duel
import sys; sys.argv=['x']; from fire import *; from PIL import Image
D='/home/claude/cockpit-commander/art/duel/'
S=asyncio.run(shots([['wings',['#c0392b','#f5e6c8'],1200,520,5.9,0],['gw',7,1200,520,5.9,0]]))
for i,a in zip((0,5),S):
    q=Image.fromarray(np.concatenate([a[...,:3],a[...,3:]*255],2).astype(np.uint8),'RGBA'); q=q.crop(q.getbbox()); q.resize((330,round(330*q.height/q.width)),3).save(D+f'wings{i}.webp',quality=92); print(i,q.size)
