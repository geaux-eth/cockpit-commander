# Dec 29, 8:08 to 8:19 am: AGARICA IS FREE FOR EVERYONE (no pilot needed: aircraft on loan, points wait for a first pilot, only a pilot can be a Warden); the Squad Leader's flight kit is free and the bonus shows while you choose; small fixes to r1 and r2
P='master.html'; s=open(P).read()
def R(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:130]); s=s.replace(a,b)
# ---- fixes from the first look
R(".ptt{display:inline-flex;align-items:center;white-space:nowrap}",".ptt{display:inline-flex;align-items:center;white-space:nowrap;vertical-align:middle;line-height:1}.hc .h2.red{color:#a32a1e}.sbon{margin:0;font:calc(13*var(--u))/1.3 Body,sans-serif;color:#2b1a10;text-align:center}.btn small{display:block;font:calc(11*var(--u))/1.25 Body,sans-serif;letter-spacing:0;text-transform:none}")
R("'Fully upgraded' : `Next: ${pts(UPCOST[nx])}`}</span>","'Fully upgraded' : pts(UPCOST[nx])}</span>")
R("`Costs ${pts(cost)}` : '';","pts(cost) : '';")
R("(fitIn(UI.coin, x, y, 26, 26), wordsIn(num(BOUNTY(k, a)), x + 32, y, w - 32, 28, 24, BODYF, '#a32a1e'))","(() => { cx.font = '24px ' + BODYF; const t = num(BOUNTY(k, a)), tw = cx.measureText(t).width, x0 = x + (w - tw - 32) / 2; fitIn(UI.coin, x0, y, 26, 26); cx.fillStyle = '#a32a1e'; cx.textAlign = 'left'; cx.textBaseline = 'middle'; cx.fillText(t, x0 + 32, y + 14) })()")
R("'You earned its Medal of Accuracy.' : 'Fly it again and shoot down 90% to earn its Medal of Accuracy.'}","'You earned its Medal of Accuracy.' : 'Medal of Accuracy: shoot down 90%.'}")
R("'One more strike from the ground crew.'","'One more ground crew strike.'"); R("\"Patches you up once, when you're nearly down.\"","\"When you're nearly down, it patches you up once.\"")
R("${on ? 'Take it off' : supTag(pr, u1, 14)}","${on ? 'Put it back' : supTag(pr, u1, 14)}")
R("left:${u1(22)};top:${u1(y)};width:${u1(316)};height:${u1(130)}","left:${u1(28)};top:${u1(y)};width:${u1(304)};height:${u1(130)}"); R("${at(34, y + 20, 90, `height:${u1(90)};object-fit:cover","${at(38, y + 20, 90, `height:${u1(90)};object-fit:cover")
R("pilRow(at, u1, c, 402 + i * 54,","pilRow(at, u1, c, (clear ? 402 : 356) + i * (clear ? 54 : 62),"); R("""<div class="t" ${at(28, 372, 0, `font-size:${u1(15)}`)}>Your pilots</div>${rows}""","""<div class="t" ${at(28, clear ? 372 : 324, 0, `font-size:${u1(15)}`)}>Your pilots</div>${rows}""")
# ---- the Squad Leader: full flight kit from the first day, and the bonus on screen while you choose
R("S.squadron = sq; S.leader = id; if (sl) p.name = sl;","S.squadron = sq; S.leader = id; if (sl) p.name = sl; p.kit = Math.max(1, p.kit || 0);   // the Squad Leader's flight kit is free (GEAUX, Dec 29)\n    for (const k in S.pat || {}) (S.patT = S.patT || {})[k] = S.patT[k] || Date.now();")
R("""data-act="bKind" data-t="${q}">${TYPES[q].label}</button>`).join('')}</div>`""","""data-act="bKind" data-t="${q}">${TYPES[q].label}<small>${LEADS[q][0].replace(/^b/, 'B')}</small></button>`).join('')}</div><p class="sbon">Each one gives the whole squadron a bonus.</p>`""")
R("""<button class="btn sm" data-act="bPick">Choose this pilot</button></div>`)""","""<button class="btn sm" data-act="bPick">Choose this pilot</button></div><p class="sbon">Squad bonus: ${LEADS[p.type][0]}</p>`)""")
R("""data-act="pickLeader" data-id="${p.id}">I'm sure</button></div>`)""","""data-act="pickLeader" data-id="${p.id}">I'm sure</button></div><p class="sbon">Squad bonus: ${LEADS[p.type][0]}. Free flight kit.</p>`)""")
# ---- on loan from Eastway
R("const pilot = id => S.pilots.find(p => p.id === id);","const pilot = id => S.pilots.find(p => p.id === id) || LOANS.find(p => p.id === id);")
R("const DEMO = [","""// AGARICA IS FREE FOR EVERYONE (GEAUX, Dec 29): someone with no pilot, or without this kind of pilot, flies it on loan. No upgrades, nothing kept but points and prizes that wait for a first pilot
const LOANS = [demoP('loan-cock', 'cock', 'Eastway fighter', { loan: 1 }), demoP('loan-bear', 'bear', 'Eastway bomber', { loan: 1 }), demoP('loan-rac', 'rac', 'Eastway helicopter', { loan: 1 })], loanOf = t => LOANS.find(p => p.type === t);
const DEMO = [""")
R("const canPick = patrol => [","const canPick = patrol => VISIT ? [] : [")
R("function bayPilot(t) { let l","function bayPilot(t) { if (VISIT) return loanOf(t); let l")
R("p: flier('cock'), t: 0, off: 0, z: 0, how: 6, cd: 0, lp: null","p: whoFor('duel', a), t: 0, off: 0, z: 0, how: 6, cd: 0, lp: null")
R("({ k, a, p: flier(JOB_KIND[k]), t: 0, z: 1, how: 6,","({ k, a, p: whoFor(k, a), t: 0, z: 1, how: 6,")
R("baseMake(k, typeof men === 'number' ? men : nextOf(k)); return k === 'duel' ? duelMake(typeof men === 'number' ? men : nextAce())","baseMake(k, typeof men === 'number' ? men : bountyAt(k)); return k === 'duel' ? duelMake(typeof men === 'number' ? men : bountyAt('duel'))")
assert s.count("p: flier('bear')")==1; R("p: flier('bear')","p: whoFor('convoy')")
R("const bountyAt = k => BYPLACE[k] ? nextOf(k) : 0,","const bountyAt = k => !BYPLACE[k] ? 0 : flier(JOB_KIND[k]) && !VISIT ? nextOf(k) : placesWon().includes(0) ? 0 : -1, whoFor = (k, a) => flier(JOB_KIND[k]) || (k === 'convoy' || a === 0 ? loanOf(JOB_KIND[k]) : null), lendOk = k => !!flier(JOB_KIND[k]) || !paidFor(k, 0),")
R("&& flier('bear')) l.push('convoy'); if (nextAce() >= 0 && flier('cock')) l.push('duel'); if (nextOf('raid') >= 0 && flier('bear')) l.push('raid'); if (nextOf('theft') >= 0 && flier('rac')) l.push('theft'); return l }","&& lendOk('convoy')) l.push('convoy'); for (const k of ['duel', 'raid', 'theft']) if (bountyAt(k) >= 0 && lendOk(k)) l.push(k); return l }")
R("else { const a = nextOf(k); fitIn(UI[{ duel:","else { const a = bountyAt(k); fitIn(UI[{ duel:")
R("'You can fly it on patrol.' : J.lost","(J.p.loan ? `Get a ${TYPES[J.p.type].label} pilot to fly it yourself.` : 'You can fly it on patrol.') : J.lost")
R("if (!won) return []; const lost","if (!won || VISIT) return []; const lost")
R("if (S.demo) { demoOut(); return } hangar(); return }   // no points","if (S.demo) { demoOut(); return } VISIT ? guestPage() : hangar(); return }   // no points")
R("if (!S.demo) hangar(); goJob(","if (!S.demo && !VISIT) hangar(); goJob(")
R("if (VISIT) visitorHome(); else if (S && S.leader) hangar()","if (VISIT) guestPage(); else if (S && S.leader) hangar()")
R("if (VISIT) { visitorHome(); return } pickJob = '';","if (VISIT) { guestPage(); return } pickJob = '';")
R("S.demo ? demoOut() : VISIT ? visitorHome() : hangar(); return }","S.demo ? demoOut() : VISIT ? guestPage() : hangar(); return }")
R("if (!S.leader) S.held = {};","if (!S.leader) S.held = S.cleared[0] && (S.held || {})[0] ? { 0: S.held[0] } : {};")
R("nextOk = clear && !victory, stampT","nextOk = clear && !victory && !VISIT, stampT")
R("data-act=\"hangar\">${nextOk ? 'Hangar' : 'Back to the Hangar'}</button>","data-act=\"hangar\">${nextOk ? 'Hangar' : VISIT ? (clear ? 'See the bounties' : 'Back') : 'Back to the Hangar'}</button>")
s=s.replace("${ok ? 'Back to the Hangar' : 'Hangar'}</button>","${VISIT ? 'Back' : ok ? 'Back to the Hangar' : 'Hangar'}</button>")
R("src=\"${PFP_URL(p.token)}\" alt=\"\"><div class=\"t\" ${at(84, y + 4, 0,","src=\"${p.token == null ? UIK['n_ic_fly_' + p.type] : PFP_URL(p.token)}\" alt=\"\"><div class=\"t\" ${at(84, y + 4, 0,")
R("${best0 ? 'Your best here' : 'Squadron points'}</div>","${best0 ? 'Your best here' : VISIT ? 'Your points' : 'Squadron points'}</div>")
# patrols flown on loan
R("const wardAt = i => { const o = (S.pat || {})[i],","const wardAt = i => { const o = VISIT ? 0 : (S.pat || {})[i],")
R("took = !w0 || (!w0.you && pts > w0.score), pb","beat = !w0 || (!w0.you && pts > w0.score), took = beat && !VISIT, pb")
R("const w = wardAt(si), mine = !!w.you, mid","const w = wardAt(si), mine = !!(w && w.you), mid")
R("${took ? 'Hold the title as long as you can.' : mine ?","${VISIT ? (beat ? 'That score is good enough to be the Warden.' : `Warden: ${esc(w.name)}, ${num(w.score)}`) : took ? 'Hold the title as long as you can.' : mine ?")
R("${took ? 'Your days start counting now.' : `Held ${heldFor(w)}`.replace('Held since', 'Held since').replace(/Held (\\d)/, 'Held for $1')}","${VISIT ? 'Get a pilot to hold the title.' : took ? 'Your days start counting now.' : `Held ${heldFor(w)}`.replace(/Held (\\d)/, 'Held for $1')}")
R("data-act=\"${S.demo ? 'demoOut' : 'hangar'}\">Hangar</button><button class=\"b3 go\" ${at(126, 582, 226, `height:${u1(47)};font-size:${u1(17)}`)} data-act=\"patrol\">","data-act=\"${S.demo ? 'demoOut' : 'hangar'}\">${VISIT ? 'Back' : 'Hangar'}</button><button class=\"b3 go\" ${at(126, 582, 226, `height:${u1(47)};font-size:${u1(17)}`)} data-act=\"patrol\">")
# the page of free things to fly
R("function visitorHome(keep) {","""function guestIn() { VISIT = 1; if (!S || !S.pilots || S.test) S = freshSave(true); S.deployed = LOANS.map(p => p.id); S.lead = 'loan-cock'; LOANS.forEach((p, i) => { p.token = NIBS[i] ? NIBS[i].id : null; p.mia = null }) }   // any Nibble held sits in for a face
function guestPage() { guestIn(); const [u1, at] = sheetAt(), won = !!S.cleared[0], pat = (S.pat || {})[0], c0 = crewNext(), cr = (S.held || {})[c0]; F = null; SCR = 70; state = 'ui'; view = '';
  const pay = k => paidFor(k, 0) ? '<span style="color:#5c7a34">Collected</span>' : ptTag(BOUNTY(k, 0), u1, 12.5), L = [['mission', UI['d_top0'], 'The mission', won ? `Won. Your best: ${num((S.bests || {})[0] || 0)}` : 'Bring down the Dreadnought.', 1], ['duel', UI.d_ace0, 'Dogfight', pay('duel'), won], ['raid', UI.d_bomber0, 'Base Strike', pay('raid'), won], ['theft', UI.d_heli0, 'Night Raid', pay('theft'), won], ['convoy', UI.j_truck, 'Enemy Convoy', pay('convoy'), won], ['patrol', UI.warden0, 'Patrol', pat ? `Your best: ${num(pat)}` : 'See how long you can last.', won], ['crew', UI.gc_gun2, 'Ground Crew', cr ? `${PLACE(c0)} is held` : `Defend ${esc(STAGES[c0].n)}.`, 1]];
  showUI(`<div class="sheet4"><div class="sh" style="top:${u1(8)};height:${u1(566)}"></div><div class="t" ${at(28, 26, 200, `font-size:${u1(24)};font-family:Typed,monospace`)}>${PLACE(0)}</div><div class="t" style="right:${u1(28)};top:${u1(26)};font-size:${u1(17)}">${S.points ? ptTag(S.points, u1, 17) : ''}</div>
    <div class="t" ${at(28, 58, 304, `font-size:${u1(13.5)};white-space:normal;line-height:1.35`)}>${S.points ? `Your ${num(S.points)} points are waiting for your first pilot.` : "Free for everyone. We'll lend you the aircraft."}</div>
    ${L.map(([k, im, nm, sub, ok], i) => { const y = 104 + i * 65; return `<div style="position:absolute;left:${u1(28)};top:${u1(y)};width:${u1(304)};height:${u1(59)};background:${ok ? '#f7ebcb' : '#ecdcb4'};border:${u1(2)} solid #2b1a10;border-radius:${u1(6)};box-sizing:border-box"></div><img ${at(36, y + 6, 50, `height:${u1(47)};object-fit:contain${ok ? '' : ';filter:grayscale(1);opacity:.5'}`)} src="${im.src}" alt=""><div class="t" ${at(94, y + 10, 160, `font-size:${u1(15)}`)}>${nm}</div><div class="t" ${at(94, y + 32, 164, `font-size:${u1(12)}`)}>${ok ? sub : 'Win the mission first.'}</div><button class="b3 ${ok && !(k === 'mission' && won) ? 'go' : ''}" ${at(262, y + 10, 62, `height:${u1(39)};font-size:${u1(14)};padding:0`)} data-act="guestGo" data-k="${k}" ${ok ? '' : 'disabled'}>${ok ? (k === 'crew' ? 'Play' : 'Fly') : 'Fly'}</button>` }).join('')}
    <button class="b3" ${at(8, 582, 112, `height:${u1(47)};font-size:${u1(14)}`)} data-act="visitor">Back</button><a class="b3 go" ${at(126, 582, 226, `height:${u1(47)};font-size:${u1(17)};display:flex;align-items:center;justify-content:center;text-decoration:none`)} href="${OPENSEA}" target="_blank" rel="noopener">Get a pilot</a></div>`) }
function visitorHome(keep) {""")
R("No pilot helmet, no squadron. But you can take a fighter up in Flight School.</div>","No pilot yet? You can still fly. Agarica is open to everyone.</div>")
R("""<button class="b3" data-act="crewIn">Ground Crew</button><button class="b3 go" data-act="school">Flight School</button></div>""","""<button class="b3 go" style="left:calc(125*var(--u));width:calc(227*var(--u));font-size:calc(16*var(--u))" data-act="guest">Fly for free</button></div>""")
R("  else if (a === 'crewIn') {","""  else if (a === 'guest') { audio(); sfx.swap(); guestPage() }
  else if (a === 'guestGo') { const k = b.dataset.k; guestIn(); pickM = 0; if (k === 'mission') depart(0, false); else if (k === 'patrol') depart(0, true); else if (k === 'crew') { hideUI(); crewPage(crewNext()) } else goJob(k, BYPLACE[k] ? 0 : undefined) }
  else if (a === 'crewIn') {""")
R("  else if (a === 'visitor') { sel = 0; visitorHome() }","  else if (a === 'visitor') { sel = 0; VISIT = 0; visitorHome() }")
# the last battle: say early that it takes all three
R("`Held by the ${st.foe.replace(/^The /, '')}. Win ${esc(STAGES[i - 1].n)} first.`","i === 7 ? `The last battle takes all three: a fighter, a bomber and a helicopter. Win ${esc(STAGES[6].n)} first.` : `Held by the ${st.foe.replace(/^The /, '')}. Win ${esc(STAGES[i - 1].n)} first.`")
# straight there, with no pilot: test/index.html?free (nothing saved)
R("let caps = [];","let caps = []; const FREEQ = TESTCOPY && /[?&]free\\b/.test(location.search);")
R("  if (S.demo) return;   // a straight","  if (S.demo || FREEQ) return;   // a straight")
R("if (JOBQ) { S = freshSave(); S.demo = 1;","if (FREEQ) { S = freshSave(true); held = [] }\nif (JOBQ) { S = freshSave(); S.demo = 1;")
open(P,'w').write(s)
