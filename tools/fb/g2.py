import g_lib as G; from g_lib import rep
rep("cx.drawImage(tf, -w / 2 + B.tail[0] * k - s2 / 2, -h / 2 + B.tail[1] * k - s2 / 2, s2, s2) }","cx.drawImage(tf, (-w / 2 + B.tail[0] * k) * rc - s2 * rc / 2, -h / 2 + B.tail[1] * k - s2 / 2, s2 * rc, s2) }")
rep("cx.drawImage(ef, -w / 2 + mx * k - s2 / 2, -h / 2 + my * k, s2, hh); cx.globalAlpha = 1 } }","cx.drawImage(ef, (-w / 2 + mx * k) * rc - s2 / 2, -h / 2 + my * k, s2, hh); cx.globalAlpha = 1 } }")
rep("cx.drawImage(im, F.x - sz / 2, F.y - hh / 2 - sz * .85, sz, sz) } }","const yw = (F.bank || 0) * YAW[cur().p.type][0] + (F.bank2 || 0) * YAW[cur().p.type][1]; cx.save(); cx.translate(F.x, F.y); cx.rotate(yw); cx.drawImage(im, -sz / 2, -hh / 2 - sz * .85, sz, sz); cx.restore() } }")
G.save()
