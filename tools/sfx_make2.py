"""COCKPIT COMMANDER sound effects from GEAUX's picks (Dec 21). Cuts single gun rounds (played once per volley, so the
rhythm follows the game's fire rate), hits, explosions, warnings and the parachute bail-out. Writes out/sfx_*.mp3 and a
listening reel (out/sfx_reel.mp3) that plays each one the way the game uses it."""
import numpy as np, subprocess, os
SR = 44100; os.chdir('/home/claude/audio/sfx'); os.makedirs('out', exist_ok=True)
def load(f):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', 'src/' + f + '.mp3', '-f', 'f32le', '-ac', '1', '-ar', str(SR), '-'], capture_output=True).stdout
    return np.frombuffer(raw, np.float32).copy()
def cut(x, a, b, fin=.002, fout=.02, curve=1.0):
    y = x[int(a * SR):int(b * SR)].copy(); n1, n2 = int(fin * SR), int(fout * SR)
    if n1: y[:n1] *= np.linspace(0, 1, n1)
    if n2: y[-n2:] *= np.linspace(1, 0, n2) ** curve
    return y
def decay(y, t0, tau):  # exponential fade after t0 seconds
    t = np.arange(len(y)) / SR; return y * np.where(t < t0, 1, np.exp(-(t - t0) / tau))
def lowpass(y, hz):
    k = np.exp(-2 * np.pi * hz / SR); o = np.empty_like(y); s = 0.
    for i, v in enumerate(y): s = (1 - k) * v + k * s; o[i] = s
    return o
def mix(*parts):  # (signal, offset s, gain)
    L = max(int(o * SR) + len(s) for s, o, g in parts); m = np.zeros(L, np.float32)
    for s, o, g in parts: i = int(o * SR); m[i:i + len(s)] += s * g
    return m
def norm(y, peak=.95): return (y * (peak / max(1e-6, np.abs(y).max()))).astype(np.float32)
OUT = {}
def save(y, name, peak=.95, br='64k'):
    y = norm(y, peak); OUT[name] = y
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ac', '1', '-ar', str(SR), '-i', '-', '-b:a', br, f'out/sfx_{name}.mp3'], input=y.tobytes())
    print(f'{name:10s} {len(y) / SR:5.2f} s {os.path.getsize(f"out/sfx_{name}.mp3") // 1024:3d} KB')

# ---- our guns: single rounds, a few of each so repeats don't sound looped ----
f = load('mg_fighter')   # rounds every ~0.09 s, the fighter fires every 0.08 s
for i, a in enumerate([.31, .49, .75]): save(decay(cut(f, a - .006, a + .11, fout=.03), .03, .03), f'gunF{i + 1}', .8)
t = load('mg_turret')    # heavier and slower: rounds every ~0.12 s, the bomber fires every 0.16 s
for i, a in enumerate([.158, .28, .53]): save(decay(cut(t, a - .006, a + .15, fout=.04), .04, .04), f'gunB{i + 1}', .85)
h = load('mg_heli')      # a fast rattle (~0.047 s): two rounds per helicopter volley (0.1 s)
for i, a in enumerate([.13, .27, .365]): save(decay(cut(h, a - .006, a + .12, fout=.03), .06, .03), f'gunH{i + 1}', .8)
c = load('cannon')       # tier III: one big 20 mm thump, cut short because it repeats every 0.1-0.2 s
save(decay(cut(c, .02, .26, fout=.06), .05, .05), 'canS', .9)            # fighter and helicopter cannons
save(decay(cut(c, .02, .42, fout=.1), .08, .09), 'canL', .95)            # bomber cannons (fire every 0.2 s)

# ---- hits ----
hb = load('hit_bullet')  # our rounds striking a Gnome craft: short metallic hits with a ricochet whine
for i, a in enumerate([.05, 1.01, 1.65]): save(decay(cut(hb, a - .004, a + .3, fout=.08), .05, .08), f'hitE{i + 1}', .9)
rb = load('ric_big')     # bullets hitting our plane (loud in the source: GEAUX asked to damp it)
for i, a in enumerate([.17, 1.79, 3.72]): save(lowpass(decay(cut(rb, a - .01, a + .55, fout=.15), .06, .14), 5200), f'hitP{i + 1}', .85)
hg = load('hit_big'); bs = load('boom_small')
save(mix((cut(hg, .06, .5, fout=.1), 0, 1), (decay(cut(bs, .0, .8, fout=.2), .1, .2), .01, .55)), 'hitBig', .95)   # big shells, torpedoes, rams
rs = load('ric_small')   # a ricochet whine: the shield turning a round away
save(decay(cut(rs, .45, 1.0, fout=.2), .1, .2), 'deflect', .8)

