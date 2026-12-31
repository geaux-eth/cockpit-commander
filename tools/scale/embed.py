# put a picture file into master.html under its UIK name: embed.py d_twA=art/grounds/timberA.webp ...
import sys,re,base64
P='/home/claude/cockpit-commander/master.html'; s=open(P).read()
for a in sys.argv[1:]:
    k,f=a.split('='); t='UIK.'+k+" = '"; i=s.index(t)+len(t); j=s.index("'",i); d=open(f,'rb').read(); print(k,(j-i)*3//4//1024,'KB ->',len(d)//1024,'KB'); s=s[:i]+'data:image/webp;base64,'+base64.b64encode(d).decode()+s[j:]
open(P,'w').write(s)
