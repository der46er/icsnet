# builds _monitor.svg: a small stack of photo prints; the top print cycles through drawn "project photos" (network cabling motifs)
import re
BG='<rect x="-20" y="-20" width="216" height="158" fill="%s"/>'
Pn=lambda x,y,w=12,h=9,c='#9fd0f0':'<rect x="%d" y="%d" width="%d" height="%d" rx="1.5" fill="%s"/>'%(x,y,w,h,c)
def rack():
    o=BG%'#0c2440'+'<rect x="40" y="6" width="96" height="106" rx="4" fill="#12395e"/>'
    for r in range(5):
        y=14+r*20
        o+='<rect x="46" y="%d" width="84" height="16" rx="2" fill="#0a1d33"/>'%y
        for i in range(12): o+=Pn(50+i*6.4,y+4,5,8,'#3b8fd0' if (i+r)%3 else '#9fd0f0')
    return o
def cables():
    o=BG%'#12395e'+'<rect x="14" y="10" width="148" height="22" rx="3" fill="#0a1d33"/><rect x="14" y="88" width="148" height="22" rx="3" fill="#0a1d33"/>'
    cols=['#3b8fd0','#9fd0f0','#e6f6fa','#1f6a96']
    for i in range(10):
        x=24+i*13.5; x2=24+((i*7)%10)*13.5; c=cols[i%4]
        o+='<path d="M%.1f 32 C%.1f 56 %.1f 64 %.1f 88" fill="none" stroke="%s" stroke-width="3.2" stroke-linecap="round"/>'%(x,x,x2,x2,c)
        o+=Pn(x-4,14,8,10,'#1f6a96')+Pn(x2-4,96,8,10,'#1f6a96')
    return o
def wifi():
    o=BG%'#0c2440'+'<path d="M30 112 L30 66 L88 30 L146 66 L146 112Z" fill="#1f6a96"/><rect x="74" y="78" width="28" height="34" fill="#0a1d33"/><rect x="40" y="76" width="20" height="16" fill="#9fd0f0"/><rect x="116" y="76" width="20" height="16" fill="#9fd0f0"/>'
    for r in(14,26,38): o+='<path d="M%d %d A%d %d 0 0 1 %d %d" fill="none" stroke="#3b8fd0" stroke-width="4" stroke-linecap="round"/>'%(88-r,14,r,r,88+r,14)
    return o
def outlet():
    o=BG%'#1f6a96'+'<rect x="48" y="14" width="80" height="90" rx="8" fill="#e6f6fa"/>'
    for y in(26,62):
        o+='<rect x="62" y="%d" width="52" height="30" rx="3" fill="#0a1d33"/><rect x="70" y="%d" width="36" height="8" fill="#3b8fd0"/>'%(y,y+8)
    o+='<circle cx="56" cy="22" r="2.5" fill="#1f6a96"/><circle cx="120" cy="96" r="2.5" fill="#1f6a96"/>'
    return o
def graph():
    o=BG%'#0c2440'
    nodes=[(88,60),(34,28),(144,26),(30,96),(146,98),(88,14),(88,108)]
    for a in nodes[1:]: o+='<path d="M88 60 L%d %d" stroke="#3b8fd0" stroke-width="3"/>'%a
    for i,(x,y) in enumerate(nodes): o+='<circle cx="%d" cy="%d" r="%d" fill="%s"/>'%(x,y,13 if i==0 else 8,'#9fd0f0' if i==0 else '#1f6a96')
    return o
def tray():
    o=BG%'#12395e'+'<rect x="-10" y="48" width="196" height="26" fill="#0a1d33"/><rect x="-10" y="44" width="196" height="5" fill="#9fd0f0"/><rect x="-10" y="73" width="196" height="5" fill="#9fd0f0"/>'
    for i,c in enumerate(['#3b8fd0','#9fd0f0','#e6f6fa','#1f6a96','#3b8fd0','#9fd0f0']): o+='<path d="M-10 %d Q60 %d 110 %d T190 %d" fill="none" stroke="%s" stroke-width="3.4"/>'%(52+i*4,50+i*4+(i%2)*3,56+i*3,54+i*4,c)
    for x in(30,90,150): o+='<rect x="%d" y="42" width="5" height="38" fill="#9fd0f0"/>'%x
    return o
SC=[rack,cables,wifi,outlet,graph,tray]
W=820
defs=''.join('<g id="m%d">%s</g>'%(i,f()) for i,f in enumerate(SC))
xs=[88,248,408,568,728]; rots=[-3,2.5,-1.5,3,-2.5]
prints=''
for x,r in zip(xs,rots):
    uses=''.join('<use class="sc" href="#m%d" transform="translate(-67 8) scale(.761)"/>'%i for i in range(len(SC)))
    cat='<image class="sc sc-cat" href="../img/monitor/cat.jpg" x="-67" y="8" width="134" height="90" preserveAspectRatio="xMidYMid slice"/>'
    prints+=(f'<g class="pr" transform="translate({x} 26) rotate({r})">'
      '<rect x="-75" y="2" width="150" height="138" rx="5" fill="#f4f9fd" stroke="#04101d" stroke-opacity=".25"/>'
      '<rect x="-67" y="8" width="134" height="90" rx="3" fill="#0c2440"/>'
      f'<g clip-path="url(#mnclip)">{uses}{cat}</g>'
      '<rect x="-60" y="108" width="62" height="5" rx="2.5" fill="#1f6a96" fill-opacity=".5"/><rect x="-60" y="118" width="36" height="4" rx="2" fill="#1f6a96" fill-opacity=".3"/>'
      '<rect x="-6" y="-8" width="12" height="22" rx="2.5" fill="var(--tertiary)"/></g>')
line='<path d="M0 14 Q410 34 820 14" fill="none" stroke="var(--on-primary-c)" stroke-opacity=".55" stroke-width="2"/>'
svg=f'''<svg class="mon" viewBox="0 0 {W} 200" aria-hidden="true" focusable="false">
 <defs><clipPath id="mnclip"><rect x="-67" y="8" width="134" height="90" rx="3"/></clipPath>{defs}</defs>
 {line}{prints}
</svg>
'''
open('_monitor.svg','w',encoding='utf-8').write(svg)
b=open('_build.py',encoding='utf-8').read()
b=re.sub(r'width:calc\([\d.]+vw - [\d.]+px\)(?=;height:auto;color:var\(--on-primary-c\))','width:calc(%.3fvw - %.1fpx)'%(11.06*W/200,12.2*W/200),b,count=1)
open('_build.py','w',encoding='utf-8').write(b)
