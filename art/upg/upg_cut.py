import sys, json, io, base64
sys.path.insert(0, '/home/claude/art')
import numpy as np, cv2
from PIL import Image
from keyer import unmix
D = '/home/claude/art/upg/'
def uri(im, q=86):
    b = io.BytesIO(); im.save(b, 'WEBP', quality=q, method=6); return 'data:image/webp;base64,' + base64.b64encode(b.getvalue()).decode()
def key(path):
    a = unmix(path); al = (a[..., 3] > 40).astype(np.uint8)
    k, lab, st, _ = cv2.connectedComponentsWithStats(al, 8); keep = np.zeros_like(al)
    for i in range(1, k):
        if st[i, 4] > 60: keep[lab == i] = 1
    a[..., 3] *= keep; return a.clip(0, 255).astype(np.uint8)
def bbox(a, thr=20):
    ys, xs = np.where(a[..., 3] > thr); return xs.min(), ys.min(), xs.max() + 1, ys.max() + 1
OUT = {}
# ---------- armor flight sprites: align to the existing fighter frames (230x212) by the yellow nose ring and the wingspan
def yellow(a):
    hsv = cv2.cvtColor(a[..., :3], cv2.COLOR_RGB2HSV); m = (hsv[..., 0] > 18) & (hsv[..., 0] < 32) & (hsv[..., 1] > 150) & (hsv[..., 2] > 170) & (a[..., 3] > 200)
    h = a.shape[0]; m[int(h * .45):] = False   # nose ring only (top part), not the N roundels
    ys, xs = np.where(m); return xs.mean(), ys.mean(), m.sum()
orig = np.asarray(Image.open('/home/claude/art/fighter-clean.webp').convert('RGBA'))
ox0, oy0, ox1, oy1 = bbox(orig); oyx, oyy, _ = yellow(orig); ospan = ox1 - ox0
print('orig', orig.shape, (ox0, oy0, ox1, oy1), round(oyx, 1), round(oyy, 1))
for t in (2, 3):
    a = key(D + f'armor{t}_sheet.png'); W = a.shape[1]; col = (a[..., 3] > 40).any(0)
    # split into 4 cells at the widest gaps
    runs = []; inside = False
    for x, c in enumerate(col):
        if c and not inside: s = x; inside = True
        if not c and inside: runs.append([s, x]); inside = False
    if inside: runs.append([s, W])
    # merge small runs (debris) into neighbours until 4 groups
    while len(runs) > 4:
        gaps = [runs[i + 1][0] - runs[i][1] for i in range(len(runs) - 1)]; i = int(np.argmin(gaps)); runs[i] = [runs[i][0], runs[i + 1][1]]; del runs[i + 1]
    cells = [a[:, r[0]:r[1]] for r in runs]
    x0, y0, x1, y1 = bbox(cells[0]); sc = ospan / (x1 - x0)
    for f, c in zip(['clean', 'light', 'heavy', 'critical'], cells):
        cy_ = yellow(c); h, w = c.shape[:2]
        im = Image.fromarray(c, 'RGBA').resize((round(w * sc), round(h * sc)), Image.LANCZOS)
        canvas = Image.new('RGBA', (orig.shape[1], orig.shape[0]), (0, 0, 0, 0))
        canvas.alpha_composite(im, (round(oyx - cy_[0] * sc), round(oyy - cy_[1] * sc))) if True else None
        canvas.save(D + f'fighter{t}-{f}.png'); OUT.setdefault(f'fighter{t}', {})[f] = uri(canvas)
    print('armor', t, [r for r in runs], round(sc, 3))
# ---------- parked bodies (same crop box as tier 1)
for t, n in [(1, 'fighter_raw'), (2, 'fighter_body2_raw'), (3, 'fighter_body3_raw')]:
    a = key('/home/claude/art/parked/' + n + '.png')[73:991, 27:1519]
    hsv = cv2.cvtColor(a[..., :3], cv2.COLOR_RGB2HSV).astype(np.float32); hsv[..., 1] *= .86; hsv[..., 2] = hsv[..., 2] * .96 + 4
    a[..., :3] = cv2.cvtColor(hsv.clip(0, 255).astype(np.uint8), cv2.COLOR_HSV2RGB)
    im = Image.fromarray(a, 'RGBA'); OUT.setdefault('ui', {})[f'parkF{t}'] = uri(im.resize((760, round(im.height * 760 / im.width)), Image.LANCZOS))
