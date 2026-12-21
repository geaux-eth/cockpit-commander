"""Builds the art-prompt page (an artifact) from prompts/prompts.json: one card per prompt, numbered, with a Copy prompt button and
its own references right under it (tap a picture to see it big, Copy image to paste it into ChatGPT, Open to save it).
Run: python3 tools/prompt_pack.py <out dir>   (then publish the out dir's files)"""
import json, os, sys, hashlib, html, shutil
from PIL import Image
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
out = sys.argv[1] if len(sys.argv) > 1 else '/home/claude/prompt_site'
data = json.load(open(os.path.join(ROOT, 'prompts', 'prompts.json')))
os.makedirs(out + '/refs', exist_ok=True); os.makedirs(out + '/thumbs', exist_ok=True)
seen = {}
def add_ref(path):   # same picture used twice = one file
    h = hashlib.sha1(open(path, 'rb').read()).hexdigest()[:10]
    if h in seen: return seen[h]
    im = Image.open(path).convert('RGBA' if path.lower().endswith('.png') else 'RGB')
    full = f'refs/{h}.png'; im.save(out + '/' + full)
    t = im.copy(); t.thumbnail((480, 480)); thumb = f'thumbs/{h}.webp'; t.save(out + '/' + thumb, quality=82)
    seen[h] = (full, thumb); return seen[h]
N = len(data['prompts']); cards = []
for i, p in enumerate(data['prompts']):
    refs = []
    for tag, name, path in p['refs']:
        full, thumb = add_ref(path)
        refs.append(f'''<figure><button class="pic" data-full="{full}" aria-label="See {html.escape(tag)} big"><img src="{thumb}" alt="{html.escape(tag)}: {html.escape(name)}" loading="lazy"></button>
<figcaption><b>{html.escape(tag)}</b> {html.escape(name)}</figcaption><div class="row"><button class="small" data-img="{full}">Copy</button><a class="small" href="{full}" target="_blank" rel="noopener">Open</a></div></figure>''')
    cards.append(f'''<article id="{p['id']}" class="card"><header><span class="num">Prompt {i + 1} of {N}</span><h2>{html.escape(p['title'])}</h2><p class="for">{html.escape(p['for'])} · {html.escape(p['tool'])}</p>
<label class="done"><input type="checkbox" id="done-{p['id']}"> Done</label></header>
<button class="copy" data-txt="t{i}">Copy prompt</button>
<h3>Its references ({len(refs)})</h3><div class="refs">{''.join(refs)}</div>
<details><summary>Read the prompt</summary><pre id="t{i}">{html.escape(p['prompt'])}</pre></details></article>''')
page = f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(data['title'])}</title>
<meta name="claude:search" content="Art prompt pack for the game Cockpit Commander. Each numbered card has one image-generation prompt with a copy button and its own reference pictures right below it, which can be seen big, copied or opened. A checklist of prompts to run in order, styled like the game's teal and cream panels.">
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
.toast{{position:fixed;left:50%;bottom:18px;transform:translateX(-50%);background:#2b2118;color:#fbf1dc;padding:10px 16px;border-radius:10px;font-weight:700;display:none;z-index:10;max-width:90vw;text-align:center}}.toast.on{{display:block}}
</style>
<div class="top"><h1>{html.escape(data['title'])}</h1><p>Run them in order. For each one: Copy prompt, paste it into ChatGPT, then attach its references (Copy image and paste, or hold a picture to save it). Updated {html.escape(data['updated'])}.</p></div>
<main>{''.join(cards)}</main>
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
document.querySelectorAll('.done input').forEach(c=>{{const card=c.closest('.card');let v=false;try{{v=localStorage.getItem(c.id)==='1'}}catch(e){{}}c.checked=v;card.classList.toggle('isdone',v);c.addEventListener('change',()=>{{card.classList.toggle('isdone',c.checked);try{{localStorage.setItem(c.id,c.checked?'1':'0')}}catch(e){{}}}})}});
}}
</script></body></html>'''
open(out + '/index.html', 'w').write(page)
print('cards', N, 'pictures', len(seen), 'size', sum(os.path.getsize(os.path.join(dp, f)) for dp, _, fs in os.walk(out) for f in fs) // 1024, 'KB')
