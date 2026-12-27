# a copy of the real game that writes down every sound it plays, for filming
s=open('/home/claude/cockpit-commander/master.html').read()
def r(a,b):
    global s; assert s.count(a)==1,(s.count(a),a[:80]); s=s.replace(a,b)
r('window.__game = {',"""window.__r3 = { log: [], get T() { return T }, snd: () => JSON.stringify([SFX_SRC, Object.fromEntries(['m1','engF','dreadIn','dreadLoop'].map(k => [k, musSrc(k)]))]) };\nwindow.__game = {""")
r("function sp(k, g, gap, rate) {","function sp(k, g, gap, rate) {\n  if (window.__REC) { const key = Array.isArray(k) ? k[0] : k, name = Array.isArray(k) ? k[Math.floor(Math.random() * k.length)] : k; if (!SFX_SRC[name]) return true; if (gap && sfxLast[key] !== undefined && T - sfxLast[key] < gap) return true; sfxLast[key] = T; __r3.log.push([T, name, g, name === 'bossAlarm' ? 1 : (rate || 1) * (1 + (Math.random() - .5) * .06)]); return true }")
r("  radio: (dur) => {","  radio: (dur) => {\n    if (window.__REC) { sp(dur >= .2 ? 'radioOn' : 'radioOff', .5); return }")
open('/home/claude/r3/film2.html','w').write(s)
import base64,cv2   # his other two pilots load from the collection's server in the real game; filming has no network
s=open('/home/claude/r3/film2.html').read(); x=''
for i in (1189,1654):
    a=cv2.resize(cv2.imread(f'/home/claude/full/p/{i}.png'),(400,400),interpolation=cv2.INTER_AREA); x+=f'"{i}": "data:image/webp;base64,'+base64.b64encode(cv2.imencode('.webp',a,[64,90])[1].tobytes()).decode()+'", '
assert s.count('const PFP = {')==1; open('/home/claude/r3/film2.html','w').write(s.replace('const PFP = {','const PFP = {'+x))
