# Jan 1, evening (GEAUX: "Yeah. Awesome"): each boss gets its own music, and DRAKKEN's arrival video goes into the game
import base64
p='master.html'; s=open(p).read()
def r(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a[:90]); s=s.replace(a,b)
B=dict(bDread=('dreadnought',38.650,.73),bTimber=('timberwatch',31.554,.66),bDrakken=('drakken',41.989,.75),bWar=('warpath',33.127,.72),bTon=('tonitrus',45.964,.78),bDoom=('doomtooth',45.964,.74),bWeapon=('secretweapon',38.650,.72))
r('const MUS_SRC = {"m2":','const MUS_SRC = {'+', '.join(f'"{k}": "data:audio/mpeg;base64,{base64.b64encode(open("/tmp/bm/"+v[0]+".mp3","rb").read()).decode()}"' for k,v in B.items())+', "m2":')
r("m8: { a: 48.483, b: 98.685, g: 1.1, lvl: 1 },","m8: { a: 48.483, b: 98.685, g: 1.1, lvl: 1 },\n  // each boss's own tune (tools/bossmusic). It takes over as the boss's name lands\n  "+', '.join(f"{k}: {{ a: .25, b: {b}, g: {g}, lvl: 1 }}" for k,(_,b,g) in B.items())+",")
# F.bm: 1 = the level's music stops for the alarm, 2 = the boss's tune, 3 = the boss is down, quiet for the explosions. F.md = how loud the level's music may be (it sinks while DOOMTOOTH swims by)
r("function musTick() {\n","const BOSSMUS = { blimp: 'bDread', fort: 'bTimber', longship: 'bDrakken', wartrain: 'bWar', skyfort: 'bTon', doom: 'bDoom', robot: 'bWeapon' }, bossMus = () => F && !F.patrol && !F.job && !F.gc && BOSSMUS[F.st && F.st.boss] || '';\nfunction bmStep() { if (!F || !F.bm) return ''; if (F.bm === 1 && F.air && F.air.t >= BEAT * 5 - .3) F.bm = 2; if (F.bm === 2 && boss && boss.dead) F.bm = 3; return F.bm === 2 ? (musBufs[bossMus()] ? bossMus() : missionMus()) : 'hush' }\nfunction musTick() {\n")
r("if (missionMus() !== 'm1') musLoad(missionMus());","if (missionMus() !== 'm1') musLoad(missionMus()); if (bossMus()) musLoad(bossMus());")
r("  const want = state === 'play' || state === 'paused' || state === 'dead' ? (musBufs[missionMus()] ? missionMus() : 'm1')","  const flt = state === 'play' || state === 'paused' || state === 'dead', bm = flt ? bmStep() : ''; if (bm === 'hush') { if (musNow !== 'hush') { for (const k in musPlay) musStop(musPlay[k], F.bm === 1 ? .35 : 1.4); musPlay = {}; musNow = 'hush' } return }\n  const want = bm && musBufs[bm] ? bm : flt ? (musBufs[missionMus()] ? missionMus() : 'm1')")
r("if (want[0] === 'm' && stingUntil","if (/^[mb]/.test(want) && stingUntil")
r("const at = ac.currentTime + .05; musPlay[want] = musStart(want, at);","const at = ac.currentTime + .05; musPlay[want] = musStart(want, at); if (want[0] === 'b') musPlay[want].g.gain.value = MUS[want].g;")
r("else if (musPlay[musNow]) musFade(musPlay[musNow], MUS[musNow].g, .4);","else if (musPlay[musNow]) musFade(musPlay[musNow], MUS[musNow].g * (flt && F && F.md !== undefined ? F.md : 1), flt && F && F.mds || .4);")
import re
i=s.index("function duckMusic(sec) {"); j=s.index("\n",i); s=s[:i]+"function duckMusic() { if (F) F.bm = 1 }"+s[j:]
s=s.replace("duckMusic(6.9)","duckMusic()")
i=s.index("function glDuck(v, sec) {"); j=s.index("\n",i); s=s[:i]+"function glDuck(v, sec) { F.md = v; F.mds = sec }"+s[j:]
g='tools/gloom/game.js'; t=open(g).read(); i=t.index("function glDuck(v, sec) {"); j=t.index("\n",i); open(g,'w').write(t[:i]+"function glDuck(v, sec) { F.md = v; F.mds = sec }"+t[j:])
r("sfx.warn(); banner = { t: 2.2, a: 'WARNING', b: 'Timberwatch' };","sfx.warn(); F.bm = 1; later.push({ t: 1.9, f: () => { if (F) F.bm = 2 } }); banner = { t: 2.2, a: 'WARNING', b: 'Timberwatch' };")
r("if (bt === 'robot' && F.opened) {","if (bt === 'robot') F.bm = 2; if (bt === 'robot' && F.opened) {")
# the arrival videos
CODE=r'''
/* ---- A BOSS'S ARRIVAL: a short movie with no words, in the middle of the flight, then the fight goes on from its name. BFV = one per boss (art/film, tools/bossvid). Not on the device yet = no movie, the usual WARNING ---- */
const BFV = { longship: { f: 'drakken' } }, bfOf = si => { const k = STAGES[si] && STAGES[si].boss, b = BFV[k]; if (b) b.k = k; return b };
async function bfLoad(si) { const b = bfOf(si); if (!b || b.ok || b.on) return; b.on = true; for (const o of Object.values(BFV)) if (o !== b && o.ok) { o.ok = false; o.v = o.buf = null; o.pr = 0 }
  const src = e => (window.BOSS_SRC || {})[b.f + e] || b.f + e, [v, a] = await Promise.all([grab(src('.mp4'), () => {}), grab(src('.mp3'), () => {})]);
  if (v) { const B = new Blob([v], { type: 'video/mp4' }); for (let n = 0; n < 4; n++) { const e = document.createElement('video'); e.muted = true; e.setAttribute('muted', ''); e.playsInline = true; e.setAttribute('playsinline', ''); e.preload = 'auto'; e.src = n > 2 ? src('.mp4') : URL.createObjectURL(B); b.v = e; for (let i = 0; i < 25 && e.readyState < 4 && !e.error; i++) await nap(100); if (!e.error) break; b.v = null; await nap(200) } }
  if (a) try { b.buf = await unpack(a) } catch (e) {} b.ok = !!b.v; b.on = false }
function bfPrime(si) { const b = bfOf(si), v = b && b.v; if (!v || b.pr) return; b.pr = 1; const q = v.play(); if (q) q.then(() => { if (view !== 'film') { v.pause(); v.currentTime = 0 } }).catch(() => { b.pr = 0 }) }
function bfHush(b) { if (b.n) { try { b.n.stop() } catch (e) {} b.n = null } }
function bfSound(b) { const v = b.v; bfHush(b); if (!ac || !b.buf || !fxOut || v.currentTime >= b.buf.duration) return; const n = b.n = ac.createBufferSource(); n.buffer = b.buf; n.connect(fxOut); n.start(0, v.currentTime); b.at = ac.currentTime - v.currentTime }
// true = the movie is on and `then` comes after it. Once per visit: trying the same boss again goes straight to the fight
function bfShow(then) { const b = bfOf(F.si), v = b && b.v; if (!b || !b.ok || b.seen || !v) return false; b.seen = 1; audio(); let was = false; try { was = !!localStorage.getItem('sl-' + b.f) } catch (e) {}
  drag = null; dragId = null; hideUI(); view = 'film'; state = 'ui'; if (musOut) musOut.gain.value = 0; let raf = 0; const f0 = F;
  const go = () => { if (go.d) return; go.d = 1; cancelAnimationFrame(raf); clearTimeout(go.w); bfHush(b); v.onended = v.onerror = v.onpause = v.onplaying = null; v.pause(); v.remove(); try { v.currentTime = 0; localStorage.setItem('sl-' + b.f, '1') } catch (e) {} ui.classList.remove('on'); ui.innerHTML = ''; view = ''; if (F !== f0) return; state = 'play'; last = performance.now(); then() };
  ui.innerHTML = `<div id="film">${was ? '<button class="b3" data-act="filmSkip">Skip</button>' : ''}</div>`; ui.classList.add('on'); filmShow.go = go; ui.querySelector('#film').prepend(v); try { if (v.currentTime) v.currentTime = 0 } catch (e) {}
  v.onended = go; v.onerror = go; v.onplaying = () => { clearTimeout(go.w); bfSound(b) }; v.onpause = () => { bfHush(b); if (!go.d && !v.ended && !document.hidden) setTimeout(() => { if (!go.d && v.paused && !document.hidden) v.play().catch(go) }, 120) };
  const tick = () => { if (go.d) return; raf = requestAnimationFrame(tick); if (b.n && ac.state === 'running' && !v.paused && Math.abs(ac.currentTime - b.at - v.currentTime) > .14 && performance.now() - (b.rs || 0) > 1500) { b.rs = performance.now(); bfSound(b) } }; tick();
  go.w = setTimeout(go, 4000); const q = v.play(); if (q) q.catch(go); return true }   // a phone that won't play it goes straight on to the fight
document.addEventListener('visibilitychange', () => { const v = F && view === 'film' && (bfOf(F.si) || {}).v; if (v && v.isConnected && !document.hidden && v.paused && !v.ended) v.play().catch(() => {}) });
'''
k="function showHangarOrStart() {"; r(k,CODE.strip('\n')+"\n"+k)
r("if (bt === 'longship' && dgOn()) { if (!w.arrived) { F.air = { t: 0, name: 'DRAKKEN', s: 'INCOMING ENEMY WARSHIP' }; sfx.airship(); duckMusic(); later.push({ t: 3.3, f: () => spawnWave({ k: 'boss', arrived: 1 }) }); return }",
  "if (bt === 'longship' && dgOn()) { if (!w.arrived) { arrive('DRAKKEN', 'INCOMING ENEMY WARSHIP'); return }")
