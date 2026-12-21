"""COCKPIT COMMANDER sound pass 2 (GEAUX's picks, Dec 21): dying engines, bullets flying by, distant enemy fire, the radio
(push-to-talk, static bed, chatter), splashes, crashes, casings, the parachute whoosh, hat rustle, repair ratchet, mission
won / failed stings and a shortened air-raid siren. Writes out/sfx_*.mp3, out/mus_win.mp3, out/mus_fail.mp3, out/siren_short.mp3
and a listening reel out/sfx_reel2.mp3."""
import numpy as np, subprocess, os
SR = 44100; os.chdir('/home/claude/audio/sfx'); os.makedirs('out', exist_ok=True)
def load(f, af=None):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', 'src/' + f + '.mp3'] + (['-af', af] if af else []) + ['-f', 'f32le', '-ac', '1', '-ar', str(SR), '-'], capture_output=True).stdout
    return np.frombuffer(raw, np.float32).copy()
def cut(x, a, b, fin=.003, fout=.03):
    y = x[int(a * SR):int(b * SR)].copy(); n1, n2 = int(fin * SR), int(fout * SR)
    if n1: y[:n1] *= np.linspace(0, 1, n1)
    if n2: y[-n2:] *= np.linspace(1, 0, n2)
    return y
def decay(y, t0, tau): t = np.arange(len(y)) / SR; return y * np.where(t < t0, 1, np.exp(-(t - t0) / tau))
def lp(y, hz):
    k = np.exp(-2 * np.pi * hz / SR); o = np.empty_like(y); s = 0.
    for i, v in enumerate(y): s = (1 - k) * v + k * s; o[i] = s
    return o
def hp(y, hz): return y - lp(y, hz)
def mix(*parts):
    L = max(int(o * SR) + len(s) for s, o, g in parts); m = np.zeros(L, np.float32)
    for s, o, g in parts: i = int(o * SR); m[i:i + len(s)] += s * g
    return m
def warp(y, r0, r1):   # play y with the speed sliding from r0 to r1 (pitch falls as the engine dies)
    n = len(y); rate = np.linspace(r0, r1, n); pos = np.cumsum(rate); pos = pos[pos < n - 1]
    return np.interp(pos, np.arange(n), y).astype(np.float32)
def loopify(y, xf=.4):
    n = int(xf * SR); z = y.copy(); w = np.linspace(0, 1, n); z[-n:] = z[-n:] * (1 - w) + z[:n] * w; return z[n:]
def norm(y, peak=.95): return (y * (peak / max(1e-6, np.abs(y).max()))).astype(np.float32)
OUT = {}
def save(y, name, peak=.95, br='64k', pre='sfx_'):
    y = norm(y, peak); OUT[name] = y
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ac', '1', '-ar', str(SR), '-i', '-', '-b:a', br, f'out/{pre}{name}.mp3'], input=y.tobytes())
    print(f'{pre}{name:10s} {len(y) / SR:5.2f} s {os.path.getsize(f"out/{pre}{name}.mp3") // 1024:3d} KB')
rng = np.random.default_rng(7)

