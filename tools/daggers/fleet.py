src=open('/tmp/prev.py').read(); src=src[:src.index("N=[(")]; exec(src)
R='/home/claude/cockpit-commander/art/'
def gr(n,off): return tile(n,off)
def sp(c,n,x,y,s,rot=0,wake=True,sh=.4):
    i=pc(n,s); i=i.rotate(rot,expand=True,resample=Image.BICUBIC) if rot else i; l=Image.new('RGBA',c.size); l.paste(i,(round(x*K-i.width/2),round(y*K-i.height/2)))
    if wake: foam(c,l,70,5,(200,226,234),.55); foam(c,l,118,3,(236,246,248),.8)
    else: shadow(c,l,16,20,4,sh)
    c.alpha_composite(l)
def air(c,f,x,y,w,rot=180,blade=None):
    i=Image.open(R+f'duel/{f}.webp').convert('RGBA'); i=i.resize((round(w*K),round(w*K*i.height/i.width)),1).rotate(rot,expand=True,resample=Image.BICUBIC); l=Image.new('RGBA',c.size); l.paste(i,(round(x*K-i.width/2),round(y*K-i.height/2))); shadow(c,l,54,66,4,.4); c.alpha_composite(l)
def A():
    c=gr('daggersF',120)
    sp(c,'raider',104,84,.62,4); sp(c,'raider',182,66,.62,-3); sp(c,'raider',258,92,.62,-5); sp(c,'tortoiseO',118,262,.6,2); sp(c,'harpooner',236,270,.66,-3); sp(c,'raider',178,410,.62,3)
    fire(c,122,347,16); fire(c,129,346,16); shells(c,[(106,168,2),(184,152,0),(252,178,6),(124,380,4),(134,392,-6),(180,500,0)]); craft(c,150,566); return c.convert('RGB')
def pl(c,k,x,y,w,rot=180): i=Image.open(f'/tmp/pl_{k}1t.png').convert('RGBA'); i=i.resize((round(w*K),round(w*K*i.height/i.width)),1).rotate(rot,expand=True,resample=Image.BICUBIC); l=Image.new('RGBA',c.size); l.paste(i,(round(x*K-i.width/2),round(y*K-i.height/2))); shadow(c,l,54,66,4,.4); c.alpha_composite(l)
def B():
    c=gr('daggersM',300); sp(c,'cliffgun',84,120,.42,0,False); sp(c,'cliffgun',286,250,.42,0,False); fire(c,79,168,16); fire(c,88,168,16)
    pl(c,'bo',190,110,86); pl(c,'ace',70,300,56,176); pl(c,'ace',140,270,56,184); pl(c,'he',250,380,60,180); shells(c,[(84,215,0),(110,240,20),(276,325,-12),(292,330,10),(70,350,0),(160,400,-20)]); craft(c,176,560); return c.convert('RGB')
if __name__=='__main__':
    f=F.font_variant(size=44); H0=620; o=Image.new('RGB',(1820,1600+20+H0),'#17181c'); o.paste(A().resize((900,1600),1),(0,0)); o.paste(B().resize((900,1600),1),(920,0))
    b=sea().resize((2160,3840),1).crop((100,500,1920,500+H0)).point(lambda v:int(v*.8)); d=ImageDraw.Draw(b)
    for n,t,x,s in (('raider','Raider',190,.72),('harpooner','Harpoon ship',560,.64),('tortoise','Shield ship',940,.6),('tortoiseO','...guns out',1270,.6),('cliffgun','Cliff gun',1620,.66)):
        i=Image.open(f'/tmp/bs/{n}_0.png').convert('RGBA'); i=i.crop(i.getbbox()); i=i.resize((round(i.width*s),round(i.height*s)),1); b.alpha_composite(i,(x-i.width//2,290-i.height//2)); d.text((x,H0-52),t,font=f,fill='#fff3d6',stroke_width=5,stroke_fill='#1b1510',anchor='mm')
    o.paste(b.convert('RGB'),(0,1620)); o.save('/home/claude/r8/send/Frozen Daggers fleet.jpg',quality=92)
