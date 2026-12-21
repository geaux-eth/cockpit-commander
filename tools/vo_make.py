"""Pilot voices (GEAUX's picks, Dec 21): picked = first tap on a pilot, confirm = making him Squad Leader / deploying.
Bear: yawn / "huh?"; Cock: "hey" / "okay" (cut from "that's okay"); Raccoon: "yeaaahh" / "yeah boi". Evened out by loudness."""
import numpy as np, subprocess, os
SR = 44100; os.chdir('/home/claude/audio/vo')
def load(f):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', 'src/' + f + '.mp3', '-f', 'f32le', '-ac', '1', '-ar', str(SR), '-'], capture_output=True).stdout
    return np.frombuffer(raw, np.float32).copy()
def cut(x, a, b, fin=.008, fout=.05):
    y = x[int(a * SR):int(b * SR)].copy(); n1, n2 = int(fin * SR), int(fout * SR); y[:n1] *= np.linspace(0, 1, n1); y[-n2:] *= np.linspace(1, 0, n2); return y
CUTS = {'bear_pick': ('bear_yawn', .2, 1.5), 'bear_ok': ('bear_huh', .25, .68), 'cock_pick': ('cock_hey', .07, .5),
        'cock_ok': ('cock_ok', .437, .82), 'rac_pick': ('rac_yeah', .02, 1.05), 'rac_ok': ('rac_boi', .01, .88)}
for name, (src, a, b) in CUTS.items():
    y = cut(load(src), a, b)
    act = y[np.abs(y) > np.abs(y).max() * .05]; rms = np.sqrt((act ** 2).mean())
    y = y * (.16 / rms); y = y * min(1, .95 / np.abs(y).max())            # same loudness, no clipping
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ac', '1', '-ar', str(SR), '-i', '-', '-b:a', '64k', f'out/vo_{name}.mp3'], input=y.astype(np.float32).tobytes())
    print(f'{name:10s} {len(y) / SR:4.2f} s  peak {np.abs(y).max():.2f}')
# a short reel: pick then confirm, for each
parts = []
for k in ['bear', 'cock', 'rac']:
    for t in ['pick', 'ok']:
        raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', f'out/vo_{k}_{t}.mp3', '-f', 'f32le', '-ac', '1', '-ar', str(SR), '-'], capture_output=True).stdout
        parts += [np.frombuffer(raw, np.float32), np.zeros(int(SR * (.5 if t == 'pick' else 1.1)), np.float32)]
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ac', '1', '-ar', str(SR), '-i', '-', '-b:a', '96k', 'out/vo_reel.mp3'], input=np.concatenate(parts).tobytes())
