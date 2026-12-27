# Dec 27: the Mushroom Gnome cap hangs on its peg, Hangar pilots wear their flight kit, Start over in the test copy
p='/home/claude/cockpit-commander/master.html'; s=open(p).read()
def r(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a[:110]); s=s.replace(a,b)
r("  if (i === 0) STAGES.slice(0, 6).forEach((st, k) => { const c = S.hats[k] || 0; if (!c) return; const [hx, hy] = (overOnly === 'close' ? PEGS_C : PEGS)[k]; gnomeHat(hx, hy, st.c[0], 1.5); cx.fillStyle = '#220d01'; cx.font = '900 7px system-ui,sans-serif'; cx.textAlign = 'center'; cx.textBaseline = 'middle'; cx.fillText('×' + c, hx, hy + 11) });",
"""  // trophies: the clan's own cap, draped over its peg; up close, a paper tag says how many (only the Mushroom Gnomes' cap is drawn so far)
  if (i === 0) STAGES.slice(0, 6).forEach((st, k) => { const c = S.hats[k] || 0, im = k === 0 ? UI.capM : null; if (!c) return; const [hx, hy] = (overOnly === 'close' ? PEGS_C : PEGS)[k];
    if (sprOk(im)) { const w = 19, h = w * im.naturalHeight / im.naturalWidth, x = hx - w * .52, y = hy - 9.5; cx.fillStyle = 'rgba(40,26,14,.28)'; cx.beginPath(); cx.ellipse(hx + 2.5, y + h * .62, w * .42, h * .4, 0, 0, 7); cx.fill(); cx.drawImage(im, x, y, w, h); if (overOnly === 'close') { const ty = y + h + 2; cx.fillStyle = '#efdcb4'; cx.strokeStyle = '#2b1a10'; cx.lineWidth = .5; cx.beginPath(); cx.roundRect(hx - 8, ty, 16, 7, 1); cx.fill(); cx.stroke(); cx.fillStyle = '#2b1a10'; cx.font = '5.4px ' + TYPED; cx.textAlign = 'center'; cx.textBaseline = 'middle'; cx.fillText('×' + c, hx, ty + 3.8) } }
    else gnomeHat(hx, hy, st.c[0], 1.5) });""")
r("  const pa = p.token != null && PILOT_ART[p.token], pup = !pa && p.token != null && PUPS[p.token];\n  if (pup) drawPupPilot",
"""  const pa = p.token != null && PILOT_ART[p.token], pup = !pa && p.token != null && PUPS[p.token];
  // in the Hangar he wears his flight kit, the same picture as in his file, at true size beside his aircraft (GEAUX, Dec 27)
  const kit = view === 'hangar' && p.token != null && STAND[p.token] && UI['n_std' + p.token];
  if (sprOk(kit)) { const h = STAND_H[p.token] * .214, w = h * kit.naturalWidth / kit.naturalHeight; cx.fillStyle = 'rgba(30,24,18,.3)'; cx.beginPath(); cx.ellipse(px + 1, py - .5, w * .42, 3.4, 0, 0, 7); cx.fill(); cx.drawImage(kit, px - w / 2, py - h * .985, w, h) }
  else if (pup) drawPupPilot""")
r("const TESTING = /[?&]test\\b/.test(location.search);","const TESTCOPY = /\\/test\\//.test(location.pathname);   // the playable test copy: its title has a Start over key, so choosing the Squad Leader can be tried again (GEAUX, Dec 27)\nconst TESTING = /[?&]test\\b/.test(location.search);")
r("""<button class="b3" data-act="film">Watch the opening</button>${muteKey()}</div></div>`""","""<button class="b3" data-act="film">Watch the opening</button>${muteKey()}</div>${TESTCOPY && S && S.leader ? '<div class="tt2"><button class="b3" data-act="startOver">Start over</button></div>' : ''}</div>`""")
r("  else if (a === 'filmSkip') filmShow.go();","  else if (a === 'startOver') { try { localStorage.removeItem('cc-save-v1') } catch (er) {} S = freshSave(); B = null; filmShow(showHangarOrStart) }\n  else if (a === 'filmSkip') filmShow.go();")
open(p,'w').write(s)
t='/home/claude/cockpit-commander/tools/build_test.sh'; b=open(t).read()
i=b.index("""a+="try { if (localStorage.getItem('cc-test-v1') === null"""); j=b.index('_="try {'); b=b[:i]+b[j:]   # no longer copied from the live save: the test copy starts from the very beginning
b=b.replace("cc-test-v1","cc-test-v2").replace("""a+="try { if (/[?&]new""","""a+="try { if (localStorage.getItem('cc-test-v2') === null) localStorage.removeItem('sl-film') } catch (e) {}\\n"; a+="try { if (/[?&]new""")
open(t,'w').write(b); print(b[:1500])
