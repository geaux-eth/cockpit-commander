import g_lib as G; from g_lib import rep,cut
# keys: no leftover picture borders, gold really is gold on the small ones too
rep(".b3,.btn,.btn.alt,.btn.red,.b3.sml,.btn.sm,.b3.two,.w5 .b3.dn{border:calc(2.4*var(--u)) solid #2b1a10;border-image:none;",".b3,.btn,.btn.alt,.btn.red,.b3.sml,.btn.sm,.b3.two,.w5 .b3.dn{border:calc(2.4*var(--u)) solid #2b1a10!important;border-image:none!important;")
rep(".btn,.b3.red,.btn.red,.b3.go{background:#f2b83c;",".btn,.btn.sm:not(.alt),.b3.red,.btn.red,.b3.go{background:#f2b83c;")
rep(".btn.alt{background:#f7e7c1;box-shadow:inset 0 calc(-3.6*var(--u)) 0 #dfc792}\n",".btn.alt,.btn.sm.alt{background:#f7e7c1;box-shadow:inset 0 calc(-3.6*var(--u)) 0 #dfc792}\n")
rep("color:#7d6a4c;border-color:#7d6a4c;opacity:1;","color:#7d6a4c;border-color:#7d6a4c!important;opacity:1;")
rep(".b3:disabled,.btn:disabled{",".b3:disabled,.b3.go:disabled,.b3.red:disabled,.btn:disabled{")
rep("translateY(calc(-50% + 40*var(--u)))","translateY(-50%)")
rep("<b>COMMANDER ORPINGTON</b>","<b>Commander Orpington</b>")
rep(".stage .nav.nm{top:calc(300px * var(--s,1));",".stage .nav.nm{top:calc(228px * var(--s,1));")
# the Briefing Room fills the screen down to his box
rep("B.hs = B.step === 'type' ? 285 : B.step === 'intro' ? 420 : B.step === 'who' ? 345 : 372;","B.hs = B.step === 'type' ? 350 : B.step === 'intro' ? 478 : B.step === 'who' ? 482 : B.step === 'confirm' ? 436 : 396;")
rep("return { x: 627, y: 640, z: 1 }","return { x: 640, y: 640, z: Math.max(1, (B.hs || 360) / 360) }")
# come home to the Squad Leader's bay
rep("if (sel < 0) { sel = 0; hv = 0 }","sel = Math.max(0, roster().findIndex(q => q.id === S?.leader)); hv = sel; opsGo = ''; officeT = 0; officeDir = 0; zoomK = ''; zoomT = 0; zoomDir = 0")
# ---------- the close-ups fill the picture area. The map is big enough to read: drag it, or tap a place and it slides there
cut("    const cl = closeArt(zoomK);\n","    cx.restore();\n    return;\n  }","""    cx.restore(); const cl = closeArt(zoomK), a = clamp((zoomT - .55) / .45, 0, 1);
    if (cl && a > 0) { const C = CLOSE_V[zoomK], cw = cl.naturalWidth, ch = cl.naturalHeight, s1 = C.s * (.8 + .2 * easeIO(a)), X = zoomK === 'map' ? mapX : C.x, yb = 459; cx.save(); cx.globalAlpha = a; cx.fillStyle = '#231812'; cx.fillRect(0, 0, W, H);
      const top = C.fit ? yb - ch * s1 : 229 - ch * s1 / 2; if (C.fit && top > 0) cx.drawImage(cl, 0, 0, cw, 6, W / 2 - X * s1, 0, cw * s1, top + 1);   // the plank wall simply carries on upward
      cx.translate(W / 2 - X * s1, top); cx.scale(s1, s1);
      if (zoomK === 'frame') { cx.translate(cw / 2, ch / 2); cx.rotate(frameTurn(zFrame)); cx.scale(1.06, 1.06); cx.translate(-cw / 2, -ch / 2) }
      cx.drawImage(cl, 0, 0, cw, ch); if (zoomK === 'map') drawMapMarks(); if (zoomK === 'cork') drawBoard();
      if (zoomK === 'pegs') { cx.scale(cw / rw, cw / rw); cx.translate(-rx, -ry); drawWallArt(0, 'close') }
      if (zoomK === 'frame') { const rp = S.pilots.filter(p => p.away)[zFrame]; if (rp) { cx.translate(cw / 2, ch / 2); cx.rotate(-frameTurn(zFrame)); cx.translate(-cw / 2, -ch / 2); cx.scale(cw / rw, cw / rw); cx.translate(-rx, -ry); photoAt(rp, FRAME_PHOTO[zFrame]); plateAt(rp, FRAME_PHOTO[zFrame], .68, .12) } }
      cx.restore() }
    return;
  }""")
