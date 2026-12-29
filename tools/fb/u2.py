# Dec 29, 11:24 am (GEAUX): nothing ever loads during the movie, on a PC or a phone. The whole movie is stored on the device before Tap to start exists; the loading shows on the title's flying sky; there's no way forward until what comes next is in
P='master.html'; s=open(P).read()
def R(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:120]); s=s.replace(a,b)
a=s.index("let ART_N = 0, ART_DONE = 0, FILMV = null"); b=s.index("const artPct = () =>",a); b=s.index("\n",b)
s=s[:a]+r"""/* ---- LOADING (GEAUX, Dec 29): "the movie should never load, pause, or stutter once it's played... you should not be able to move forward if it's not loaded yet". Files are fetched whole, kept on the device for next time, and asked for again until they arrive ---- */
const FILM = window.FILM_SRC || 'opening.mp4'; let ART_N = 0, ART_DONE = 0, FILMV = null, NETBAD = 0;
const LD = { film: { got: 0, size: window.FILM_SZ || 1, ok: false, on: false }, rest: { got: 0, size: 1, ok: ART_READY, on: false } }, PEND = [], BUFS = {}, KEEP = 'sl-files';
const nap = ms => new Promise(r => setTimeout(r, ms));
async function grab(u, on) {
  let c = null; try { c = await caches.open(KEEP); const r = await c.match(u); if (r) { const b = await r.blob(); if (b.size) { on(b.size); return b } } } catch (e) {}
  let parts = [], got = 0, bad = 0;
  for (;;) { let tm; try {
      const ctl = new AbortController(), arm = () => { clearTimeout(tm); tm = setTimeout(() => ctl.abort(), 15000) }; arm();
      const r = await fetch(u, { signal: ctl.signal, headers: got ? { Range: `bytes=${got}-` } : {} }); if (r.status === 404 || r.status === 410) { clearTimeout(tm); return null } if (!r.ok) throw r.status; if (got && r.status !== 206) { parts = []; got = 0; on(0) }
      const plain = !r.headers.get('content-encoding'), total = plain ? got + (+r.headers.get('content-length') || 0) : 0, rd = r.body && r.body.getReader ? r.body.getReader() : null;
      if (rd) for (;;) { const { done, value } = await rd.read(); if (done) break; arm(); parts.push(value); got += value.length; on(got) } else { const b = await r.blob(); parts.push(b); got += b.size; on(got) }
      clearTimeout(tm); if (total && got < total) throw 'short'; NETBAD = 0; const b = new Blob(parts, { type: r.headers.get('content-type') || '' }); if (c) c.put(u, new Response(b, { headers: { 'Content-Type': b.type } })).catch(() => {}); return b
    } catch (e) { clearTimeout(tm); bad++; if (bad > 2) NETBAD = 1; if (bad > 3 && location.protocol === 'file:') return null; await nap(Math.min(4000, 350 * bad)) } } }
// a sound unpacked before the first tap (a phone won't open the speakers until then, but it will unpack)
async function unpack(b) { const O = window.OfflineAudioContext || window.webkitOfflineAudioContext, o = new O(2, 1, 44100), d = await b.arrayBuffer(); return new Promise((y, n) => { const p = o.decodeAudioData(d, y, n); if (p && p.catch) p.catch(n) }) }
// 1: the movie, plus the music and sounds the Briefing Room opens with
async function loadFilm() { const L = LD.film; if (L.on || L.ok) return; L.on = true; const b = await grab(FILM, n => { L.got = n });
  const E = [['hangar', 1], ['radio', 1], ['key1'], ['key2'], ['key3'], ['key4'], ['lamp'], ['sheet']]; await Promise.all(E.map(async ([k, m]) => { const v = (m ? MUS_SRC : SFX_SRC)[k], u = v && v[0] === '@' ? (window.ART_MAP || {})[v] : null; if (!u) return; const q = BUFS[u] || (BUFS[u] = await grab(u, () => {})); if (q) try { (m ? musBufs : sfxBufs)[k] = await unpack(q) } catch (e) {} }));
  if (b) { const v = document.createElement('video'); v.playsInline = true; v.setAttribute('playsinline', ''); v.preload = 'auto'; v.src = URL.createObjectURL(b.type ? b : new Blob([b], { type: 'video/mp4' })); v.load(); FILMV = v; for (let i = 0; i < 25 && v.readyState < 4 && !v.error; i++) await nap(100); if (v.error) FILMV = null }
  L.ok = true; L.on = false }
function filmDrop() { const v = FILMV; if (v) { v.onended = v.onerror = null; v.pause(); v.remove(); try { v.currentTime = 0 } catch (e) {} } }
// 2: everything else. While the movie plays the files only come down, four at a time; nothing is unpacked or drawn until it's over
const putArt = (im, b) => { const u = URL.createObjectURL(b), done = () => { im.onload = im.onerror = null; URL.revokeObjectURL(u); if (++ART_DONE >= ART_N) ART_READY = true }; im.onload = im.onerror = done; im.src = u };
function flushArt() { if (view === 'film') return; for (const [im, b] of PEND.splice(0, 24)) putArt(im, b); if (PEND.length) setTimeout(flushArt, 16) }
let restSizes = {};
window.__artFill = (map, sizes) => { window.ART_MAP = map; restSizes = sizes || {}; ART_N = Object.keys(map).filter(k => ART_Q[k]).length; if (!ART_N) ART_READY = true };
async function loadRest() { const L = LD.rest; if (L.on || L.ok) return; L.on = true; while (!window.ART_MAP) await nap(60); const map = window.ART_MAP, later = new Set(Object.keys(MUS).filter(k => MUS[k].lvl).map(k => MUS_SRC[k])), J = [];
  for (const k in map) if (ART_Q[k]) J.push([map[k], b => { if (!b) { if (++ART_DONE >= ART_N) ART_READY = true; return } PEND.push([ART_Q[k], b]); if (view !== 'film') flushArt() }]);
  for (const A of [TURN, FLY]) for (const t in A) if (!A[t].startsWith('data:')) { const u = A[t]; J.push([u, b => { if (b) A[t] = URL.createObjectURL(b) }]) }
  for (const k in map) if (!ART_Q[k] && !later.has(k)) J.push([map[k], b => { if (b) BUFS[map[k]] = b }]);
  if (window.FLY_SRC) J.push([window.FLY_SRC, b => { if (b) window.FLY_SRC = URL.createObjectURL(new Blob([b], { type: 'text/javascript' })) }]);
  L.size = J.reduce((a, [u]) => a + (restSizes[u] || 60000), 0); const G = {}; let i = 0; const sum = () => { let t = 0; for (const u in G) t += G[u]; L.got = t };
  await Promise.all([0, 1, 2, 3, 4, 5, 6, 7].map(async w => { for (;;) { while (w > 3 && view === 'film' && i < J.length) await nap(200); if (i >= J.length) return; const [u, f] = J[i++]; f(await grab(u, n => { G[u] = Math.min(n, restSizes[u] || n); sum() })) } }));
  while (!ART_READY && view !== 'film') { flushArt(); await nap(60) } L.ok = true; L.on = false; loadMore() }
// 3: in the background after that: the later places' music and the aircraft on the pages
async function loadMore() { const map = window.ART_MAP || {}, A = []; for (const k in MUS) if (MUS[k].lvl && MUS_SRC[k][0] === '@') A.push([map[MUS_SRC[k]], (u, b) => { BUFS[u] = b }]); for (const Q of [USFLY, FIFLY, BOFLY, HEFLY, ACEFLY]) Q.forEach((u, i) => { if (!u.startsWith('data:')) A.push([u, (x, b) => { Q[i] = URL.createObjectURL(b) }]) }); for (const [u, f] of A) { while (view === 'film' || state === 'play') await nap(500); const b = u && await grab(u, () => {}); if (b) f(u, b) }
  try { const c = await caches.open(KEEP), ok = new Set([FILM, window.FLY_FILE, ...Object.values(map), ...ALLFILES].filter(Boolean).map(u => new URL(u, location.href).href)); for (const r of await c.keys()) if (!ok.has(r.url)) c.delete(r) } catch (e) {} }
const soundFile = u => BUFS[u] ? BUFS[u].arrayBuffer() : fetch(u).then(r => r.arrayBuffer());"""+s[b:]
s=s.replace("Loading… ${artPct()}","Loading…")
# sounds come from what's already here
R("fetch(src).then(r => r.arrayBuffer())","soundFile(src)",2)
# ---- the title: the meter stands where the button will be
a=s.index("function showTitle() {"); b=s.index("/* ================= screens (DOM)",a)
s=s[:a]+r"""const newHere = () => !(S && S.leader) && !filmSeen();
// what: 'start' = Tap to start, 'film' = watch the opening again, 'on' = the movie is over (or skipped) and what comes next isn't in yet
let titleWant = 'start', titleThen = null;
const titleOk = () => titleWant === 'film' ? LD.film.ok : titleWant === 'on' ? LD.rest.ok : newHere() ? LD.film.ok : LD.rest.ok;
const titleFrac = () => { const L = titleWant === 'film' || (titleWant === 'start' && newHere()) ? LD.film : LD.rest; return clamp(L.got / L.size, 0, 1) };
function showTitle(want, then) { titleWant = want || 'start'; titleThen = then || null; state = 'ui'; ui.innerHTML = `<div class="titleTap" style="top:${titleGap()}%"></div>`; ui.classList.add('on', 'clear'); if (view !== 'title') TT.t0 = T; view = 'title'; titleTick(); if (JOBQ) loadRest(); else if (titleWant === 'film' || (titleWant === 'start' && newHere())) loadFilm().then(loadRest); else loadRest() }
function titleTick() { const el = ui.querySelector('.titleTap'); if (view !== 'title' || !el) return;
  if (titleOk()) { if (titleWant === 'on') { const f = titleThen; titleWant = 'start'; f(); return }
    el.innerHTML = `<button class="btn big" data-act="${titleWant === 'film' ? 'filmGo' : 'titleGo'}">${titleWant === 'film' ? 'WATCH THE OPENING' : 'TAP TO START'}</button>${titleWant === 'start' && (filmSeen() || (S && S.leader)) ? '<div class="tt2"><button class="b3" data-act="film">Watch the opening</button></div>' : ''}${titleWant === 'start' && TESTCOPY && S && S.leader ? '<div class="tt2"><button class="b3" data-act="startOver">Start over</button></div>' : ''}`; return }
  if (!el.firstChild) el.innerHTML = '<div class="ldm" role="progressbar" aria-label="Loading"><i></i><b>LOADING</b></div><p class="ldn"></p>'; const m = el.querySelector('.ldm'); if (m) { const f = Math.max(.02, titleFrac()); m.firstChild.style.width = f * 100 + '%'; m.setAttribute('aria-valuenow', Math.round(f * 100)); el.querySelector('.ldn').textContent = NETBAD ? 'The connection dropped. Trying again.' : '' } setTimeout(titleTick, 100) }
"""+s[b:]
a=s.index("function filmShow(then) {"); b=s.index("function showHangarOrStart()",a)
s=s[:a]+r"""// the movie is already on the device, so this only presses play. Skip shows up once there's somewhere to skip to
function filmShow(then) { if (!FILMV) { then(); return } if (musOut) musOut.gain.value = 0; introDone = true; hideUI(); view = 'film'; state = 'ui'; const go = () => { if (go.d) return; go.d = 1; filmDrop(); if (LD.rest.ok) { view = ''; flushArt(); then() } else showTitle('on', then) };
  ui.innerHTML = '<div id="film"><button class="b3" data-act="filmSkip" hidden>Skip</button></div>'; ui.classList.add('on'); filmShow.go = go; const v = FILMV, box = ui.querySelector('#film'), sk = box.querySelector('button'); try { if (v.currentTime) v.currentTime = 0 } catch (e) {} box.prepend(v); v.muted = muted; v.onended = go; v.onerror = go;
  const see = () => { if (go.d) return; if (LD.rest.ok) sk.hidden = false; else setTimeout(see, 200) }; see();
  const q = v.play(); if (q) q.catch(() => { if (go.d) return; v.muted = true; v.play().catch(() => { if (!go.d) go() }) }) }
"""+s[b:]
R("else if (a === 'film') filmShow(() => { ui.classList.remove('on'); showTitle() });","else if (a === 'film') { if (LD.film.ok) filmShow(() => { ui.classList.remove('on'); showTitle() }); else showTitle('film') }\n  else if (a === 'filmGo') filmShow(() => { ui.classList.remove('on'); showTitle() });")
R("S = freshSave(); B = null; filmShow(showHangarOrStart) }","try { localStorage.removeItem('sl-film') } catch (er) {} S = freshSave(); B = null; showTitle() }")
# while the movie plays the game itself stands still: no drawing, no unpacking
R("function frame(now) {\n","function frame(now) {\n  if (view === 'film') { last = now; if (musOut) musOut.gain.value = 0; requestAnimationFrame(frame); return }\n")
R(" for (const k in MUS) if (!MUS[k].lvl) musLoad(k); sfxLoadAll(); return }"," return }")
R("#film .fw{position:absolute;left:0;right:0;top:46%;margin:0;text-align:center;color:#f3e6c6;font:calc(16*var(--u))/1 Typed,monospace;opacity:0;transition:opacity .3s;pointer-events:none}#film.slow .fw{opacity:1}",".ldm{position:relative;width:calc(158*var(--u));height:calc(46*var(--u));box-sizing:border-box;border:calc(2.6*var(--u)) solid #2b1a10;border-radius:calc(9*var(--u));background:#f7e7c1;overflow:hidden}.ldm i{position:absolute;left:0;top:0;bottom:0;width:2%;background:#f2b83c;transition:width .25s linear}.ldm b{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;color:#2b1a10;font:400 calc(17*var(--u))/1 Panel,sans-serif;letter-spacing:.04em}.ldn{margin:0;min-height:1.2em;color:#2b1a10;font:calc(13*var(--u))/1.2 Body,sans-serif}#film [hidden]{display:none}")
i=s.index("if (!ART_READY) { const sc = document.createElement('script'); sc.src = 'art.js?v='"); print(s[i:i+200])
open(P,'w').write(s)
