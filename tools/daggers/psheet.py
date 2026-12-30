src=open('/tmp/prev.py').read(); src=src[:src.index("N=[(")]; exec(src)
W2,RH=1800,1000; o=Image.new('RGB',(W2,RH*2+20),'#17181c')
for r,t in enumerate(('A   As they are now','B   No dragon heads')):
    b=Image.new('RGBA',(W2,RH),'#3f7089'); d=ImageDraw.Draw(b); d.text((36,24),t,font=F.font_variant(size=64),fill='#fff3d6',stroke_width=7,stroke_fill='#1b1510')
    for k,(n,name) in enumerate((('ace','Fighter'),('he','Helicopter'),('bo','Zeppelin'))):
        cx=300+k*600
        for v,y,mw,mh in (('q',340,520,390),('t',730,300,350)):
            i=Image.open(f'/tmp/pl_{n}{r}{v}.png').convert('RGBA'); q=min(mw/i.width,mh/i.height); i=i.resize((round(i.width*q),round(i.height*q)),1); b.alpha_composite(i,(cx-i.width//2,y-i.height//2))
        d.text((cx,RH-48),name,font=F.font_variant(size=46),fill='#fff3d6',stroke_width=5,stroke_fill='#1b1510',anchor='mm')
    o.paste(b.convert('RGB'),(0,r*(RH+20)))
o.save('/home/claude/r8/send/Viking planes.jpg',quality=92)