# ---------- close-ups (already keyed and colour-matched), full frame kept so they line up with each other
for g, gg in [('engine', 'E'), ('weapons', 'G')]:
    for t in '123':
        im = Image.open(f'/home/claude/art/parked/fighter_{g}{t}.png'); OUT['ui'][f'c{gg}{t}'] = uri(im.resize((960, 640), Image.LANCZOS), 84)
# ---------- exhaust: 3 rows x 4 frames, each row cropped to one shared box so frames line up
a = key(D + 'exhaust_sheet.png'); cw, ch = 384, 341
for r, nm in enumerate(['exA', 'exB', 'exC']):
    cells = [a[r * ch:(r + 1) * ch, c * cw:(c + 1) * cw] for c in range(4)]
    bb = [bbox(c) for c in cells]; x0 = min(b[0] for b in bb); y0 = min(b[1] for b in bb); x1 = max(b[2] for b in bb); y1 = max(b[3] for b in bb)
    # keep the column centred on the emission point (the top-centre of frame 1)
    cx_ = (bb[0][0] + bb[0][2]) / 2; half = max(cx_ - x0, x1 - cx_); x0 = int(cx_ - half); x1 = int(cx_ + half)
    for i, c in enumerate(cells):
        im = Image.fromarray(c[y0:y1, max(0, x0):x1], 'RGBA'); im = im.resize((round(im.width * .5), round(im.height * .5)), Image.LANCZOS); OUT.setdefault('fx', {})[f'{nm}{i + 1}'] = uri(im)
    print(nm, (x0, y0, x1, y1))
# ---------- cannon sheet
a = key(D + 'cannon_sheet.png')
def group(cells, nm, centre=None):
    bb = [bbox(c) for c in cells]; x0 = min(b[0] for b in bb); y0 = min(b[1] for b in bb); x1 = max(b[2] for b in bb); y1 = max(b[3] for b in bb)
    for i, c in enumerate(cells):
        im = Image.fromarray(c[y0:y1, x0:x1], 'RGBA'); im = im.resize((round(im.width * .5), round(im.height * .5)), Image.LANCZOS); OUT['fx'][f'{nm}{i + 1}'] = uri(im)
    return (x0, y0, x1, y1)
cell = lambda r, c: a[r * ch:(r + 1) * ch, c * cw:(c + 1) * cw]
print('shell', group([cell(0, 0), cell(0, 1)], 'shell'))
print('shellHit', group([cell(0, 2), cell(0, 3)], 'shHit'))
print('bigMuz', group([cell(1, c) for c in range(4)], 'bigMuz'))
for c in range(4):
    x0, y0, x1, y1 = bbox(cell(2, c)); im = Image.fromarray(cell(2, c)[y0:y1, x0:x1], 'RGBA'); s = 60 / max(im.size); OUT['fx'][f'bigCas{c + 1}'] = uri(im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS))
# ---------- gauges and stamps: group nearby pieces
a = key(D + 'gauges_sheet.png'); m = (a[..., 3] > 30).astype(np.uint8); md = cv2.dilate(m, np.ones((25, 25), np.uint8))
k, lab, st, cen = cv2.connectedComponentsWithStats(md, 8)
parts = sorted([(st[i, 1], st[i, 0], i) for i in range(1, k) if st[i, 4] > 2000])
pieces = []
for y, x, i in parts:
    x0, y0, w, h = st[i, :4]; sub = a[y0:y0 + h, x0:x0 + w].copy(); sub[..., 3] = sub[..., 3] * (lab[y0:y0 + h, x0:x0 + w] == i); pieces.append(((y0, x0), sub))
print('gauge pieces', [(p[0], p[1].shape[:2]) for p in pieces])
rows = {}
for (y0, x0), sub in pieces: rows.setdefault('top' if y0 < 300 else 'mid' if y0 < 720 else 'bot', []).append((x0, sub))
names = {'top': ['gArmor', 'gEngine', 'gGuns'], 'mid': ['gNeedle', 'gArmorS', 'gEngineS', 'gGunsS'], 'bot': ['stInstalled', 'stLocked']}
for r in rows:
    for (x0, sub), nm in zip(sorted(rows[r], key=lambda q: q[0]), names[r]):
        x0_, y0_, x1_, y1_ = bbox(sub); im = Image.fromarray(sub[y0_:y1_, x0_:x1_], 'RGBA')
        s = {'gNeedle': .5, 'stInstalled': .6, 'stLocked': .6}.get(nm, .55 if nm in ('gArmor', 'gEngine', 'gGuns') else .8)
        im.save(D + nm + '.png'); OUT['ui'][nm] = uri(im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)); print(nm, im.size)
json.dump(OUT, open(D + 'assets.json', 'w')); print('bytes', sum(len(v) for g in OUT.values() for v in g.values()))