# ---- explosions ----
es, el, eh, wb = load('exp_small'), load('exp_large'), load('exp_huge'), load('wood_boom')
woodA, woodB = decay(cut(wb, .09, 1.1, fout=.3), .15, .25), decay(cut(wb, 4.40, 5.4, fout=.3), .15, .25)
boomS = decay(cut(bs, .0, .8, fout=.2), .1, .2)
save(mix((cut(es, .03, .78, fout=.2), 0, 1), (woodA, .0, .45), (boomS, 0, .4)), 'popA', .9)          # a Gnome craft goes down
save(mix((cut(es, .03, .78, fout=.2), 0, 1), (woodB, .0, .45), (boomS, 0, .4)), 'popB', .9)
save(mix((decay(cut(el, .0, 2.6, fout=.6), .8, .6), 0, 1), (boomS, 0, .6), (woodA, .05, .35)), 'boom', .95)   # a big Gnome craft or our plane
save(mix((decay(cut(eh, .0, 4.2, fout=1.0), 1.5, 1.0), 0, 1), (boomS, 0, .7)), 'bomb', .97)                  # the bomb special
save(mix((cut(eh, .0, 7.9, fout=2.0), 0, 1), (decay(cut(el, .5, 4.5, fout=1.2), 1.5, .9), 1.1, .8), (boomS, 0, .8), (boomS, 1.1, .7), (boomS, 2.3, .6)), 'bossDie', .97)
save(mix((boomS, 0, 1), (lowpass(woodA, 1800), 0, .5)), 'thud', .85)                                    # bombs and shells hitting the ground

# ---- warnings ----
save(cut(load('warn_wave'), .12, 1.52, fout=.05), 'lowHp', .7)     # cockpit warning: last hit left
save(cut(load('warn_dread'), .0, 1.45, fout=.1), 'alarm', .75)     # the Dreadnought (and every boss) arrives

# ---- bail-out: a pack popping open, then the canopy rustling out (the whoosh joins when it comes) ----
dr, fb = load('drawer'), load('fabric')
save(mix((cut(dr, .70, .95, fout=.08), 0, 1), (cut(fb, 3.60, 3.86, fin=.01, fout=.1), .07, 1.2)), 'chute', .7)

# ---- listening reel: each sound the way the game plays it, a gap between ----
reel, at = [], 0.
def put(y, g=1.):
    global at; reel.append((y, at, g))
def gap(s):
    global at; at += s
def burst(names, every, secs, g):
    global at
    k = 0; t0 = at
    while at < t0 + secs: put(OUT[names[k % len(names)]], g); k += 1; at += every
    at += .8
burst(['gunF1', 'gunF2', 'gunF3'], .08, 2, .45)
burst(['gunB1', 'gunB2', 'gunB3'], .16, 2, .5)
burst(['gunH1', 'gunH2', 'gunH3'], .10, 2, .45)
burst(['canS'], .10, 2, .5)
burst(['canL'], .20, 2, .55)
for n in ['hitE1', 'hitE2', 'hitE3']: put(OUT[n], .5); gap(.35)
gap(.6)
for n in ['hitP1', 'hitP2', 'hitP3', 'hitBig', 'deflect']: put(OUT[n], .8); gap(1.0)
for n in ['popA', 'popB']: put(OUT[n], .8); gap(1.0)
put(OUT['chute'], .7); gap(1.2)
put(OUT['boom'], .9); gap(2.8)
put(OUT['thud'], .8); gap(1.0)
put(OUT['bomb'], 1); gap(4.4)
put(OUT['lowHp'], .7); gap(1.8)
put(OUT['alarm'], .75); gap(1.8)
put(OUT['bossDie'], 1); gap(8.2)
m = mix(*reel); m = m * (.95 / max(1., np.abs(m).max()))
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ac', '1', '-ar', str(SR), '-i', '-', '-b:a', '96k', 'out/sfx_reel.mp3'], input=m.astype(np.float32).tobytes())
print('reel', round(len(m) / SR, 1), 's')
