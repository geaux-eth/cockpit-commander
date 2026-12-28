# bundles the takeoff (three.js + the modelling kit + our aircraft) into tools/fly3d/fly3d.min.js
set -e; W=/home/claude/fly; mkdir -p $W/b; R=/home/claude/cockpit-commander/tools; cp $R/fly3d/fly3d.js $R/fly3d/ride.js $W/b/; cp $R/models3d/site/models.js $W/b/; sed "s#'./three.module.min.js'#'three'#" $R/models3d/site/kit.js | sed "s#T.toCreasedNormals(#toCreasedNormals(#g; 2a import { toCreasedNormals } from 'three/examples/jsm/utils/BufferGeometryUtils.js';" > $W/b/kit.js
[ -d $W/node_modules/three ] || { mkdir -p $W/node_modules; cp -r $W/package $W/node_modules/three; }
/opt/npm-tools/node_modules/@esbuild/linux-x64/bin/esbuild $W/b/fly3d.js --bundle --minify --format=iife --target=safari15 --legal-comments=none --outfile=$R/fly3d/fly3d.min.js; ls -la $R/fly3d/fly3d.min.js
# and into the game
python3 - <<'P'
import re; p='/home/claude/cockpit-commander/master.html'; s=open(p).read(); m=re.search(r'<script type="text/plain" id="fly3dsrc">.*?</script>\n',s,re.S); s=s[:m.start()]+'<script type="text/plain" id="fly3dsrc">'+open('/home/claude/cockpit-commander/tools/fly3d/fly3d.min.js').read()+'</script>\n'+s[m.end():]; open(p,'w').write(s)
P
