# Jan 1: the Dark Mage's opening goes into Prodesta (GEAUX: "Badass!"). The picture is a silent movie, the sound is its own track, and the game types his words itself so any squadron's name fits
import base64
p='master.html'; s=open(p).read()
def r(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a[:90]); s=s.replace(a,b)
r("UIK.n_strip = 'data:image/webp;base64,","UIK.n_stripM = 'data:image/webp;base64,"+base64.b64encode(open('art/film/mage_strip.webp','rb').read()).decode()+"';\nUIK.n_strip = 'data:image/webp;base64,")
CSS=""".dlg .nm.mg{background:url(${UIK.n_stripM}) center/100% 100% no-repeat}#mgb{position:absolute;left:calc(9*var(--u));right:calc(9*var(--u));bottom:calc(20*var(--u));height:calc(136*var(--u));cursor:default;transform:translateY(140%);transition:transform .22s cubic-bezier(.2,.8,.3,1)}#mgb.on{transform:none}#mgb .dt{font-size:calc(17*var(--u));line-height:1.36;min-height:0}
"""
r(".dlg{display:flex;flex-direction:column;box-sizing:border-box}.pan{",CSS+".dlg{display:flex;flex-direction:column;box-sizing:border-box}.pan{")
CODE=r'''
/* ---- PRODESTA'S OPENING: the Dark Mage comes in himself, then sends out The Secret Weapon. His words are GEAUX's own (prompts/mage_script_geaux.md): don't change them ----
   The movie has no words and no sound of its own. MGL = when each line starts, how long it takes to type, when it goes (seconds into the movie; tools/mage/tl.json) */
const MGF = window.MAGE_SRC || 'mage.mp4', MGA = window.MAGE_SND || 'mage.mp3', MG = { ok: false, on: false, v: null, buf: null, n: null, raf: 0 };
const MGL = [[4.65, 1.1, 6.7, q => 'So this is the famous ' + q + '.'], [6.7, .36, 8.307, () => 'I am…'], [8.307, 1.09, 10.748, () => 'Unimpressed.'], [10.748, 2.5, 14.281, () => "Every clan I sent for Franky's apples came back empty-handed because of you."], [14.281, .33, 16.831, () => 'No matter.', 15.061, .8, () => "I'm done sending clans."], [16.831, .97, 19.0, () => 'Time to deal with you myself!'], [19.548, .9, 21.05, () => 'Send out The Secret Weapon!']];
const mageSquad = () => { const n = String(S && S.squadron || '').trim().replace(/^the\s+/i, '').replace(/[.!?]+$/, ''); return n || 'Squadron' };
async function mageLoad() { if (MG.ok || MG.on) return; MG.on = true; const [v, a] = await Promise.all([grab(MGF, () => {}), grab(MGA, () => {})]);
  if (v) { const b = new Blob([v], { type: 'video/mp4' }); for (let n = 0; n < 4; n++) { const e = document.createElement('video'); e.muted = true; e.setAttribute('muted', ''); e.playsInline = true; e.setAttribute('playsinline', ''); e.preload = 'auto'; e.src = n > 2 ? MGF : URL.createObjectURL(b); MG.v = e; for (let i = 0; i < 25 && e.readyState < 4 && !e.error; i++) await nap(100); if (!e.error) break; MG.v = null; await nap(200) } }
  if (a) try { MG.buf = await unpack(a) } catch (e) {} MG.ok = true; MG.on = false }
// a phone that saves power only lets a movie start from a tap: the tap on Take off starts it and stops it again at once
function magePrime() { const v = MG.v; if (!v || MG.pr) return; MG.pr = 1; const q = v.play(); if (q) q.then(() => { if (view !== 'film') { v.pause(); v.currentTime = 0 } }).catch(() => {}) }
const mageWants = (si, patrol, job) => si === 6 && !patrol && !job;
function mageHush() { if (MG.n) { try { MG.n.stop() } catch (e) {} MG.n = null } }
function mageSound(v) { mageHush(); if (!ac || !MG.buf || !fxOut || v.currentTime >= MG.buf.duration) return; const n = MG.n = ac.createBufferSource(); n.buffer = MG.buf; n.connect(fxOut); n.start(0, v.currentTime); MG.at = ac.currentTime - v.currentTime }
function mageShow(then) { const v = MG.v; if (!v) { then(); return } audio(); if (musOut) musOut.gain.value = 0; hideUI(); view = 'film'; state = 'ui'; let seen = false; try { seen = !!localStorage.getItem('sl-mage') } catch (e) {}
  const go = () => { if (go.d) return; go.d = 1; cancelAnimationFrame(MG.raf); mageHush(); v.onended = v.onerror = v.onpause = v.onplaying = null; v.pause(); v.remove(); try { v.currentTime = 0; localStorage.setItem('sl-mage', '1') } catch (e) {} ui.classList.remove('on'); ui.innerHTML = ''; view = ''; then() };
  ui.innerHTML = `<div id="film"><div class="dlg" id="mgb"><b class="nm orp mg">The Dark Mage</b><div class="dt"></div></div>${seen ? '<button class="b3" data-act="filmSkip">Skip</button>' : ''}</div>`; ui.classList.add('on'); filmShow.go = go; const bx = ui.querySelector('#film'), d = bx.querySelector('#mgb'), dt = d.querySelector('.dt'), sq = mageSquad(); bx.prepend(v); try { if (v.currentTime) v.currentTime = 0 } catch (e) {}
  v.onended = go; v.onerror = go; v.onplaying = () => mageSound(v); v.onpause = () => { mageHush(); if (!go.d && !v.ended && !document.hidden) setTimeout(() => { if (!go.d && v.paused && !document.hidden) v.play().catch(() => {}) }, 120) };
  let last = ''; const tick = () => { if (go.d) return; MG.raf = requestAnimationFrame(tick); const t = v.currentTime, L = MGL.filter(l => t >= l[0]).pop();
    if (MG.n && ac.state === 'running' && !v.paused && Math.abs(ac.currentTime - MG.at - t) > .14 && performance.now() - (MG.rs || 0) > 1500) { MG.rs = performance.now(); mageSound(v) }
    d.classList.toggle('on', t > MGL[0][0] - .25 && t < 21.05); if (!L) return; const a = L[3](sq); let s = t < L[2] ? a.slice(0, Math.ceil(clamp((t - L[0]) / L[1], 0, 1) * a.length)) : L === MGL[6] ? a : ''; if (L[4] && t >= L[4]) { const b = L[6](); s = a + '\n' + b.slice(0, Math.ceil(clamp((t - L[4]) / L[5], 0, 1) * b.length)) } if (s !== last) dt.textContent = last = s };
  tick(); const q = v.play(); if (q) q.catch(() => { if (go.d) return; const b = document.createElement('button'); b.className = 'b3'; b.textContent = 'Play'; b.onclick = () => { b.remove(); v.play().catch(go) }; bx.append(b) }) }
document.addEventListener('visibilitychange', () => { const v = MG.v; if (v && view === 'film' && v.isConnected && !document.hidden && v.paused && !v.ended) v.play().catch(() => {}) });
'''
k="function showHangarOrStart() {"; r(k,CODE.strip('\n')+"\n"+k)
# it comes down in the background once it's nearly Prodesta's turn, and Take off waits for it up in the clouds
r("async function loadMore() {","async function loadMore() { if (S && S.stage >= 5) setTimeout(mageLoad, 4000);")
r("new Set([FILM, ...Object.keys(restSizes)]","new Set([FILM, MGF, MGA, ...Object.keys(restSizes)]")
r("audio(); sfx.swap(); DEP = { si, patrol, job, t: 0, T: 1.1, f3: false };","audio(); sfx.swap(); if (mageWants(si, patrol, job)) { mageLoad(); magePrime() } DEP = { si, patrol, job, t: 0, T: 1.1, f3: false };")
r("if (DEP.t >= DEP.T) { const { si, patrol, job } = DEP; if (DEP.snd) musStop(DEP.snd, .7); DEP = null; launch(si, false, patrol, job); if (F) F.fog = 1 } }","if (DEP.t >= DEP.T) { const { si, patrol, job } = DEP; if (mageWants(si, patrol, job) && !MG.ok) { DEP.t = DEP.T; return } if (DEP.snd) musStop(DEP.snd, .7); DEP = null; if (mageWants(si, patrol, job) && MG.v) { mageShow(() => { launch(si, false, patrol, job); if (F) F.opened = true }); return } launch(si, false, patrol, job); if (F) F.fog = 1 } }")
r("function loadPage(si) {","function loadPage(si) { if (si === 6) mageLoad();")
# his test link
r("gloomwater|powerups)\\b/","gloomwater|prodesta|powerups)\\b/")
r("  else if (JOBQ === 'aetheris') {","  else if (JOBQ === 'prodesta') { S.sup = 160; S.stage = 6; S.cleared = { 0: true, 1: true, 2: true, 3: true, 4: true, 5: true }; S.pilots.forEach(p => { p.kit = 1; p.up = { armor: 2, engine: 2, guns: 2 } }); mageLoad(); (function w() { ART_READY ? loadPage(6) : setTimeout(w, 150) })() }\n  else if (JOBQ === 'aetheris') {")
open(p,'w').write(s)
d='tools/deploy_split.py'; t=open(d).read()
a=";window.FILM_SZ='+str(len(fw))+';'"; assert t.count(a)==1; t=t.replace(a,";window.FILM_SZ='+str(len(fw))+';window.MAGE_SRC=\"mage.mp4?v='+hashlib.sha1(MV).hexdigest()[:8]+'\";window.MAGE_SND=\"mage.mp3?v='+hashlib.sha1(MS).hexdigest()[:8]+'\";'")
a="fw=open(FW,'rb').read()\n"; assert t.count(a)==1; t=t.replace(a,a+"MV,MS=(open(os.path.join(R,'art/film',n),'rb').read() for n in ('mage.mp4','mage.mp3'))   # Prodesta's opening: silent picture, and its sound\n")
a="open(os.path.join(out,'opening.mp4'),'wb').write(fw)\n"; assert t.count(a)==1; t=t.replace(a,a+"open(os.path.join(out,'mage.mp4'),'wb').write(MV); open(os.path.join(out,'mage.mp3'),'wb').write(MS)\n"); open(d,'w').write(t)
