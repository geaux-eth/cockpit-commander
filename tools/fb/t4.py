# Dec 29: in Orpington's radio box a sentence never breaks early to dodge a stray word; the lettering gets a touch smaller instead, until every line is full and no word is left alone
P='master.html'; s=open(P).read()
def R(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:90]); s=s.replace(a,b)
R("function paged(s, maxW, n) {","""// [size, pages]: the biggest lettering that fills every line and leaves no one or two words alone at the end
function radioFit(t, maxW, n) { const S = t.split(/(?<=[.!?]["']?)\\s+(?=["']?[A-Z0-9])/); for (const few of [4, 6]) for (let z = 14; z >= 12; z -= .5) { cx.font = z + 'px ' + BODYF; if (S.every(q => { const L = wrap1(q, maxW); return L.length < 2 || q.split(' ').length < few || L[L.length - 1].split(' ').length > 2 })) return [z, paged(t, maxW, n)] } cx.font = '14px ' + BODYF; return [14, paged(t, maxW, n)] }
function paged(s, maxW, n) {""")
R("tx = bx + 74, hh = 92, top = H - 6 - hh; cx.font = '14px ' + BODYF;","tx = bx + 73, hh = 92, top = H - 6 - hh;")
R("const all = m.pg || (m.pg = paged(m.text, bx + bw - tx - 10, 3)), np","if (!m.pg) [m.z, m.pg] = radioFit(m.text, bx + bw - tx - 8, 3); const all = m.pg, np")
R("cx.fillStyle = '#2b1a10'; cx.font = '14px ' + BODYF; cx.textAlign = 'left'; cx.textBaseline = 'middle'; lines.forEach((l, i) => cx.fillText(l, tx, top + 38 + (3 - per) * 8.5 + i * 17));","cx.fillStyle = '#2b1a10'; cx.font = m.z + 'px ' + BODYF; cx.textAlign = 'left'; cx.textBaseline = 'middle'; lines.forEach((l, i) => cx.fillText(l, tx, top + 38 + (3 - per) * 8.5 + i * 17));")
open(P,'w').write(s)
