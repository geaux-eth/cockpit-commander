# Base Strike by day: the four lamp spots hold the clan's parked trucks instead, so there's as much to bomb as before; the guns can see you, so their flak bursts closer.
p='master.html'; s=open(p,encoding='utf-8').read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
r("T: Object.entries(LAY).filter(([q]) => k !== 'raid' || q !== 'light').flatMap(([q, L]) => ","T: Object.entries(LAY).map(([q, L]) => [k === 'raid' && q === 'light' ? 'truck' : q, L]).flatMap(([q, L]) => ")
r("gun: 54, light: 34 }, THIT = {","gun: 54, light: 34, truck: 25 }, THIT = { truck: [19, 36],")
r("q.k === 'light' ? 'd_lbase' :","q.k === 'light' ? 'd_lbase' : q.k === 'truck' ? 'j_truck' :")
r("const w = lit ? 9 : 58 - 24 * pass,","const w = lit ? 9 : J.k === 'raid' ? 40 - 16 * pass : 58 - 24 * pass,")
open(p,'w',encoding='utf-8').write(s)