r("function duckMusic() {","// the movie ends under the WARNING tape, so the fight picks up at the strip after it\nfunction arrive(name, s, at = 3.3) { const go = t => { F.air = { t, name, s }; if (!sfxBufs.bossAlarm || !t) sfx.airship(); else spFrom('bossAlarm', .85, t); later.push({ t: Math.max(.05, at - t), f: () => spawnWave({ k: 'boss', arrived: 1 }) }) }; duckMusic(); if (!bfShow(() => go(BEAT * 2))) go(0) }\nfunction spFrom(k, g, at) { if (!ac || muted || sfxVol <= 0 || !sfxBufs[k]) return; const s = ac.createBufferSource(), v = ac.createGain(); s.buffer = sfxBufs[k]; v.gain.value = g; s.connect(v); v.connect(fxOut || ac.destination); s.start(0, Math.min(at, s.buffer.duration - .05)) }\nfunction duckMusic() {")
r("function loadPage(si) { if (si === 6) mageLoad();","function loadPage(si) { if (si === 6) mageLoad(); bfLoad(si);")
r("if (S && S.stage >= 5) setTimeout(mageLoad, 4000);","if (S && S.stage >= 5) setTimeout(mageLoad, 4000); if (S) setTimeout(() => bfLoad(S.stage), 5000);")
r("if (mageWants(si, patrol, job)) { mageLoad(); magePrime() }","if (mageWants(si, patrol, job)) { mageLoad(); magePrime() } if (!patrol && !job) { bfLoad(si); bfPrime(si) }")
r("new Set([FILM, MGF, MGA, ...","new Set([FILM, MGF, MGA, ...Object.values(window.BOSS_SRC || {}), ...")
# straight to a boss, for trying it out
r("|prodesta|powerups)\\b/","|prodesta|powerups|drakken)\\b/")
r("const JOBQ = TESTCOPY && (","const TOBOSS = TESTCOPY && /[?&]job=(drakken)\\b/.test(location.search); const JOBQ = TESTCOPY && (")
r(".replace('groundcrew', 'crew');",".replace('groundcrew', 'crew').replace('drakken', 'frozendaggers');")
r("  if (job) jobStart(); else if (school","  if (!job && !school && !patrol && TOBOSS) { const q = spawnQ.find(o => o.k === 'boss'), n = q ? Math.max(0, q.t - 3.5) : 0; if (q) { spawnQ = [q]; F.t = n; F.opened = true; for (const o of [F.tw, F.dg, F.cs, F.ae, F.gl]) if (o) o.D += n * 70; if (si === 0) F.shore = Math.max(1, (n - SHORE_AT()) * 70) } }\n  if (job) jobStart(); else if (school")
open(p,'w').write(s)
d='tools/deploy_split.py'; t=open(d).read()
a="src=src.replace('<script>','<script>window.ART_V="; assert t.count(a)==1
t=t.replace(a,"BOSSF={n+e:open(os.path.join(R,'art/film',n+e),'rb').read() for n in ('drakken',) for e in ('.mp4','.mp3')}   # the bosses' arrival videos and their sound\n"+a.replace("window.ART_V=","window.BOSS_SRC='+json.dumps({k:k+'?v='+hashlib.sha1(b).hexdigest()[:8] for k,b in BOSSF.items()})+';window.ART_V="))
a="open(os.path.join(out,'mage.mp4'),'wb').write(MV);"; assert t.count(a)==1; t=t.replace(a,"[open(os.path.join(out,k),'wb').write(b) for k,b in BOSSF.items()]; "+a); open(d,'w').write(t)
