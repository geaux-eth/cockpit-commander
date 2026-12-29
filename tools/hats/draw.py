import base64,subprocess,math,sys
bg=base64.b64encode(open('bg.png','rb').read()).decode()
INK='#2a160d'
K1=((257-185)*4,(751-640)*4); K2=((387.7-185)*4,(751-640)*4)
def P(d,f,sw=0,ex=''): return f'<path d="{d}" fill="{f}" '+(f'stroke="{INK}" stroke-width="{sw}" stroke-linejoin="round" stroke-linecap="round"' if sw else '')+f' {ex}/>'
CONE="M118,-22 C172,10 208,92 214,186 C219,280 196,362 160,440 C130,504 104,548 84,598 C66,646 34,694 -14,704 C-46,708 -62,682 -46,658 C-22,622 -4,574 -8,520 C-14,462 -54,414 -80,362 C-96,330 -98,300 -90,262 Z"
BANDF="M42,-52 C84,-64 128,-48 146,-10 C166,46 142,122 90,190 C48,244 -8,290 -54,300 C-88,304 -114,274 -120,246 C-122,228 -110,220 -92,210 C-34,172 32,112 50,54 C60,18 54,-20 42,-52 Z"
FAR="M44,-50 C10,-58 -34,-34 -66,24 C-100,88 -128,160 -124,246 C-116,262 -92,240 -70,222 C0,176 60,100 62,30 C62,0 56,-28 44,-50 Z"
HOLE="M36,-24 C8,-26 -24,2 -48,48 C-76,102 -98,164 -98,216 C-40,186 30,120 44,54 C50,22 46,-4 36,-24 Z"
def star(x,y,r,rot):
    p=[]
    for i in range(10):
        a=math.radians(rot-90+36*i); q=r if i%2==0 else r*.54; p.append((x+q*math.cos(a),y+q*math.sin(a)))
    s=''
    for i in range(10):
        a,b,c=p[i-1],p[i],p[(i+1)%10]; t=.3 if i%2==0 else .12
        e=(b[0]+(a[0]-b[0])*t,b[1]+(a[1]-b[1])*t); g=(b[0]+(c[0]-b[0])*t,b[1]+(c[1]-b[1])*t)
        s+=f'{"M" if i==0 else "L"}{e[0]:.1f},{e[1]:.1f} Q{b[0]:.1f},{b[1]:.1f} {g[0]:.1f},{g[1]:.1f} '
    return s+'Z'
def patch(x,y,r,c,rot=0,sx=.72): return f'<path transform="translate({x},{y}) rotate({rot}) scale({sx},1)" d="M0,{-r} Q{r*.16},{-r*.16} {r},0 Q{r*.16},{r*.16} 0,{r} Q{-r*.16},{r*.16} {-r},0 Q{-r*.16},{-r*.16} 0,{-r}Z" fill="{c}"/>'
def skull(x,y,s,c,e,r,sx=1): return f'<g transform="translate({x},{y}) rotate({r}) scale({s*sx},{s})"><path d="M-42,2 C-46,-58 46,-58 42,2 C42,18 28,24 25,32 L25,46 Q19,52 13,46 Q7,52 0,47 Q-7,52 -13,46 Q-19,52 -25,46 L-25,32 C-28,24 -42,18 -42,2Z" fill="{c}"/><g fill="{e}"><ellipse cx="-17" cy="1" rx="11" ry="12"/><ellipse cx="17" cy="1" rx="11" ry="12"/><path d="M0,14 l7,13 h-14z"/></g></g>'
def folds(d):
    f=lambda p,o=1: P(p,d,0,f'opacity="{o}"')
    return ''.join([
     f("M214,186 C219,280 196,362 160,440 C130,504 104,548 84,598 C66,646 34,694 -14,704 C-30,706 -44,700 -50,690 C-2,676 30,626 50,578 C70,524 106,472 136,410 C168,342 186,264 178,150 Z",.7),
     f("M-90,262 C-96,300 -94,330 -78,362 C-52,412 -14,456 -6,506 C-2,530 -4,552 -8,574 C14,520 14,474 -10,430 C-34,388 -58,346 -54,296 Z",.7),
     f("M150,-10 C168,60 140,130 90,196 C48,250 -8,296 -60,306 C-52,322 -30,322 -4,312 C60,284 120,226 152,160 C176,106 176,40 150,-10Z",.75)])
def lines(d2):
    t=lambda p: P(p,d2)
    return ''.join([t("M168,150 C178,238 160,322 122,404 C108,434 96,458 88,482 C90,450 102,420 116,388 C144,314 162,238 168,150Z"),
      t("M84,234 C92,290 84,340 66,392 C66,340 72,286 84,234Z"),
      t("M44,470 C40,516 30,566 4,616 C12,566 24,516 44,470Z"),
      t("M-60,312 C-52,342 -36,366 -14,388 C-46,376 -66,346 -60,312Z")])
