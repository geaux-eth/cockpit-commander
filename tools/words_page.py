"""Builds the words page (an artifact): every bit of text a player reads, from tools/words/words.txt, with Keep / Edit / Save on each.
A line in words.txt: text || where it shows [|| yours or - (or ok = he already settled this wording, so it starts out done) || a suggestion]. '# Title|note|key' starts a section. [brackets] = filled in by the game.
Answers live in the artifact's database: collection `words`, doc = item id {id, choice: keep|edit, text, was, at}; doc `sec-<key>` = the whole section kept.
Run: python3 tools/words_page.py <out dir>"""
import json, sys, os, hashlib, shutil
R = os.path.dirname(os.path.abspath(__file__)) + '/words/'; out = sys.argv[1]; os.makedirs(out + '/shots', exist_ok=True)
secs, used = [], set()
for l in open(R + 'words.txt'):
    l = l.rstrip('\n')
    if not l: continue
    if l[0] == '#': t, n, k = l[2:].split('|'); secs.append(dict(t=t, n=n, k=k, items=[])); continue
    p = [x.strip() for x in l.split(' || ')]; s = secs[-1]; i = s['k'] + '-' + hashlib.sha1((p[0] + '|' + p[1]).encode()).hexdigest()[:8]
    assert i not in used, l; used.add(i)
    w = p[1].lower(); small = s['k'] not in ('movie', 'brief') and not (len(p) > 2 and p[2] == 'yours') and len(p) < 4 and (w.startswith(('button', 'label', 'row', 'bar', 'picture choice', 'background choice', 'shape choice')) or (len(p[0].split()) < 4 and p[0][-1] not in '.!?'))
    s['items'].append(dict(id=i, t=p[0], w=p[1], y=int(len(p) > 2 and p[2] == 'yours'), ok=int(len(p) > 2 and p[2] == 'ok'), i=p[3] if len(p) > 3 else '', s=int(small)))
for s in secs:
    f = R + 'shots/' + s['k'] + '.webp'; s['p'] = int(os.path.exists(f))
    if s['p']: shutil.copy(f, out + '/shots/')
import re, base64; m = open(os.path.dirname(os.path.dirname(R[:-1])) + '/master.html').read()
ff = lambda n: re.search(r'@font-face\s*\{[^}]*font-family:\s*["\']?' + n + r'\b[^}]*\}', m)[0]
page = open(R + 'page.html').read().replace('/*FONTS*/', '\n'.join(ff(n) for n in ('Typed', 'Panel', 'Body'))).replace('/*DATA*/', json.dumps(secs, ensure_ascii=False).replace('<', '\\u003c'))
open(out + '/index.html', 'w').write(page); print(sum(len(s['items']) for s in secs), 'items', len(secs), 'sections', sum(1 for s in secs for i in s['items'] if i['i']), 'ideas', sum(i['s'] for s in secs for i in s['items']), 'small', [s['k'] for s in secs if not s['p']])
