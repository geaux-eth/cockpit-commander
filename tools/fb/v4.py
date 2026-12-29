P='master.html'; s=open(P).read()
def r(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a[:90]); s=s.replace(a,b)
# lines about the fight itself (o.lull) never stop it: they wait for a gap that comes by itself, and are dropped if they're old news by then
r("(radio.some(q => !q.now) && !(radio[0].now) || !!F.air), cardUp","(radio.length > 0 && !radio[0].now && (!radio[0].lull || !!radio[0].up) || !!F.air), cardUp")
r("const clearSky = () =>","const gapNow = () => !ebullets.length && !enemies.some(e => !e.dead) && !(boss && !boss.dead);\nconst clearSky = () =>")
r("if (m.ok && !m.ok()) { radio.shift(); m = null } else if (m.now || clearSky())","if ((m.ok && !m.ok()) || (m.lull && m.w > 9)) { radio.shift(); m = null } else if (m.now || (m.lull ? gapNow() : clearSky()))")
r("say(`${c.p.name}, you're smoking! Swap out!`, 3, { ok:","say(`${c.p.name}, you're smoking! Swap out!`, 3, { lull: 1, ok:")
r("you've got the lead!`, 3.5);","you've got the lead!`, 3.5, { lull: 1 });")
open(P,'w').write(s)
