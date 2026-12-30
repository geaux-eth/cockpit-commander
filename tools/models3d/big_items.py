# The six big power-ups (24-frame spins) and the wrecking ball that rolls as it flies (12 frames) -> art/power/
import re; src=open('/home/claude/cockpit-commander/tools/models3d/spin_items.py').read()
src=src.replace("OUT='/home/claude/cockpit-commander/art/models'","OUT='/home/claude/cockpit-commander/art/power'; import os; os.makedirs(OUT,exist_ok=True)")
src=src.replace("{'P':'ammo','S':'armor','B':'bigbomb','H':'repair','F':'helmet'}","{'Wray':'deathray','Wzap':'tesla','Wball':'iron','Wspin':'pinwheel','Whorn':'horn','Wfire':'flamer'}").replace("N=24; C=112","N=24; C=132")
i=src.index("        await g.evaluate('()=>{window.INK=2}')"); j=src.index("        await b.close()")
src=src[:i]+"""        await g.evaluate('()=>{window.INK=3}'); fr=[]
        for n in range(12):
            a=dec(await g.evaluate("p=>shot('iron',17,p,448,448)",30*n)); f=a.astype(np.float32); f[...,:3]*=f[...,3:]/255; f=cv2.resize(f,(160,160),interpolation=cv2.INTER_AREA); f[...,:3]/=np.maximum(f[...,3:]/255,1e-3); fr.append(np.clip(f,0,255).astype(np.uint8))
        cv2.imwrite(OUT+'/ball.webp',cv2.hconcat(fr),[cv2.IMWRITE_WEBP_QUALITY,88])
"""+src[j:]
exec(compile(src,'big','exec'))
