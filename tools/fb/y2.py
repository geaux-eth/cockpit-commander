# a title try that gets no answer is sent once more before the page says it didn't get through
P='/home/claude/cockpit-commander/master.html'; s=open(P).read()
def rep(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a[:90]); s=s.replace(a,b)
rep("tryT = { si, d, to: setTimeout(() => titleBack({ id: 'title-' + si, error: 'no answer' }), 6000) } }","const t = tryT = { si, d }; t.to = setTimeout(() => { nibbles({ type: 'title', id: TITLES[si], score: pts }, 'title-' + si); t.to = setTimeout(() => titleBack({ id: 'title-' + si, error: 'no answer' }), 4000) }, 4000) }")
rep("  if (!tryT || tryT.si !== si) return; const t = tryT;","  if (!tryT || tryT.si !== si) return; if (r.error && r.error !== 'no answer' && !tryT.again) { tryT.again = 1; return } const t = tryT, got = r.result === 'took' || (r.result === 'kept' && t.d.beat);   // refused once: the second try is already on its way")
rep("if (r.result === 'took') musSting('win'); patrolPage({ ...t.d, wait: 0, took: r.result === 'took',","if (got) musSting('win'); patrolPage({ ...t.d, wait: 0, took: got,")
open(P,'w').write(s)
