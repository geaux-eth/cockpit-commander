# The Upgrade screen, rebuilt to match the pilot's file (Dec 26): no gold dials, no I/II/III, same names and numbers as the file, nothing to scroll.
f='master.html'; s=open(f).read()
def r(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a[:90]); s=s.replace(a,b)
r("const WS_GY = 285,","const WS_GY = 235,"); r("WS_PR = [0, 50, 360, 240], WS_BAY = -150;","WS_PR = [0, 0, 360, 240], WS_BAY = -200;")
i=s.index("const WS_INFO = {"); j=s.index("function drawWorkshop() {")
s=s[:i]+"""const WS_INFO = {
  armor: { name: 'Armor', ic: () => GEAR_IM.armor, tiers: ['Factory paint', 'Riveted plates', 'Full plating'], fit: ['', 'riveted plates', 'full plating'], say: ['', '', ''] },
  engine: { name: 'Speed', ic: () => UIK.n_iEngine, tiers: ['Stock engine', 'Tuned engine', 'Super-charger'], fit: ['', 'tuned engine', 'supercharger'], say: ['', '', ''] },
  guns: { name: 'Firepower', ic: () => UIK.n_iGuns, tiers: ['Twin guns', 'Four guns', 'Cannons'], fit: ['', 'four guns', 'cannons'], say: ['', '', 'Heavy shells that splash onto nearby enemies.'] }
};
// the same numbers as the pilot's file, for any tier: [words, how full the bar is]
function wsStat(p, k, t) { const q = { ...p, up: { ...upOf(p), [k]: t } }; if (k === 'armor') { const h = maxHp(q); return [h - 1, h / 11 * 100] } const v = k === 'engine' ? Math.round(spdOf(q) / 457 * 100) : Math.round(FIRE[p.type][t] * (1 + gearOf(p).fire) / 1.15); return [v, v] }
"""+s[j:]
r(" cx.save(); if (re > 0) cx.translate(rnd(-1, 1) * 1.6 * re, rnd(-1, 1) * 1.1 * re); drawPark(p, im, x, y, w, h, wsK"," cx.save(); drawPark(p, im, x, y, w, h, wsK")
r("const re = rev.id === p.id && rev.t < 1.5 && ca <= 0 ? revEnv(rev.t) : 0; cx.save(); drawPark(p, im, x, y, w, h, wsK","cx.save(); drawPark(p, im, x, y, w, h, wsK")
r("  txt('THE WORKSHOP', W / 2, 16, 15, '#ffd166');\n  txt(p.name, W / 2, 38, 15, '#fff');\n","")
i=s.index("function workshopUI(keep) {"); j=s.index("function wsSlot(k) {")
s=s[:i]+"""function workshopUI(keep) {
  state = 'ui'; const p = pilot(wsP), u = upOf(p), t = TYPES[p.type], kind = t.kind.toLowerCase(), u1 = n => `calc(${n}*var(--u))`, pts = n => `${n} point${n === 1 ? '' : 's'}`;
  const bar = (v, g) => `<span class="tb4"><i><b style="width:${Math.max(2, Math.min(100, v))}%"></b>${g > 0 ? `<b class="nw" style="width:${Math.min(g, 100 - v)}%"></b>` : ''}</i></span>`;
  const words = (k, a, b) => k === 'armor' ? `Survives ${a}${b !== a ? ` to ${b}` : ''} hits`.replace(/(\\d+) to (\\d+)/, '$1, then $2') : b !== a ? `${a}, then ${b} of 100` : `${a} of 100`;
  let body;
  if (!wsK) body = `<div class="t4 lt" style="top:${u1(16)};font-size:${u1(19)}">Upgrade the ${kind}</div><div class="t4 lt" style="top:${u1(42)}">${esc(p.name)} has <span class="tick">${pts(p.pts)}</span> to spend. Each level earns 1.</div>
    ${UPK.map((k, i) => { const I = WS_INFO[k], [v, f] = wsStat(p, k, u[k]), nx = u[k] + 1, can = nx < 3 && p.pts >= UPCOST[nx];
      return `<div class="sr" style="top:${u1(70 + i * 80)}"><img src="${I.ic()}" alt=""><span class="k">${I.name}</span><span class="v">${words(k, v, v)}</span>${bar(f)}<button class="b3 ${can ? 'red' : ''}" data-act="wsSlot" data-k="${k}">${nx > 2 ? 'Best' : can ? 'Upgrade' : 'Look'}</button></div>` }).join('')}
    <button class="b3" style="left:${u1(25)};right:${u1(25)};top:${u1(320)};height:${u1(46)}" data-act="fileOpen">Back to file</button>`;
  else { const I = WS_INFO[wsK], own = u[wsK], cost = UPCOST[wsTier], [a, fa] = wsStat(p, wsK, own), [b, fb] = wsStat(p, wsK, Math.max(own, wsTier)), y = 226;
    const act = wsTier <= own ? `<img class="wsStamp ${wsSlam ? 'slam' : ''}" style="top:${u1(y - 2)}" src="${UIK.stInstalled}" alt="Fitted">`
      : `<button class="b3 red big" style="left:${u1(25)};right:${u1(25)};top:${u1(y)};height:${u1(52)}" data-act="wsInstall" ${wsTier === own + 1 && p.pts >= cost ? '' : 'disabled'}>${wsTier > own + 1 ? `Fit ${I.fit[own + 1]} first` : p.pts >= cost ? `Fit ${I.fit[wsTier]}` : `Needs ${pts(cost)}`}</button>`;
    const line = wsTier > own ? `Costs ${pts(cost)}. ${esc(p.name)} has ${p.pts}.` : '';
    body = `<div class="t4 lt" style="top:${u1(16)};font-size:${u1(19)}">${I.name}</div><div class="t4 rt" style="top:${u1(21)}"><span class="tick">${pts(p.pts)}</span> to spend</div>
    ${[0, 1, 2].map(n => `<button class="b3 two ${n === wsTier ? 'dn' : ''}" style="left:${u1(25 + n * 105)};width:${u1(100)};top:${u1(48)};height:${u1(44)}" data-act="wsTier" data-t="${n}" aria-pressed="${n === wsTier}">${I.tiers[n]}</button><div class="t4 wl ${n === own ? 'tick' : ''}" style="left:${u1(25 + n * 105)};top:${u1(95)}">${n === own ? 'Fitted' : n < own ? 'Replaced' : n === own + 1 ? 'Next' : 'Later'}</div>`).join('')}
    <div class="sr wd" style="top:${u1(120)}"><img src="${I.ic()}" alt=""><span class="k">${I.name}</span><span class="v">${words(wsK, a, b)}</span>${bar(fa, fb - fa)}</div>
    <div class="t4 lt" style="top:${u1(200)}">${I.say[wsTier] || line}</div>${act}${I.say[wsTier] && line ? `<div class="t4 lt" style="top:${u1(y + 58)}">${line}</div>` : ''}
    <button class="b3" style="left:${u1(25)};width:${u1(153)};top:${u1(320)};height:${u1(46)}" data-act="wsSlot" data-k="">All upgrades</button><button class="b3" style="right:${u1(25)};width:${u1(153)};top:${u1(320)};height:${u1(46)}" data-act="fileOpen">Back to file</button>` }
  wsSlam = false;
  showUI(`<div class="stage" id="stage" style="height:calc(246px * var(--s,1))"></div><div class="pf w5"><div class="sh"></div>${body}</div>`, keep);
  view = 'workshop'; ui.classList.add('clear');
}
"""+s[j:]
r(".tst{margin:6px 8px;color:#fff}",""".pf.w5{inset:auto 0 auto 0;top:calc(246*var(--u));height:calc(388*var(--u))}.pf.w5 .sh{top:0;height:calc(388*var(--u))}
.w5 .sr{left:calc(27*var(--u))!important;width:calc(306*var(--u))!important}.w5 .sr .tb4{right:calc(112*var(--u))}.w5 .sr.wd .tb4{right:0}.w5 .sr .b3{right:0;top:calc(14*var(--u));width:calc(100*var(--u));height:calc(46*var(--u))}
.w5 .wl{width:calc(100*var(--u));text-align:center}.w5 .b3.dn{border-image-source:url(${UIK.n_btnCp});padding-top:calc(3*var(--u));color:#a32a1e}.w5 .wsStamp{position:absolute;left:0;right:0;margin:auto;height:calc(52*var(--u));width:auto}
.tb4 i b.nw{background:#5f9fb5;box-shadow:inset 0 calc(2*var(--u)) 0 #93c6d6;border-radius:0}
.tst{margin:6px 8px;color:#fff}""")
open(f,'w').write(s)
