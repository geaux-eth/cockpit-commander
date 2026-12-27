p='b/index.html'; s=open(p).read()
def r(a,b):
    global s; assert s.count(a)==1,(s.count(a),a[:60]); s=s.replace(a,b)
r("function drawCraft(p, x, y, t, fx) {","function drawCraft(p, x, y, t, fx) { if (window.__hide) return;")
r("const k = B.len ? B.len / B.fh : B.span / B.fw; shade(SPR[B.set].shadow, x, y,","const k = B.len ? B.len / B.fh : B.span / B.fw, hh_ = window.__h || 0; shade(SPR[B.set].shadow, x + hh_ * 26, y + hh_ * 54,")
r("    for (const b of bullets) if (!b.bomb && b.shell) {","    if (window.__ace) __ace(cx);\n    for (const b of bullets) if (!b.bomb && b.shell) {")
r("    drawPieces(); drawFx(false); if (F.raid) drawRaid();","    drawPieces(); if (window.__loop) __loop(cx); drawFx(false); if (F.raid) drawRaid();")
r("window.__game = {","window.__x = { SPR, rollIm, propF, drawProp, explode, sprOk, SHD, get fx() { return fx }, get bullets() { return bullets }, noSpawn() { spawnQ = []; enemies.length = 0; ebullets.length = 0; items.length = 0 }, dark(b) { return b }, shake(v) { shake = v }, dmgSmoke(x, y, d) { fx.push({ k: d ? 'smokeD' : 'smokeL', n: 6, x, y, vx: 0, vy: 40, t: 0, life: .7, size: 24 }) } };\nwindow.__game = {")
open(p,'w').write(s)
