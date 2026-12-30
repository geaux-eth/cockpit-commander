# Dec 30, 2:50 pm: the reworked power-ups' art, sound and hooks
import base64,re
R='/home/claude/cockpit-commander/'; P=R+'master.html'; s=open(P).read(); b=lambda f,m:f'data:{m};base64,'+base64.b64encode(open(R+f,'rb').read()).decode()
def rep(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a[:100]); s=s.replace(a,b)
def art(k,v,pre=None):
    global s; m=re.search(r'"%s": "data:[^"]*", '%k,s); assert m,k; s=s[:m.start()]+v+s[m.end():]
art('wball',f'"wshell": "{b("art/power/shell.webp","image/webp")}", "wsaw": "{b("art/power/saw.webp","image/webp")}", ')
for k in ('ball','spin'): art('puW'+k,f'"puW{k}": "{b(f"art/power/pu_W{k}.webp","image/webp")}", ')
rep('const SFX_SRC = {','const SFX_SRC = {'+''.join(f'"{k}": "{b(f"audio/sfx/power/{k}.mp3","audio/mpeg")}", ' for k in ('zhum','saw','bigshell')))
rep("  const on = Math.min(1, c.age / .38), blink","""  // the glow of a big power-up: the plane's own shape in light, brighter at the edges, shivering (GEAUX, Dec 30: "a purple glowing plane")
  if (c.glow) { const [g1, g2, g3] = c.glow === 'zap' ? ['#7d4dff', '#c7b2ff', '122,70,255'] : ['#1fb6c6', '#c4fbf7', '40,200,214'], f = c.on * (.86 + .14 * Math.sin(c.age * 41) * Math.sin(c.age * 23)); x.drawImage(im, 0, 0, W2, H2); x.globalCompositeOperation = 'source-atop';
    if (part === 'rim') { for (const [o, al, col] of [[15, .08, g1], [10.5, .13, g1], [6.5, .24, g1], [3.6, .45, g1], [1.8, .95, g2]]) { x.fillStyle = col; x.fillRect(0, 0, W2, H2); cx.save(); cx.globalAlpha *= al * f; for (let i = 0; i < 12; i++) { const a = i * Math.PI / 6; cx.drawImage(coatC, -w / 2 + Math.cos(a) * o, -h / 2 + Math.sin(a) * o, w, h) } cx.restore() } return }
    x.fillStyle = `rgba(${g3},${.42 * f})`; x.fillRect(0, 0, W2, H2); const u = c.age * 1.9 % 1, y = H2 * (1.25 - 1.5 * u); x.fillStyle = `rgba(255,255,255,${.5 * f})`; x.fillRect(0, y, W2, H2 * .1); cx.drawImage(coatC, -w / 2, -h / 2, w, h); return }
  const on = Math.min(1, c.age / .38), blink""")
rep("coat: F.shield > 0 ? { age: F.t - (F.shT || 0), left: F.shield } : F.shPop > 0 ? { age: 9, left: 9, pop: true } : null });","coat: wpCoat() || (F.shield > 0 ? { age: F.t - (F.shT || 0), left: F.shield } : F.shPop > 0 ? { age: 9, left: 9, pop: true } : null) });")
i=s.index("      if (!(F.job && F.job.lp)) if (F.raid || F.shPop > 0"); j=s.index("\n",i); s=s[:j]+"\n      drawCharge();"+s[j:]
rep("ball: 'Wrecking ball', spin: 'Pinwheel'","ball: 'Giant shells', spin: 'Saw blades'")
open(P,'w').write(s)
