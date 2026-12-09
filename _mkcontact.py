# builds _contact.svg: phone, envelope and map pin joined by a cable; a signal pulse runs along it
W=820
def badge(cx,icon):
    return (f'<g transform="translate({cx} 100)"><circle r="62" style="fill:light-dark(color-mix(in srgb,var(--tertiary) 14%,#fff),color-mix(in srgb,var(--tertiary) 55%,var(--primary-c)))"/>'
            f'<circle r="62" fill="none" stroke="color-mix(in srgb,var(--on-primary-c) 55%,var(--primary-c))" stroke-width="3"/>'
            f'<g fill="none" stroke="var(--on-primary-c)" stroke-width="6" stroke-linecap="round" stroke-linejoin="round">{icon}</g></g>')
phone='<path d="M-24 -26 C-30 -10 -10 26 22 30 L30 18 L16 8 L8 14 C0 10 -10 0 -14 -8 L-8 -16 L-18 -30Z"/>'
mail='<rect x="-30" y="-20" width="60" height="40" rx="5"/><path d="M-28 -17 L0 6 L28 -17"/>'
pin='<path d="M0 32 C-22 8 -24 -4 -24 -12 A24 24 0 0 1 24 -12 C24 -4 22 8 0 32Z"/><circle cy="-12" r="8"/>'
ring=''.join(f'<path class="rg r{i}" d="M{30+i*0} -34 A{22+i*12} {22+i*12} 0 0 1 {30+22+i*12} -6" fill="none" stroke="var(--on-primary-c)" stroke-width="5" stroke-linecap="round"/>' for i in range(0))
cable=('<path d="M140 100 H680" stroke="color-mix(in srgb,var(--on-primary-c) 55%,var(--primary-c))" stroke-width="12" fill="none"/>'
       '<path class="pl" d="M140 100 H680" stroke="var(--tertiary)" stroke-width="12" fill="none" pathLength="100" stroke-dasharray="4 46"/>')
svg=(f'<svg class="ctart" viewBox="0 0 {W} 200" aria-hidden="true" focusable="false">{cable}{badge(140,phone)}{badge(410,mail)}{badge(680,pin)}'
     '<g class="rings" transform="translate(140 100)" fill="none" stroke="var(--tertiary)" stroke-width="5" stroke-linecap="round"><path class="rg" d="M40 -62 A74 74 0 0 1 74 -28"/><path class="rg" d="M52 -74 A92 92 0 0 1 90 -36"/></g></svg>')
open('_contact.svg','w',encoding='utf-8').write(svg)
