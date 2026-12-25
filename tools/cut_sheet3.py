# Cuts the Dec 25 sheets (magenta key): cockpit parts, military paperwork, shield. Every piece found as its own connected shape, edges un-mixed from the magenta.
import cv2, numpy as np, json, os, sys
from scipy import ndimage as nd
def key(path):
    im = cv2.imread(path).astype(np.float32); b, g, r = im[..., 0], im[..., 1], im[..., 2]
    m = np.minimum(r, b) - g                       # how magenta a pixel is
    a = np.clip(1 - (m - 30) / 170., 0, 1); a[(np.minimum(r, b) < 90)] = 1
    return im, a
def unmix(im, a):                                  # take the magenta back out of the soft edge pixels
    out = im.copy(); k = (a > .02) & (a < .999); A = a[..., None]; M = np.array([255, 0, 255], np.float32)
    out[k] = np.clip((im - M * (1 - A)) / np.maximum(A, .02), 0, 255)[k]
    # leftover pink cast on edge pixels: pull toward the nearest solid pixel's colour
    sol = a >= .999; sol = nd.binary_erosion(sol, iterations=1); idx = nd.distance_transform_edt(~sol, return_distances=False, return_indices=True)
    e = (a > .02) & ~sol; near = im[idx[0], idx[1]]; d = nd.distance_transform_edt(~sol); e &= d < 5; out[e] = near[e]
    return out
def pieces(path, minpx=250, join=0):
    im, a = key(path); solid = a > .5; j = nd.binary_dilation(solid, iterations=join) if join else solid
    lab, n = nd.label(j, np.ones((3, 3))); rgb = unmix(im, a); res = []
    for i, sl in enumerate(nd.find_objects(lab), 1):
        if ((lab[sl] == i) & solid[sl]).sum() < minpx: continue
        y0, y1, x0, x1 = max(0, sl[0].start - 2), sl[0].stop + 2, max(0, sl[1].start - 2), sl[1].stop + 2
        near = nd.binary_dilation(lab == i, iterations=2)[y0:y1, x0:x1]
        al = a[y0:y1, x0:x1] * near; res.append(((x0, y0, x1, y1), np.dstack([rgb[y0:y1, x0:x1], al * 255]).astype(np.uint8)))
    return res
if __name__ == '__main__':
    for n, j, mn in (('art/uikit3/cockpit_sheet.png', 0, 250), ('art/uikit3/docs_sheet.png', 1, 250), ('art/fx3/shield_sheet.png', 0, 60)):
        ps = pieces(n, mn, j); print(n, len(ps)); [print('  ', i, b, b[2] - b[0], b[3] - b[1]) for i, (b, _) in enumerate(ps)]