def hat(kind):
    if kind=='light': c,cs,cl,m,ms,md,far,hole=('#f2d083','#d9a955','#8a5a22','#e3a23f','#c17f2c','#8a5620','#c98a35','#5f3a17')
    else: c,cs,cl,m,ms,md,far,hole=('#a4648a','#824a6c','#4d2640','#8d4f75','#6f3a5b','#4d2640','#70395c','#3a1a30')
    o=[P(CONE,c,0),f'<g clip-path="url(#cone)">',folds(cs)]
    if kind=='light': o+=[patch(20,384,32,'#c08a3c',22),patch(130,250,33,'#c08a3c',12),patch(82,520,28,'#c08a3c',16,.66)]
    else: o+=[skull(130,250,.98,'#6b3657',c,14,.9),skull(16,392,.95,'#6b3657',c,24,.95),skull(76,528,.78,'#6b3657',c,20,.82)]
    o+=[lines(cl),'</g>',P(CONE,'none',14)]
    o+=[P(FAR,far,14),P(HOLE,hole,8),
        P("M36,-24 C8,-26 -24,2 -48,48 C-60,72 -72,98 -80,124 C-50,70 -10,20 44,20 C46,2 42,-12 36,-24Z",'#000',0,'opacity=".22"')]
    f=[P(BANDF,m,0),'<g clip-path="url(#band)">',P("M146,-10 C166,46 142,122 90,190 C48,244 -8,290 -54,300 C-78,302 -96,288 -108,268 C-60,280 0,238 48,184 C96,130 126,60 122,-40 Z",ms,0),
       P("M100,-52 C110,-14 108,24 96,58 C98,22 98,-16 100,-52Z",md),P("M60,82 C72,98 78,118 78,140 C66,124 58,104 60,82Z",md),P("M-40,204 C-26,222 -20,240 -20,262 C-34,246 -42,226 -40,204Z",md),'</g>',P(BANDF,'none',14)]
    if kind=='light': f+=[P(star(62,296,60,22),'#d9a955',0,'transform="translate(5,8)" opacity=".8"'),P(star(62,296,60,22),'#fbe9c4',12)]
    else:
        S="M156,28 C190,52 190,112 154,172 C112,240 40,302 -24,326 C-58,338 -90,322 -102,294 C-120,288 -148,302 -150,332 C-172,306 -150,262 -112,262 C-96,262 -84,274 -70,280 C-48,290 -20,276 14,252 C68,212 116,158 138,104 C148,78 152,52 156,28Z"
        f+=[P(S,'#c39ccb',12),P("M160,88 C146,128 120,170 84,208 C42,252 -8,290 -46,300 C2,306 74,254 116,202 C142,168 158,128 160,88Z",'#a07aae')]
    return ''.join(o),''.join(f)
DEFS=f'''<clipPath id="cone"><path d="{CONE}"/></clipPath><clipPath id="band"><path d="{BANDF}"/></clipPath>
<filter id="hand" x="-10%" y="-10%" width="120%" height="120%"><feTurbulence type="fractalNoise" baseFrequency=".012" numOctaves="2" seed="4" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="9" xChannelSelector="R" yChannelSelector="G" result="d"/>
<feTurbulence type="fractalNoise" baseFrequency=".55" numOctaves="3" seed="9" result="g"/><feColorMatrix in="g" type="matrix" values="0 0 0 0 .25  0 0 0 0 .14  0 0 0 0 .06  .55 .55 0 0 -.52" result="gg"/><feComposite in="gg" in2="d" operator="in" result="gr"/><feMerge><feMergeNode in="d"/><feMergeNode in="gr"/></feMerge></filter>'''
def svg(n,w,h,body,defs=''):
    open(n+'.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{w}" height="{h}"><defs>{DEFS}{defs}</defs>{body}</svg>'); subprocess.run(['rsvg-convert',n+'.svg','-o',n+'.png','--unlimited'],check=True)
if __name__=='__main__':
    PART=len(sys.argv)>1
    IM=f'<image xlink:href="data:image/png;base64,{bg}" width="1320" height="1320"/>'
    b=IM; defs=''
    for i,(K,k) in enumerate(((K1,'light'),(K2,'dark'))):
        a,f=hat(k); G=f'translate({K[0]+10},{K[1]+4}) scale(1.06)'
        defs+=f'<clipPath id="kn{i}"><circle cx="{K[0]}" cy="{K[1]}" r="79"/></clipPath>'
        b+=f'<g transform="translate(18,22)" opacity=".3"><g transform="{G}"><path d="{CONE}"/><path d="{BANDF}"/><path d="{FAR}"/></g></g><g transform="{G}" filter="url(#hand)">{a}</g><g clip-path="url(#kn{i})">{IM}</g><g transform="{G}" filter="url(#hand)">{f}</g>'
    svg('rack',1320,1320,b,defs)
