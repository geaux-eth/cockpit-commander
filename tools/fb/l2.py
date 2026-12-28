# GEAUX, Dec 28 (11:32 am): Base Strike is in the daytime, "no search lights either". Night Raid keeps the night and the lamps.
p='master.html'; s=open(p,encoding='utf-8').read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
r("/* ---- a clan's airfield at night, for the Bear's raid and the Raccoon's theft","/* ---- a clan's airfield, by day for the Bear's Base Strike and by night for the Raccoon's Night Raid")
r("T: Object.entries(LAY).flatMap(","T: Object.entries(LAY).filter(([q]) => k !== 'raid' || q !== 'light').flatMap(")
r("  cx.save(); cx.globalCompositeOperation = 'multiply'; cx.fillStyle = '#5a68a6'; cx.fillRect(-20, -60, W + 40, H + 120); cx.restore();\n","  const day = J.k === 'raid'; if (!day) { cx.save(); cx.globalCompositeOperation = 'multiply'; cx.fillStyle = '#5a68a6'; cx.fillRect(-20, -60, W + 40, H + 120); cx.restore() }\n")
r("if (J.k === 'theft' ? J.st === 'in' : !J.lost && !(J.done && J.up)) { const y = J.k === 'theft' ? J.py : baseY(J, STAND_AT[1]); if (y > -90 && y < H + 90) { cx.save(); cx.globalAlpha = .72; J.k === 'theft' ? heliAt(J.a, STAND_AT[0], y, HE_L, 0, .3) : bomberAt(J.a, STAND_AT[0], y, 1); cx.restore() } }",
  "if (!day && J.st === 'in' && J.py > -90 && J.py < H + 90) { cx.save(); cx.globalAlpha = .72; heliAt(J.a, STAND_AT[0], J.py, HE_L, 0, .3); cx.restore() }")
r("{ const y = J.k === 'theft' ? J.py : baseY(J, STAND_AT[1]); if (y > -80 && y < H + 80 && J.st === 'in') for","{ const y = J.py; if (!day && y > -80 && y < H + 80 && J.st === 'in') for")
r("// night: everything on the ground goes blue","// night (Night Raid only): everything on the ground goes blue")
open(p,'w',encoding='utf-8').write(s)
