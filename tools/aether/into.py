# puts tools/aether/game.js into master.html between its marks. Edit game.js, then run this
R='/home/claude/cockpit-commander/'; P=R+'master.html'; s=open(P).read(); a,b='/*AETHER>*/\n','/*<AETHER*/'; i=s.index(a)+len(a); j=s.index(b); open(P,'w').write(s[:i]+open(R+'tools/aether/game.js').read()+s[j:])
