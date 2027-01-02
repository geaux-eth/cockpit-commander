# TONITRUS's fight in the dark storm (GEAUX, Jan 1, 8:48 pm: "Let me see what the dark fight would look like"). A PREVIEW: only ?job=tonitrus&dark shows it until he says yes (aeStorm())
import base64,json,re
R='/home/claude/cockpit-commander/'; P=R+'master.html'; s=open(P).read(); G=R+'tools/aether/game.js'; g=open(G).read()
b64=lambda f,m='image/webp':f'data:{m};base64,'+base64.b64encode(open(R+f,'rb').read()).decode()
if 'd_twE_gl0' not in s:
    i=s.index('UIK.d_twE_g0 = '); s=s[:i]+''.join(f"UIK.d_twE_gl{k} = '{b64(f'art/aether/gl{k}.webp')}';\n" for k in range(10))+s[i:]
    i=s.index('"zhum": "data:audio') if '"zhum": "data:audio' in s else s.index("zhum\": \"data:audio")-1; s=s[:i]+''.join(f'"thun{k}": "{b64(f"audio/sfx/aether/thun{k}.mp3","audio/mpeg")}", ' for k in (1,2))+s[i:]
def rep(a,b):
    global g; assert g.count(a)==1,(g.count(a),a[:90]); g=g.replace(a,b)
L=open(''+R+'tools/aether/lightning_places.txt').readline().strip()
rep("function aeGround() {","""/* --- the storm round TONITRUS: the sky goes dark as it comes, lightning lights whole painted clouds from the inside (never a circle, never the open sky), and the sun comes back when it gets away --- */
const aeStorm = () => TESTCOPY && /[?&]dark\\b/.test(location.search), STORM = '#4c609a', AEL = @L@;   // which cloud tile, where on it, half its size
const islD = {}; function darkOf(k) { if (islD[k]) return islD[k]; const im = UI['d_twE_' + k]; if (!sprOk(im)) return null; const c = document.createElement('canvas'); c.width = im.naturalWidth; c.height = im.naturalHeight; const g = c.getContext('2d'); g.drawImage(im, 0, 0); g.globalCompositeOperation = 'multiply'; g.fillStyle = '#7484b8'; g.fillRect(0, 0, c.width, c.height); g.globalCompositeOperation = 'destination-in'; g.drawImage(im, 0, 0); return islD[k] = c }
function strike(pick, loud) { const q = F.ae, S = 1120, n0 = Math.floor(q.S / S), C = []; for (let n = n0; n * S < q.S + H; n++) AEL.forEach((a, i) => { const y = H + q.S - S * (n + 1) + a[2]; if (a[0] === n % 2 && y > 20 && y < H - 60 && q.li !== i && !q.L.some(l => l.i === i)) C.push({ i, n, y }) }); if (!C.length) return; const c = C[Math.random() * C.length | 0]; q.li = c.i; q.L.push({ i: c.i, n: c.n, t: 0, k: rnd(.75, 1), d: Math.random() < .6 }); if (!loud) later.push({ t: rnd(.12, .5), f: () => sp(['thun1', 'thun2'][Math.random() * 2 | 0], rnd(.3, .5), .3, rnd(.85, 1.1)) }) }
function stormStep(dt) { const q = F.ae; if (!q.storm) return; q.L = q.L || []; q.dk = clamp((q.dk || 0) + (q.storm === 1 ? dt / 1.6 : -dt / 3.2), 0, 1); for (const l of q.L) l.t += dt; q.L = q.L.filter(l => l.t < .7); if (q.storm === 1) { q.lt = (q.lt ?? .8) - dt; if (q.lt <= 0) { strike(); q.lt = rnd(1.5, 3.4) } } }
const litOf = l => { const a = t => t < 0 ? 0 : t < .035 ? t / .035 : Math.exp(-(t - .035) * 9); return Math.min(1, Math.max(a(l.t), l.d ? a(l.t - .15) * .8 : 0)) * l.k };   // on, out, and often once more
function stormSky() { const q = F.ae; if (!q.dk) return; cx.save(); cx.globalCompositeOperation = 'multiply'; cx.globalAlpha = q.dk; cx.fillStyle = STORM; cx.fillRect(-20, -20, W + 40, H + 40); cx.restore(); for (const l of q.L) { const a = AEL[l.i], im = UI['d_twE_gl' + l.i], r = a[3], k = litOf(l) * q.dk; if (!sprOk(im) || k < .02) continue; cx.save(); cx.globalAlpha = k; cx.drawImage(im, a[1] - 20 - r, H + q.S - 1120 * (l.n + 1) + a[2] - r, r * 2, r * 2); cx.restore() } }
function aeGround() {""".replace('@L@',L))
rep("if (sprOk(im)) cx.drawImage(im, -20, top, 400, S + .6) }","if (sprOk(im)) cx.drawImage(im, -20, top, 400, S + .6) } stormSky(); const dk = q.dk || 0;")
rep("softSh(o.k, o.x + 30, o.y + 66, c[0] * .94, c[1] * .94, .24) }","softSh(o.k, o.x + 30, o.y + 66, c[0] * .94, c[1] * .94, .24 * (1 - dk * .6)) }")
rep("if (sprOk(im)) cx.drawImage(im, o.x - c[0] / 2, o.y - c[1] / 2, c[0], c[1]); if (o.dead)","if (sprOk(im)) cx.drawImage(im, o.x - c[0] / 2, o.y - c[1] / 2, c[0], c[1]); if (dk) { const d = darkOf(o.k); if (d) { cx.save(); cx.globalAlpha = dk; cx.drawImage(d, o.x - c[0] / 2, o.y - c[1] / 2, c[0], c[1]); cx.restore() } } if (o.dead)")
rep("if (q.fast) SCR +=","stormStep(dt); if (q.fast) SCR +=")
rep("if (!q.go) { q.go = 1;","if (!q.go) { q.go = 1; if (F.ae.storm) { F.ae.storm = 2; for (let i = 0; i < 3; i++) strike(0, 1); sp('thun1', .6, 0, .9) }")
open(G,'w').write(g)
a="if (!w.arrived) { F.ae.fast = 1; arrive('TONITRUS', 'INCOMING ENEMY FORTRESS'); return }"; assert s.count(a)==1 or 'F.ae.storm = 1' in s
s=s.replace(a,"if (!w.arrived) { F.ae.fast = 1; if (aeStorm()) { F.ae.storm = 1; F.ae.L = [] } if (arrive('TONITRUS', 'INCOMING ENEMY FORTRESS') && F.ae.storm) F.ae.dk = 1; return }")
open(P,'w').write(s)
