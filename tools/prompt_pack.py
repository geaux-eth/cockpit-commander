"""Builds the art-prompt page (an artifact) from prompts/prompts.json: one card per prompt, numbered, with a Copy prompt button and
its own references right under it (tap a picture to see it big, Copy image to paste it into ChatGPT, Open to save it).
Run: python3 tools/prompt_pack.py <out dir>   (then publish the out dir's files)"""
import json, os, sys, hashlib, html, shutil
from PIL import Image
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
out = sys.argv[1] if len(sys.argv) > 1 else '/home/claude/prompt_site'
data = json.load(open(os.path.join(ROOT, 'prompts', 'prompts.json')))
# GEAUX, Dec 28: "completely remove things that are finished". The page shows only what is still open; prompts.json keeps the full record (sounds with their source files included).
ALL = '--all' in sys.argv
if not ALL:
    data['prompts'] = [p for p in data['prompts'] if not p.get('done')]; data['todo'] = [x for x in data['todo'] if not x['done']]
    for c in data['sound_cats']: c['items'] = [x for x in c['items'] if not x['done'] and not x['unused']]
    data['sound_cats'] = [c for c in data['sound_cats'] if c['items']]
    for d in ('refs', 'thumbs', 'snd'): shutil.rmtree(out + '/' + d, ignore_errors=True)
os.makedirs(out + '/refs', exist_ok=True); os.makedirs(out + '/thumbs', exist_ok=True)
seen = {}
def add_ref(path):   # same picture used twice = one file
    h = hashlib.sha1(open(path, 'rb').read()).hexdigest()[:10]
    if h in seen: return seen[h]
    im = Image.open(path).convert('RGBA' if path.lower().endswith('.png') else 'RGB')
    full = f'refs/kit-{h}.png'; im.save(out + '/' + full)
    t = im.copy(); t.thumbnail((480, 480)); thumb = f'thumbs/kit-{h}.webp'; t.save(out + '/' + thumb, quality=82)
    seen[h] = (full, thumb); return seen[h]
def pic(path):   # pictures for picks and pages: a big WebP and a phone-size one
    h = hashlib.sha1(open(os.path.join(ROOT, path), 'rb').read()).hexdigest()[:10]; im = Image.open(os.path.join(ROOT, path)).convert('RGB')
    full, th = f'refs/{h}.webp', f'thumbs/{h}-m.webp'; im.save(out + '/' + full, quality=88); t = im.copy(); t.thumbnail((760, 1200)); t.save(out + '/' + th, quality=84); return full, th
N = len(data['prompts']); cards = []
for i, p in enumerate(data['prompts']):
    refs = []
    for tag, name, path in p['refs']:
        full, thumb = add_ref(path)
        refs.append(f'''<figure><button class="pic" data-full="{full}" aria-label="See {html.escape(tag)} big"><img src="{thumb}" alt="{html.escape(tag)}: {html.escape(name)}" loading="lazy"></button>
<figcaption><b>{html.escape(tag)}</b> {html.escape(name)}</figcaption><div class="row"><button class="small" data-img="{full}">Copy</button><a class="small" href="{full}" target="_blank" rel="noopener">Open</a></div></figure>''')
    cards.append(f'''<article id="{p['id']}" class="card"><header><span class="num">Prompt {i + 1} of {N}</span><h2>{html.escape(p['title'])}</h2><p class="for">{html.escape(p['for'])} · {html.escape(p['tool'])}</p>
<label class="done"><input type="checkbox" class="chk" data-id="p-{p['id']}" data-def="{1 if p.get('done') else 0}"> Done</label></header>
<button class="copy" data-txt="t{i}">Copy prompt</button>
<h3>Its references ({len(refs)})</h3><div class="refs">{''.join(refs)}</div>
<details><summary>Read the prompt</summary><pre id="t{i}">{html.escape(p['prompt'])}</pre></details></article>''')
esc = html.escape
os.makedirs(out + '/snd', exist_ok=True)
ICO = '<span class="st"><svg class="y" viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="11"/><path d="M6.5 12.5l3.8 3.8 7.4-8"/></svg><svg class="n" viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="9.5"/></svg><em class="y">Done</em><em class="n">Not done</em></span>'
def snd(x):
    u = ''
    if x['file']:
        u = f"snd/{x['id']}-{hashlib.md5(open(x['file'], 'rb').read()).hexdigest()[:6]}.mp3"; shutil.copy(x['file'], out + '/' + u)
    play = f'<button class="play" data-u="{u}" aria-label="Play {esc(x["name"])}"><svg viewBox="0 0 24 24" aria-hidden="true"><path class="tri" d="M8 5v14l11-7z"/><path class="sq" d="M7 7h10v10H7z"/></svg></button>' if u else '<span class="play none">No sound yet</span>'
    tags = ''
    if x['made']: tags += '<i class="who code">Made by Claude</i>'
    if x['who']: tags += '<i class="who {}">{}</i>'.format(*(('need', 'Needs your file') if x['who'] == 'GEAUX' else ('claude', "Claude's turn")))
    look = f'<div class="look"><span>Look for: <b>{esc(x["look"])}</b></span><button class="small cpy" data-t="{esc(x["look"])}">Copy</button></div>' if x['look'] else ''
    st = '<span class="st off">Not used</span>' if x['unused'] else f'<label class="stl"><input type="checkbox" class="chk" data-id="s-{x["id"]}" data-def="{1 if x["done"] else 0}" aria-label="{esc(x["name"])} done">{ICO}</label>'
    return f'<li class="item snd" data-made="{int(x["made"])}"><div class="sr">{play}<div class="sx"><b>{esc(x["name"])}</b>{f"<small>{esc(x['for'])}</small>" if x["for"] else ""}<small class="src">{esc(x["src"])}</small>{f"<div class=tags>{tags}</div>" if tags else ""}</div>{st}</div>{look}</li>'
