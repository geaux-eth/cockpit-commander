# after the opening nobody has to introduce him again: no briefing line, no second WARNING tape, and his name is The Secret Weapon
p='master.html'; s=open(p).read()
def r(a,b):
    global s; assert s.count(a)==1,(s.count(a),a[:80]); s=s.replace(a,b)
r("function missionStart() { const { si, st, school } = F; if (F.patrol)","function missionStart() { const { si, st, school } = F; if (F.opened) return; if (F.patrol)")
r("mageShow(() => { launch(si, false, patrol, job); if (F) F.opened = true })","mageShow(() => { OPENED = true; launch(si, false, patrol, job); OPENED = false })")
r("F = { si, st, t: 0, score: 0,","F = { opened: OPENED, si, st, t: 0, score: 0,")
r("const mageWants = ","let OPENED = false; const mageWants = ")
r("    if (bt === 'robot' || bt === 'mage') sfx.warn(); banner = { t: 2.2, a: 'WARNING', b: bt === 'robot' ? 'The Robot Gnome' :","    if (bt === 'robot' && F.opened) { banner = { t: 2.4, a: 'THE SECRET WEAPON', b: '' }; return }\n    if (bt === 'robot' || bt === 'mage') sfx.warn(); banner = { t: 2.2, a: 'WARNING', b: bt === 'robot' ? 'The Secret Weapon' :")
open(p,'w').write(s)
