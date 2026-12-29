P='master.html'; s=open(P).read()
def R(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:120]); s=s.replace(a,b)
R("rest: { got: 0, size: 1, ok: ART_READY, on: false }","rest: { got: 0, size: 1, ok: false, on: false }")
a=s.index("  try { const c = await caches.open(KEEP), ok = new Set([FILM"); b=s.index("\n",a)
s=s[:a]+"  try { const c = await caches.open(KEEP), ok = new Set([FILM, ...Object.keys(restSizes)].map(u => new URL(u, location.href).href)); if (ok.size > 9) for (const r of await c.keys()) if (!ok.has(r.url)) c.delete(r) } catch (e) {} }   // last build's files go"+s[b:]
R("L.on = true; while (!window.ART_MAP) await nap(60);","if (!window.ART_V) { L.ok = true; return } L.on = true; while (!window.ART_MAP) await nap(60);")
a=s.index("async function loadFilm() {"); b=s.index("  if (b) { const v = document.createElement('video');",a)
s=s[:a]+"""async function loadFilm() { const L = LD.film; if (L.on || L.ok) return; L.on = true; const G = {}, say = (u, n) => { G[u] = n; let t = 0; for (const k in G) t += G[k]; L.got = t }, film = grab(FILM, n => say(FILM, n));
  while (window.ART_V && !window.ART_MAP) await nap(60); const E = window.ART_V ? [['hangar', 1], ['radio', 1], ['key1'], ['key2'], ['key3'], ['key4'], ['lamp'], ['sheet']].map(([k, m]) => { const v = (m ? MUS_SRC : SFX_SRC)[k]; return [k, m, v && v[0] === '@' ? window.ART_MAP[v] : null] }).filter(e => e[2]) : []; L.size = (window.FILM_SZ || 1) + E.reduce((a, e) => a + (restSizes[e[2]] || 60000), 0);
  await Promise.all(E.map(async ([k, m, u]) => { const q = await grab(u, n => say(u, n)); if (q) try { (m ? musBufs : sfxBufs)[k] = await unpack(q) } catch (e) {} })); const b = await film;
"""+s[b:]
R("const soundFile = u => BUFS[u] ? BUFS[u].arrayBuffer() : fetch(u).then(r => r.arrayBuffer());","const soundFile = u => { const b = BUFS[u]; delete BUFS[u]; return b ? b.arrayBuffer() : fetch(u).then(r => r.arrayBuffer()) };")
R("if (!FILMV) { then(); return } if (musOut)","if (!FILMV) { if (LD.rest.ok) then(); else showTitle('on', then); return } if (musOut)")
R("if (JOBQ) loadRest(); else if (titleWant","if (boot) { const i = boot.querySelector('i'); if (i) bootF = clamp(i.offsetWidth / i.parentNode.offsetWidth, 0, .3); const b = boot; boot = null; requestAnimationFrame(() => requestAnimationFrame(() => b.remove())) } if (titleWant")
R("let titleWant = 'start', titleThen = null;","let titleWant = 'start', titleThen = null, boot = document.getElementById('boot'), bootF = 0;   // boot = the same sky and meter, shown while the page itself comes down (tools/boot)")
R("return clamp(L.got / L.size, 0, 1) };","return bootF + (1 - bootF) * clamp(L.got / L.size, 0, 1) };")
R("if (JOBQ) { S = freshSave(); S.demo = 1;","if (JOBQ) { boot && boot.remove(); loadRest(); S = freshSave(); S.demo = 1;")
open(P,'w').write(s)
d=open('tools/deploy_split.py').read()
def D(a,b):
    global d
    assert d.count(a)==1,(d.count(a),a[:90]); d=d.replace(a,b)
D("""src=src.replace('<script>','<script>window.ART_V="'+v+'";window.FLY_SRC="fly3d.js?v='+FV+'";',1)""","""# the movie as the page plays it: a third smaller, the same picture. Made again whenever the movie changes
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'); FM=os.path.join(R,'art/film/opening.mp4'); FW=os.path.join(R,'art/film/opening_web.mp4'); FH=os.path.join(R,'art/film/opening_web.from'); fh=hashlib.sha1(open(FM,'rb').read()).hexdigest()
if not os.path.exists(FH) or open(FH).read()!=fh:
    import subprocess; subprocess.run(['ffmpeg','-v','error','-y','-i',FM,'-c:v','libx264','-preset','slow','-crf','26','-maxrate','1700k','-bufsize','2600k','-pix_fmt','yuv420p','-g','60','-c:a','copy','-movflags','+faststart',FW],check=True); open(FH,'w').write(fh)
fw=open(FW,'rb').read()
src=src.replace('<script>','<script>window.ART_V="'+v+'";window.FLY_SRC="fly3d.js?v='+FV+'";window.FILM_SRC="opening.mp4?v='+hashlib.sha1(fw).hexdigest()[:8]+'";window.FILM_SZ='+str(len(fw))+';',1)
# the title's sky and an empty meter, up while the page itself is still coming down
b0='<body>\\n<canvas id="c"'; assert src.count(b0)==1; src=src.replace(b0,'<body>\\n'+open(os.path.join(R,'tools/boot/boot.html')).read().strip()+'\\n<canvas id="c"')""")
D("open(os.path.join(out,'art.js'),'w').write('window.__artFill('+json.dumps(art)+');')","sizes={k:len(b) for k,b in files.items()}; sizes['fly3d.js?v='+FV]=len(FLY.encode())\nopen(os.path.join(out,'art.js'),'w').write('window.__artFill('+json.dumps(art)+','+json.dumps(sizes)+');')")
D("""if "'opening.mp4'" in src: shutil.copy(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','art','film','opening.mp4'), os.path.join(out,'opening.mp4'))""","open(os.path.join(out,'opening.mp4'),'wb').write(fw)")
open('tools/deploy_split.py','w').write(d)
s=open(P).read()
R("window.__game = { addE:","window.__game = { LD, titleSky: () => { TT.t0 = T; cx.save(); cx.setTransform(cv.width / W, 0, 0, cv.height / H, 0, 0); drawTitle(true); cx.restore(); return cv.toDataURL('image/png') }, titleGap: () => titleGap(), addE:")
open(P,'w').write(s)
