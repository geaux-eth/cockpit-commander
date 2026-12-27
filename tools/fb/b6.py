f='master.html'; s=open(f).read()
def r(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a[:90]); s=s.replace(a,b)
i=s.index("function wsStat(p, k, t) {"); j=s.index("function drawWorkshop() {")
s=s[:i]+"""function wsStat(p, k, t) { const q = { ...p, up: { ...upOf(p), [k]: t } }, g = gearOf(p); if (k === 'armor') { const h = maxHp(q); return [h - 1, h / 11 * 100, g.hits / 11 * 100] } const v = k === 'engine' ? Math.round(spdOf(q) / 457 * 100) : Math.round(FIRE[p.type][t] * (1 + g.fire) / 1.15), v0 = k === 'engine' ? Math.round(spdOf(q) / (1 + g.spd) / 457 * 100) : Math.round(FIRE[p.type][t] / 1.15); return [v, v, v - v0] }
"""+s[j:]
i=s.index("  const bar = (v, g) =>"); j=s.index("  let body;",i)
s=s[:i]+"""  const bar = (v, g, nw) => `<span class="tb4"><i><b style="width:${Math.max(2, Math.min(100, v) - g)}%"></b>${g > 0 ? `<b class="gr" style="width:${g}%"></b>` : ''}${nw > 0 ? `<b class="nw" style="width:${Math.min(nw, 100 - v)}%"></b>` : ''}</i></span>`;
  const words = (k, a, b) => (k === 'armor' ? `Survives ${b} hits` : `${b} of 100`) + (b !== a ? ` (now ${a})` : '');
"""+s[j:]
r("${esc(p.name)} has <span class=\"tick\">${pts(p.pts)}</span> to spend. Each level earns 1.</div>","<span class=\"tick\">${pts(p.pts)}</span> to spend. Each level earns 1.</div>")
r("const I = WS_INFO[k], [v, f] = wsStat(p, k, u[k])","const I = WS_INFO[k], [v, f, g] = wsStat(p, k, u[k])"); r("${bar(f)}<button","${bar(f, g)}${nx > 2 ? '<span class=\"fu\">Fully upgraded</span>' : ''}<button")
r("${nx > 2 ? 'Best' : can ? 'Upgrade' : 'Look'}","${can ? 'Upgrade' : 'Look'}")
r("[a, fa] = wsStat(p, wsK, own)","[a, fa, ga] = wsStat(p, wsK, own)"); r("${bar(fa, fb - fa)}","${bar(fa, ga, fb - fa)}")
r("alt=\"Fitted\"","alt=\"Installed\""); r("? 'Fitted' :","? 'Installed' :"); r("`Fit ${I.fit[own + 1]} first`","`Install ${I.fit[own + 1]} first`"); r("`Fit ${I.fit[wsTier]}`","`Install ${I.fit[wsTier]}`")
r("tiers: ['Twin guns', 'Four guns', 'Cannons']","tiers: ['Twin<br>guns', 'Four<br>guns', 'Cannons']")
r(".w5 .b3.dn{border-image-source:url(${UIK.n_btnCp});padding-top:calc(3*var(--u));color:#a32a1e}",".w5 .b3.two{font-size:calc(10*var(--u));padding-bottom:calc(1.5*var(--u))}.w5 .b3.dn{border-image-source:url(${UIK.n_btnCp});padding:calc(2*var(--u)) 0 0;color:#a32a1e}.w5 .sr .fu{right:0;width:calc(100*var(--u));top:0;text-align:center;font-size:calc(10.5*var(--u));line-height:1.1;color:#a32a1e}")
r("  cx.fillStyle = '#3a3128'; cx.fillRect(0, 0, W, H);\n  const at = wsK","  cx.fillStyle = '#7d7462'; cx.fillRect(0, 0, W, H);\n  const at = wsK")
open(f,'w').write(s)
