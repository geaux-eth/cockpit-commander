import sys; src=open('/home/claude/cockpit-commander/tools/worlds/boss_scenes.py').read(); src=src[:src.index("P=[flag()")]; exec(src)
from PIL import ImageFont
F=ImageFont.truetype('/home/claude/cockpit-commander/art/fonts/'+__import__('os').popen("ls /home/claude/cockpit-commander/art/fonts | grep -i -E 'saira.*ttf|stencil.*ttf' | head -1").read().strip(),80) if __import__('os').popen("ls /home/claude/cockpit-commander/art/fonts | grep -i -E 'saira.*ttf|stencil.*ttf'").read() else ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',90)
def g(n,t):
    c=tile('gloom',60); s=pc(n,.84); l=Image.new('RGBA',c.size); l.paste(s,(round(180*K-s.width/2),round(262*K-s.height/2))); foam(c,l,40,10,(74,66,104),.55); foam(c,l,100,4,(176,170,205),.85); c.alpha_composite(l); craft(c,268,596); ImageDraw.Draw(c).text((40,24),t,font=F,fill='#fff3d6',stroke_width=8,stroke_fill='#1b1510'); return c.convert('RGB')
def tr(): c=train(); return c.convert('RGB')
def head(n,t):
    c=tile('gloom',60).resize((1080*2,1920*2),1).crop((540,900,1620,1980)); s=Image.open(f'/tmp/bs/{n}_0.png').convert('RGBA').crop((0,960,1080,2040)); c.alpha_composite(s); ImageDraw.Draw(c).text((44,30),t,font=F.font_variant(size=130),fill='#fff3d6',stroke_width=10,stroke_fill='#1b1510'); return c.convert('RGB').resize((720,720),1)
N=[('gatorShut','A'),('gatorTrap','B'),('gator','C')]
o=Image.new('RGB',(720*3+40,720+20+1280),'#17181c')
for i,(n,t) in enumerate(N): o.paste(head(n,t),(i*740,0)); o.paste(g(n,'').resize((720,1280),1),(i*740,740))
o.save('/home/claude/r8/send/DOOMTOOTH mouths.jpg',quality=92)
t=tr().resize((720,1280),1); L=line().resize((720,2000),1); o=Image.new('RGB',(1460,2000),'#17181c'); o.paste(t,(0,360)); o.paste(L,(740,0)); o.save('/home/claude/r8/send/WARPATH without spikes.jpg',quality=92)
