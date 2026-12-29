import sys,subprocess,hats4 as H
from draw import svg
from PIL import Image
def export(k,out,fn=H.hat4,defs=H.D4):
    svg('ex_'+k,900,1700,f'<g transform="translate(450,230) scale(2)" filter="url(#hand)">{fn(k)}</g>',defs)
    im=Image.open('ex_'+k+'.png').convert('RGBA'); a=im.split()[3].point(lambda v:0 if v<8 else v); im.putalpha(a); b=a.getbbox(); im=im.crop(b); print(k,'box',b,'centre',(450-b[0])/(b[2]-b[0]),'top',(230-b[1])/2/ (im.height/2))
    im.resize((round(im.width*620/im.height),620),Image.LANCZOS).save(out,quality=92,method=6)
if __name__=='__main__':
    R='/home/claude/cockpit-commander/art/office/trophies/'
    export('light',R+'hat_light.webp'); export('dark',R+'hat_dark.webp')
