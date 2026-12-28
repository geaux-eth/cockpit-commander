import re,base64,io,numpy as np
from PIL import Image
from gilt import gilt
s=open('/home/claude/cockpit-commander/master.html').read()
def g(k):
    for pat in (r'UIK\.%s = [\'"]data:image/\w+;base64,([^\'"]+)'%k, r'"%s": "data:image/\w+;base64,([^"]+)"'%k):
        m=re.search(pat,s)
        if m: return Image.open(io.BytesIO(base64.b64decode(m[1]))).convert('RGBA')
if __name__=='__main__':
    L=['parkF1','parkB1','parkR1','parkF3','parkB3g3','parkR3']; w=Image.new('RGB',(3*620,2*430+260),'#998')
    for i,k in enumerate(L):
        im=Image.fromarray(gilt(np.array(g(k)))); im.thumbnail((610,420)); w.paste(im,((i%3)*620,(i//3)*430),im)
    import glob
    for i,f in enumerate(['fighter-clean','bomber-clean','chopper-clean','fighter-heavy','bomber-heavy','heli-clean','fighter2-clean','fighter3-clean']):
        for q in glob.glob(f'/home/claude/cockpit-commander/art/{f}.*')[:1]: im=Image.open(q).convert('RGBA'); im=Image.fromarray(gilt(np.array(im))); im.thumbnail((225,250)); w.paste(im,(i*230,865),im); print(q)
    w.save('/tmp/s.jpg',quality=90)
