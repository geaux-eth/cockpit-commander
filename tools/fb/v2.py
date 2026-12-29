P='master.html'; s=open(P).read()
def r(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a[:90]); s=s.replace(a,b)
r("const L = enemies.filter(e => !e.dead); if (L.length) { F.bossW","const L = enemies.filter(e => !e.dead); if (L.length || ebullets.length || radio.length) { F.bossW")
r("if (cardUp() && !F.gc && !F.warm) return;","if ((cardUp() || F.air) && !F.gc && !F.warm) return;")
open(P,'w').write(s)
