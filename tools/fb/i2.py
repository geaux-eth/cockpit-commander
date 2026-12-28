# GEAUX, Dec 27 (11:54 pm): win all the dogfights and you win the BLAZING WINGS pin. Run once, after i1.py.
import base64
D='art/duel/'; b64=lambda f:base64.b64encode(open(D+f,'rb').read()).decode()
s=open('master.html').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:110]); s=s.replace(a,b)
r("UIK.d_gunner = ","UIK.d_blaze = 'data:image/webp;base64,"+b64('blaze.webp')+"';\nUIK.d_gunner = ")
r("\nconst turnTag = t =>","\nconst PINBURN = \"data:image/webp;anim=1;base64,"+b64('blazeBurn.webp')+"\";\nconst turnTag = t =>")
r("let goldDue = false;","pinWon = () => ACE.every((_, i) => (S.aces || {})[i]); let prizes = [];   // won, and about to be shown")
i=s.index("function goldPage(next) {"); j=s.index("\nconst shapes = {}",i)
s=s[:i]+"""// each prize gets its own page once, on the way out of the page that won it
const PRIZE = { gold: ['GOLDEN GUNNER', 'You earned every Medal of Accuracy.', GOLDTURN, 'A golden fighter plane on a wooden stand', 'It stands on your medal cabinet in the Ops Room.'], pin: ['BLAZING WINGS', 'You won every dogfight.', PINBURN, "A pilot's gold wings on fire", 'The pin goes in your medal cabinet in the Ops Room.'] };
function prizePage(k, next) { const u1 = n => `calc(${n}*var(--u))`, c = (y, z, f) => `style="left:${u1(20)};width:${u1(320)};top:${u1(y)};font-size:${u1(z)};text-align:center;white-space:normal${f ? ';font-family:Typed,monospace' : ''}"`, P = PRIZE[k]; S[k] = 1; save(); musSting('win'); haptic([60, 40, 60]);
  showUI(`<div class="sheet4"><div class="sh" style="top:${u1(8)};height:${u1(566)}"></div><div class="t" ${c(34, 31, 1)}>${P[0]}</div><div class="t" ${c(80, 14.5)}>${P[1]}</div><img style="left:${u1(k === 'gold' ? 45 : 25)};top:${u1(120)};width:${u1(k === 'gold' ? 270 : 310)};height:${u1(340)};object-fit:contain" src="${P[2]}" alt="${P[3]}"><div class="t" ${c(486, 14.5)}>${P[4]}</div>
    <button class="b3 go" style="left:${u1(8)};top:${u1(582)};width:${u1(344)};height:${u1(47)};font-size:${u1(17)}" data-act="${next}">Continue</button></div>`) }"""+s[j:]
r("if (goldWon() && !S.gold) goldDue = true }","if (goldWon() && !S.gold) prizes.push('gold') }")
r("if (goldDue && ['hangar', 'next', 'toRescue'].includes(b.dataset.act)) { goldDue = false; S.gold = 1; save(); goldPage(b.dataset.act); return }","if (prizes.length && ['hangar', 'next', 'toRescue', 'goldDemo'].includes(b.dataset.act)) { prizePage(prizes.shift(), b.dataset.act); return }")
r("(S.aces[J.a] || 0) + 1;","(S.aces[J.a] || 0) + 1; if (ok && J.k === 'duel' && !S.demo && pinWon() && !S.pin) prizes.push('pin');")
r("if (ART_READY) goldPage('goldDemo');","if (ART_READY) { prizes = ['pin']; prizePage('gold', 'goldDemo') }")
r("  // the glass\n","  put('d_blaze', pinWon(), 833, 1068 - 52, 330);   // the Blazing Wings pin sits under Prodesta and The Vortex, which have no aces\n  // the glass\n")
r("page('Medals of Accuracy', 'Shoot down 90% in a mission to earn its medal. Earn all eight to win the Golden Gunner. Win a dogfight to earn that ace\\'s wings.'","page('Medal cabinet', 'Shoot down 90% in a mission to earn its Medal of Accuracy. Earn all eight to win the Golden Gunner. Win every dogfight to win the Blazing Wings.'")
r("""<div class="t" ${at(68, 252, 0, `font-size:${u1(16)};font-family:Typed,monospace`)}>Medal of Accuracy</div><div class="t" ${at(68, 274, 0, `font-size:${u1(13)}`)}>${medal ? `You shot down ${pct}%.` : `You shot down ${pct}%. You need 90%.`}</div>""","""<div class="t" ${at(68, medal ? 252 : 244, 0, `font-size:${u1(16)};font-family:Typed,monospace`)}>Medal of Accuracy</div><div class="t" ${at(68, medal ? 274 : 265, 0, `font-size:${u1(13)}`)}>You shot down ${pct}%.${medal ? '' : '<br>Shoot down 90% to earn it.'}</div>""")
r("const q = 112; cx.drawImage(im, -w / 2 + 12, 88 - q","const q = 100; cx.drawImage(im, -w / 2 + 14, 100 - q")
open('master.html','w').write(s)
