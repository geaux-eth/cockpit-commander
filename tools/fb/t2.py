P='master.html'; s=open(P).read()
def R(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:140]); s=s.replace(a,b)
R("L = bountiesOn(), h = Math.min(120, 452 / Math.max(1, L.length));","L = bountiesOn(), hm = L.find(k => homeK(k) && !paidFor(k, bountyAt(k))), y0 = hm ? 104 : 86, h = Math.min(120, (542 - y0) / Math.max(1, L.length));")
R("y = 86 + i * (h + 4), paid = paidFor(k, a), home = homeK(k),","y = y0 + i * (h + 4) - i * 4, paid = paidFor(k, a),")
i=s.index("Each one pays once.${L.some("); j=s.index("</div>",i); s=s[:i]+"Each one pays once.${hm ? ` Your Squad Leader earns more points for ${{ duel: 'a Dogfight', raid: 'a Base Strike', theft: 'a Night Raid' }[hm]}.` : ''}"+s[j:]
R("${at(28, 58, 304, `font-size:${u1(13.5)}`)}>Each one pays once.","${at(28, 58, 304, `font-size:${u1(13.5)};white-space:normal;line-height:1.35`)}>Each one pays once.")
R("k === 'bomb' ? { x: 34, y: 77, r: 28 }","k === 'bomb' ? { x: 36, y: 50, r: 27 }")
R("if (k === 'lead') { keyBox(WSKIP.x, WSKIP.y, WSKIP.w, WSKIP.h, 'SKIP'); return }","if (k === 'lead') return;")
R("if (F.warm && p.x > WSKIP.x - 4","if (F.warm && F.warm.steps[F.warm.i] !== 'lead' && p.x > WSKIP.x - 4")
open(P,'w').write(s)
