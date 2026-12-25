import sys,asyncio; sys.path.insert(0,'/home/claude/w3'); from shoot import *
ids=sys.argv[1].split(','); V=[tuple(None if q=='_' else float(q) for q in v.split(':')) for v in sys.argv[2].split(',')]; w,h=map(int,sys.argv[3].split('x'))
f=asyncio.run(run([[f'/tmp/s_{i}_{n}.png',i,y,p,w,h] for i in ids for n,(y,p) in enumerate(V)])); contact(f,int(sys.argv[4]),'/home/claude/w3/out.png')
