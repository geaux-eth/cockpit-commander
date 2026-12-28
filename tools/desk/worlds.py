# the filmed loops -> art/desk/worlds/<world>_<sq|dc>.webp, one sheet of 40 (sq: 8 x 5 of 512; dc: 4 x 10 of 1020 x 360)
import sys,os,glob; from PIL import Image
O='/home/claude/cockpit-commander/art/desk/worlds/'; os.makedirs(O,exist_ok=True); tot=0
for d in sorted(glob.glob('/home/claude/worlds/lf/*_*')):
    f=sorted(glob.glob(d+'/*.png')); n=os.path.basename(d); o=O+n+'.webp'
    if len(f)<40 or (os.path.exists(o) and os.path.getmtime(o)>os.path.getmtime(f[-1])): continue
    c,w,h=(8,512,512) if n.endswith('sq') else (4,1020,360); S=Image.new('RGB',(c*w,-(-40//c)*h))
    for i,q in enumerate(f): S.paste(Image.open(q),(i%c*w,i//c*h))
    S.save(o,quality=72,method=4); print(n,os.path.getsize(o)//1024,'KB',flush=True)
