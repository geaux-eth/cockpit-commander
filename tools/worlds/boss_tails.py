src=open('/tmp/prev.py').read(); src=src[:src.index("N=[(")]; exec(src)
import shutil; o=Image.new('RGB',(720*3+40,720+20+1280),'#17181c')
for i,t in enumerate('ABC'):
    shutil.copy(f'/tmp/bs/wtail{t}_0.png','/tmp/bs/wtail_0.png')
    c=tile('canyon',300).resize((2160,3840),1).crop((40,700,1120,1780)); s=Image.open(f'/tmp/bs/wtail{t}_0.png').convert('RGBA'); s=s.crop(s.getbbox()); s=s.resize((round(s.width*1.18),round(s.height*1.18)),1); l=Image.new('RGBA',c.size); l.paste(s,(540-s.width//2,560-s.height//2)); shadow(c,l,30,40,8,.5); c.alpha_composite(l); ImageDraw.Draw(c).text((44,30),t,font=F.font_variant(size=130),fill='#fff3d6',stroke_width=10,stroke_fill='#1b1510')
    o.paste(c.convert('RGB').resize((720,720),1),(i*740,0)); o.paste(tr().resize((720,1280),1),(i*740,740))
o.save('/home/claude/r8/send/WARPATH back ends.jpg',quality=92)
