# a test link straight to each boss, so GEAUX can hear every tune in its own fight
p='master.html'; s=open(p).read()
def r(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a[:90]); s=s.replace(a,b)
r("|prodesta|powerups|drakken)\\b/","|prodesta|powerups|dreadnought|fortress|drakken|warpath|tonitrus|doomtooth)\\b/")
r("const TOBOSS = TESTCOPY && /[?&]job=(drakken)\\b/","const TOBOSS = TESTCOPY && /[?&]job=(dreadnought|fortress|drakken|warpath|tonitrus|doomtooth)\\b/")
r(".replace('drakken', 'frozendaggers');",".replace(/^(dreadnought|fortress|drakken|warpath|tonitrus|doomtooth)$/, k => ({ dreadnought: 'loadup', fortress: 'timberwatch', drakken: 'frozendaggers', warpath: 'cryingsun', tonitrus: 'aetheris', doomtooth: 'gloomwater' })[k]);")
open(p,'w').write(s)