cats = ''.join(f'<details class="cat" open><summary>{esc(c["name"])} <span class="cc"></span></summary><ul class="list">{"".join(snd(x) for x in c["items"])}</ul></details>' for c in data['sound_cats'])
sounds = '' if not data['sound_cats'] else f"""<section id="sounds"><h2 class="sec">Sounds <span class="cnt" data-sec="s"></span></h2><p class="note">{esc(data.get('sounds_note', ''))}</p>
<div class="flt" role="group" aria-label="Show"><button data-f="all" class="on">All</button><button data-f="open">Not done</button><button data-f="made">Made by Claude</button></div>{cats}</section>"""
def pimg(f, alt, cls='pk'):   # a tap-to-enlarge picture for the picks and pages
    full, th = pic(f); return f'<button class="pic {cls}" data-full="{full}" aria-label="See it big: {esc(alt)}"><img src="{th}" alt="{esc(alt)}" loading="lazy"></button>'
def psnd(o):   # a play button inside a pick
    u = f"snd/pick-{o['id']}-{hashlib.md5(open(o['snd'], 'rb').read()).hexdigest()[:6]}.mp3"; shutil.copy(o['snd'], out + '/' + u)
    return f'<button class="play" data-u="{u}" aria-label="Play {esc(o["name"])}"><svg viewBox="0 0 24 24" aria-hidden="true"><path class="tri" d="M8 5v14l11-7z"/><path class="sq" d="M7 7h10v10H7z"/></svg></button>'
def pick(p):
    now = f'<div class="now">{pimg(p["now"], "Now")}<small>What it is now</small></div>' if p.get('now') else ''
    big = pimg(p['big'], p['name'], 'pgbig') if p.get('big') else ''
    opts = ''.join(f'<div class="opt" data-o="{o["id"]}">{pimg(o["img"], o["name"]) if o.get("img") else ""}{psnd(o) if o.get("snd") else ""}<b>{esc(o["name"])}</b>{f"<small>{esc(o['text'])}</small>" if o["text"] else ""}<button class="pickb" data-o="{o["id"]}">Pick this</button></div>' for o in p['options'])
    return f'<article class="card pick {p["shape"]}" data-pick="{p["id"]}"><h3 class="pq">{esc(p["name"])}</h3><p class="ptx">{esc(p["q"])}</p>{big}{now}<div class="opts">{opts}</div><label class="nt">Note (or a mix)<textarea rows="2" id="note-{p["id"]}" placeholder="Anything you want different"></textarea></label><p class="pst" role="status"></p></article>'
def td(x):
    return f'<li class="item"><label class="tick"><input type="checkbox" class="chk" data-id="t-{x["id"]}" data-def="{1 if x["done"] else 0}"><span><b>{esc(x["name"])}</b><small>{esc(x["note"])}</small></span></label></li>'
