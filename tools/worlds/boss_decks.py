src=open('/tmp/prev.py').read(); src=src[:src.index("N=[(")]; exec(src)
import shutil,re
fs=open('/home/claude/cockpit-commander/tools/worlds/boss_scenes.py').read(); a=fs[fs.index('def flag():'):fs.index('def straight()')]; a=re.sub(r"    for x,y in \(\(174,303\).*\n",'',a); exec(a)
o=Image.new('RGB',(720*3+40,900+20+1280),'#17181c')
for i,t in enumerate('ABC'):
    shutil.copy(f'/tmp/bs/flag{t}_0.png','/tmp/bs/flagship_0.png'); c=sea().resize((2160,3840),1).crop((200,300,1280,1650)); s=Image.open(f'/tmp/bs/flag{t}_0.png').convert('RGBA').crop((60,780,1140,2130)); c.alpha_composite(s); ImageDraw.Draw(c).text((44,30),t,font=F.font_variant(size=130),fill='#fff3d6',stroke_width=10,stroke_fill='#1b1510')
    o.paste(c.convert('RGB').resize((720,900),1),(i*740,0)); o.paste(flag().convert('RGB').resize((720,1280),1),(i*740,920))
o.save('/home/claude/r8/send/DRAKKEN decks.jpg',quality=92)
