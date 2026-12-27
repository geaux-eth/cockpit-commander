# The page for players with no pilot, and the debrief bars, brought into the new look (Dec 26).
f='master.html'; s=open(f).read()
def r(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a[:90]); s=s.replace(a,b)
r("  if (view === 'visitor') txt('THE HANGAR', W / 2, 16, 15, '#ffd166');\n","")
i=s.index("  // name plate\n  if (view !== 'visitor') return;"); j=s.index("\n}\n",i); s=s[:i].rstrip()+s[j:]
r("if (p.token != null && sprOk(BRI.easel)) {","if (sprOk(BRI.easel)) {")
i=s.index("  const chips = STAGES.map((st, i) => `<div class=\"chip ${i === 0 ? 'next' : 'lock'}\">"); j=s.index("  view = 'visitor'; ui.classList.add('clear'); bindSwipe();",i)
s=s[:i]+"""  const gone = S && S.pilots.some(q => q.away);
  showUI(`<div class="stage" id="stage"><button class="btn nav nm l" data-act="prev" aria-label="Previous aircraft">‹</button><button class="btn nav nm r" data-act="nextp" aria-label="Next aircraft">›</button></div>
    <div class="of4 v4"><div class="sh"></div><div class="t4 v1">The ${t.kind.toLowerCase()}</div><div class="t4 v2">Needs a ${t.label} with a pilot helmet.</div><div class="t4 v3">${t.how}</div>
      <div class="t4 v3 v5"><span class="tick">Commander Orpington:</span> No pilot helmet, no squadron. But you can take a fighter up in Flight School.</div>
      <button class="b3 red" style="left:calc(25*var(--u))" data-act="school">Fly Flight School</button><a class="b3" style="right:calc(25*var(--u))" href="${OPENSEA}" target="_blank" rel="noopener">Get a pilot</a></div>
    ${gone ? `<div class="pan">${wallHtml()}</div>` : ''}
    ${TESTING ? '<div class="tst"><button class="btn sm alt" data-act="hangar">Back to the test squadron</button></div>' : ''}`, keep);
"""+s[j:]
r(".tst{margin:6px 8px;color:#fff}",""".of4.v4{height:calc(196*var(--u));margin-top:calc(-22*var(--u))}.v4 .sh{height:calc(196*var(--u))}.v4 .t4{left:calc(27*var(--u));right:calc(27*var(--u))}.v4 .v1{top:calc(15*var(--u));font-size:calc(19*var(--u))}.v4 .v2{top:calc(40*var(--u));font-size:calc(12*var(--u));color:#a32a1e}.v4 .v3{top:calc(58*var(--u));font-size:calc(11.5*var(--u));white-space:normal;line-height:1.25}.v4 .v5{top:calc(92*var(--u))}.v4 .tick{color:#a32a1e}
.v4 .b3{width:calc(153*var(--u));top:calc(136*var(--u));height:calc(46*var(--u));display:flex;align-items:center;justify-content:center;text-decoration:none}
.xpr .xb{border:0;border-style:solid;border-width:calc(4*var(--u)) calc(11*var(--u));border-image:url(${UIK.n_tube}) 27 46 fill / calc(4.6*var(--u)) calc(8*var(--u)) stretch;border-radius:0;background:none;height:calc(19*var(--u));box-sizing:border-box;overflow:visible}.xpr .xb i{margin:0 calc(-3*var(--u));max-width:calc(100% + 6*var(--u));box-shadow:inset 0 calc(2*var(--u)) 0 rgba(255,255,255,.28);border-radius:calc(1.5*var(--u))}
.tst{margin:6px 8px;color:#fff}""")
open(f,'w').write(s)
