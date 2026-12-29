# takes the loose pins (the ones holding nothing) off the cork board, in the close-up (in the room they're two dots wide, and its board is drawn a little differently), so what hangs there has a clean board behind it. Notes, frame and sign stay as they were drawn.
import sys,re,base64,io; from PIL import Image,ImageFilter,ImageDraw
PINS=[(286,221),(342,227),(310,248),(314,294),(285,326),(285,497),(412,599),(445,625),(699,226),(768,222),(739,250),(909,358),(928,393),(915,428),(797,603),(762,629)]
P='/home/claude/cockpit-commander/master.html'; s=open(P).read()
def get(k): m=re.search(r"UIK\.%s = 'data:image/[a-z]+;base64,([^']+)'"%k,s); return Image.open(io.BytesIO(base64.b64decode(m.group(1)))).convert('RGB')
def heal(im,x,y,r,cork):   # cover with a piece of plain cork from close by, soft at the edge
    best=None
    for dx,dy in ((3,0),(-3,0),(0,3),(0,-3),(2.5,2.5),(-2.5,2.5),(2.5,-2.5),(-2.5,-2.5),(4.5,0),(-4.5,0),(0,4.5),(0,-4.5)):
        a,b=x+dx*r,y+dy*r
        if a-r<cork[0] or b-r<cork[1] or a+r>cork[2] or b+r>cork[3] or any(abs(a-p)<2.1*r and abs(b-q)<2.1*r for p,q in cork[4]) or any(n[0]-r<a<n[2]+r and n[1]-r<b<n[3]+r for n in cork[5]): continue
        best=(a,b); break
    best=best or (420,300)
    q=im.crop([round(best[0]-r),round(best[1]-r),round(best[0]+r),round(best[1]+r)]); m=Image.new('L',q.size,0); ImageDraw.Draw(m).ellipse([r*.12,r*.12,q.width-r*.12,q.height-r*.12],fill=255); im.paste(q,(round(x-r),round(y-r)),m.filter(ImageFilter.GaussianBlur(r*.12)))
NOTES=[(788,196,868,284),(866,262,942,342),(260,548,346,636),(314,626,406,742),(830,528,944,660)]
c=get('corkClose'); C=(250,192,952,670,PINS,NOTES)
for x,y in PINS: heal(c,x+1,y+2,17,C)
c.save('/tmp/c.png')
if len(sys.argv)>1:
    for k2,i in (('corkClose',c),):
        b=io.BytesIO(); i.save(b,'WEBP',quality=93,method=6); s,n=re.subn(r"UIK\.%s = 'data:image/[a-z]+;base64,[^']+'"%k2,"UIK.%s = 'data:image/webp;base64,%s'"%(k2,base64.b64encode(b.getvalue()).decode()),s); assert n==1
    open(P,'w').write(s)
