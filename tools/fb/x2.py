P='/home/claude/cockpit-commander/master.html'; s=open(P).read()
def rep(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a[:90]); s=s.replace(a,b)
rep("  const am = AMMO[F.si]; fx.push({ frames: [am.set + ':mburst1'","  const am = AMMO[F.si]; if (F.tw) explode(b.x, b.y, true, 72); else fx.push({ frames: [am.set + ':mburst1'")   # real flak over the forest, no spores
rep("F.tw.fort = fortNew() }","F.tw.fort = fortNew(); for (const k of ['pit', 'gun', 'tower', 'tankB', 'tankT']) whiteOf('d_tw' + k); for (const k of ['tower', 'keep0', 'keep1', 'keep2']) shapeOf('d_tw' + k) }")
open(P,'w').write(s)
p='/home/claude/cockpit-commander/tools/timber/game.js'; s=open(p).read()
rep("twCell(ks, 0, 1, x, y - 18.3, 200, 240, 1, 0, q.hitT > 0 && (T * 30 | 0) % 2);","twCell(ks, 0, 1, x, y - 18.3, 200, 240, 1);")
rep("  for (const [fx0, fy0, r] of q.fires || [])","  if (q.hitT > 0 && q.hx !== undefined) { cx.save(); cx.globalAlpha *= .5; cx.fillStyle = '#fff6df'; cx.beginPath(); cx.arc(q.hx, q.hy, 9, 0, 7); cx.fill(); cx.restore() }   // the flash is where the round struck\n  for (const [fx0, fy0, r] of q.fires || [])")
rep("{ q.hitT = .06; q.hp -= dmg;","{ q.hitT = .06; q.hx = e.lx; q.hy = e.ly; q.hp -= dmg;")
rep("explode(b.x, b.y, false, 46); mineBurst","explode(b.x, b.y, false, 46); mineBurst") if 0 else None
open(p,'w').write(s)