# ---- dying engines (from the bubbling engine, the old idler and the falling junk) ----
idle, bub, junk = load('eng_idle'), load('eng_bubble'), load('falling_stuff')
def sputter(y, holes):   # knock gaps out of the engine (misfires)
    z = y.copy()
    for a, b in holes:
        i, j = int(a * SR), int(b * SR); n = j - i; w = np.ones(n); r = min(n // 2, int(.015 * SR)); w[:r] = np.linspace(1, .05, r); w[-r:] = np.linspace(.05, 1, r); w[r:-r] = .05; z[i:j] *= w
    return z
eng = warp(cut(idle, 2.0, 4.6, fout=.4), 1.05, .5)                                     # 2.6 s of engine winding down
eng = sputter(eng, [(.45, .58), (.8, .88), (1.05, 1.25), (1.4, 1.5), (1.62, 1.9)])
save(mix((decay(eng, 1.3, .5), 0, 1), (cut(junk, .25, 2.2, fout=.5), 1.1, .55)), 'engDie', .9)   # the flying pilot is shot down
for i, a in enumerate([1.2, 2.4, 3.6]):                                               # misfires while on the last hit
    c = sputter(cut(bub, a, a + .7, fin=.02, fout=.15), [(.18, .27), (.4, .5)]); save(warp(c, 1.0, .8), f'cough{i + 1}', .8)

# ---- bullets flying by, distant enemy fire ----
fb = load('flyby_bullets')
for i, (a, b) in enumerate([(.075, .295), (.39, .65), (1.12, 1.36), (1.475, 1.72)]): save(cut(fb, a - .01, b + .03, fout=.05), f'whiz{i + 1}', .85)
smg = load('enemy_smg')
for i, a in enumerate([.545, 6.565, 11.655, 18.09]): save(lp(decay(cut(smg, a - .005, a + .75, fout=.2), .3, .2), 4500), f'eFire{i + 1}', .85)

# ---- radio ----
gl, bp, st, ch = load('radio_glitch'), load('radio_beep'), load('radio_static'), load('radio_chatter')
beep = cut(bp, .105, .26, fin=.005, fout=.03)
save(mix((cut(gl, 3.0, 3.18, fout=.04), 0, 1), (beep, .17, .3)), 'radioOn', .7)     # key up: a burst of glitch, then the beep
save(mix((cut(gl, 9.0, 9.08, fout=.03), 0, 1), (beep, .07, .25)), 'radioOff', .7)    # key down
save(loopify(cut(st, .2, 6.1, fin=.05, fout=.05), .4), 'static', .6)                  # a faint bed under the Commander's lines
save(cut(ch, 28.0, 31.2, fin=.3, fout=.6), 'chatter', .8)                              # squadron chatter as you take off

# ---- splashes, crashes ----
ss, sb, cc, cm = load('splash_s'), load('splash_b'), load('crash_car'), load('crash_metal')
save(cut(ss, .05, .89, fout=.2), 'splashS', .85)
save(decay(cut(sb, .1, 2.6, fout=.5), 1.0, .6), 'splashB', .9)
save(decay(cut(cm, .15, 1.3, fout=.3), .5, .35), 'crashS', .85)
save(mix((decay(cut(cc, .03, 1.6, fout=.3), .7, .4), 0, 1), (decay(cut(cm, .15, 2.3, fout=.5), 1.0, .5), .02, .8)), 'crashB', .9)

# ---- casings, parachute, hat, repair ----
cs = load('casings')
for i, (a, b) in enumerate([(19.0, 19.8), (21.0, 21.9), (26.0, 26.95)]):
    k = a + np.argmax(np.abs(cs[int(a * SR):int(b * SR)])) / SR; save(hp(cut(cs, k - .008, k + .5, fout=.12), 300), f'cas{i + 1}', .8)
wh, dr, fab = load('whoosh'), load('drawer'), load('fabric')
plush = lp(lp(cut(wh, 124.38, 125.12, fin=.03, fout=.15), 2400), 2400)
save(mix((cut(dr, .70, .95, fout=.08), 0, 1), (plush, .04, .9), (cut(fab, 3.60, 3.86, fin=.01, fout=.1), .2, 1.1)), 'chute', .7)
save(cut(fab, 2.02, 2.34, fin=.01, fout=.1), 'hat', .7)
rt = load('ratchet'); save(lp(cut(rt, 21.6, 22.2, fout=.08), 5000), 'ratchet', .75)


# ---- batch 3: pickups, Workshop, Hangar UI ----
shd, eqp, col, stp, tgl, pap, shk = load('shield'), load('equip'), load('collected'), load('stamp'), load('toggle'), load('paper'), load('shock')
save(cut(shd, .035, .85, fout=.2), 'shieldUp', .8)         # Shield pickup
save(cut(eqp, .09, .62, fout=.1), 'equip', .8)             # P power-up: the guns take on more
save(cut(col, 0, .33, fout=.08), 'collect', .6)            # Bomb +1 and Formation pickups
save(cut(stp, .52, 1.15, fout=.15), 'stamp', .9)           # Workshop: INSTALLED stamp
save(cut(tgl, .005, .2, fout=.05), 'click', .7)            # Hangar buttons, pilots, office walls
h5 = int(SR * .005); pe = np.sqrt(np.convolve(pap[int(12.2 * SR):int(13.6 * SR)] ** 2, np.ones(h5) / h5, 'same'))
on = 12.2 + np.argmax(pe > pe.max() * .25) / SR; save(cut(pap, on - .02, on + .5, fin=.01, fout=.15), 'paper', .7)   # office close-ups
save(cut(shk, .04, 1.5, fout=.3), 'shock', .7)             # not used yet

# ---- stings (music volume) and the shortened siren ----
save(cut(load('fan_win'), 0, 6.7, fin=.005, fout=.6), 'win', .95, '96k', 'mus_')
save(cut(load('fan_fail'), 0, 4.6, fin=.005, fout=.5), 'fail', .95, '96k', 'mus_')
save(cut(load('siren', 'atempo=2.0,atempo=1.35'), 0, 5.4, fin=.05, fout=.8), 'siren_short', .9, '64k', '')

# ---- listening reel ----
reel, at = [], 0.
def put(n, g=1., gap=0.):
    global at; reel.append((OUT[n], at, g)); at += len(OUT[n]) / SR + gap
for n in ['engDie', 'cough1', 'cough2', 'cough3']: put(n, .9, .6)
for n in ['whiz1', 'whiz2', 'whiz3', 'whiz4']: put(n, .7, .25)
at += .5
for n in ['eFire1', 'eFire2', 'eFire3', 'eFire4']: put(n, .6, .3)
at += .5
put('radioOn', .7, 0); s0 = at; put('static', .25, 0); put('radioOff', .7, .8)
put('chatter', .6, .6)
for n in ['splashS', 'splashB', 'crashS', 'crashB']: put(n, .85, .5)
for n in ['cas1', 'cas2', 'cas3']: put(n, .5, .2)
for n in ['chute', 'hat', 'ratchet']: put(n, .7, .6)
for n in ['shieldUp', 'equip', 'collect', 'stamp', 'click', 'paper', 'shock']: put(n, .7, .5)
put('win', .8, .8); put('fail', .8, .8); put('siren_short', .6, .3)
m = mix(*reel); m = m * (.95 / max(1., np.abs(m).max()))
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ac', '1', '-ar', str(SR), '-i', '-', '-b:a', '96k', 'out/sfx_reel2.mp3'], input=m.astype(np.float32).tobytes())
print('reel', round(len(m) / SR, 1), 's')
