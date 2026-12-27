# GEAUX, Dec 27 (4:32 pm): plain keys, plain meters, no rivets, no metal plates; forward on the right, back on the left; two typefaces only
import g_lib as G, base64, subprocess, io
from g_lib import rep,cut
from PIL import Image
def webp(f,h,q=88):
    im=Image.open(f).convert('RGBA'); im=im.resize((round(im.width*h/im.height),h),Image.LANCZOS); b=io.BytesIO(); im.save(b,'WEBP',quality=q,method=6); return 'data:image/webp;base64,'+base64.b64encode(b.getvalue()).decode()
CSS='''
/* ===== PLAIN KEYS (GEAUX, Dec 27: "Not everything needs a rivet and a metal plate and all this extra crap") =====
   one key shape everywhere. Cream = back, look, not yet. Gold = go forward. Same dark lettering on both, no shadows on letters. Typed = things you read, stencil = things you press. */
#ui *{text-shadow:none!important}
.b3,.btn,.btn.alt,.btn.red,.b3.sml,.btn.sm,.b3.two,.w5 .b3.dn{border:calc(2.4*var(--u)) solid #2b1a10;border-image:none;border-radius:calc(9*var(--u));background:#f7e7c1;box-shadow:inset 0 calc(-3.6*var(--u)) 0 #dfc792;color:#2b1a10;box-sizing:border-box;padding:0 calc(8*var(--u)) calc(2*var(--u));font-family:Panel,sans-serif;letter-spacing:.03em;text-transform:uppercase;cursor:pointer}
.btn,.b3.red,.btn.red,.b3.go{background:#f2b83c;box-shadow:inset 0 calc(-3.6*var(--u)) 0 #cd8d1f}.btn.alt{background:#f7e7c1;box-shadow:inset 0 calc(-3.6*var(--u)) 0 #dfc792}
.b3:active,.btn:active,.w5 .b3.dn{box-shadow:inset 0 calc(3*var(--u)) 0 rgba(43,26,16,.22);padding:calc(2*var(--u)) calc(8*var(--u)) 0}
.b3:disabled,.btn:disabled{background:#ddceaa;box-shadow:none;color:#7d6a4c;border-color:#7d6a4c;opacity:1;cursor:default}
.btn{min-height:calc(44*var(--u));font-size:calc(13*var(--u))}.btn.sm,.mrow .btn.sm{font-size:calc(12*var(--u));min-height:calc(42*var(--u));padding-left:calc(4*var(--u));padding-right:calc(4*var(--u))}
.w5 .b3.dn{background:#2b1a10;color:#f7e7c1;box-shadow:none}
.mrow.who>.btn{flex:0 0 calc(48*var(--u));font-size:calc(22*var(--u))!important;line-height:1}
.pan>.row:has(.btn){justify-content:space-between;flex-wrap:nowrap}.pan>.row>.btn{flex:1 1 0;display:inline-flex;align-items:center;justify-content:center;text-align:center;white-space:nowrap;text-decoration:none}
/* meters: a dark slot with a dark line round it; the colour lives inside the slot and can never be bigger than it */
.tb4,.xpr .xb{border:calc(2*var(--u)) solid #2b1a10;border-image:none;border-radius:calc(6*var(--u));background:#5a4331;overflow:hidden;box-sizing:border-box;padding:0;height:calc(17*var(--u))}
.tb4 i{display:flex;height:100%;margin:0}.tb4 i b,.tb4 i b.gr,.tb4 i b.nw{display:block;height:100%;flex:none;border-radius:0;box-shadow:inset 0 calc(3*var(--u)) 0 rgba(255,255,255,.28)}.tb4 i b{background:#6fa53c}.tb4.xp i b{background:#e0a02a}.tb4 i b.gr{background:#f2b83c}.tb4 i b.nw{background:#5f9fb5}
.pts{display:inline-flex;align-items:center;gap:calc(6*var(--u));white-space:nowrap;font:calc(12*var(--u))/1 Typed,monospace;color:#2b1a10}.pts b{min-width:calc(26*var(--u));height:calc(26*var(--u));border-radius:calc(13*var(--u));background:#f2b83c;border:calc(2.2*var(--u)) solid #2b1a10;box-sizing:border-box;display:inline-flex;align-items:center;justify-content:center;font:calc(14*var(--u))/1 Panel,sans-serif;padding:0 calc(5*var(--u))}.pts.no b{background:#ddceaa}
/* the Hangar: one view. Tap the pilot or his card = his file. Tap the aircraft or its card = its upgrades. */
.hb{position:absolute;left:0;right:0;bottom:0;height:calc(118*var(--u))}.hb>*{position:absolute;box-sizing:border-box;margin:0}
.hc{top:0;height:calc(56*var(--u));border:calc(2.4*var(--u)) solid #2b1a10;border-radius:calc(9*var(--u));background:#f7e7c1;box-shadow:inset 0 calc(-3.6*var(--u)) 0 #dfc792;color:#2b1a10;font-family:Typed,monospace;text-align:left;padding:0;cursor:pointer;overflow:hidden}.hc:active{box-shadow:inset 0 calc(3*var(--u)) 0 rgba(43,26,16,.22)}
.hc.p{left:calc(8*var(--u));width:calc(196*var(--u))}.hc.a{right:calc(8*var(--u));width:calc(142*var(--u))}
.hc img{position:absolute;left:0;bottom:0;height:100%;width:auto;filter:sepia(.2) saturate(.9)}.hc span{position:absolute;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;line-height:1.15}.hc .h1{font-size:calc(14*var(--u));top:calc(8*var(--u))}.hc .h2{font-size:calc(11*var(--u));top:calc(27*var(--u));color:#6b4a2c}.hc.p span{left:calc(60*var(--u));right:calc(6*var(--u))}.hc.a span{left:calc(12*var(--u));right:calc(6*var(--u))}
.hc .pc{left:auto!important;right:calc(7*var(--u))!important;top:calc(6*var(--u));min-width:calc(22*var(--u));height:calc(22*var(--u));border-radius:calc(11*var(--u));background:#f2b83c;border:calc(2*var(--u)) solid #2b1a10;box-sizing:border-box;display:flex;align-items:center;justify-content:center;font:calc(12*var(--u))/1 Panel,sans-serif}
.hb .b3{left:calc(8*var(--u));right:calc(8*var(--u));top:calc(63*var(--u));height:calc(47*var(--u));font-size:calc(17*var(--u))}
/* a page of paper with a row of keys along its bottom */
.sheet4{position:absolute;inset:0;font-family:Typed,monospace;color:#2b1a10}.sheet4>*{position:absolute;box-sizing:border-box;margin:0}.sheet4 .sh{left:calc(7*var(--u));right:calc(7*var(--u));border-style:solid;border-width:calc(20*var(--u));border-image:url(${UIK.n_orders}) 60 fill / calc(22*var(--u)) stretch}
.sheet4 .t{line-height:1.25;white-space:nowrap}.sheet4 .red{color:#a32a1e}
.kit{border:calc(2*var(--u)) solid #2b1a10;border-radius:calc(8*var(--u));background:#fbf0d2;text-align:center}.kit img{display:block;margin:calc(6*var(--u)) auto calc(3*var(--u));height:calc(50*var(--u));max-width:88%;object-fit:contain}.kit span{display:block;font-size:calc(10*var(--u));line-height:1.2;white-space:nowrap}.kit .k2{color:#6b4a2c}.kit.off{background:#e8dabb;border-color:#8b7654;color:#7d6a4c}.kit.off img{filter:grayscale(1) brightness(1.12);opacity:.5}
.of4{height:calc(182*var(--u));font-family:Typed,monospace;color:#2b1a10}.of4 .sh{top:calc(2*var(--u));height:calc(124*var(--u))}.of4 p{left:calc(24*var(--u));right:calc(24*var(--u));margin:0;font:calc(11.6*var(--u))/1.36 Typed,monospace;white-space:normal}.of4 .b3{top:calc(130*var(--u));height:calc(47*var(--u));font-size:calc(14*var(--u))}
.of4 .bk{left:calc(8*var(--u));width:calc(112*var(--u))}.of4 .fw{right:calc(8*var(--u));width:calc(226*var(--u));font-size:calc(17*var(--u))}.of4 .fw.s{font-size:calc(13*var(--u))}
/* a card with Orpington leaning on its top edge: his jersey ends exactly on the edge, only his fingers hang over it. The card sits in the middle of the screen. */
.mid{position:absolute!important;left:calc(6*var(--u));right:calc(6*var(--u));top:50%;transform:translateY(calc(-50% + 40*var(--u)));margin:0!important}
.pan .cmd .face{bottom:calc(100% + 14*var(--u));margin-bottom:0}
.dlg.who .dft{display:none}
'''
rep(".card.dep::after{background-image:url(${STAMP.flightready});opacity:.85;width:88px;aspect-ratio:2.9;top:auto;bottom:4px;right:4px;transform:rotate(-7deg)}\n`",".card.dep::after{background-image:url(${STAMP.flightready});opacity:.85;width:88px;aspect-ratio:2.9;top:auto;bottom:4px;right:4px;transform:rotate(-7deg)}\n"+CSS+"`")
# --- the pilots as they come: helmet and their own clothes, no kit (cut from their own standing drawings)
bare=''.join(f"UIK.n_bare{t} = '{webp('/home/claude/g/bare_'+k+'.png',520)}';\n" for k,t in(('cock',1358),('bear',1189),('rac',1654)))
rep("UIK.bayA = 'data:",bare+"UIK.bayA = 'data:")
rep("const UI = {}; for (const k in UIK)","const UI = {}; for (const k in UIK)")
G.save()
