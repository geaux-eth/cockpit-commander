# board.sh name:t:t:t ... -> /tmp/s.png
for a in "$@"; do n=${a%%:*}; python3 shoot.py /tmp/w_$n.png 1 $a 2>&1 | grep "ERR\|LOG\|Error" | grep -v 404 | cut -c1-700; done
python3 - "$@" <<'PY'
import cv2,numpy as np,sys
a=[cv2.imread(f"/tmp/w_{n.split(':')[0]}.png") for n in sys.argv[1:]]; w=max(x.shape[1] for x in a); a=[np.pad(x,((0,8),(0,w-x.shape[1]),(0,0))) for x in a]; a+=[a[0]*0]*(len(a)%2)
cv2.imwrite('/tmp/s.png',np.vstack([np.hstack(a[i:i+2]) for i in range(0,len(a),2)]) if len(a)>1 else a[0])
PY
