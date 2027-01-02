import cv2,numpy as np,subprocess
for i in range(7):
    a=cv2.imread(f'/home/claude/worlds/sky/k{i:02d}.png',-1); al=a[...,3]; m=(al<200).astype(np.uint8); c=cv2.inpaint(a[...,:3],m,3,cv2.INPAINT_TELEA) if m.any() else a[...,:3]
    c=cv2.copyMakeBorder(c,4,4,4,4,cv2.BORDER_REPLICATE); q=cv2.copyMakeBorder(al,4,4,4,4,cv2.BORDER_CONSTANT,value=0)
    cv2.imwrite('/tmp/kc.png',c); cv2.imwrite('/tmp/ka.png',cv2.cvtColor(q,cv2.COLOR_GRAY2BGR))
    for s in 'ca': subprocess.run(['python3','up.py',f'/tmp/k{s}.png',f'/tmp/k{s}4.png'],cwd='/home/claude/mage',check=True)
    o=np.dstack([cv2.imread('/tmp/kc4.png'),cv2.imread('/tmp/ka4.png')[...,0]]); cv2.imwrite(f'/home/claude/worlds/ck/c{i}.png',o); print(i,o.shape,flush=True)
