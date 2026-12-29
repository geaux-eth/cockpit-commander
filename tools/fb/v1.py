# GEAUX, Dec 29, 3:28 pm: "I like A with the sparks", and the fight waits for Orpington: "if Orpington needs to say something and the thing pops up, that there's a pause between enemies or attacks"
import base64
P='master.html'; s=open(P).read()
def r(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a[:90]); s=s.replace(a,b)
i=s.index("UIK.n_radio0 = "); s=s[:i]+"UIK.n_stain = 'data:image/png;base64,"+base64.b64encode(open('art/radio/stain.png','rb').read()).decode()+"';\n"+s[i:]
# --- who waits for whom
r("function say(text, dur) { if (!radio.length) sfx.radio(.22); radio.push({ text, t: Math.max(dur || 4, 1.2 + text.length * .055), age: 0, out: 0 }); if (radio.length > 3) radio.shift() }",
"""// o.now: up at once (your own strike); o.ok: still worth saying when its turn comes?
function say(text, dur, o) { const m = { text, t: Math.max(dur || 4, 1.2 + text.length * .055), age: 0, out: 0, w: 0, ...o }; if (m.now) { radio = [m, ...radio.filter(q => !q.up)]; radK = 0 } else radio.push(m); if (radio.length > 3) radio.splice(1, 1) }
/* THE FIGHT WAITS FOR THE COMMANDER (GEAUX, Dec 29: getting hit behind a big message is "not fair"). While he has something to say, or a big warning is across the screen: nobody new comes in and nobody fires.
   His card only comes up once the small ones and their fire are gone; big ones stay where they are and hold their fire. Nothing can hurt you while it's up. */
const hush = () => !!F && !F.gc && !F.warm && (radio.length > 0 || !!F.air), cardUp = () => radio.length > 0 && !!radio[0].up;
const staysPut = e => e.type === 'boss' || e.type === 'robot' || e.type === 'mage' || (e.type === 'gun' && e.t < 15) || (e.type === 'bomber' && e.t < 24);
function stepHush(dt) {
  if (!hush()) return;
  if (spawnQ.length && spawnQ[0].t < F.t + .6) for (const q of spawnQ) q.t += dt; if (F.patrol) F.patrol.at += dt;
  const m = radio[0]; for (const e of enemies) if (!e.dead) {
    e.fire = Math.max(e.fire, e.hold = e.hold || rnd(.5, 1.2)); for (const k of ['mn', 'hv', 'keg', 'mineT', 'torpT', 'sum']) if (e[k] !== undefined) e[k] += dt; if (e.vol) e.vol += dt;
    if (staysPut(e)) { if (e.type === 'gun') e.t = Math.min(e.t, 14.9); if (e.type === 'bomber') e.t = Math.min(e.t, 23.9) } else if (m && m.w > 1.6 && !e.leave) { e.leave = 1; e.nc = 1; F.spawned-- } }
}
const clearSky = () => !F || F.gc || F.warm || state !== 'play' || (!ebullets.length && !F.air && !enemies.some(e => !e.dead && !staysPut(e)));
function stepRadio(dt) {
  let m = radio[0]; if (m && !m.up) { m.w += dt; if (m.ok && !m.ok()) { radio.shift(); m = null } else if (m.now || clearSky()) { m.up = 1; F.trayWant = false; sfx.radio(.22) } }
  const up = m && m.up; radK = up ? Math.min(1, radK + dt / .3) : Math.max(0, radK - dt / .35);
  if (up) { if (radK >= .6) m.age += dt; if (m.t > 0) { m.t -= dt; if (m.t <= 0) sfx.radio(.16) } else { m.out += dt; if (m.out >= .3) radio.shift() } }
}""")
i=s.index("  radK = radio.length ? Math.min(1, radK + dt / .3)"); j=s.index("  flash = Math.max(0, flash - dt * 2)",i); s=s[:i]+"  stepRadio(dt); stepHush(dt);\n"+s[j:]
r("l.t -= dt; if (l.t <= 0 && !l.done) { l.done = true; l.f() } }","if (l.en && hush()) continue; l.t -= dt; if (l.t <= 0 && !l.done) { l.done = true; l.f() } }")
r("later.push({ t: 2.2, f: () => { addE('dive', 46","later.push({ en: 1, t: 2.2, f: () => { addE('dive', 46")
r("later.push({ t: d > 0 ? 3.5 : 1.8, f: () => addE('fighter'","later.push({ en: 1, t: d > 0 ? 3.5 : 1.8, f: () => addE('fighter'")
r("function shoot(e, a, sp, r, col) {\n","function shoot(e, a, sp, r, col) {\n  if (hush()) return;\n")
r("function playerHit(big) {\n","function playerHit(big) {\n  if (cardUp() && !F.gc && !F.warm) return;\n")
r("radio = []; radK = 0; say('Ground crew, fire!', 1.15);","say('Ground crew, fire!', 1.15, { now: 1 });")
r("you're smoking! Swap out!`, 3);","you're smoking! Swap out!`, 3, { ok: () => cur() === c && c.hp > 0 && c.hp <= 2 && aliveCount() > 1 });")
# the plane never hides behind the card: the bottom of the sky comes up a little while it's there
r("  if (F.swapFx) { F.swapFx.t += dt; if (F.swapFx.t > .7) F.swapFx = null }","  if (radK > 0 && !F.gc) F.y = Math.min(F.y, H - 90 - 46 * radK);\n  if (F.swapFx) { F.swapFx.t += dt; if (F.swapFx.t > .7) F.swapFx = null }")
# tapping the corner still opens the squad: he stops talking first
r("{ F.trayWant = !F.trayWant; F.trayIdle = 0; sfx.tick && sfx.tick(); return } }","{ if (cardUp()) { radio[0].t = 0; F.trayWant = true } else F.trayWant = !F.trayWant; F.trayIdle = 0; sfx.tick && sfx.tick(); return } }")
r("F.tray += ((F.trayWant ? 1 : 0) - F.tray)","F.tray += ((F.trayWant && radK < .3 ? 1 : 0) - F.tray)")
# --- the look: the pilot leaves, the radio comes up alone, and the card grows out of its speaker
i=s.index("  if (k > .02) { const im = radio.length && (T * 4 % 1) < .55 ? UI.n_radio1"); j=s.index("\n",i); s=s[:i]+s[j+1:]
r("k = main ? radK : 0, sh = main && F.hurtT","k = 0, sh = main && F.hurtT")
r("  pilotBust(c, true); if (!F.job) { bombCount(14, 50); loadHud() }   // the bombs hop above the radio while he talks","  if (radK < .45) { cx.save(); cx.translate(0, Math.pow(Math.min(1, radK / .42), 2) * 130); pilotBust(c, true); cx.restore() } if (!F.job) { bombCount(14, 50); loadHud() }")
i=s.index("  // radio: messages grow up out of the set and shrink back into it"); j=s.index("/* ================= the Workshop: upgrade a plane's armor",i)
s=s[:i]+r"""  drawRadio();
}
// Orpington on the radio (GEAUX, Dec 29: "A with the sparks"): the pilot and the health bar are gone, his radio stands alone, sparks jump off the aerial, and the card's tail is a bolt that comes out of the speaker
const RDC = {}, rdCut = (im, x, y, w, h, k) => { if (RDC[k]) return RDC[k]; const c = document.createElement('canvas'); c.width = w; c.height = h; c.getContext('2d').drawImage(im, -x, -y); return RDC[k] = c };
function spark(x, y, a, L) { cx.save(); cx.translate(x, y); cx.rotate(a); cx.scale(L / 24, 1); cx.beginPath(); [[0, -1.2], [13, -5], [11, -.6], [24, -1], [9.5, 5], [11.5, 1], [0, 1.8]].forEach((p, i) => i ? cx.lineTo(...p) : cx.moveTo(...p)); cx.closePath(); cx.restore(); cx.lineJoin = 'round'; cx.strokeStyle = '#2b1a10'; cx.lineWidth = 3.4; cx.stroke(); cx.fillStyle = '#f6bd22'; cx.fill() }
function drawRadio() {
  if (radK < .02) return; const m = cardUp() ? radio[0] : null, u = Math.max(0, (radK - .3) / .7), up = 1 - Math.pow(1 - u, 3), talk = !!m && m.age > .12 && m.out <= 0, seed = Math.floor(T * 9), rn = n => { const v = Math.sin(n * 91.7 + seed * 37.3) * 43758.5; return v - Math.floor(v) };
  const h = 132, foot = H - 4, rx = 37, im = talk && (T * 4 % 1) < .55 ? UI.n_radio1 : UI.n_radio0, w = h * 192 / 473, sx = rx + 6, sy = foot - h * .556;
  if (sprOk(im)) { cx.save(); cx.translate(rx + (talk ? Math.sin(T * 60) * .5 : 0), foot + (1 - up) * (h + 34)); cx.rotate(-.04 + (talk ? Math.sin(T * 47) * .006 : 0)); cx.drawImage(im, -w / 2, -h, w, h); cx.restore() }
  if (talk) { const ax = rx - 7, ay = foot - h + 5; [[-2.6, 19], [-1.95, 23], [-1.15, 23], [-.5, 19]].forEach(([a, L], i) => { if ((i + seed) % 3) spark(ax + Math.cos(a) * 8, ay + Math.sin(a) * 8, a + (rn(i) - .5) * .16, L * (.85 + rn(i + 5) * .3)) }) }
  if (!m || !sprOk(UI.n_form)) return;
  const inK = Math.min(1, m.age / .3), outK = Math.min(1, m.out / .28), e = inK < 1 ? 1 + 2 * Math.pow(inK - 1, 3) + Math.pow(inK - 1, 2) : 1 - outK * outK; if (e < .01) return;
  const b = 98, bw = W - b - 5, hh = 98, t = H - 3 - hh, q = 7, j = talk ? (rn(1) - .5) * 1.4 : 0, tx = b + 73;
  if (!m.pg) [m.z, m.pg] = radioFit(m.text, b + bw - tx - 8, 3); const all = m.pg, np = all.length, lines = all[Math.min(np - 1, Math.floor(m.age / (m.age + Math.max(m.t, .001)) * np))];
  cx.save(); cx.globalAlpha = Math.min(1, e * 1.6); cx.translate(sx, sy); cx.scale(e, e); cx.translate(-sx, -sy);
  cx.beginPath(); cx.moveTo(b + q, t); cx.lineTo(b + bw - q, t); cx.quadraticCurveTo(b + bw, t, b + bw, t + q); cx.lineTo(b + bw, t + hh - q); cx.quadraticCurveTo(b + bw, t + hh, b + bw - q, t + hh); cx.lineTo(b + q, t + hh); cx.quadraticCurveTo(b, t + hh, b, t + hh - q);
  for (const [x, y] of [[b, t + 71], [b - 20, t + 54 + j], [b - 15.5, t + 45.5 + j], [sx, sy], [b - 10.5, t + 25.5 + j], [b - 14, t + 34 + j], [b, t + 39], [b, t + q]]) cx.lineTo(x, y); cx.quadraticCurveTo(b, t, b + q, t); cx.closePath();
  cx.save(); cx.clip(); cx.drawImage(rdCut(UI.n_form, 190, 92, 330, 104, 'paper'), b - 58, t, bw + 58, hh); if (sprOk(UI.n_stain)) cx.drawImage(UI.n_stain, b + bw - 27, t + hh - 21.5, 26.5, 21); cx.restore(); cx.lineWidth = 2.8; cx.strokeStyle = '#2b1a10'; cx.lineJoin = 'round'; cx.stroke();
  cx.drawImage(rdCut(UI.n_form, 40, 24, 738, 44, 'strip'), b + 5, t + 5, bw - 10, 21); stencil('COMMANDER ORPINGTON', b + bw / 2, t + 16.2, 14, '#fdf0d3', 'center');
  if (sprOk(orpImg)) { const ph = 64 * orpImg.naturalHeight / orpImg.naturalWidth; cx.save(); cx.beginPath(); cx.rect(b + 1.3, t, 90, hh - 1.3); cx.clip(); cx.drawImage(orpImg, b + 6, t + hh - 1.3 - ph, 64, ph); cx.restore() }
  cx.fillStyle = '#2b1a10'; cx.font = m.z + 'px ' + BODYF; cx.textAlign = 'left'; cx.textBaseline = 'middle'; lines.forEach((l, i) => cx.fillText(l, tx, t + 43 + (3 - lines.length) * 8.5 + i * 17)); cx.restore();
}


"""+s[j:]
r("get radK() { return radK },","get radK() { return radK }, get card() { return cardUp() }, get hush() { return hush() },")
open(P,'w').write(s)
