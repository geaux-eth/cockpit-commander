# puts tools/power/game.js into master.html between its marks. Edit game.js, then run this
P='/home/claude/cockpit-commander/master.html'; s=open(P).read(); a,b='/*POWER>*/\n','/*<POWER*/'; i=s.index(a)+len(a); j=s.index(b); open(P,'w').write(s[:i]+open('/home/claude/cockpit-commander/tools/power/game.js').read()+s[j:])
