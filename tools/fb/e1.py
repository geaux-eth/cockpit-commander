# GEAUX, Dec 27 (12:53 pm), first minutes of a new game
import base64,re
R='/home/claude/cockpit-commander/'; p=R+'master.html'; s=open(p).read()
def sub(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a[:90]); s=s.replace(a,b)
# --- title: the two buttons sit exactly halfway between the logo and the bottom of the screen
sub("bottom:calc(16*var(--u))!important}.tt2{","bottom:0!important;justify-content:center;padding-bottom:env(safe-area-inset-bottom)}.tt2{")
sub('`<div class="titleTap"><button class="btn big" data-act="titleGo">TAP TO START</button><div class="tt2"><button class="b3" data-act="film">Watch the opening</button></div>$','`<div class="titleTap" style="top:${titleGap()}%"><button class="btn big" data-act="titleGo">TAP TO START</button>${filmSeen() || (S && S.leader) ? \'<div class="tt2"><button class="b3" data-act="film">Watch the opening</button></div>\' : \'\'}$')
sub("function showTitle() {","const filmSeen = () => { try { return localStorage.getItem('sl-film') === '1' } catch (er) { return false } };   // the first Tap to start plays it, so a second button for it would be the same button twice\nconst titleGap = () => { const lg = TI.logo, r = sprOk(lg) ? lg.naturalHeight / lg.naturalWidth : .9; return (TT.YH - 34 + 150 * r) / H * 100 };   // the bottom edge of the logo\nfunction showTitle() {")
# --- sounds: real recordings, on the letter
b64=lambda n:base64.b64encode(open(R+'art/sfx_new/'+n+'.mp3','rb').read()).decode()
i=s.index('"lock": "data:audio'); s=s[:i]+''.join(f'"{n}": "data:audio/mpeg;base64,{b64(n)}", ' for n in ('key1','key2','key3','key4','lamp','sheet'))+s[i:]
a=s.index("  if (DLG.n < page.length) { DLG.n = Math.min(page.length, DLG.n + dt * 46)"); b=s.index("\n",a)
s=s[:a]+"""  if (DLG.wait > 0) { DLG.wait -= dt; return }
  if (DLG.n < page.length) { DLG.n = Math.min(page.length, DLG.n + dt * 32); const now = Math.floor(DLG.n);
    if (now !== was) { el.textContent = page.slice(0, now); for (let i = was; i < now; i++) if (i % 3 === 0 && page[i] > ' ') { sp(['key1', 'key2', 'key3', 'key4'], .2, .07); break } } }   // a typewriter key on every third letter, silent on spaces"""+s[b:]
sub("DLG.menu = menu || ''; DLG.tk = 0 }","DLG.menu = menu || ''; DLG.wait = 0 }")
sub("if (DLG.n < page.length) { DLG.n = page.length; if (el) el.textContent = page; return }","if (DLG.n < page.length) { DLG.n = page.length; DLG.wait = 0; if (el) el.textContent = page; return }")
sub("DLG.pi++; DLG.n = 0; if (el) el.textContent = ''; sfx.tick && sfx.tick(); return }","DLG.pi++; DLG.n = 0; if (el) el.textContent = ''; sp('sheet', .3); return }")
sub("B.st = T; if (step === 'type') sfx.get(); briefPanel() }","B.st = T; B.lit = false; briefPanel(); if (step === 'type') DLG.wait = .8 }")
# --- Read again only where there are no other choices in the box
sub('<button class="rep" data-act="dlgRe">↻ Read again</button>','${DLG.menu ? \'<span></span>\' : \'<button class="rep" data-act="dlgRe">↻ Read again</button>\'}')
# --- his new opening lines (his order)
sub("dlgSet(\"Eastway Airfield is Franky's last line of defense. I'm Commander Orpington.|Fighters.","dlgSet(\"Welcome, soldier. I'm Commander Orpington.|Eastway Airfield is Franky's last line of defense.|Fighters.")
# --- Orpington first, alone; each pilot's easel is set down when his aircraft comes up
sub("cam: { x: 627, y: 640, z: 1 } };\n  view = 'brief'; briefPanel();","cam: { ...ORP_CAM } };\n  view = 'brief'; briefPanel(); if (B.step === 'intro') DLG.wait = .7;")
sub("function brTarget() {","const ORP_CAM = { x: 1060, y: 785, z: 2.95 };\nfunction brTarget() {\n  if (B.step === 'intro' && DLG.pi < 2) return ORP_CAM;")
sub("const pose = B.step === 'type' ? 3 : B.step === 'confirm' ? 2 : 1, im","const pose = B.step === 'type' ? 3 : B.step === 'confirm' || (B.step === 'intro' && DLG.pi === 0) ? 2 : 1, im")
sub("  for (const t of KINDS) { const p = seatList(t).length ? seatPilot(t) : null; if (!p) { drawEasel(null, SEATS[t].x, SEATS[t].y, 0); continue }",
"""  const up = B.step === 'intro' ? 0 : B.step === 'type' ? B.ti + 1 : 3, on = B.step === 'type' ? T - B.st - .5 : 9;   // the light comes on once the camera is there
  if (B.step === 'type' && !B.lit && on > 0) { B.lit = true; sp('lamp', .55); sp('thud', .16) }
  for (const t of KINDS) { const ix = KINDS.indexOf(t); if (ix >= up) continue; const p = seatList(t).length ? seatPilot(t) : null;
    if (B.step === 'type' && ix === B.ti && on < .12) { if (on > -.2) { const u = (on + .2) / .32; cx.save(); cx.globalAlpha = Math.min(1, u * 2); drawEasel(p, SEATS[t].x, SEATS[t].y - (1 - u * u) * 46, 0); cx.restore() } continue }
    if (!p) { drawEasel(null, SEATS[t].x, SEATS[t].y, 0); continue }""")
sub("const S2 = SEATS[KINDS[B.ti]], age = T - B.st;","const S2 = SEATS[KINDS[B.ti]], age = Math.max(0, on);")
sub("cx.fillStyle = g; cx.fillRect(-200, -200, 1654, 1654);","cx.globalAlpha = Math.min(1, age / .12); cx.fillStyle = g; cx.fillRect(-200, -200, 1654, 1654); cx.globalAlpha = 1;")
sub("const k = Math.max(0, 1 - age / .9); if (k > 0)","const k = on > 0 ? Math.max(0, 1 - age / .9) : 0; if (k > 0)")
# --- the upgrade part page had two ways back
i=s.index('data-act="wsSlot" data-k="">All upgrades</button>'); print(s[i-150:i+330])
open(p,'w').write(s)
