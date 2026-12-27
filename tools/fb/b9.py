f='master.html'; s=open(f).read()
def r(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a[:90]); s=s.replace(a,b)
r('<button class="btn nav nm l" data-act="prev" aria-label="Previous aircraft">','<button class="btn nav ch l" data-act="prev" aria-label="Previous aircraft">'); r('<button class="btn nav nm r" data-act="nextp" aria-label="Next aircraft">','<button class="btn nav ch r" data-act="nextp" aria-label="Next aircraft">')
r(".v4 .v5{top:calc(92*var(--u))}",".v4 .v5{top:calc(88*var(--u));font-size:calc(11*var(--u))}"); r(".v4 .b3{width:calc(153*var(--u));top:calc(136*var(--u))",".v4 .b3{width:calc(153*var(--u));top:calc(138*var(--u))")
r(".xpr .xb i{margin:0 calc(-3*var(--u));",".xpr .xb i.full{width:calc(100% + 6*var(--u))}.xpr .xb i{margin:0 calc(-3*var(--u));")
open(f,'w').write(s)
