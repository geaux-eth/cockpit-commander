P='master.html'; s=open(P).read()
def r(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a[:90]); s=s.replace(a,b)
# your own strike: a short call, over before your protection runs out; the fight goes on, as it always did
r("t: Math.max(dur || 4, 1.2 + text.length * .055), age: 0, out: 0, w: 0, ...o }","t: o && o.now ? dur : Math.max(dur || 4, 1.2 + text.length * .055), age: 0, out: 0, w: 0, ...o }")
r("(radio.length > 0 || !!F.air), cardUp","(radio.some(q => !q.now) && !(radio[0].now) || !!F.air), cardUp")
open(P,'w').write(s)
