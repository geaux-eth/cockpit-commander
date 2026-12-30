# The six big power-ups (24-frame spins) and the giant shell turning as it flies (12 frames), the saw blade -> art/power/
import re; src=open('/home/claude/cockpit-commander/tools/models3d/spin_items.py').read()
src=src.replace("OUT='/home/claude/cockpit-commander/art/models'","OUT='/home/claude/cockpit-commander/art/power'; import os; os.makedirs(OUT,exist_ok=True)")
src=src.replace("{'P':'ammo','S':'armor','B':'bigbomb','H':'repair','F':'helmet'}","{'Wray':'deathray','Wzap':'tesla','Wball':'sharkshell','Wspin':'saw','Whorn':'horn','Wfire':'flamer'}").replace("N=24; C=112","N=24; C=132")
i=src.index("        await g.evaluate('()=>{window.INK=2}')"); j=src.index("        await b.close()")
src=src[:i]+"""        await g.evaluate('()=>{window.INK=3}'); fr=[]
        def small(a,w,h):
            f=a.astype(np.float32); f[...,:3]*=f[...,3:]/255; f=cv2.resize(f,(w,h),interpolation=cv2.INTER_AREA); f[...,:3]/=np.maximum(f[...,3:]/255,1e-3); return np.clip(f,0,255).astype(np.uint8)
        for n in range(12): fr.append(small(dec(await g.evaluate("p=>shot('sharkshell',p,6,320,800)",30*n)),120,300))
        cv2.imwrite(OUT+'/shell.webp',cv2.hconcat(fr),[cv2.IMWRITE_WEBP_QUALITY,88])
        cv2.imwrite(OUT+'/saw.webp',small(dec(await g.evaluate("()=>shot('saw',0,0,480,480)")),160,160),[cv2.IMWRITE_WEBP_QUALITY,90])
"""+src[j:]
exec(compile(src,'big','exec'))