i=G.s.index("    return;\n  }    cx.restore();\n    return;\n  }") if "    return;\n  }    cx.restore();\n    return;\n  }" in G.s else -1
if i>=0: G.s=G.s.replace("    return;\n  }    cx.restore();\n    return;\n  }","    return;\n  }",1)
rep("const CLOSE_C = {};","const CLOSE_C = {}, CLOSE_V = { map: { s: 459 / 800, x: 600 }, cork: { s: .447, x: 600, fit: 1 }, pegs: { s: .4, x: 620, fit: 1 }, frame: { s: 459 / 900, x: 450 } }, MX0 = W / 2 / (459 / 800), mapTo = i => clamp(PLACES[i][0], MX0, 1200 - MX0);\nlet mapX = 600, mapDrag = null;",1)
rep("    if (mapAfter && view === 'office'","    if (zoomK === 'map') { if (mapDrag === null) mapX += (mapTo(pickM) - mapX) * Math.min(1, dt * 5) * (mapHold ? 0 : 1) } else { mapX = mapTo(pickM); mapHold = false }\n    if (mapAfter && view === 'office'")
rep("let pickM = 0, mapAfter = false;","let pickM = 0, mapAfter = false, mapHold = false;")
rep("const v = zoomView(), R = ZR.map, mx = ((px - v.tx) / v.sc - R[1]) / R[3] * 1200, my = ((py - v.ty) / v.sc - R[2]) / R[4] * 800;","const s1 = CLOSE_V.map.s, mx = (px - W / 2) / s1 + mapX, my = py / s1;")
rep("if (b >= 0 && b !== pickM) { pickM = b; sfx.swap(); officeUI(true) } return }","if (b >= 0) { mapHold = false; if (b !== pickM) { pickM = b; sfx.swap(); officeUI(true) } } return }")
rep("  st.addEventListener('pointerdown', e => { if (!e.target.closest('button')) x0 = e.clientX });","  st.addEventListener('pointerdown', e => { if (!e.target.closest('button')) { x0 = e.clientX; if (view === 'office' && zoomK === 'map' && zoomT === 1) { mapDrag = { x: e.clientX, m: mapX }; try { st.setPointerCapture(e.pointerId) } catch (er) {} } } });\n  st.addEventListener('pointermove', e => { if (!mapDrag) return; const k = st.getBoundingClientRect().width / W; mapX = clamp(mapDrag.m - (e.clientX - mapDrag.x) / k / CLOSE_V.map.s, MX0, 1200 - MX0) });\n  st.addEventListener('pointercancel', () => { mapDrag = null; x0 = null });")
rep("const d = e.clientX - x0; x0 = null;\n","const d = e.clientX - x0; x0 = null; if (mapDrag) { mapDrag = null; if (Math.abs(d) > 8) { mapHold = true; return } }\n")
# ---------- clouds: each one's flat underside is covered by the next one down
cut("  L.forEach(([x, y, c], i) =>","  cx.globalAlpha = clamp((k - .55) / .4","""  L.forEach(([x, y, c], i) => { const im = TI['k' + (c % 14)]; if (!sprOk(im)) return; const o = 1 - Math.pow(1 - clamp(k * 1.35 - (i % 4) * .08, 0, 1), 2), w = 520, h = w * im.naturalHeight / im.naturalWidth, sd = i % 2 ? 1 : -1; cx.globalAlpha = Math.min(1, o * 1.5); cx.drawImage(im, x - w / 2 + sd * (1 - o) * 430, y - h, w, h) });
""")
rep("const L = [[-60, 120, 9], [250, 40, 5], [120, 330, 12], [-40, 520, 6], [280, 470, 8], [130, 190, 3], [60, 610, 4], [330, 250, 10], [-20, 300, 1], [200, 560, 0]];","const L = [[60, 150, 3], [310, 190, 0], [90, 270, 1], [290, 330, 4], [70, 410, 2], [300, 470, 5], [100, 550, 0], [280, 610, 3], [80, 690, 1], [300, 740, 6], [170, 800, 4]];")
rep("cx.globalAlpha = clamp((k - .55) / .4, 0, 1);","cx.globalAlpha = clamp((k - .35) / .45, 0, 1);")
G.save()
