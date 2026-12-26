# outlines of the hat pieces from the cut-outs, and the cut-outs saved for the page
import json,cv2,numpy as np,outl,sys
from outl import radii,region,cols
W=json.load(open('wseeds.json')); S=json.load(open('seeds.json')); O_KIND=json.load(open('outl.json')); O={}; import os; os.makedirs('hats',exist_ok=True)
for h,v in W.items():
    a=cv2.imread(f'hat/{h}.png',-1); al=(a[:,:,3]>127).astype(np.uint8); im=a[:,:,:3].copy(); im[al==0]=0; outl.TH=46; O[h]={}; M={}
    # stray bits: keep what is joined to a named piece, or big
    n,l,s,_=cv2.connectedComponentsWithStats(al); keep=np.zeros_like(al)
    for i in range(1,n):
        if s[i,4]>9000 or any('s' in p and any(l[y,x]==i for x,y in p['s']) for p in v['parts'].values()): keep|=(l==i).astype(np.uint8)
    al=keep
    for f in v.get('cut',[]): cv2.fillPoly(al,[np.array(f,np.int32)],0)
    vis=im.copy(); vis[al==0]=(200,0,200)
    for n,p in v['parts'].items():
        if 's' in p: M[n]=region(im,p['s'])
        elif 'p' in p: M[n]=cv2.fillPoly(np.zeros((1024,1024),np.uint8),[np.array(p['p'],np.int32)],1)
    for n,p in v['parts'].items():
        c=None; skip=p.get('skip',[])
        if p.get('cap'):
            k=S[v['kind']]; outl.TH=k.get('ink',75); b=cv2.resize(cv2.imread(f"p/{k['id']}.png")[:,:,:3],(1024,1024),interpolation=cv2.INTER_AREA); hd=region(b,k['parts']['head']['s']); outl.TH=46; m=al.copy()
            for q in M: m[cv2.dilate(M[q],np.ones((9,9),np.uint8))>0]=0
            m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((9,9),np.uint8)); m=((m|hd)>0).astype(np.uint8); c=k['parts']['head']['c']; skip=p.get('skip',k['parts']['head']['skip']); M[n]=m
        O[h][n]=cols(M[n]) if p.get('col') else radii(M[n],skip,c); q=O[h][n]
        for i,r in enumerate(q['r']):
            if r: cv2.circle(vis,(int(q['c'][0]+r*np.cos(i/96*2*np.pi)),int(q['c'][1]+r*np.sin(i/96*2*np.pi))),5,[(0,200,0),(255,0,0),(0,0,255),(0,200,255),(255,255,0),(255,120,0),(0,120,255)][len(O[h])%7],-1)
    # which piece every pixel belongs to: 0 nothing, 1.. in order, 250 = hidden behind an ear
    names=list(v['parts']); L=np.zeros((1024,1024),np.uint8); L[al>0]=1+names.index('cap') if 'cap' in names else 1
    for q in names:
        if not v['parts'][q].get('cap'): L[(cv2.dilate(M[q],np.ones((3,3),np.uint8))>0)&(al>0)]=1+names.index(q)
    for e in ('ear','earR'):
        if e in S[v['kind']]['parts']:
            c=O_KIND[v['kind']][e]; pts=[[c['c'][0]+(r or 0)*np.cos(i/96*2*np.pi),c['c'][1]+(r or 0)*np.sin(i/96*2*np.pi)] for i,r in enumerate(c['r'])]; em=cv2.fillPoly(np.zeros((1024,1024),np.uint8),[np.array(pts,np.int32)],1); L[(em>0)&(L==0)]=250
    O[h]['names']=names; O[h]['rimAt']=(v['parts'].get('rim') or {'s':[[0,0]]})['s'][-1]; cv2.imwrite(f'hats/{h}_l.png',L)
    if len(sys.argv)>1: cv2.imwrite(f'o_{h}.png',cv2.resize(vis,(640,640),interpolation=cv2.INTER_AREA))
    al=cv2.dilate(al,np.ones((3,3),np.uint8)); cv2.imwrite(f'hats/{h}.webp',np.dstack([a[:,:,:3],al*255]),[cv2.IMWRITE_WEBP_QUALITY,92])
open('woutl.js','w').write('export const WOUT='+json.dumps(O,separators=(',',':'))+';')
