# script/index.html: the script as it stands, ready to copy and send to the voice actor. Run by tools/build_test.sh on every publish, so it always says what the game says.
# The movie comes from prompts/intro_script_geaux.md (the locked script); Orpington's Briefing Room lines are read straight out of master.html.
import re,html,json,datetime,os,subprocess
R='/home/claude/cockpit-commander/'; md=open(R+'prompts/intro_script_geaux.md').read(); md=md[md.index('# Working version'):]; g=open(R+'master.html').read()
movie=md[md.index('## Movie')+8:md.index('## Orpington')].strip()
sents=lambda t:[x.strip() for p in t.split('|') for x in re.findall(r'[^.?!]+[.?!]+',p)]
intro=re.search(r"B\.step === 'intro'\) dlgSet\(\"([^\"]+)\"",g).group(1); kind=re.search(r"B\.step === 'kind'\) dlgSet\(\"([^\"]+)\"",g).group(1); K={k:re.search(k+r': "(Cocks|Bears|Raccoons)([^"]+)"',g) for k in('cock','bear','rac')}
para=lambda t:'\n'.join(sents(t))
room='\n\n'.join([para(intro)]+[para(K[k].group(1)+K[k].group(2)) for k in('cock','bear','rac')]+[para(kind)])
# lines spoken in flight: only the ones GEAUX has approved, read out of the game (Dec 29: the three after the practice strike)
L=dict(re.findall(r'(cock|bear|rac): "([^"]+)"',re.search(r"const LEADSAY = \{(.*?)\};",g).group(1))); assert len(L)==3
fly='(After your first practice strike. The game plays one of these, depending on your Squad Leader.)\n'+'\n'.join(L[k] for k in('cock','bear','rac'))
# the document and the game must agree
n=lambda t:re.sub(r'[^a-z]+',' ',re.sub(r'\([^)]*\)','',t).lower()).strip(); doc=md[md.index('## Orpington')+12:md.index('\nNotes:')]; assert n(doc)==n(room),('script document and game differ',n(doc),n(room))
film=open(R+'tools/opening_film.py').read(); w=re.search(r'# WORDS ON SCREEN, in order\nWORDS=(\[.*?\])\n',film,re.S)
if w: assert n(' '.join(' '.join(x) for x in eval(w.group(1))))==n(movie),('movie captions and script differ',n(' '.join(' '.join(x) for x in eval(w.group(1)))),n(movie))
now=datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=-6))).strftime('%B %-d, %Y, %-I:%M %p')
old=R+'script/state.json'; st=json.load(open(old)) if os.path.exists(old) else {}
if st.get('movie')!=movie or st.get('room')!=room or st.get('fly')!=fly: st={'movie':movie,'room':room,'fly':fly,'when':now}
json.dump(st,open(old,'w'),indent=1,ensure_ascii=False)
VO='The voice is Commander Orpington, all the way through. One calm voice telling a history in plain words, then the same voice talking to you in the Briefing Room.'
A='SQUAD LEADER: SCRIPT\nUpdated '+st['when']+'\n\n'+VO+'\n\nPART 1: THE OPENING MOVIE\n\n'+movie+'\n\n\nPART 2: THE BRIEFING ROOM\n\n'+room+'\n\n\nPART 3: DURING THE MISSIONS\n\n'+fly+'\n\n(The other lines in the missions are still being written.)\n'
open(R+'script/script.txt','w').write(A)
LOG=[l for l in md.split('\n') if l.startswith('CHANGE ')]
e=html.escape; b=lambda t:''.join('<p>'+'<br>'.join(('<i>'+e(l)+'</i>') if l.startswith('(') else e(l) for l in p.split('\n'))+'</p>' for p in t.split('\n\n'))
open(R+'script/index.html','w').write(f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex"><title>Squad Leader: script</title>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Special+Elite&family=Saira+Stencil+One&display=swap">
<style>
:root{{--ink:#2a1a12;--paper:#f3e6c6;--edge:#d9c596;--red:#a5342b;--steel:#5b6480;--room:#1d1512;color-scheme:light}}
*{{box-sizing:border-box}}body{{margin:0;background:var(--room);color:var(--ink);font:18px/1.62 'Special Elite','Courier New',monospace;padding:20px 14px 90px}}
main{{max-width:680px;margin:0 auto;display:grid;gap:18px}}
.sheet{{background:var(--paper);border:1px solid var(--edge);box-shadow:0 2px 0 #0006,inset 0 0 0 7px var(--paper),inset 0 0 0 9px #7f8a8f;border-radius:5px;padding:30px 26px 24px}}
h1{{font:400 34px/1.05 'Saira Stencil One','Special Elite',sans-serif;margin:0 0 6px;letter-spacing:.02em}}h2{{font:400 21px/1.2 'Saira Stencil One','Special Elite',sans-serif;margin:0 0 14px;color:var(--red)}}
.meta{{color:var(--red);margin:0 0 12px}}p{{margin:0 0 1.15em}}p:last-of-type{{margin-bottom:.4em}}i{{color:#7d6a52;font-style:normal;font-size:.86em}}
button{{font:400 17px 'Saira Stencil One','Special Elite',sans-serif;letter-spacing:.03em;border:3px solid #1f1410;border-radius:9px;padding:13px 18px;min-height:48px;cursor:pointer;background:#f0dcae;color:var(--ink);width:100%}}button.main{{background:var(--red);color:#fff6e2}}button:focus-visible{{outline:3px solid #7fa3c7;outline-offset:2px}}
.off{{opacity:.75}}@media(min-width:560px){{.sheet{{padding:38px 40px 32px}}}}
</style></head><body><main>
<div class="sheet"><h1>Squad Leader: script</h1><p class="meta">Updated {e(st['when'])}</p><p>{e(VO)}</p><button class="main" data-c="all">Copy the whole script</button></div>
<div class="sheet"><h2>Part 1: The opening movie</h2>{b(movie)}<button data-c="movie">Copy part 1</button></div>
<div class="sheet"><h2>Part 2: The Briefing Room</h2>{b(room)}<button data-c="room">Copy part 2</button></div>
<div class="sheet"><h2>Part 3: During the missions</h2>{b(fly)}<p><i>The other lines in the missions are still being written.</i></p><button data-c="fly">Copy part 3</button></div>
</main><script>
const T={json.dumps({'all':A,'movie':movie,'room':room,'fly':fly},ensure_ascii=False).replace('</','<\\/')};
document.querySelectorAll('button').forEach(b=>{{const w=b.textContent;b.onclick=async()=>{{const t=T[b.dataset.c];let ok=false;try{{await navigator.clipboard.writeText(t);ok=true}}catch(e){{const a=document.createElement('textarea');a.value=t;a.style.cssText='position:fixed;opacity:0';document.body.append(a);a.select();a.setSelectionRange(0,t.length);try{{ok=document.execCommand('copy')}}catch(e){{}}a.remove()}}b.textContent=ok?'Copied':'Select the text and copy it';setTimeout(()=>b.textContent=w,1800)}}}});
</script></body></html>''')
print('script page:',st['when'],len(A),'letters')
