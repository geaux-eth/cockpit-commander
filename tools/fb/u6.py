# GEAUX, Dec 29, 11:58 am: the radio stands whole on top of the health bar; his name on a taller strip in his shirt's green, in bigger letters
import base64,re
P='master.html'; s=open(P).read()
def r(a,b):
    global s; assert s.count(a)==1,(s.count(a),a[:80]); s=s.replace(a,b)
s,n=re.subn(r"UIK\.n_form = 'data:image/webp;base64,[^']+'",lambda m:"UIK.n_form = 'data:image/webp;base64,"+base64.b64encode(open('/tmp/n_form2.webp','rb').read()).decode()+"'",s); assert n==1
r("const h = w * 1.02, ww = h * im.naturalWidth / im.naturalHeight, u = Math.max(0, (k - .35) / .65), e = 1 - Math.pow(1 - u, 3); cx.drawImage(im, x - ww / 2, yb - h * e * .92, ww, h)","const h = w * 1.02, ww = h * im.naturalWidth / im.naturalHeight, u = Math.max(0, (k - .35) / .65), e = 1 - Math.pow(1 - u, 3); cx.drawImage(im, x - ww / 2, by - bh / 2 + 2 - h * e, ww, h)")
r("hh = 92, top = H - 6 - hh;","hh = 98, top = H - 3 - hh;")
r("nine(UI.n_form, 40, 54, 14, 18, bx, top, bw, hh);","nine(UI.n_form, 40, 84, 14, 28, bx, top, bw, hh);")
r("stencil('COMMANDER ORPINGTON', tx, top + 11.7, 9.5, '#fdf0d3');","stencil('COMMANDER ORPINGTON', bx + bw / 2, top + 16.6, 14, '#fdf0d3', 'center');")
r("top + 38 + (3 - per) * 8.5 + i * 17)","top + 43 + (3 - per) * 8.5 + i * 17)")
open(P,'w').write(s)