pages = ''.join(f'<div class="pg">{pimg(g["img"], g["n"], "pgp")}<div><b>{esc(g["n"])}</b><i class="who {"" if g["ok"] else "need"}">{esc(g["st"])}</i></div></div>' for g in data['pages'])
todo = ('' if not data['picks'] else f"""<section id="picks"><h2 class="sec">Your picks <span class="cnt" data-sec="k"></span></h2><p class="note">Tap a picture to see it big. Tap Pick this and I get your answer; you can change it any time.</p>{''.join(pick(p) for p in data['picks'])}</section>
""") + ''.join(f"""<section id="{k}"><h2 class="sec">{h}</h2><ul class="list">{''.join(td(x) for x in L)}</ul></section>""" for k, h, L in (('you', 'Needs you', [x for x in data['todo'] if x['who'] == 'GEAUX']), ('todo', "Claude's list", [x for x in data['todo'] if x['who'] != 'GEAUX'])) if L)
prompts = '' if not cards else f"""<section id="prompts"><h2 class="sec">Prompts <span class="cnt" data-sec="p"></span></h2><p class="note">Copy the prompt, paste it into ChatGPT, then attach its references (Copy, or hold a picture to save it).</p><div class="cards">{''.join(cards)}</div></section>"""
page = f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(data['title'])}</title>
<meta name="claude:search" content="To-do list for the game Squad Leader: only what is still open. What needs GEAUX comes first, then what Claude is building. Art prompts, sounds and picture choices show up here only while they are open.">
<link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=Lilita+One&family=Inter:wght@400;600;700&display=swap" rel="stylesheet">
<style>
:root{{color-scheme:light dark;--bg:#0f4650;--card:light-dark(#fbf1dc,#1d2b2e);--ink:light-dark(#2b2118,#f3ead6);--soft:light-dark(#6b5a44,#b9ad96);--red:#d93a2b;--gold:#f2b632;--line:light-dark(#2b2118,#0a0f10)}}
:root[data-theme=light]{{color-scheme:light}}:root[data-theme=dark]{{color-scheme:dark}}
*{{box-sizing:border-box;min-width:0}}body{{margin:0;background:var(--bg);color:var(--ink);font:16px/1.5 Inter,system-ui,sans-serif;overflow-x:clip}}
h1,h2,.num{{font-family:"Lilita One",Inter,sans-serif;font-weight:400;letter-spacing:.3px}}
@media (prefers-reduced-motion:reduce){{*,*::before,*::after{{animation:none!important;transition:none!important}}}}
</style></head><body>
<style>
.top{{padding:22px 16px 10px;max-width:760px;margin:auto;color:#fbf1dc}}.top h1{{font-size:34px;line-height:1.05;margin:0 0 6px;color:var(--gold)}}.top p{{margin:0;opacity:.9;font-size:15px}}
main{{max-width:760px;margin:auto;padding:8px 12px 40px;display:grid;gap:16px}}
.card{{background:var(--card);border:3px solid var(--line);border-radius:16px;padding:16px;box-shadow:0 4px 0 #0006}}
.card header{{display:grid;grid-template-columns:1fr auto;gap:2px 10px;align-items:start}}.num{{grid-column:1;color:var(--red);font-size:15px}}.card h2{{grid-column:1;margin:0;font-size:26px;line-height:1.1}}
.for{{grid-column:1;margin:2px 0 0;color:var(--soft);font-size:14px}}.done{{grid-column:2;grid-row:1/span 3;display:flex;gap:6px;align-items:center;font-weight:700;font-size:14px}}.done input{{width:22px;height:22px;accent-color:#2f7d3a}}
.card.isdone{{opacity:.55}}
button,a.small{{font:700 16px Inter,sans-serif;border:3px solid var(--line);border-radius:12px;cursor:pointer;text-decoration:none;display:inline-flex;align-items:center;justify-content:center}}
.copy{{width:100%;min-height:52px;margin:14px 0 4px;background:var(--red);color:#fff;font-size:18px}}.copy.ok{{background:#2f7d3a}}
h3{{margin:14px 0 8px;font-size:15px}}
.refs{{display:grid;grid-template-columns:repeat(auto-fill,minmax(150px,1fr));gap:12px}}figure{{margin:0;display:grid;gap:6px}}
.pic{{padding:0;background:#fff;overflow:hidden;aspect-ratio:1;border-radius:10px}}.pic img{{width:100%;height:100%;object-fit:contain;display:block}}
figcaption{{font-size:14px;line-height:1.3;min-height:2.6em}}.row{{display:flex;gap:6px}}.small{{flex:1;min-height:44px;font-size:14px;background:var(--gold);color:#2b2118}}.small.ok{{background:#2f7d3a;color:#fff}}
details{{margin-top:12px}}summary{{cursor:pointer;font-weight:700;min-height:44px;display:flex;align-items:center}}pre{{white-space:pre-wrap;overflow-wrap:anywhere;font:14px/1.5 Inter,sans-serif;background:light-dark(#fff8ea,#141d1f);border:2px solid var(--line);border-radius:10px;padding:12px;margin:0}}
.box{{position:fixed;inset:0;background:#000d;display:none;align-items:center;justify-content:center;padding:14px;z-index:9}}.box.on{{display:flex}}.box img{{max-width:100%;max-height:100%;background:#fff;border-radius:8px}}
.box button{{position:absolute;top:12px;right:12px;width:48px;height:48px;background:var(--gold)}}
.nav{{position:sticky;top:0;z-index:5;display:flex;gap:6px;max-width:760px;margin:auto;padding:8px 12px;background:var(--bg)}}.nav a{{flex:1;text-align:center;font:700 14px Inter,sans-serif;color:#2b2118;background:var(--gold);border:3px solid var(--line);border-radius:12px;padding:8px 4px;text-decoration:none;min-height:44px;display:flex;align-items:center;justify-content:center;gap:4px}}
section{{display:grid;gap:12px;scroll-margin-top:66px}}.cards{{display:grid;gap:16px}}.sec{{color:var(--gold);font-size:28px;margin:10px 2px 0}}.cnt{{font:700 13px Inter,sans-serif;background:var(--red);color:#fff;border-radius:99px;padding:1px 8px;vertical-align:middle}}.cnt:empty{{display:none}}
.note{{color:#fbf1dc;opacity:.9;margin:-6px 2px 0;font-size:15px}}
.list{{list-style:none;margin:0;padding:0;display:grid;gap:10px}}.item{{background:var(--card);border:3px solid var(--line);border-radius:14px;padding:12px;box-shadow:0 3px 0 #0006}}.item.isdone{{opacity:.55}}.item.isdone b{{text-decoration:line-through}}
.tick{{display:flex;gap:12px;align-items:flex-start;cursor:pointer}}.tick input{{width:24px;height:24px;flex:none;margin-top:2px;accent-color:#2f7d3a}}.tick span{{display:grid;gap:2px}}.tick small{{color:var(--soft);font-size:14px;line-height:1.35}}
.look{{display:flex;gap:8px;align-items:center;margin:8px 0 0 36px;font-size:14px}}.look span{{flex:1}}.look .small{{flex:none;padding:0 14px}}
.who{{justify-self:start;font:700 12px Inter,sans-serif;font-style:normal;border-radius:99px;padding:1px 8px;vertical-align:middle;background:#2f7d3a;color:#fff}}.who.claude{{background:#c47a1c}}
.dn{{background:#0003;border-radius:14px;padding:0 12px 12px;color:#fbf1dc}}.dn .list{{margin-top:4px}}.dn .item{{color:var(--ink)}}
.flt{{display:flex;gap:6px}}.flt button{{flex:1;min-height:44px;font-size:14px;background:var(--card);color:var(--ink);padding:0 6px}}.flt .on{{background:var(--gold);color:#2b2118}}
.cat{{margin:0}}.cat summary{{color:#fbf1dc;font-size:18px;gap:8px}}.cc{{font-size:13px;font-weight:600;opacity:.8}}
.item.snd.isdone{{opacity:1}}.item.snd.isdone b{{text-decoration:none}}.item[hidden],.cat[hidden]{{display:none}}
.sr{{display:grid;grid-template-columns:52px minmax(0,1fr) 62px;gap:12px;align-items:center}}.sx{{display:grid;gap:1px}}.sx b{{line-height:1.25}}.sx small{{color:var(--soft);font-size:14px;line-height:1.35}}.sx .src{{font-size:13px;opacity:.8;overflow-wrap:anywhere}}.tags{{display:flex;flex-wrap:wrap;gap:4px;margin-top:4px}}
.play{{width:52px;height:52px;border-radius:50%;background:var(--gold);padding:0}}.play svg{{width:26px;height:26px;fill:#2b2118}}.play .sq,.play.on .tri{{display:none}}.play.on .sq{{display:block}}.play.on{{background:var(--red)}}.play.on svg{{fill:#fff}}.play.wait{{opacity:.5}}.play.none{{background:none;color:var(--soft);font-size:12px;line-height:1.15;display:grid;place-items:center;text-align:center;border:2px dashed var(--soft)}}
.stl{{cursor:pointer;position:relative}}.stl input{{position:absolute;inset:0;opacity:0;width:100%;height:100%;margin:0;cursor:pointer}}.st{{display:grid;justify-items:center;gap:2px;font-size:12px;font-weight:700;text-align:center}}.st svg{{width:30px;height:30px;fill:none;stroke-width:3;stroke-linecap:round;stroke-linejoin:round}}.st svg.y circle{{fill:#2f7d3a}}.st svg.y path{{stroke:#fff}}.st svg.n circle{{stroke:var(--red);stroke-dasharray:4 5}}.st em{{font-style:normal}}
.stl .y,.stl input:checked+.st .n{{display:none}}.stl input:checked+.st .y{{display:block}}.stl input:focus-visible+.st{{outline:3px solid var(--gold);border-radius:8px}}.st.off{{color:var(--soft)}}
.who.need{{background:var(--red)}}.who.code{{background:#5a4a8a}}.snd .look{{margin-left:0}}
.nav a{{font-size:13px;gap:3px}}.nav .cnt{{padding:1px 6px}}
.pick{{display:grid;gap:12px}}.pq{{margin:0;font:400 24px/1.1 "Lilita One",Inter,sans-serif}}.ptx{{margin:0;font-size:15px}}
.pick .pic,.pg .pic{{aspect-ratio:auto;width:100%;background:none;border-radius:10px}}.pick .pic img{{object-fit:cover}}.wide .pk img{{aspect-ratio:440/300}}.tall .pk img{{aspect-ratio:780/1000;object-position:50% 20%}}
.now{{display:grid;gap:4px;justify-items:center}}.wide .now .pic{{width:min(100%,260px)}}.tall .now .pic{{width:min(100%,190px)}}.now small,.opt small{{color:var(--soft);font-size:14px;line-height:1.35}}
.opts{{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px}}.wide .opts{{grid-template-columns:1fr}}@media(min-width:640px){{.wide .opts{{grid-template-columns:repeat(3,minmax(0,1fr))}}}}
.opt{{display:flex;flex-direction:column;gap:4px;border:3px solid #0000;border-radius:14px;padding:6px}}.opt b{{font-size:17px}}.pickb{{min-height:48px;margin-top:auto;background:var(--gold);color:#2b2118}}.opt.sel{{border-color:#2f7d3a}}.opt.sel .pickb{{background:#2f7d3a;color:#fff}}
.nt{{display:grid;gap:4px;font-weight:700;font-size:14px}}.nt textarea{{font:16px/1.4 Inter,sans-serif;border:2px solid var(--line);border-radius:10px;padding:8px;background:light-dark(#fff8ea,#141d1f);color:var(--ink);resize:vertical}}.pst{{margin:0;font-size:14px;font-weight:700;color:light-dark(#2f7d3a,#7fce8a)}}.pst:empty{{display:none}}
.pgs{{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:14px;color:#fbf1dc}}.pg{{display:grid;gap:6px;align-content:start}}.pg>div{{display:flex;justify-content:space-between;align-items:center;gap:6px;flex-wrap:wrap}}
.toast{{position:fixed;left:50%;bottom:18px;transform:translateX(-50%);background:#2b2118;color:#fbf1dc;padding:10px 16px;border-radius:10px;font-weight:700;display:none;z-index:10;max-width:90vw;text-align:center}}.toast.on{{display:block}}
</style>
<div class="top"><h1>{html.escape(data['title'])}</h1><p>Only what's still open. Updated {html.escape(data['updated'])}.</p></div>
<main>{prompts}{sounds}{todo}</main>
<div class="box" id="box"><img id="boxImg" alt=""><button id="boxX" aria-label="Close">✕</button></div><div class="toast" id="toast"></div>
<script>
{{
const $=s=>document.querySelector(s),toast=$('#toast');let tt;
const say=m=>{{toast.textContent=m;toast.classList.add('on');clearTimeout(tt);tt=setTimeout(()=>toast.classList.remove('on'),2200)}};
const flash=(b,txt)=>{{const o=b.textContent;b.textContent=txt;b.classList.add('ok');setTimeout(()=>{{b.textContent=o;b.classList.remove('ok')}},1600)}};
async function copyText(t){{try{{await navigator.clipboard.writeText(t);return true}}catch(e){{const a=document.createElement('textarea');a.value=t;a.style.position='fixed';a.style.opacity='0';document.body.appendChild(a);a.select();let ok=false;try{{ok=document.execCommand('copy')}}catch(e2){{}}a.remove();return ok}}}}
document.querySelectorAll('.copy').forEach(b=>b.addEventListener('click',async()=>{{const ok=await copyText(document.getElementById(b.dataset.txt).textContent);ok?flash(b,'Copied ✓'):say('Copy was blocked: open "Read the prompt" and copy it by hand')}}));
document.querySelectorAll('[data-img]').forEach(b=>b.addEventListener('click',async()=>{{try{{await navigator.clipboard.write([new ClipboardItem({{'image/png':fetch(b.dataset.img).then(r=>r.blob())}})]);flash(b,'Copied ✓')}}catch(e){{say('This app won\\'t copy pictures: tap Open, or hold the picture to save it')}}}}));
const box=$('#box'),bi=$('#boxImg');document.querySelectorAll('.pic').forEach(b=>b.addEventListener('click',()=>{{bi.src=b.dataset.full;box.classList.add('on')}}));
const shut=()=>box.classList.remove('on');$('#boxX').addEventListener('click',shut);box.addEventListener('click',e=>{{if(e.target===box)shut()}});addEventListener('keydown',e=>{{if(e.key==='Escape')shut()}});
document.querySelectorAll('.cpy').forEach(b=>b.addEventListener('click',async()=>{{(await copyText(b.dataset.t))?flash(b,'Copied ✓'):say('Copy was blocked')}}));
// sounds: one player; short ones are fetched ahead so they start at once
const au=new Audio(),blobs={{}};let cur=null,want=0;
const get=u=>blobs[u]||(blobs[u]=fetch(u).then(r=>{{if(!r.ok)throw 0;return r.blob()}}).then(b=>URL.createObjectURL(new Blob([b],{{type:'audio/mpeg'}}))).catch(e=>{{delete blobs[u];throw e}}));
const stop=()=>{{au.pause();if(cur)cur.classList.remove('on','wait');cur=null}};au.addEventListener('ended',stop);
document.querySelectorAll('button.play').forEach(b=>b.addEventListener('click',async()=>{{const same=cur===b;stop();const id=++want;if(same)return;cur=b;b.classList.add('on','wait');
  if(!au.dataset.un){{au.dataset.un=1;au.src='data:audio/wav;base64,UklGRiQAAABXQVZFZm10IBAAAAABAAEAQB8AAEAfAAABAAgAZGF0YQAAAAA=';au.play().catch(()=>{{}})}}
  try{{const u=await get(b.dataset.u);if(id!==want)return;au.src=u;await au.play();b.classList.remove('wait')}}catch(e){{if(id===want){{stop();say('Could not play that one: tap it again')}}}}}}));
const io=new IntersectionObserver(es=>es.forEach(e=>{{if(e.isIntersecting){{io.unobserve(e.target);get(e.target.dataset.u).catch(()=>{{}})}}}}),{{rootMargin:'300px'}});
const BIG=/^snd\\/(title|hangar|office-radio|m1|finale)-/;document.querySelectorAll('button.play').forEach(b=>{{if(!BIG.test(b.dataset.u))io.observe(b)}});
let flt='all';const filter=()=>document.querySelectorAll('.cat').forEach(c=>{{let n=0,d=0,t=0;c.querySelectorAll('.snd').forEach(i=>{{const k=i.querySelector('.chk');if(k){{t++;d+=k.checked}}const v=flt==='all'||(flt==='open'?k&&!k.checked:i.dataset.made==='1');i.hidden=!v;n+=v}});c.hidden=!n;c.querySelector('.cc').textContent=t?d+' of '+t+' done':''}});
document.querySelectorAll('.flt button').forEach(b=>b.addEventListener('click',()=>{{flt=b.dataset.f;document.querySelectorAll('.flt button').forEach(x=>x.classList.toggle('on',x===b));filter()}}));
// done ticks: kept in the artifact's database so they follow you to every device and Claude can read them; this browser only if it's unavailable
const chks=[...document.querySelectorAll('.chk')],byId={{}};chks.forEach(c=>byId[c.dataset.id]=c);
const box2=c=>c.closest('.card,.item');
const counts=()=>{{filter();for(const k of ['p','s','t','k']){{const n=k==='k'?document.querySelectorAll('.pick:not([data-ch])').length:chks.filter(c=>c.dataset.id[0]===k&&!c.checked).length;document.querySelectorAll('.cnt[data-sec='+k+']').forEach(e=>e.textContent=n?(e.dataset.n?n:n+' open'):'')}}}};
const show=(c,v)=>{{c.checked=v;box2(c).classList.toggle('isdone',v)}};
const local=id=>{{try{{const v=localStorage.getItem('cc-'+id);return v===null?null:v==='1'}}catch(e){{return null}}}};
chks.forEach(c=>{{const l=local(c.dataset.id);show(c,l===null?c.dataset.def==='1':l)}});counts();
let db=null;
// picks: one record each in the database (picks/<id>), this browser as a fallback
const pk={{}};const showPick=(el,v)=>{{const c=v.choice||'';c?el.dataset.ch=c:delete el.dataset.ch;el.querySelectorAll('.opt').forEach(o=>{{const on=o.dataset.o===c;o.classList.toggle('sel',on);o.querySelector('.pickb').textContent=on?'Picked ✓':'Pick this'}});const t=el.querySelector('textarea');if(t!==document.activeElement)t.value=v.note||''}};
const savePick=async el=>{{const id=el.dataset.pick,v={{id,choice:el.dataset.ch||'',note:el.querySelector('textarea').value.slice(0,2000),at:Date.now()}},st=el.querySelector('.pst');pk[id]=v;try{{localStorage.setItem('cc-pick-'+id,JSON.stringify(v))}}catch(e){{}}
  if(!db){{st.textContent='Saved on this device only: tell Claude in chat too';return}}try{{await db.doc('picks/'+id).set(v);st.textContent='Saved. Claude can see it.'}}catch(e){{st.textContent='Could not save: try again, or tell Claude in chat'}}}};
document.querySelectorAll('.pick').forEach(el=>{{try{{const v=JSON.parse(localStorage.getItem('cc-pick-'+el.dataset.pick));if(v)showPick(el,v)}}catch(e){{}}let tm;
  el.querySelectorAll('.pickb').forEach(b=>b.addEventListener('click',()=>{{const c=el.dataset.ch===b.dataset.o?'':b.dataset.o;showPick(el,{{choice:c,note:el.querySelector('textarea').value}});counts();savePick(el)}}));
  el.querySelector('textarea').addEventListener('input',()=>{{clearTimeout(tm);tm=setTimeout(()=>savePick(el),700)}});el.querySelector('textarea').addEventListener('blur',()=>{{if(tm){{clearTimeout(tm);tm=0;savePick(el)}}}})}});counts();
chks.forEach(c=>c.addEventListener('change',async()=>{{show(c,c.checked);counts();try{{localStorage.setItem('cc-'+c.dataset.id,c.checked?'1':'0')}}catch(e){{}}
  if(db){{try{{await db.doc('done/'+c.dataset.id).set({{id:c.dataset.id,done:c.checked,at:Date.now()}})}}catch(e){{say('Could not save that tick: try again')}}}}}}));
(async()=>{{try{{if(!window.claude||!claude.use)return;db=await claude.use('db');if(!db)return;
  db.collection('picks').onSnapshot(snap=>{{for(const d of snap.docs){{const v=d.data(),el=v&&document.querySelector('.pick[data-pick="'+CSS.escape(d.id)+'"]');if(el)showPick(el,v)}}counts()}},()=>{{}});
  db.collection('done').onSnapshot(snap=>{{for(const d of snap.docs){{const v=d.data();const c=byId[v&&v.id];if(c&&typeof v.done==='boolean'&&c!==document.activeElement)show(c,v.done)}}counts()}},()=>{{}})}}catch(e){{}}}})();
}}
</script></body></html>'''
open(out + '/index.html', 'w').write(page)
print('cards', N, 'pictures', len(seen), 'size', sum(os.path.getsize(os.path.join(dp, f)) for dp, _, fs in os.walk(out) for f in fs) // 1024, 'KB')
