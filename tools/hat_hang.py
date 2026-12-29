import base64,subprocess
bg=base64.b64encode(open('bg.png','rb').read()).decode()
# rack.png px -> (x-185)*4,(y-640)*4 ; knob centres rack(257,751) and (387.7,751), r 19
K1=((257-185)*4,(751-640)*4); K2=((387.7-185)*4,(751-640)*4)
INK='#2b160c'
def star(x,y,r,rot=0):
    import math
    p=[]
    for i in range(10):
        a=math.radians(rot-90+36*i); q=r if i%2==0 else r*.52
        p.append(f'{x+q*math.cos(a):.1f},{y+q*math.sin(a):.1f}')
    return ' '.join(p)

def fold(p,d): return f'<path d="{p}" fill="{d}" stroke="none"/>'
def A(c,m,d,n):
    return f"""
<g stroke="{INK}" stroke-width="14" stroke-linejoin="round" stroke-linecap="round">
<path d="M-160,190 C-158,290 -128,360 -112,440 C-100,510 -128,560 -150,610 C-166,650 -140,684 -104,668 C-40,636 6,560 44,480 C84,400 142,320 158,170 Z" fill="{c}"/>
{fold('M-92,268 C-86,350 -66,410 -70,500 C-50,420 -62,350 -92,268Z',d)}
{fold('M96,262 C84,350 40,430 -8,520 C50,450 100,370 96,262Z',d)}
{fold('M-30,470 C-40,530 -66,580 -96,622 C-54,586 -26,540 -30,470Z',d)}
<path d="M-178,128 C-172,40 -60,-26 4,-26 C70,-22 158,10 178,82 C190,150 -170,200 -178,128 Z" fill="{m}"/>
<path d="M-150,122 C-138,56 -48,8 4,8 C58,10 132,38 150,84 C130,136 -118,176 -150,122 Z" fill="{n}" stroke-width="9"/>
</g>"""
def Afront(m,d):
    return f"""<g stroke="{INK}" stroke-width="14" stroke-linejoin="round" stroke-linecap="round"><path d="M-179,120 C-150,186 142,146 179,78 C198,112 200,172 188,206 C140,268 -112,304 -180,246 C-198,214 -196,156 -179,120 Z" fill="{m}"/>{fold('M-186,232 C-110,284 130,250 188,192 C186,200 186,204 184,208 C130,262 -110,296 -176,246Z',d)}<path d="M-120,196 C-116,222 -104,240 -92,250 M118,164 C124,186 122,206 114,222" fill="none" stroke-width="7"/></g>"""
def g(k,s): return f'<g transform="translate({k[0]},{k[1]})">{s}</g>'
def skull(x,y,s,c): return f'<g transform="translate({x},{y}) scale({s})" fill="{c}"><path d="M-40,0 C-42,-60 42,-60 40,0 C40,20 24,24 22,34 L20,48 L-20,48 L-22,34 C-24,24 -40,20 -40,0Z"/></g><g transform="translate({x},{y}) scale({s})" fill="#a05f86"><circle cx="-15" cy="0" r="10"/><circle cx="15" cy="0" r="10"/><path d="M0,14 l6,12 h-12z"/></g>'

W,H=1320,1320
IM=f'<image xlink:href="data:image/png;base64,{bg}" width="{W}" height="{H}"/>'
gold=('#f5cf7c','#e9a63c','#c98a35','#7a4a18'); pur=('#a05f86','#8a4d72','#6b3a58','#4a2438')
def patch(x,y,r,c): return f'<path d="M{x},{y-r} Q{x+r*.18},{y-r*.18} {x+r*.8},{y} Q{x+r*.18},{y+r*.18} {x},{y+r} Q{x-r*.18},{y+r*.18} {x-r*.8},{y} Q{x-r*.18},{y-r*.18} {x},{y-r}Z" fill="{c}"/>'
def sk(x,y,s,c,e,r): return f'<g transform="translate({x},{y}) rotate({r}) scale({s})"><path d="M-40,0 C-42,-60 42,-60 40,0 C40,20 24,24 22,34 L20,48 L-20,48 L-22,34 C-24,24 -40,20 -40,0Z" fill="{c}"/><g fill="{e}"><circle cx="-15" cy="0" r="10"/><circle cx="15" cy="0" r="10"/><path d="M0,14 l6,12 h-12z"/></g></g>'
L=lambda k:(A(*gold)+patch(-108,330,34,gold[2])+patch(-20,430,38,gold[2])+patch(-92,560,30,gold[2]), Afront(gold[1],gold[2])+f'<polygon points="{star(26,338,62,10)}" fill="#fbe6bd" stroke="{INK}" stroke-width="12" stroke-linejoin="round"/>')
D=lambda k:(A(*pur)+sk(-58,350,1.05,pur[2],pur[0],-6)+sk(62,342,1.05,pur[2],pur[0],8)+sk(-36,500,.95,pur[2],pur[0],14), Afront(pur[1],pur[2])+f'<path d="M-188,212 C-150,300 -40,214 60,226 C130,234 170,196 214,204 C246,206 256,176 236,160 C290,166 280,244 214,246 C160,250 120,282 40,272 C-60,262 -150,340 -188,262Z" fill="#c79bcf" stroke="{INK}" stroke-width="12" stroke-linejoin="round"/>')
import sys
def kn(k): return f'<g clip-path="url(#k{k})">{IM}</g>'
def out(n,w,h,body,defs=''):
    open(n+'.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{w}" height="{h}"><defs>{defs}</defs>{body}</svg>'); subprocess.run(['rsvg-convert',n+'.svg','-o',n+'.png','--unlimited'],check=True)
l,d=L(0),D(0)
defs=''.join(f'<clipPath id="k{i}"><circle cx="{K[0]}" cy="{K[1]}" r="79"/></clipPath>' for i,K in ((1,K1),(2,K2)))
sh=lambda K:f'<g transform="translate({K[0]+16},{K[1]+18})" opacity=".28"><path d="M-178,100 C-172,40 -60,-26 4,-26 C70,-22 158,10 178,82 C200,200 160,300 44,480 C6,560 -40,636 -104,668 C-140,684 -166,650 -150,610 C-128,560 -100,510 -112,440 C-140,340 -200,250 -178,100Z"/></g>'
out('rack',W,H,IM+sh(K1)+sh(K2)+g(K1,l[0])+kn(1)+g(K1,l[1])+g(K2,d[0])+kn(2)+g(K2,d[1]),defs)
out('guide',1536,1024,'<rect width="1536" height="1024" fill="#00ffff"/>'+f'<g transform="translate(400,110) scale(1.18)">{l[0]+l[1]}</g><g transform="translate(1110,110) scale(1.18)">{d[0]+d[1]}</g>')
