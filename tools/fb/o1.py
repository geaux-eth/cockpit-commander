# Dec 28, 2:58 pm, second half: the clans' trophies on the pegs, clan flags on the map, the way into Ground Crew without a pilot, the jagged Frozen Daggers
import re,base64
P='/home/claude/cockpit-commander/master.html'; s=open(P).read(); A='/home/claude/cockpit-commander/art/'
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:140]); s=s.replace(a,b)
d=lambda f:'data:image/webp;base64,'+base64.b64encode(open(A+f,'rb').read()).decode()
E={**{f'hat_{n}':d(f'office/trophies/hat_{n}.webp') for n in('forest','viking','steam','light','dark')},**{f'cflag{i}':d(f'crew/cflag{i}.webp') for i in range(6)}}
i=s.index("UIK.d_cam = '"); s=s[:i]+''.join(f"UIK.{k} = '{v}';\n" for k,v in E.items())+s[i:]
# hats
r("function capIcon(x, y, h, col, s) { if (F.si === 0 && sprOk(SPR.fx.capM)) { const im = SPR.fx.capM, w","const TROPHY = ['capM', 'hat_forest', 'hat_viking', 'hat_steam', 'hat_light', 'hat_dark'];   // what each clan leaves on its peg; the Vikings' is their cloak\nfunction capIcon(x, y, h, col, s) { const im = F.si === 0 ? SPR.fx.capM : UI[TROPHY[F.si]]; if (sprOk(im)) { const w")
r("(only the Mushroom Gnomes' cap is drawn so far)","(tools/hats: the other five, made the way the first one hangs)")
r("const c = S.hats[k] || 0, im = k === 0 ? UI.capM : null;","const c = S.hats[k] || 0, im = UI[TROPHY[k]];")
r("{ const w = 19, h = w * im.naturalHeight / im.naturalWidth, x = hx - w * .52,","{ const h = 28.4, w = h * im.naturalWidth / im.naturalHeight, x = hx - w * (k ? .5 : .52),")
# map: whose flag flies there
a=s.index("    if ((S.held || {})[i] && sprOk(UI.gc_flag)) {"); b=s.index("    else if (next) {",a)
s=s[:a]+"""    // whose place is it? The clan's own flag flies over it until you win it, then yours does; held for good adds your gun at its foot
    const fl = UI[done ? 'gc_flag' : 'cflag' + i]; if (i < 6 && sprOk(fl)) { const h = done ? 84 : 74, w = h * fl.naturalWidth / fl.naturalHeight, fx = x + 40, fy = y - 92 + 84 - h; cx.drawImage(fl, fx, fy, w, h); const gn = UI.gc_gun2; if ((S.held || {})[i] && sprOk(gn)) { const gw = 46; cx.drawImage(gn, fx + 12, y - 40, gw, gw * gn.naturalHeight / gn.naturalWidth) } }
    else if (done) { cx.lineCap = 'round'; cx.lineJoin = 'round'; for (const [c, l] of [['#2b1a10', 24], ['#6fa53c', 13]]) { cx.strokeStyle = c; cx.lineWidth = l; cx.beginPath(); cx.moveTo(x + 40, y - 46); cx.lineTo(x + 56, y - 28); cx.lineTo(x + 90, y - 72); cx.stroke() } }
"""+s[b:].replace("    else if (next) {","    if (next) {",1)
# the Frozen Daggers: a stretch with water, then a stretch of nothing but jagged peaks
r("J.off = (J.off + SCR * dt) % 1120; if (J.cd","J.off += SCR * dt; if (J.off >= 1120) { J.off -= 1120; J.tn = (J.tn || 0) + 1 } if (J.cd")
r("{ const S = 1120; for (let y = F.job.off - S; y < H; y += S) cx.drawImage(UI['d_g' + F.job.a], -20, y, 400, S + .5) }","{ const S = 1120, two = F.job.a === 2 && sprOk(UI.d_g2m); for (let y = F.job.off - S, n = (F.job.tn || 0) + 1; y < H; y += S, n--) cx.drawImage(two && n % 2 ? UI.d_g2m : UI['d_g' + F.job.a], -20, y, 400, S + .5) }")
# no pilot: Ground Crew is open to them too
r("""href="${OPENSEA}" target="_blank" rel="noopener">Get a pilot</a><button class="b3 go" style="right:calc(25*var(--u))" data-act="school">Flight School</button></div>""","""href="${OPENSEA}" target="_blank" rel="noopener">Get a pilot</a><button class="b3" data-act="crewIn">Ground Crew</button><button class="b3 go" data-act="school">Flight School</button></div>""")
r("""<a class="b3" style="left:calc(25*var(--u))" href""","""<a class="b3" href""")
r(".of4 .bk{left:",".of4.v4 .b3{width:calc(110*var(--u));font-size:calc(13*var(--u))}.of4.v4 a.b3{left:calc(8*var(--u))}.of4.v4 button.b3{left:calc(125*var(--u))}.of4.v4 button.b3.go{left:calc(242*var(--u))}.of4 .bk{left:")
r("  else if (a === 'visitor') {","  else if (a === 'crewIn') { VISIT = 1; audio(); sfx.swap(); if (!S || !S.pilots) S = freshSave(held !== null); hideUI(); crewPage(crewNext()) }\n  else if (a === 'crewNext') { sfx.swap(); crewPage(crewNext()) }\n  else if (a === 'visitor') {")
r("const crewNext = () => { const w = placesWon()","// VISIT: he holds no pilot, so there's no squadron to win places first; he works the gun at one place after another (GEAUX, Dec 28)\nlet VISIT = 0;\nconst crewNext = () => { const w = (VISIT ? CREW_AT : placesWon())")
r("  else if (a === 'hangar') { if (S","  else if (a === 'hangar') { if (VISIT) visitorHome(); else if (S")
r("  else if (a === 'crewBack') { pickJob","  else if (a === 'crewBack') { if (VISIT) { visitorHome(); return } pickJob")
r("S.demo ? demoOut() : hangar(); return }\n  S.sup","S.demo ? demoOut() : VISIT ? visitorHome() : hangar(); return }\n  S.sup")
r("data-act=\"crewAgain\">${ok ? 'Play again' : 'Try again'}</button></div>`) }","data-act=\"${VISIT && first ? 'crewNext' : 'crewAgain'}\">${VISIT && first ? 'Next place' : ok ? 'Play again' : 'Try again'}</button></div>`) }")
r("${S.demo ? 'demoOut' : 'hangar'}\">Hangar</button><button class=\"b3 go\" ${at(126, 582, 226, `height:${u1(47)};font-size:${u1(17)}`)} data-act=\"${VISIT","${S.demo ? 'demoOut' : 'hangar'}\">${VISIT ? 'Back' : 'Hangar'}</button><button class=\"b3 go\" ${at(126, 582, 226, `height:${u1(47)};font-size:${u1(17)}`)} data-act=\"${VISIT")
r("function hangar(keep) {","function hangar(keep) { VISIT = 0;")
r("  if (!S || !S.pilots) S = freshSave(held !== null);\n  briefing();","  if (!S || !S.pilots) S = freshSave(held !== null);\n  VISIT = 0; if (!S.leader) S.held = {};   // places he held before he had a squadron are his to win now\n  briefing();")
open(P,'w').write(s); print('ok',len(s)//1000000,'MB')
