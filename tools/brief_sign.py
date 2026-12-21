"""Briefing Room sign (Dec 21): ChatGPT's EASTWAY AIRFIELD glowed like word art, so the band is rebuilt from the clean planks above it
(mirrored rows, lamp light matched top to bottom, feathered edges) and the name is painted on in Stardos Stencil Bold as worn paint
that takes the wall's light, with the plank seams and grain showing through.
Run from the repo root: python3 tools/brief_sign.py <StardosStencil-Bold.ttf>   (in: art/brief/room_v4_src.png, out: art/brief/room_v5.png)"""
import sys, numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy.ndimage import uniform_filter1d, gaussian_filter
im = np.asarray(Image.open('art/brief/room_v4_src.png').convert('RGB')).astype(np.float32)
y0, y1, x0, x1 = 234, 326, 326, 940
above = im[200:y0, x0:x1]; n = above.shape[0]; tile = np.concatenate([above, above[::-1]], 0)
ma = uniform_filter1d(above.mean(0), 31, axis=0); mb = uniform_filter1d(im[y1:y1 + 5, x0:x1].mean(0), 31, axis=0)
patch = np.zeros((y1 - y0, x1 - x0, 3), np.float32)
for i in range(y1 - y0):
    t = i / (y1 - y0 - 1); patch[i] = tile[i % (2 * n)] * ((ma * (1 - t) + mb * t) / np.maximum(ma, 1))
Hh, Ww = patch.shape[:2]; wy = np.minimum(np.arange(Hh), np.arange(Hh)[::-1]); wx = np.minimum(np.arange(Ww), np.arange(Ww)[::-1])
a = np.minimum((wy / 6).clip(0, 1)[:, None], (wx / 18).clip(0, 1)[None, :])[..., None]
wall = im.copy(); wall[y0:y1, x0:x1] = im[y0:y1, x0:x1] * (1 - a) + patch * a
H, W = wall.shape[:2]; txt = 'EASTWAY AIRFIELD'; f = ImageFont.truetype(sys.argv[1], 800)
bb = f.getbbox(txt); tw = bb[2] - bb[0]; th = bb[3] - bb[1]
m = Image.new('L', (tw + 80, th + 80), 0); ImageDraw.Draw(m).text((40 - bb[0], 40 - bb[1]), txt, font=f, fill=255)
s = 566 / tw; m = m.resize((int(m.width * s), int(m.height * s)), Image.LANCZOS)
M = np.zeros((H, W), np.float32); ox = 631 - m.width // 2; oy = 280 - m.height // 2; M[oy:oy + m.height, ox:ox + m.width] = np.asarray(m) / 255
rng = np.random.default_rng(3); blot = gaussian_filter(rng.random((H, W)), 3); blot = (blot - blot.mean()) / blot.std(); speck = rng.random((H, W))
A = (M * np.clip(1.35 + .5 * blot, 0, 1) * np.where(speck < .035, .4, 1.) * .92)[..., None]
lum = wall.mean(2, keepdims=True); detail = lum - gaussian_filter(lum, (4, 4, 0)); light = gaussian_filter(lum, (25, 25, 0)) / 150.
pc = np.array((236, 226, 200), np.float32)[None, None, :] * np.clip(light, .78, 1.12) + detail * .9
Image.fromarray((wall * (1 - A) + pc * A).clip(0, 255).astype(np.uint8)).save('art/brief/room_v5.png')
