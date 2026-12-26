# sound that survives the iPhone's ringer switch and interruptions, a sound on/off key, and the opening movie in its place (Dec 26)
P='/home/claude/cockpit-commander/master.html'; s=open(P).read()
def r(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a[:120]); s=s.replace(a,b)
i=s.index("function audio() { if (!ac)"); j=s.index("\n",i)
s=s[:i]+"""// iPhones: say we're playing sound on purpose (otherwise the ringer switch silences the game), and start again after ANY interruption (a call, a screen recording: the
// state is then 'interrupted', not 'suspended'). Older iPhones don't know audioSession, so a silent clip played on the first tap does the same job.
let hush = null;
function audio() {
  try { if (navigator.audioSession && navigator.audioSession.type !== 'playback') navigator.audioSession.type = 'playback' } catch (e) {}
  if (!ac) { try { ac = new (window.AudioContext || window.webkitAudioContext)() } catch (e) {}
    if (!navigator.audioSession && /iP(hone|ad|od)/.test(navigator.userAgent)) try { const n = 4410, u = new Uint8Array(44 + n), v = new DataView(u.buffer), w = (o, t) => { for (let i = 0; i < t.length; i++) u[o + i] = t.charCodeAt(i) }; w(0, 'RIFF'); v.setUint32(4, 36 + n, true); w(8, 'WAVEfmt '); v.setUint32(16, 16, true); v.setUint16(20, 1, true); v.setUint16(22, 1, true); v.setUint32(24, 44100, true); v.setUint32(28, 44100, true); v.setUint16(32, 1, true); v.setUint16(34, 8, true); w(36, 'data'); v.setUint32(40, n, true); u.fill(128, 44); hush = new Audio(URL.createObjectURL(new Blob([u], { type: 'audio/wav' }))); hush.loop = true } catch (e) {} }
  if (ac && ac.state !== 'running') ac.resume().catch(() => {}); if (hush && hush.paused) hush.play().catch(() => {}) }
for (const k of ['pointerup', 'touchend', 'click', 'keydown']) addEventListener(k, () => { if (ac && ac.state !== 'running') audio() }, true);
document.addEventListener('visibilitychange', () => { if (document.hidden) { if (hush) hush.pause() } else if (ac) audio() });
if (window.parent === window) try { muted = localStorage.getItem('sl-mute') === '1' } catch (e) {}
function muteTog() { muted = !muted; try { localStorage.setItem('sl-mute', muted ? '1' : '0') } catch (e) {} const v = document.querySelector('#film video'); if (v) v.muted = muted; document.querySelectorAll('[data-act=mute]').forEach(b => b.textContent = muted ? 'Sound is off' : 'Sound is on') }
const muteKey = c => inMachine ? '' : `<button class="b3 ${c || ''}" data-act="mute">${muted ? 'Sound is off' : 'Sound is on'}</button>`;"""+s[j:]
r("  engTick();\n  for (const k in MUS)","  engTick(); if (view === 'film') { musOut.gain.value = 0; introDone = true; for (const k in MUS) musLoad(k); sfxLoadAll(); return }\n  for (const k in MUS)")
# the opening movie: Tap to start -> movie -> Briefing Room, the first time only; the title screen can always play it again
r("""<button class="btn big" data-act="titleGo">TAP TO START</button></div>`""","""<button class="btn big" data-act="titleGo">TAP TO START</button><div class="tt2"><button class="b3" data-act="film">Watch the opening</button>${muteKey()}</div></div>`""")
r("function showHangarOrStart() {","""const FILM = 'opening.mp4';
function filmShow(then) { hideUI(); view = 'film'; state = 'ui'; const go = () => { if (!go.d) { go.d = 1; const v = document.querySelector('#film video'); if (v) v.pause(); then() } };
  ui.innerHTML = `<div id="film"><video src="${FILM}" playsinline ${muted ? 'muted' : ''}></video><button class="b3" data-act="filmSkip">Skip</button></div>`; ui.classList.add('on'); filmShow.go = go;
  const v = ui.querySelector('video'); v.muted = muted; v.onended = go; v.onerror = go; const q = v.play(); if (q) q.catch(() => { v.muted = true; v.play().catch(go) }) }
function showHangarOrStart() {""")
r("  if (a === 'titleGo') { ui.classList.remove('clear'); showHangarOrStart() }","""  if (a === 'titleGo') { ui.classList.remove('clear'); let seen = false; try { seen = localStorage.getItem('sl-film') === '1' } catch (er) {}
    if (seen || (S && S.leader)) showHangarOrStart(); else { try { localStorage.setItem('sl-film', '1') } catch (er) {} filmShow(showHangarOrStart) } }
  else if (a === 'film') filmShow(() => { ui.classList.remove('on'); showTitle() });
  else if (a === 'filmSkip') filmShow.go();
  else if (a === 'mute') muteTog();""")
r("""data-act="quit">Leave the mission</button>""","""data-act="quit">Leave the mission</button>${muteKey()}""")
r("style=\"margin-top:calc(170*var(--u))\"><div class=\"cl\"></div><div class=\"or2\">Paused","style=\"margin-top:calc(130*var(--u))\"><div class=\"cl\"></div><div class=\"or2\">Paused")
r("#ui{--u:calc(1px*var(--s,1))}\n","""#ui{--u:calc(1px*var(--s,1))}
#film{position:absolute;inset:0;background:#000}#film video{width:100%;height:100%;object-fit:contain;display:block}#film .b3{position:absolute;right:calc(10*var(--u));top:calc(10*var(--u));width:calc(76*var(--u));height:calc(36*var(--u))}
.titleTap{flex-direction:column;align-items:center;gap:calc(8*var(--u));bottom:calc(16*var(--u))!important}.tt2{display:flex;gap:calc(8*var(--u));pointer-events:auto}.tt2 .b3{width:calc(150*var(--u));height:calc(36*var(--u));font-size:calc(9.5*var(--u))}.tt2 .b3+.b3{width:calc(112*var(--u))}
""")
# a mission must not count as a visit to the film
open(P,'w').write(s)
d=open('/home/claude/cockpit-commander/tools/deploy_split.py').read()
if 'opening.mp4' not in d:
    d=d.replace("print('art files',","if \"'opening.mp4'\" in src: shutil.copy(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','art','film','opening.mp4'), os.path.join(out,'opening.mp4'))\nprint('art files',",1); open('/home/claude/cockpit-commander/tools/deploy_split.py','w').write(d)
import re,subprocess
js='\n'.join(re.findall(r'<script[^>]*>(.*?)</script>',s,re.S)); open('/tmp/p.js','w').write(js); print(subprocess.run(['node','--check','/tmp/p.js'],capture_output=True,text=True).stderr[-700:] or 'parses')
