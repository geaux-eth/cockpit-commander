# Prodesta before it's built: the works and the Robot Gnome's three forms at the game's one scale -> one picture for GEAUX
import sys,math; sys.path.insert(0,'/home/claude/cockpit-commander/tools/gloom'); from scene import *
S='/home/claude/cockpit-commander/tools/prodesta/src/'; U=.78   # one unit of his model, in meters
def bot(n,pxm): i=trim(Image.open(S+n+'.png').convert('RGBA')); return rz(i,pxm*U/30*K)   # drawn at 30 px a unit
def tile(off): g=Image.open(R+'grounds/pr0.webp').convert('RGBA').resize((1200,3360),Image.LANCZOS); q=Image.new('RGBA',(1200,6720)); q.paste(g,(0,0)); q.paste(g,(0,3360)); return q.crop((60,off*K,60+W*K,(off+H)*K))
def shade(c,i,x,y,al=.45): flat(c,i.split()[3],x,y,(54,44,60),al)
def flame(c,x,y,w,h,up=1):   # torn engine fire, flat tones
    r=np.random.RandomState(int(x)); l=Image.new('RGBA',c.size); d=ImageDraw.Draw(l)
    for k,col in((1,(232,92,36)),(.68,(255,160,60)),(.36,(255,236,170))):
        L=[];Rr=[]
        for i in range(9): u=i/8; q=w/2*k*(1-u)**.7*(1+.28*math.sin(i*2.1+x)); L.append(((x-q)*K,(y-up*u*h*(.55+.45*k))*K)); Rr.append(((x+q*(1+.1*math.sin(i*3)))*K,(y-up*u*h*(.55+.45*k))*K))
        d.polygon(L+Rr[::-1],fill=col+(255,))
    c.alpha_composite(l)
def A():   # the jet, in the air: 5.7 px a meter
    c=tile(40); j=bot('jet_0',5.7); x,y=188,178; g=rz(j,.66); shade(c,g,x+34,y+74,.42)
    for s in(-1,1): flame(c,x+s*5*U*5.7,y-j.height/K/2+6,26,48)
    put(c,j,x,y); ey=y+j.height/K*.44; fire(c,[(x-43,ey+14),(x+43,ey+14),(x-43,ey+44),(x+43,ey+44),(x-46,ey+76),(x+46,ey+76),(x-76,y+52),(x+76,y+52),(x-80,y+96),(x+80,y+96)]); craft(c,'fighter-clean.webp',206,560,63); prop(c,206,533); return c
def B():   # the warrior on his feet in the yard: his feet are on the ground, his head is almost up with you
    c=tile(470); w=bot('war_2',4.95); x,y=180,196; f=w.height/K/2
    for u in np.linspace(.05,1,14): shade(c,rz(w,.97),x+34*u,y+30*u,.11)
    put(c,w,x,y); m=(x-54,x+56); fire(c,[(m[0]-2,y+12),(m[1]+2,y+12),(m[0]-8,y+52),(m[1]+6,y+52),(m[0]-14,y+96),(m[1]+10,y+96)],18); fire(c,[(64,300),(76,302),(58,330),(70,333),(52,362),(64,366),(300,276),(308,300),(316,326)]); craft(c,'heli-clean.webp',214,566,21); rotor(c,214,555,60); return c
def Cc(n='sie_1'):   # the siege gun
    c=tile(820); w=bot(n,4.3); x,y=180,210
    shade(c,w,x+16,y+22,.5); put(c,w,x,y); return c,x,y,w
def C1():
    c,x,y,w=Cc('sie_0'); fire(c,[(96,250),(112,252),(252,250),(268,252),(90,290),(108,294),(258,294),(274,290),(84,330),(104,336),(262,336),(282,330)]); craft(c,'bomber-clean.webp',176,566,100); prop(c,158,540,1,34); prop(c,194.5,540,2,34); return c
def C2():
    c,x,y,w=Cc('sie_3'); q=w.height/K; craft(c,'bomber-clean.webp',250,560,100); prop(c,232,534,1,34); prop(c,268.5,534,2,34); return c
if __name__=='__main__':
    F=ImageFont.truetype('/home/claude/fonts/saira.ttf',44); L=[(A(),'1: THE JET'),(B(),'2: THE WARRIOR'),(C1(),'3: THE SIEGE GUN'),(C2(),'THE GUN COMES DOWN TO FIRE')]; o=Image.new('RGB',(len(L)*(W*K+30)-30,H*K+90),'#efe4c8'); d=ImageDraw.Draw(o)
    for i,(c,s) in enumerate(L): o.paste(c.convert('RGB'),(i*(W*K+30),90)); d.text((i*(W*K+30)+24,18),s,font=F,fill='#3a2a1c')
    o.save('/home/claude/Prodesta first look.jpg',quality=89); print(o.size); o.thumbnail((2400,1100)); o.save('/tmp/ps.jpg')
