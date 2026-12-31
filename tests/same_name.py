# two top-level functions with the same name in master.html: the later one silently replaces the first. Must print []
# (Dec 31: now also finds the ones that share a line with something else: the scorch marks under every wreck had been silently replaced by the convoy's burnt truck)
import re,collections
s=open('/home/claude/cockpit-commander/master.html').read()
s=re.sub(r'base64,[A-Za-z0-9+/=]+','~',s)
L=re.findall(r"\n(?:async )?function (\w+)",s)
for l in s.split('\n'):
    if re.match(r'(const|let|var) ',l):
        d=0; i=0
        for m in re.finditer(r"[{}]|; function (\w+)",l):
            t=m.group(0)
            if t=='{': d+=1
            elif t=='}': d-=1
            elif d==0: L.append(m.group(1))
c=collections.Counter(L); print([k for k,v in c.items() if v>1])
