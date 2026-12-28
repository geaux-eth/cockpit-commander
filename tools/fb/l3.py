# GEAUX, Dec 28 (11:34 am): the last three sounds, made from his own files and wired in; Base Strike's daylight tuned.
import base64
p='master.html'; s=open(p,encoding='utf-8').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a); s=s.replace(a,b)
B=lambda k:'"%s": "data:audio/mpeg;base64,%s", '%(k,base64.b64encode(open(f'art/sfx_new/{k}.mp3','rb').read()).decode())
r('const SFX_SRC = {','const SFX_SRC = {'+B('swipe')+B('dive')+B('form'))
r("sel = (i + n) % n; sfx.swap(); visitorHome(true)","sel = (i + n) % n; sfx.swipe(); visitorHome(true)")
r("if (sel !== s0) sfx.swap(); hangar(true)","if (sel !== s0) sfx.swipe(); hangar(true)")
r("  thud: () => { if (sp('thud'","  swipe: () => { if (!sp('swipe', .42, .08)) sfx.swap() }, dive: () => sp('dive', .3, 5), form: () => sp('form', .6),\n  thud: () => { if (sp('thud'")
r("enemies.push(e); if (type !== 'boss'","if (type === 'fighter') sfx.dive(); enemies.push(e); if (type !== 'boss'")
r("{ F.form = 10; coach()","{ F.form = 10; sfx.form(); coach()")
open(p,'w',encoding='utf-8').write(s)
