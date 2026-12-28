# GEAUX, Dec 28 (12:39 pm): the desk in the Ops Room makes your own GIFs, pictures and banners
import base64
p='master.html'; s=open(p,encoding='utf-8').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:120]); s=s.replace(a,b)
im=lambda f:'data:image/webp;base64,'+base64.b64encode(open(f,'rb').read()).decode()
i=s.index('UIK.gc_pit = '); s=s[:i]+f"UIK.d_fire = '{im('art/desk/ring.webp')}';\nUIK.d_cam = '{im('art/desk/camera.webp')}';\n"+s[i:]
r("\n/* ---- shared ---- */\n","\n"+open('tools/desk/desk.js',encoding='utf-8').read()+"\n/* ---- shared ---- */\n")
r("const ZR = { cork: [0, 40, 136.7, 193.3, 128.8],","const ZR = { cork: [0, 40, 136.7, 193.3, 128.8], desk: [0, 62, 268, 182, 124],")
r("zoomTo(k, ID_R, [x, y, rw, rh]); if (k === 'cork') {","zoomTo(k, ID_R, [x, y, rw, rh]); if (k === 'desk') { sfx.swap(); setTimeout(() => { if (view === 'office' && zoomK === 'desk') { hideUI(); deskPage() } }, 430); return } if (k === 'cork') {")
r("  if (i === 2 && overOnly !== 'close') S.pilots.filter(p => p.away)","""  // the desk: a press camera and a few prints of his own pilots, so it says what it's for
  if (i === 0 && !overOnly) { const L = S.pilots.filter(p => !p.away).slice(0, 3); [[104, 309, -.2], [121, 313, .12]].forEach(([x, y, a], k) => { const q = L[k % Math.max(1, L.length)]; if (!q) return; const im = pfp(q.token); cx.save(); cx.translate(x, y); cx.transform(1, 0, -.35, .62, 0, 0); cx.rotate(a); cx.fillStyle = '#f7ebcb'; cx.strokeStyle = '#2b1a10'; cx.lineWidth = .7; cx.fillRect(-9, -9, 18, 21); cx.strokeRect(-9, -9, 18, 21); if (sprOk(im)) cx.drawImage(im, -7.4, -7.4, 14.8, 14.8); cx.restore() }); const c = UI.d_cam; if (sprOk(c)) { const w = 30, h = w * c.naturalHeight / c.naturalWidth; cx.fillStyle = 'rgba(38,22,12,.3)'; cx.beginPath(); cx.ellipse(151, 313, 15, 3, 0, 0, 7); cx.fill(); cx.drawImage(c, 135, 314 - h, w, h) } }
  if (i === 2 && overOnly !== 'close') S.pilots.filter(p => p.away)""")
r("'There is a job on the board. Tap it to look closer. Turn to see the map and the Wall of Fame.'","'There is a job on the board. Tap it to look closer. Tap the desk to make a picture for your profile.'")
r("'Tap the board for your record, or the hat rack for what you brought home. Turn to see the map and the Wall of Fame.'","'Tap the board for your record, or the hat rack for what you brought home. Tap the desk to make a picture for your profile.'")
r("  else if (a === 'crewBack') {","""  else if (a === 'dk') { const k = b.dataset.k, d = +b.dataset.d, n = { s: DKS.length, w: DKW.length }[k]; sfx.swap(); if (k === 'i') DK.i += d; else if (k === 'z') { const Z = Object.keys(DKZ); DK.z = Z[(Z.indexOf(DK.z) + d + Z.length) % Z.length] } else DK[k] = (DK[k] + d + n) % n; deskPage() }
  else if (a === 'dkMake') deskMake(b.dataset.k);
  else if (a === 'dkAgain') { dkBusy++; deskPage() }
  else if (a === 'dkSave') dkSave();
  else if (a === 'dkShare') navigator.share({ files: [new File([dkOut.blob], dkOut.name, { type: dkOut.blob.type })] }).catch(e => { if (e.name !== 'AbortError') dkSave() });
  else if (a === 'dkBack') { dkRun++; opsGo = ''; enterOps(); officeT = 1; zoomK = ''; zoomT = 0; zoomDir = 0; officeUI() }
  else if (a === 'crewBack') {""")
r("window.__game = {","window.__game = { DK, deskPage: () => deskPage(), dkDraw: (g, W, H, t, o) => dkDraw(g, W, H, t, o), dkLoad: L => dkLoad(L), dkMen: () => dkMen(), dkFile: (m, o, f) => dkFile(m, o, f), dkFr,")
r("|crew|groundcrew)","|crew|groundcrew|desk)")
r("  else if (JOBQ === 'patrol') {","  else if (JOBQ === 'desk') { S.pin = 1; S.pilots.forEach(p => { p.kit = 1; p.up = { armor: 1, engine: 1, guns: 1 } }); (function w() { ART_READY && FL.st === 2 ? deskPage() : setTimeout(w, 150) })() }\n  else if (JOBQ === 'patrol') {")
open(p,'w',encoding='utf-8').write(s); print(len(s)//1000000,'MB')
