P='/home/claude/cockpit-commander/master.html'; s=open(P).read()
def r(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a[:120]); s=s.replace(a,b)
r("stencil('SKIP PRACTICE', b.x + b.w / 2 + .5, b.y + b.h / 2, 9,","stencil('SKIP', b.x + b.w / 2 + .5, b.y + b.h / 2, 13,")
r("if (k === 'item') { addItem('P', W / 2, 60);","if (k === 'item') { for (const e of enemies) if (!e.dead) { e.dead = true; explode(e.x, e.y, false); wreck(e) } addItem('P', W / 2 + 70, 176);")
r("addItem('P', clamp(F.x, 60, W - 60), -10); w.it","addItem('P', clamp(F.x, 60, W - 60), 176); w.it")
r("burst(F.x, F.y, 10, '#ffffff', 120); if (coach()) F.callout","burst(F.x, F.y, 10, '#ffffff', 120); if (coach() && !F.warm) F.callout")
r("B.step === 'intro' ? 420 : 372;","B.step === 'intro' ? 420 : B.step === 'who' ? 345 : 372;")
r('<div class="dlg" id="dlg" data-act="dlgTap">','<div class="dlg${B && B.step === \'who\' ? \' who\' : \'\'}" id="dlg" data-act="dlgTap">')
r(".pv,.flyb{border-image:none;",""".dlg.who .dt{min-height:0}.dlg.who .dft{display:none}.mrow .btn.sm{font-size:calc(10*var(--u));letter-spacing:.01em;border-width:calc(8*var(--u)) calc(8*var(--u));padding-left:0;padding-right:0}.mrow.who .btn.sm{font-size:calc(20*var(--u))}
.say{font-weight:400}
.card,.card.dep{border:calc(2*var(--u)) solid #2b1a10;border-image:none;background:#fbf0d2;padding:calc(9*var(--u)) calc(11*var(--u));margin:calc(9*var(--u)) 0;color:#2b1a10}.tag,.chip{background:#f1dfb4;color:#2b1a10;border:calc(1.5*var(--u)) solid #2b1a10;border-radius:0;font-weight:400;font-family:Typed,monospace}
.bar{border-radius:0;background:#3a2417;border:calc(1.5*var(--u)) solid #2b1a10}.bar i{background:#d79a24;border-radius:0}
.pv,.flyb{border-image:none;""")
open(P,'w').write(s)
