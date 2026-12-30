# puts tools/timber/game.js into master.html between its marks. Edit game.js, then run this
P='/home/claude/cockpit-commander/master.html'; s=open(P).read(); a,b='/*TIMBER>*/\n','/*<TIMBER*/'; i=s.index(a)+len(a); j=s.index(b); open(P,'w').write(s[:i]+open('/home/claude/cockpit-commander/tools/timber/game.js').read()+s[j:])
