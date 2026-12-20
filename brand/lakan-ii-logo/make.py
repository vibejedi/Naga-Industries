# Builds the LAKAN II box logo SVGs in this folder. Run: python3 make.py
# One unbroken stroke family: the L's foot becomes the snake's tapering tail, the A's are sharp fangs,
# the II are two cyan bars. Colours are Naga's tokens only.
import math, os
W=92; R=W/2; TOP=100; BASE=500
def apex(half):
    # centerline apex y so that the sharp outer tip lands exactly on the cap line
    y=TOP+60
    for _ in range(60):
        th=math.atan2(half, BASE-y); y=TOP+R/math.sin(th)
    return y
def bez(p0,p1,p2,p3,n):
    return [tuple((1-t)**3*a+3*(1-t)**2*t*b+3*(1-t)*t*t*c+t**3*d for a,b,c,d in zip(p0,p1,p2,p3)) for t in [i/n for i in range(n+1)]]
def tail():
    c=bez((60,BASE),(190,BASE),(250,660),(540,660),60)[:-1]+bez((540,660),(900,660),(1200,590),(1520,610),80)[:-1]+bez((1520,610),(1800,630),(1960,650),(2140,605),60)
    n=len(c)-1; L=[];Rt=[]
    for i,(x,y) in enumerate(c):
        t=i/n; w=W if t<0.12 else W*((1-t)/(0.88))**1.1
        xa,ya=c[max(0,i-1)]; xb,yb=c[min(n,i+1)]; dx,dy=xb-xa,yb-ya; l=math.hypot(dx,dy); nx,ny=-dy/l,dx/l
        L.append((x+nx*w/2,y+ny*w/2)); Rt.append((x-nx*w/2,y-ny*w/2))
    return 'M'+' L'.join(f'{a:.1f} {b:.1f}' for a,b in L+Rt[::-1])+' Z'
def A(cx,half=165):
    ay=apex(half); return f'M{cx-half} {BASE} L{cx} {ay:.1f} L{cx+half} {BASE}'
def svg(bg, ink, accent):
    bgr=f'<rect x="-400" y="-300" width="3200" height="1400" fill="{bg}"/>' if bg else ''
    s=f'fill="none" stroke="{ink}" stroke-width="{W}" stroke-linecap="round"'
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="40 50 2320 680" width="2320" height="680">
<title>LAKAN II</title>
{bgr}
<g transform="skewX(-12) translate(150 0)">
 <path d="M60 {TOP+R} L60 {BASE}" {s}/>
 <path d="{tail()}" fill="{ink}"/>
 <path d="{A(520)}" {s} stroke-linejoin="miter" stroke-miterlimit="10"/>
 <path d="M850 {TOP+R} L850 {BASE}" {s}/>
 <path d="M1040 {TOP+R} L900 300 L1040 {BASE}" {s} stroke-linejoin="round"/>
 <path d="{A(1305)}" {s} stroke-linejoin="miter" stroke-miterlimit="10"/>
 <path d="M1610 {BASE} L1610 {TOP+R} L1810 {BASE} L1810 {TOP+R}" {s} stroke-linejoin="round"/>
 <path d="M1990 {TOP+R} L1990 {BASE} M2130 {TOP+R} L2130 {BASE}" fill="none" stroke="{accent}" stroke-width="{W}" stroke-linecap="round"/>
</g>
</svg>'''

V = {
    'for-black-box':    ('#F5F7F8', '#00D9F5'),   # onvoid letters, cyan II
    'for-white-box':    ('#101214', '#00758C'),   # ink letters, cyan-link II
    'one-colour-white': ('#FFFFFF', '#FFFFFF'),
    'one-colour-black': ('#101214', '#101214'),
}
here = os.path.dirname(os.path.abspath(__file__))
for k, (ink, accent) in V.items():
    with open(os.path.join(here, f'lakan-ii-logo-{k}.svg'), 'w') as f: f.write(svg(None, ink, accent))
