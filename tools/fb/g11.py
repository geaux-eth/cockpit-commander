import g_lib as G, base64; from g_lib import rep
rep("e.hy = e.hy || rnd(105, 140);","e.hy = e.hy || (enemies.some(o => o.type === 'bomber' && !o.dead) ? rnd(192, 215) : rnd(105, 140));")
G.save()
