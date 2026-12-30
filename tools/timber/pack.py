# art/timber/parts -> art/timber/*.webp (sheets) used by the game. every cell is (w,h)*3 px, the anchor in its middle
import glob; from PIL import Image
D='/home/claude/cockpit-commander/art/timber/'; P=D+'parts/'
def sheet(n,N,cols,q=84):
    a=[Image.open(f'{P}{n}_{i}.png') for i in range(N)]; w,h=a[0].size; o=Image.new('RGBA',(w*cols,h*-(-N//cols)))
    for i,m in enumerate(a): o.paste(m,(i%cols*w,i//cols*h))
    o.save(f'{D}{n}.webp',quality=q,method=6); print(n,o.size)
for n,N,c in (('gun',24,6),('big',24,6),('tankB',13,5),('tankT',24,6),('fall',8,4)): sheet(n,N,c)
for n in 'pit tower stump keep0 keep1 keep2 keep3'.split(): sheet(n,1,1)
o=Image.new('RGBA',(1020,840))   # the four bridges on one sheet
for i in range(4): o.alpha_composite(Image.open(f'{P}br{i}_0.png'))
o.save(D+'bridges.webp',quality=84,method=6)
for n in ('capL','capR','glade'): Image.open(D+n+'.png').save(D+n+'.webp',quality=88,method=6)
