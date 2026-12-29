# Dec 29, 10 am: memos on the board (missions come off it), the Warden's Star with a turning propeller in the wings' colors, nothing about strikes or bounties while choosing a Squad Leader, and Orpington teaches the strike in the practice
import base64,re,io
from PIL import Image
P='master.html'; s=open(P).read()
def R(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:140]); s=s.replace(a,b)
im=lambda f:'data:image/webp;base64,'+base64.b64encode(open(f,'rb').read()).decode()
def enc(f,q=93): b=io.BytesIO(); Image.open(f).convert('RGB').save(b,'WEBP',quality=q,method=6); return 'data:image/webp;base64,'+base64.b64encode(b.getvalue()).decode()
def setk(k,v):
    global s
    s,n=re.subn(r"UIK\.%s = 'data:image/[a-z]+;base64,[^']*'"%k,lambda m:"UIK.%s = '%s'"%(k,v),s); assert n==1,(k,n)
for i in range(8): setk(f'warden{i}',im(f'art/warden/warden{i}.webp'))
setk('corkClose',enc('/home/claude/bd/cork1.png')); setk('officeIn',enc('/home/claude/bd/room1.png'))
for k in('b_map','b_want','b_tin','b_star'): s,n=re.subn(r"UIK\.%s = 'data:image/webp;base64,[^']*';\n"%k,'',s); assert n==1
R("UIK.coin = '",''.join("UIK.%s = '%s';\n"%(k,im(f'art/board/{k}.webp')) for k in('m_bounties','m_crew','m_patrol','m_rescue'))+''.join("UIK.wprop%d = '%s';\n"%(i,im(f'art/warden/wprop{i}.webp')) for i in range(8))+"UIK.coin = '")
# ---- THE BOARD
a=s.index("// one real thing for each thing there is to do, hung from a pin"); b=s.index("const JOB_C = {",a)
s=s[:a]+"""// a memo for each thing there is to do, each in a style of its own: a wanted poster, a blueprint, a page of notes with a photograph, a telegram (GEAUX, Dec 29, 10 am: "they just need to be memos, but memos in a specific style per thing"). It goes up once there's something behind it. Missions aren't here: they belong on the map. [picture, middle, top, height, lean] in the close-up's pixels
const BOARD = { bounties: ['m_bounties', 396, 206, 372, -.016], crew: ['m_crew', 702, 208, 222, .014], patrol: ['m_patrol', 850, 430, 232, .03], rescue: ['m_rescue', 634, 456, 172, -.03] };
const boardOn = () => { const j = jobsOn(); return [...(bountiesOn().length ? ['bounties'] : []), ...(j.includes('crew') ? ['crew'] : []), ...(placesWon().length ? ['patrol'] : []), ...(j.includes('rescue') ? ['rescue'] : [])] };
const boardAt = (x, y) => boardOn().reverse().find(k => { const [im, m, t, h] = BOARD[k], i = UI[im], w = h * i.naturalWidth / i.naturalHeight; return x > m - w / 2 - 8 && x < m + w / 2 + 8 && y > t - 8 && y < t + h + 8 });
function drawBoard(far) { for (const k of boardOn()) { const [im, x, t, h, r] = BOARD[k], i = UI[im]; if (!sprOk(i)) continue; const w = h * i.naturalWidth / i.naturalHeight; cx.save(); cx.translate(x, t + h / 2); cx.rotate(r); cx.shadowColor = 'rgba(43,26,16,.5)'; cx.shadowBlur = (far ? 1.5 : 4) * dpr; cx.shadowOffsetX = (far ? .8 : 2.4) * dpr; cx.shadowOffsetY = (far ? 1 : 3) * dpr; cx.drawImage(i, -w / 2, -h / 2, w, h); cx.restore() } }
"""+s[b:]
# in the room the cork is a little squarer than in the close-up, so the memos are fitted to it
R("const [, x, y, w] = ZR.cork; cx.save(); cx.translate(x, y); cx.scale(w / 1200, w / 1200); drawBoard(true); cx.restore()","cx.save(); cx.translate(45.1, 145); cx.scale(.1521, .1521); drawBoard(true); cx.restore()")
R("page('The board', stranded().length ? 'A pilot is down at sea. Tap the life ring.' : boardOn().length > 1 ? 'Tap one to open it.' : 'Tap the map to choose a mission. Win a place and more goes up here.')","page('The board', stranded().length ? 'A pilot is down at sea. Tap the telegram.' : boardOn().length ? 'Tap a memo to open it.' : 'Nothing here yet. Win your first mission and memos start going up.', 0, go)")
R("'Tap the board to choose what to do. Tap the hat rack to see your hats. Tap the desk to make a picture for your profile.'","'Tap the board to read the memos. Tap the hat rack to see your hats. Tap the desk to make a picture for your profile.'")
R("function boardGo(k) { if (k === 'missions') { zoomK = ''; zoomT = 0; zoomDir = 0; ow += 1; RC = {}; mapAfter = true; officeUI() } else if (k === 'crew')","function boardGo(k) { if (k === 'crew')")
# ---- THE WARDEN'S STAR, its propeller turning slowly
R("function patrolEnd() {","""// the Star with its propeller turning (a full turn every 2 seconds); one that isn't yours to win yet hangs still and gray
const starTag = (i, x, y, h, u1, o = {}) => { const w = h * .8776; return `<div class="wst" role="img" aria-label="The Warden's Star of ${esc(STAGES[i].n)}" style="left:${u1(x - w / 2)};top:${u1(y)};width:${u1(w)};height:${u1(h)}${o.css ? ';' + o.css : ''}"><img src="${UI['warden' + i].src}" alt=""><img class="wp${o.still ? ' off' : ''}" src="${UI['wprop' + i].src}" alt=""></div>` };
function patrolEnd() {""")
R("""<img ${at(50, 134, 260, `height:${u1(258)};object-fit:contain${mine ? '' : ';filter:grayscale(1) brightness(.8);opacity:.6'}`)} src="${UI['warden' + si].src}" alt="The Warden's Star of ${esc(STAGES[si].n)}">""","""${starTag(si, 180, 134, 258, u1, mine ? {} : { still: 1, css: 'filter:grayscale(1) brightness(.8);opacity:.6' })}""")
R("""return `<img ${at(26, y, 44, `height:${u1(48)};object-fit:contain${won(i) ? '' : ';filter:grayscale(1) brightness(1.1);opacity:.45'}`)} src="${UI['warden' + i].src}" alt=""><div""","""return `${starTag(i, 49, y, 50, u1, won(i) ? {} : { still: 1, css: 'filter:grayscale(1) brightness(1.1);opacity:.45' })}<div""")
R("""<img ${at(36, y + 6, 50, `height:${u1(47)};object-fit:contain${ok ? '' : ';filter:grayscale(1);opacity:.5'}`)} src="${im.src}" alt=""><div""","""${k === 'patrol' ? starTag(0, 61, y + 6, 47, u1, ok ? {} : { still: 1, css: 'filter:grayscale(1);opacity:.5' }) : `<img ${at(36, y + 6, 50, `height:${u1(47)};object-fit:contain${ok ? '' : ';filter:grayscale(1);opacity:.5'}`)} src="${im.src}" alt="">`}<div""")
R(".sheet4{position:absolute;inset:0;",".wst img{position:absolute;left:0;top:0;width:100%;height:100%}.wst .wp{left:28.55%;top:49.63%;width:42.79%;height:37.55%;animation:wsp 2s linear infinite}.wst .wp.off{animation:none}@keyframes wsp{to{transform:rotate(360deg)}}\n.sheet4{position:absolute;inset:0;")
# ---- CHOOSING A SQUAD LEADER: only the squad bonus and the kit
R("""<p class="sbon l">${STRIKE[p.type]}</p><p class="sbon l">${HOMEB[p.type]} bounties pay 50% more.</p>""","")
# ---- THE BOUNTIES PAGE says it, in the one place it matters
R("const u1 = 0","const u1 = 0",0)
R("""Each one pays once.</div>""","""Each one pays once.${L.some(k => homeK(k) && !paidFor(k, bountyAt(k))) ? ` Your Squad Leader earns more points for ${{ duel: 'a Dogfight', raid: 'a Base Strike', theft: 'a Night Raid' }[L.find(homeK)]}.` : ''}</div>""")
R("""${home && !paid ? `<div class="t" ${at(136, y + m + 65, 190, `font-size:${u1(11.5)};color:#a32a1e`)}>Squad Leader bonus</div>` : ''}""","")
# ---- THE PRACTICE: call the strike in, then Orpington says what your Squad Leader adds to it
R("'fly', 'guns', 'hurt', 'bomb', 'item',","'fly', 'guns', 'hurt', 'bomb', ...(LEADSAY[strikeOf()] ? ['lead'] : []), 'item',")
R("function warmStart() {","""// spoken by Orpington, right after your first strike (GEAUX, Dec 29: "He can tell you... You can practice an airstrike"). Waiting for GEAUX's OK on the words
const LEADSAY = { cock: "Well done! After every strike, our guns fire faster.", bear: "Well done! Our ground crew always fires twice.", rac: "Well done! Every strike patches up your aircraft, too." };
function warmStart() {""")
R("if (k === 'bomb') warmFoes(4);","if (k === 'bomb') { warmFoes(4); if (strikeOf() === 'rac') cur().hp = Math.max(1, cur().max - 2) } if (k === 'lead') { say(LEADSAY[strikeOf()], 4.2); warmFoes(4); F.bombs = Math.max(F.bombs, w.b0) }")
R("k === 'item' ? w.it.gone : k === 'swap'","k === 'lead' ? w.t > 5 : k === 'item' ? w.it.gone : k === 'swap'")
R("(k === 'go' || k === 'pause' || k === 'hurt' ? .01 : .75)","(k === 'go' || k === 'pause' || k === 'hurt' || k === 'lead' ? .01 : .75)")
R("function drawWarm() { const w = F.warm, k = w.steps[w.i], L","function drawWarm() { const w = F.warm, k = w.steps[w.i]; if (k === 'lead') { keyBox(WSKIP.x, WSKIP.y, WSKIP.w, WSKIP.h, 'SKIP'); return } const L")
open(P,'w').write(s)
