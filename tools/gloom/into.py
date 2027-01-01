# puts tools/gloom/game.js into master.html between its marks. Edit game.js, then run this
import json; R='/home/claude/cockpit-commander/'; P=R+'master.html'; s=open(P).read(); a,b='/*GLOOM>*/\n','/*<GLOOM*/'; i=s.index(a)+len(a); j=s.index(b)
g=open(R+'tools/gloom/game.js').read(); L=json.load(open(R+'tools/gloom/land.json')); q=g.index('/*GLL>*/'); w=g.index('/*<GLL*/')
g=g[:q+8]+', '.join(f"'{k}': '{','.join(v)}'.split(',')" for k,v in L.items())+g[w:]; open(P,'w').write(s[:i]+g+s[j:])
