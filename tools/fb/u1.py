# Dec 29, 11 am (GEAUX on a PC: "trouble loading and skipping"): the movie used to wait behind 23 MB of game art. Now it starts loading on the title, the art stands back whenever the movie runs low, skipping drops the movie's download at once, and a picture that fails is asked for again
P='master.html'; s=open(P).read()
def R(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:120]); s=s.replace(a,b)
a=s.index("window.__artFill = map => {"); b=s.index("if (!left) ART_READY = true };",a)+len("if (!left) ART_READY = true };")
s=s[:a]+"""let ART_N = 0, ART_DONE = 0, FILMV = null, FILMT = 0;
// the opening movie comes first: is it still short of the next 8 seconds? (a phone may refuse to load it before the tap, so the title only waits 6 s for it)
const filmHungry = () => { const v = FILMV; if (!v || v.ended || v.error) return false; if (v.paused && performance.now() - FILMT > 6000) return false; const d = v.duration || 71, t = v.currentTime; let e = t; for (let i = 0; i < v.buffered.length; i++) if (v.buffered.start(i) <= t + .3) e = Math.max(e, v.buffered.end(i)); return e < Math.min(d - .5, t + 8) };
function filmLoad() { if (FILMV) return FILMV; const v = document.createElement('video'); v.preload = 'auto'; v.playsInline = true; v.setAttribute('playsinline', ''); v.src = 'opening.mp4'; FILMT = performance.now(); return FILMV = v }
function filmDrop() { const v = FILMV; FILMV = null; if (v) { v.onended = v.onerror = null; v.pause(); v.removeAttribute('src'); v.load() } }   // stops its download too
// six pictures at a time, never while the movie is hungry; one that fails is asked for twice more
window.__artFill = map => { window.ART_MAP = map; const L = Object.keys(map).filter(k => ART_Q[k]); ART_N = L.length; let i = 0; if (!ART_N) { ART_READY = true; return }
  const next = () => { if (i >= L.length) return; if (filmHungry()) { setTimeout(next, 150); return } const k = L[i++], im = ART_Q[k]; let tries = 0; const done = () => { im.onload = im.onerror = null; if (++ART_DONE >= ART_N) ART_READY = true; next() }; im.onload = done; im.onerror = () => { if (++tries > 2) { done(); return } setTimeout(() => { im.src = map[k] + '?r=' + tries }, 500 * tries) }; im.src = map[k] };
  for (let q = 0; q < 6; q++) next() };
const artPct = () => ART_N ? Math.floor(ART_DONE / ART_N * 100) + '%' : '';"""+s[b:]
a=s.index("const FILM = 'opening.mp4';"); b=s.index("function showHangarOrStart()",a)
s=s[:a]+"""function filmShow(then) { hideUI(); view = 'film'; state = 'ui'; const go = () => { if (!go.d) { go.d = 1; filmDrop(); then() } };
  ui.innerHTML = `<div id="film"><p class="fw">Loading…</p><button class="b3" data-act="filmSkip">Skip</button></div>`; ui.classList.add('on'); filmShow.go = go;
  const v = filmLoad(), box = ui.querySelector('#film'); box.prepend(v); v.muted = muted; v.onended = go; v.onerror = go; const late = () => { if (!go.d && v.isConnected) box.classList.toggle('slow', v.readyState < 3 && !v.ended) }; v.onwaiting = () => setTimeout(late, 500); v.onplaying = v.oncanplay = late; setTimeout(late, 500);
  const q = v.play(); if (q) q.catch(() => { if (go.d) return; v.muted = true; v.play().catch(() => { if (!go.d) go() }) }) }
"""+s[b:]
n=s.count('<h2>Loading…</h2></div>`); setTimeout(() => launch(')+s.count('<h2>Loading…</h2></div>`); setTimeout(() => crewStart('); assert n==2,n
s=s.replace('<h2>Loading…</h2></div>`); setTimeout(() => launch(','<h2>Loading… ${artPct()}</h2></div>`); setTimeout(() => launch(').replace('<h2>Loading…</h2></div>`); setTimeout(() => crewStart(','<h2>Loading… ${artPct()}</h2></div>`); setTimeout(() => crewStart(')
open(P,'w').write(s)
s=open(P).read()
R("ui.classList.add('on', 'clear'); view = 'title'; TT.t0 = T;","ui.classList.add('on', 'clear'); view = 'title'; TT.t0 = T; if (!filmSeen() && !(S && S.leader) && !JOBQ) filmLoad();")
R("#film .b3{position:absolute;","#film .fw{position:absolute;left:0;right:0;top:46%;margin:0;text-align:center;color:#f3e6c6;font:calc(16*var(--u))/1 Typed,monospace;opacity:0;transition:opacity .3s;pointer-events:none}#film.slow .fw{opacity:1}#film .b3{position:absolute;")
open(P,'w').write(s)
