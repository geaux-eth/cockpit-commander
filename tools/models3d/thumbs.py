import sys,asyncio,re; sys.path.insert(0,'/home/claude/w3'); from shoot import *; from PIL import Image
ids=re.findall(r"\{ id: '(\w+)'",open('site/models.js').read()); print(len(ids))
asyncio.run(run([[f'/tmp/t_{i}.png',i,None,None,640,480] for i in ids]))
for i in ids: Image.open(f'/tmp/t_{i}.png').resize((320,240),Image.LANCZOS).save(f'site/t/{i}.webp',quality=88)
R='/home/claude/cockpit-commander/art/'
for i,f in dict(fighter='parked/fighter.png',bomber='parked/bomber.png',helicopter='parked/heli.png',**{c:f'clans/{c}_q.png' for c in('mushroom','forest','viking','steam','light','dark')}).items():
    a=Image.open(R+f).convert('RGBA'); a=a.crop(a.getbbox()); a.thumbnail((380,280),Image.LANCZOS); a.save(f'site/y/{i}.webp',quality=86)
