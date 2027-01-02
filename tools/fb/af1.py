# Jan 1, 8:48 pm, "the tonitrus video skipped twice": a movie's sound is never restarted because the picture fell behind. The picture catches up to the sound instead
P='master.html'; s=open(P).read()
def R(a,b):
    global s; assert s.count(a)==1,(s.count(a),a[:80]); s=s.replace(a,b)
R("if (b.n && ac.state === 'running' && !v.paused && Math.abs(ac.currentTime - b.at - v.currentTime) > .14 && performance.now() - (b.rs || 0) > 1500) { b.rs = performance.now(); bfSound(b) }","keepUp(b, v, () => bfSound(b))")
R("if (MG.n && ac.state === 'running' && !v.paused && Math.abs(ac.currentTime - MG.at - t) > .14 && performance.now() - (MG.rs || 0) > 1500) { MG.rs = performance.now(); mageSound(v) }","keepUp(MG, v, () => mageSound(v))")
R("v.onplaying = () => { clearTimeout(go.w); bfSound(b) }","v.onplaying = () => { clearTimeout(go.w); if (!b.n || Math.abs(ac.currentTime - b.at - v.currentTime) > 1.2) bfSound(b) }")
R("v.onplaying = () => mageSound(v)","v.onplaying = () => { if (!MG.n || Math.abs(ac.currentTime - MG.at - v.currentTime) > 1.2) mageSound(v) }")
R("function mageShow(then)","""// the sound runs straight through; a picture that falls behind plays a touch faster until it's level again. Only a real stop (the phone slept) starts the sound over
function keepUp(o, v, again) { if (!o.n || !ac || ac.state !== 'running' || v.paused) return; const d = ac.currentTime - o.at - v.currentTime, n = performance.now(); if (Math.abs(d) > 1.2) { if (n - (o.rs || 0) > 1500) { o.rs = n; again() } return } const a = Math.abs(d); if (a > .06) o.ku = 1; else if (a < .02) o.ku = 0; const r = o.ku ? clamp(1 + d * .7, .92, 1.12) : 1; if (Math.abs(v.playbackRate - r) > .015 || r === 1 && v.playbackRate !== 1) v.playbackRate = r }
function mageShow(then)""")
open(P,'w').write(s)
