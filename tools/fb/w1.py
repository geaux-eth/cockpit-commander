# GEAUX, Dec 29 (9:37 pm): the green name strip behind COMMANDER ORPINGTON in the Briefing Room too (same strip, letters and color as his radio card)
import re,base64,io; from PIL import Image
P='/home/claude/cockpit-commander/master.html'; s=open(P).read()
def rep(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a[:80]); s=s.replace(a,b)
src=re.search(r"UIK\.n_form = 'data:image/webp;base64,([^']+)'",s)[1]; im=Image.open(io.BytesIO(base64.b64decode(src))).convert('RGB').crop((40,24,778,68)); o=io.BytesIO(); im.save(o,'webp',quality=88)
rep("UIK.n_form = 'data:","UIK.n_strip = 'data:image/webp;base64,"+base64.b64encode(o.getvalue()).decode()+"';\nUIK.n_form = 'data:")
rep(""": '<b class="nm">Commander Orpington</b>'}<div class="dt" id="dt">""",""": '<b class="nm orp">Commander Orpington</b>'}<div class="dt" id="dt">""")
rep(".dlg{display:flex;flex-direction:column;box-sizing:border-box}",".dlg .nm.orp,.say b{background:url(${UIK.n_strip}) center/100% 100% no-repeat;color:#fdf0d3;font:calc(15*var(--u))/calc(25*var(--u)) Panel,sans-serif!important;text-transform:uppercase;letter-spacing:.02em;text-align:center;margin:0 calc(-3*var(--u)) calc(7*var(--u))}\n.dlg{display:flex;flex-direction:column;box-sizing:border-box}")
open(P,'w').write(s)
