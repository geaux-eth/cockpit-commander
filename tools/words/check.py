# is every line in words.txt really in the game? prints what isn't found
import re,html
R='/home/claude/cockpit-commander/'; m=open('/tmp/m.html').read()+open(R+'prompts/intro_script_geaux.md').read(); n=lambda s:re.sub(r"[^a-z0-9%+]+",' ',s.lower().replace("\\'","'")).strip(); M=n(re.sub(r'<[^>]{0,200}>',' ',m)); k=0; miss=0
for l in open(R+'tools/words/words.txt'):
    l=l.rstrip('\n')
    if not l or l[0]=='#': continue
    k+=1; t=l.split(' || ')[0]
    for sent in re.split(r'(?<=[.!?:])\s+',t):
        for p in re.split(r'\[[^\]]*\]',sent):
            p=n(p)
            if len(p)>2 and p not in M: miss+=1; print('NOT FOUND |',p,'|',t[:80])
print(k,'lines',miss,'not found')
