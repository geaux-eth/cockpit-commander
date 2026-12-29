# the movie file is always handed over as an mp4, tried again if the browser refuses it, and never quietly dropped
P='master.html'; s=open(P).read()
def r(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a[:80]); s=s.replace(a,b)
r("""if (b) { const v = document.createElement('video'); v.playsInline = true; v.setAttribute('playsinline', ''); v.preload = 'auto'; v.src = URL.createObjectURL(b.type ? b : new Blob([b], { type: 'video/mp4' })); v.load(); FILMV = v; for (let i = 0; i < 25 && v.readyState < 4 && !v.error; i++) await nap(100); if (v.error) FILMV = null }""",
"""if (b) { FILMB = new Blob([b], { type: 'video/mp4' }); for (let n = 0; n < 4; n++) { const v = filmMake(n); for (let i = 0; i < 25 && v.readyState < 4 && !v.error; i++) await nap(100); L.tries = n + 1; L.err = v.error ? v.error.code + ' ' + v.error.message : ''; if (!v.error) break; await nap(200) } }""")
r("function filmDrop() {","""// the last try plays the file straight off the site: it's already on this device, so it still comes at once
function filmMake(n) { const v = document.createElement('video'); v.playsInline = true; v.setAttribute('playsinline', ''); v.preload = 'auto'; v.src = n > 2 || !FILMB ? FILM : URL.createObjectURL(FILMB); return FILMV = v }
function filmDrop() {""")
r("FILMV = null, NETBAD = 0;","FILMV = null, FILMB = null, NETBAD = 0;")
open(P,'w').write(s)
