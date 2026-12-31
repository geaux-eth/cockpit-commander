import sys; from PIL import Image
def sheet(L,out,W=1600,bg='#6f8797'):
    x=y=h=0; o=Image.new('RGB',(W,2600),bg)
    for i in L:
        if x+i.width>W: x=0; y+=h; h=0
        o.paste(i,(x,y),i); x+=i.width; h=max(h,i.height)
    o.crop((0,0,W,y+h)).save(out,quality=90)
