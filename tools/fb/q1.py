# Dec 28, 5:44 pm: a sentence uses the whole width before it breaks; our pilots are never he, him or his
P='/home/claude/cockpit-commander/master.html'; s=open(P).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:140]); s=s.replace(a,b)
# ---- lines. One rule for every message: a new sentence starts its own line, a sentence fills the box before it breaks, and a last line of one or two words takes just enough words with it to make three
a=s.index("function sentences(s, maxW) {"); b=s.index("\n",a)
s=s[:a]+"""function fillLines(t, maxW) { const L = wrap1(t, maxW).map(l => l.split(' ')), n = t.split(' ').length; if (L.length > 1 && n > 5) { const z = L[L.length - 1], y = L[L.length - 2]; while (z.length < 3 && y.length > 2 && cx.measureText(y[y.length - 1] + ' ' + z.join(' ')).width <= maxW) z.unshift(y.pop()) } return L.map(l => l.join(' ')) }
function sentences(s, maxW) { return s.split(/(?<=[.!?]["']?)\\s+(?=["']?[A-Z0-9])/).map(q => fillLines(q, maxW)) }"""+s[b:]
r(".bal,.sn{text-wrap:balance}.sn{display:block}",".sn{display:block}")
r("continue; el.classList.add('bal');","continue; el.classList.add('fl');")
r("c.className = 'sn'; c.dataset.ln = 1; c.append(...q); return c })) } }","c.className = 'sn'; c.dataset.ln = 1; c.append(...q); return c })) } noStrays() }\n"
"""// the page's half of the same rule: when a sentence ends on a line of one or two words, tie its last three words together
function noStrays() { for (const el of ui.querySelectorAll('.sn,.fl')) { if (el.querySelector('.sn')) continue; const W = [], w = document.createTreeWalker(el, 4); let n; while ((n = w.nextNode())) { const re = /[^ \\n]+/g; let m; while ((m = re.exec(n.data))) { const q = document.createRange(); q.setStart(n, m.index); q.setEnd(n, m.index + m[0].length); const b = q.getBoundingClientRect(); if (b.width) W.push([n, m.index, Math.round(b.top)]) } }
    if (W.length < 6) continue; const y = W[W.length - 1][2]; if (Math.abs(W[0][2] - y) < 5 || W.filter(q => Math.abs(q[2] - y) < 5).length > 2) continue;
    for (const [t, i] of W.slice(-2)) if (i > 0 && t.data[i - 1] === ' ') t.data = t.data.slice(0, i - 1) + '\\u00a0' + t.data.slice(i) } }
if (document.fonts) document.fonts.ready.then(noStrays);""")
# Orpington's box in the Briefing Room: its lines are laid out before they are typed, so no word jumps down while it's being typed
a=s.index("function pagesOf(t) {"); b=s.index("function dlgSet(",a)
s=s[:a]+"""const DLG_W = 312;   // the box's inside width, on the 360-wide screen
function pagesOf(t) { if (t.includes('|')) return t.split('|').flatMap(pagesOf); cx.save(); cx.font = '15px ' + BODYF; const fits = q => cx.measureText(q).width <= DLG_W, ss = (t.match(/[^.!?]+[.!?]+["']?\\s*|[^.!?]+$/g) || [t]).map(x => x.trim()).filter(Boolean), un = [];
  for (const x of ss) { const l = un[un.length - 1]; if (l && x.length < 13 && l.split(' ').length < 4 && fits(l + ' ' + x)) un[un.length - 1] = l + ' ' + x; else un.push(x) }   // "Fighters. Bombers. Helicopters." stays on one line
  const out = []; let cur = []; for (const u of un) { const L = fillLines(u, DLG_W); if (cur.length && cur.length + L.length > 3) { out.push(cur.join('\\n')); cur = [] } cur.push(...L) } if (cur.length) out.push(cur.join('\\n')); cx.restore(); return out }
"""+s[b:]
# ---- words. A pilot is a pilot
r("Even when a raccoon is busy dodging, he's still hitting his target.","Even when a raccoon is busy dodging, the guns are still hitting the target.")
r("|He will captain your squadron from the first mission to the last.|","|Your Squad Leader will captain your squadron from the first mission to the last.|")
r("Make him your Squad Leader?","Make this pilot your Squad Leader?")
r('<span class="h1">Rescue him</span>','<span class="h1">Rescue pilot</span>')
r('<span class="h1">On his way</span>','<span class="h1">On the way</span>')
r("Down at sea. His rescue is on the board","Down at sea. The rescue is on the board")
r("Retired. If he comes back to your wallet, he flies again.","Retired. Back in your wallet, this pilot flies again.")
r("If one comes back to your wallet, he flies again at his old level.","A pilot who comes back to your wallet flies again at the same level.",2)
r("`His bonus doubles: ","`The Squad Leader's bonus doubles: ")
r("'His rank now'","'Rank now'")
r("'Go and rescue him.'","'Go and rescue this pilot.'")
r('"He\'ll miss one mission."',"'Back in 1 mission.'")
r("'Rescue them' : 'Rescue him'","'Rescue pilots' : 'Rescue pilot'")
r(">Man the gun<",">Work the gun<")
r("['nft', 'Just him']","['nft', 'Just the Nibble']")
r("'His name', .5]","'Name', .5]")
r("'Put it in front of him' : 'Put it behind him'","'Put it in front of the Nibble' : 'Put it behind the Nibble'")
r("'Add his name'","'Add the name'")
r("(names.length > 1 ? 'They\\'re home' : 'He\\'s home')","(names.length > 1 ? 'Pilots home' : 'Pilot home')")
open(P,'w').write(s)
p='/home/claude/cockpit-commander/prompts/intro_script_geaux.md'; t=open(p).read(); i=t.index('# Working version'); h,t=t[:i],t[i:]
for a,b in (("Even when a raccoon is busy dodging, he's still hitting his target.","Even when a raccoon is busy dodging, the guns are still hitting the target."),("He will captain your squadron from the first mission to the last.","Your Squad Leader will captain your squadron from the first mission to the last.")): assert t.count(a)==1; t=t.replace(a,b)
t=t.rstrip()+"\n\nChanged Dec 28 (5:44 pm; GEAUX: no he, him or his for our pilots): the raccoon line and the captain line in the Briefing Room.\n"; open(p,'w').write(h+t)
