# two top-level functions with the same name in master.html: the later one silently replaces the first. Must print []
import re,collections
s=open('/home/claude/cockpit-commander/master.html').read()
s=re.sub(r'base64,[A-Za-z0-9+/=]+','~',s)
c=collections.Counter(re.findall(r"\n(?:async )?function (\w+)",s)); print([k for k,v in c.items() if v>1])
