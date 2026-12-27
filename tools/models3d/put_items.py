# Puts the spinning power-ups and the pause key (art/models) into master.html
import re,base64
p='/home/claude/cockpit-commander/master.html'; s=open(p).read(); b=lambda f:'data:image/webp;base64,'+base64.b64encode(open('/home/claude/cockpit-commander/art/models/'+f,'rb').read()).decode()
for k in 'PSBHF': s,n=re.subn(r'("pu%s": ")[^"]+"'%k,lambda m:m.group(1)+b(f'pu_{k}.webp')+'"',s); assert n==1
s,n=re.subn(r"(UIK\.n_pause = ')[^']+'",lambda m:m.group(1)+b('pausekey.webp')+"'",s); assert n==1; open(p,'w').write(s)
