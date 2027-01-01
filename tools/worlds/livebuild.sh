# the circling fight on its own -> test/circle/
set -e; W=/home/claude/worlds; R=/home/claude/cockpit-commander; O=${1:-$R/test/circle}; mkdir -p $O/a $O/sky; cd $W
/opt/npm-tools/node_modules/@esbuild/linux-x64/bin/esbuild live.js --bundle --minify --format=esm --target=safari15 --legal-comments=none --outfile=$O/live.js 2>&1 | tail -3
cp live.html $O/index.html; cp $R/art/fonts/body-cabin-500.woff2 $O/a/body.woff2
python3 - $O <<'P'
import sys,re,base64,os; from PIL import Image; O=sys.argv[1]
for n,q in (('pr_bare',82),('pr_yard',82),('sky/k04',88),('sky/k09',88),('sky/k11',88)): Image.open(f'/home/claude/worlds/{n}.png').save(f'{O}/{n}.webp',quality=q,method=6)
P
for n in thud crashB canL canS eFire1 eFire3 ratchet bomb boom bossDie gunF1 hitE1 hitE2 hitE3 hitP1 hitP2 hitP3 hitBig whiz1 whiz2 whiz3 engDie; do cp $R/audio/sfx/sfx_$n.mp3 $O/a/; done; cp $R/audio/mission7.mp3 $R/audio/eng_fighter.mp3 $O/a/; du -sh $O; ls -la $O
python3 - $O <<'P'
import sys,re,base64; s=open('/home/claude/cockpit-commander/master.html').read()
for f,o in (('Typed','type'),('Panel','stencil')): m=re.search(r'@font-face\{font-family:'+f+r';src:url\(data:font/woff2;base64,([^)]+)\)',s); open(f'{sys.argv[1]}/a/{o}.woff2','wb').write(base64.b64decode(m[1]))
P
