"""Builds g-site: shared CSS/JS plus en/ and de/ pages. Run: python _build.py"""
import re, os, json
os.chdir(os.path.dirname(os.path.abspath(__file__)))
src = open('../g-material3.html', encoding='utf-8').read()

# ---------- shared CSS ----------
css = src.split('<style>')[1].split('</style>')[0]
css = re.sub(r'\.carousel[^\n]*\n', '', css)
css = css.replace('--r-l:28px;--r-xl:48px','--r-l:44px;--r-xl:44px').replace('.tile:active{border-radius:var(--r-l)}','.tile:active{border-radius:var(--r-m)}')
css = css.replace('--secondary-c:light-dark(oklch(0.9 0.07 195),oklch(0.38 0.07 195))','--secondary-c:light-dark(oklch(0.948 0.018 225),oklch(0.38 0.07 195))').replace('--on-secondary-c:light-dark(oklch(0.26 0.07 200),oklch(0.93 0.06 195))','--on-secondary-c:light-dark(oklch(0.26 0.06 238),oklch(0.93 0.06 195))').replace('--tertiary-c:light-dark(oklch(0.93 0.05 225),','--tertiary-c:light-dark(oklch(0.935 0.04 250),').replace('--tertiary:light-dark(oklch(0.5 0.11 215),oklch(0.86 0.12 205))','--tertiary:light-dark(oklch(0.5 0.12 238),oklch(0.86 0.12 205))').replace('--on-tertiary:light-dark(oklch(1 0 0),oklch(0.26 0.07 215))','--on-tertiary:light-dark(oklch(1 0 0),oklch(0.26 0.07 215))').replace('oklch(0.4 0.13 250),oklch(0.86 0.12 205))','oklch(0.4 0.13 250),oklch(0.86 0.12 205))')
css = css.replace('  .cols,.team,.contact{grid-template-columns:1fr}', '  .cols,.team,.contact,.foot-grid{grid-template-columns:1fr}')
# selected menu item is a quiet tonal pill, so it never competes with the filled call-to-action button
css = css.replace('.bar nav a[aria-current="page"]{background:var(--primary);color:var(--on-primary)}',
                  '.bar nav a[aria-current="page"]{background:var(--sc-high);color:var(--on-surface)}')
css += '''
.bar-cta{min-height:48px;padding:0 var(--s5)}
.sz{display:inline-grid}.sz>*{grid-area:1/1;text-align:center}.sz>[aria-hidden]{visibility:hidden}
.lang{display:flex;background:var(--sc-high);border-radius:999px;padding:var(--s1);gap:var(--s1)}
.lang a{display:flex;align-items:center;justify-content:center;min-width:44px;min-height:40px;border-radius:999px;font-weight:700;font-size:.9rem;text-decoration:none;color:var(--on-variant);transition:background .2s var(--ease)}
.lang a:hover{background:var(--state)}
.lang a[aria-current="true"]{background:var(--surface);color:var(--on-surface)}
.phead{background:var(--primary-c);color:var(--on-primary-c);border-radius:var(--r-xl) var(--r-xl) var(--r-xl) var(--r-s);padding:clamp(24px,4vw,64px)}
.phead h1{font-size:clamp(2.2rem,4.4vw,4.6rem);font-weight:700;letter-spacing:-.03em;margin-bottom:var(--s4)}
.phead p{font-size:clamp(1.05rem,1.3vw,1.35rem);max-width:36em}
.gallery{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,420px),1fr));gap:var(--s3)}
.gallery figure{margin:0;border-radius:var(--r-l);overflow:hidden;background:var(--sc-high)}
.gallery figure:nth-child(odd){border-radius:var(--r-xl) var(--r-l) var(--r-l) var(--r-l)}
.gallery img{width:100%;aspect-ratio:4/3;object-fit:cover}
html{scrollbar-width:thin;scrollbar-color:light-dark(rgb(20 40 90 / .28),rgb(255 255 255 / .26)) transparent;scrollbar-gutter:stable}
.help{display:flex;flex-wrap:wrap;align-items:center;gap:var(--s3) var(--s5);margin-top:var(--s3);padding:var(--s5) var(--s6);background:var(--primary-c);color:var(--on-primary-c);border-radius:var(--r-s) var(--r-l) var(--r-l) var(--r-l)}
.help p{margin:0 auto 0 0;font-size:1.25rem;font-weight:700}
.help b{display:block;margin-bottom:var(--s1);font-size:.9rem;color:var(--primary)}
.rsup{display:grid;grid-template-columns:minmax(0,5fr) minmax(0,7fr);gap:var(--s6);align-items:stretch}
.page{padding-bottom:var(--s5)}
.foot{padding:var(--s5) var(--s2) 0;font-size:.95rem}
.foot-grid{display:grid;grid-template-columns:1fr auto;column-gap:96px;align-items:center;gap:var(--s6);padding-top:var(--s5);border-top:1px solid var(--outline-v)}
.f-col{display:grid;align-content:start;line-height:1.7}
.f-col h2{font:700 1.05rem "Schibsted Grotesk",sans-serif;color:var(--on-surface);margin-bottom:var(--s2);line-height:1.3}
.f-brand b{font:700 1.05rem "Schibsted Grotesk",sans-serif;color:var(--on-surface);margin-bottom:var(--s2);line-height:1.3}
.f-col p{margin:0;line-height:1.6}
.f-col a{color:var(--on-variant);text-decoration:none;width:max-content}
.f-end{grid-column:2;text-align:right;display:grid;gap:var(--s1);justify-items:end}
.f-end h2{font:700 1.05rem "Schibsted Grotesk",sans-serif;color:var(--on-surface);margin:0 0 var(--s1);line-height:1.3}
.f-end a{color:var(--on-variant);text-decoration:none}
.f-end a:hover{color:var(--on-surface);text-decoration:underline;text-underline-offset:3px}
.f-end nav{font-size:1.05rem;line-height:1.7;color:var(--on-variant)}
.f-end p{margin:0;font-size:.8rem;line-height:1.5}
.f-note{opacity:.75}
.f-ct{margin-top:0!important}
.f-brand p+p{margin-top:var(--s3)}
.f-col a:hover{color:var(--on-surface);text-decoration:underline;text-underline-offset:3px}
.dlcard{min-height:0}
.rs-l{display:grid;grid-template-rows:auto 1fr;gap:var(--s5)}
.rs-l h2{font-size:clamp(1.8rem,3.2vw,3.2rem);letter-spacing:-.02em}
.dlcard .tv{grid-column:1;grid-row:1}
.dlcard>div{display:contents}
.dlcard h3{grid-column:2;grid-row:1;margin:0;padding-left:var(--s4);border-left:2px solid currentColor;line-height:1.1}
.dlcard p{grid-column:1/3;grid-row:2}
.dlcard .btn{grid-column:3;grid-row:1/3}
.dlcard h3{font-size:clamp(1.4rem,1.7vw,1.7rem);margin-bottom:var(--s2)}
.dlcard p{font-size:1.15rem;line-height:1.5;max-width:46ch}
.dlcard .btn{justify-self:end;justify-content:center;min-width:clamp(230px,17vw,280px);min-height:56px;padding:0 var(--s5);font-size:1.05rem;white-space:nowrap}
.steps{list-style:none;margin:0;padding:0;display:grid;gap:var(--s2);align-content:stretch;grid-auto-rows:1fr}
.steps li{display:grid;grid-template-columns:56px 1fr;gap:var(--s4);align-items:center;padding:var(--s3) var(--s5);background:var(--sc-high);border-radius:var(--r-l)}
.steps b{display:grid;place-items:center;width:56px;height:56px;border-radius:50%;background:var(--primary);color:var(--on-primary);font:700 1.5rem "Schibsted Grotesk",sans-serif}
.steps h3{font-size:1.4rem;margin-bottom:var(--s1)}
.steps p{font-size:1.15rem;color:var(--on-variant)}
.dl{display:grid;grid-template-columns:1fr;grid-template-rows:1fr 1fr;gap:var(--s3)}
.dlcard{display:grid;gap:var(--s4);grid-template-columns:auto minmax(0,1fr) auto;grid-template-rows:auto auto;align-content:center;align-items:center;gap:var(--s3) var(--s6);padding:var(--s5) var(--s6);text-decoration:none;border-radius:var(--r-l)}
.dlcard.a{background:var(--secondary-c);color:var(--on-secondary-c)}
.dlcard.b{background:var(--tertiary-c);color:var(--on-tertiary-c)}
.dlcard .tv{justify-self:start;width:clamp(170px,13vw,210px);height:auto;fill:currentColor}
.gallery figcaption{padding:var(--s4) var(--s5);font-weight:700}
.tw{display:grid}.tw>*{grid-area:1/1}.tw>[aria-hidden]{visibility:hidden}
.links{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,250px),1fr));gap:var(--s3)}
.lk{display:grid;gap:var(--s1);text-align:center;padding:var(--s5) var(--s6);background:var(--sc-high);border-radius:var(--r-l);text-decoration:none;transition:background .2s}
.lk i{display:block;flex:1;height:100%;background:var(--m) center/contain no-repeat}.lr{display:flex;align-items:center;justify-content:center;gap:var(--s3);height:56px;margin-bottom:var(--s2)}:root[data-theme=dark] .lk i.dv{background-image:var(--md)}.lk i.sy{flex:none;width:56px}.lk i.sy+b{margin:0}:root[data-theme=dark] .lk i.dk{filter:brightness(0) invert(1)}:root[data-theme=dark] .lk i.lb{filter:brightness(1.7)}.lg{display:grid;grid-template-columns:minmax(0,3fr) minmax(0,9fr);gap:var(--s4) var(--s6);align-items:start;padding:var(--s6) 0;border-top:1px solid var(--outline-v)}.lg:first-child{border-top:0;padding-top:0}.lg:last-child{padding-bottom:0}.lg-h h2{font-size:clamp(1.5rem,2vw,2rem);margin-bottom:var(--s2)}.lg-h p{color:var(--on-variant);font-size:1.1rem}.lg .links{grid-template-columns:repeat(4,minmax(0,1fr))}.lg .lk{padding:var(--s6) var(--s5)}.lg .lr{height:72px}.phead.x{display:grid;grid-template-columns:minmax(0,1fr) auto;align-items:center;gap:var(--s6);padding:clamp(20px,2.2vw,40px) clamp(24px,4vw,64px)}.url{font:700 clamp(1.1rem,2vw,2.4rem)/1 "Cascadia Mono","JetBrains Mono",Consolas,monospace;width:34ch;box-sizing:content-box;padding:.7em .9em;border:2px solid color-mix(in srgb,var(--on-primary-c) 45%,transparent);border-radius:var(--r-l);white-space:nowrap;overflow:hidden;color:var(--on-primary-c);user-select:none;pointer-events:none}.url .u-s{opacity:.6}.url .u-t{display:inline-block;color:var(--tertiary)}.url .u-c{display:inline-block;width:.6ch;height:1em;margin-left:2px;background:currentColor;vertical-align:-.12em;animation:blink 1s steps(1) infinite}@keyframes blink{50%{opacity:0}}@media(prefers-reduced-motion:reduce){.url .u-c{animation:none}}.card[id],.svc-box[id]{scroll-margin-top:110px}.card h2{font-size:clamp(1.6rem,2.2vw,2.2rem);margin-bottom:var(--s4)}.card .lead{color:var(--on-variant);font-size:1.15rem;margin-bottom:var(--s3)}#data .team{gap:var(--s4)}.prose{columns:2;column-gap:var(--s7)}.prose p{break-inside:avoid;margin:0 0 var(--s4);font-size:1.15rem;line-height:1.6}.pair{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:var(--s4)}.pair .card{display:block}.tl{list-style:none;padding:0;margin:0;display:grid;gap:var(--s2)}.tl li{background:var(--sc-high);border-radius:var(--r-s);padding:var(--s3) var(--s4);font-size:1.1rem}.svc{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));grid-template-rows:auto auto;gap:var(--s4);align-items:stretch}.svc-col{display:contents}#svc{grid-area:1/1}#retail{grid-area:2/1}#know{grid-area:1/2/3/2}.svc-box{background:var(--sc-high);border-radius:var(--r-l);padding:var(--s5) var(--s6)}.svc-box h3{font-size:clamp(1.3rem,1.7vw,1.7rem);margin-bottom:var(--s3);text-transform:none}.nl,.nl ul{margin:0;padding-left:1.2em}.nl li{margin-bottom:var(--s1)}.nl>li>b{font-weight:700}.nl ul{margin:var(--s1) 0 var(--s2);color:var(--on-variant)}.person p{margin:0 0 var(--s2)}.person ul{margin-bottom:var(--s3)}.phead.ab{grid-template-columns:minmax(0,5fr) minmax(0,7fr)}.tl-art{justify-self:end;max-width:100%}.tl-art pre{margin:0;font:700 clamp(10px,1vw,20px)/1.55 "Cascadia Mono","JetBrains Mono",Consolas,monospace;color:var(--on-primary-c);white-space:pre;overflow:hidden;user-select:none}.jump{display:grid;grid-template-columns:minmax(0,1fr);align-items:center;gap:var(--s5);background:var(--sc);border-radius:var(--r-l);padding:var(--s4) var(--s5)}.jump-l{font-weight:700;color:var(--on-variant);white-space:nowrap}.jump-l{display:flex;align-items:center;gap:var(--s2)}.jump-c .twin>div{display:grid;grid-template-columns:repeat(8,minmax(0,1fr));gap:var(--s2)}.jump-c a{display:flex;align-items:center;justify-content:center;text-align:center;min-height:3.4em;white-space:nowrap;padding:var(--s2) var(--s2);border-radius:var(--r-s);background:var(--sc-high);color:inherit;text-decoration:none;font-weight:700;font-size:.95rem;line-height:1.25;transition:background .2s}.jump-c a:hover{background:var(--primary-c);color:var(--on-primary-c)}.team.exp .person{padding-bottom:var(--s3)}.team.exp .person>.twin:last-of-type ul{margin-bottom:0}.person .pm{margin:var(--s1) 0 0}.person .pm a{color:var(--primary);font-weight:700}.team.exp{grid-template-rows:repeat(4,auto)}.team.exp .person{grid-row:span 4}.mail-ic{position:absolute;top:var(--s4);right:var(--s4);display:grid;place-items:center;width:40px;height:40px;border-radius:50%;background:var(--primary-c);color:var(--on-primary-c)}.mail-ic:hover{background:var(--primary);color:var(--on-primary,#fff)}.person{position:relative}.person .ph{display:flex;align-items:center;gap:var(--s4);margin-bottom:var(--s4)}.person img{width:96px;height:96px;object-position:center;margin:0}.team{grid-template-rows:repeat(5,auto)}.person{display:grid;grid-row:span 5;padding-bottom:var(--s6);grid-template-rows:subgrid;row-gap:0;align-content:start}.person .ph{margin-bottom:var(--s4)}.person>ul{margin:0}.person .sp{margin:var(--s2) 0 var(--s1)}.person .twin ul{margin:0 0 var(--s2)}.person>.twin:nth-child(2) ul{margin-bottom:0}.person .btn-mail{display:block;text-align:center;background:var(--primary);color:var(--on-primary,#fff);text-decoration:none;padding:var(--s3) var(--s5);border-radius:999px;font-weight:700}.person .since{color:var(--primary);font-weight:700;margin:0}.pgal{display:flex;flex-wrap:wrap;gap:var(--s3)}.pgal::after{content:'';flex-grow:10000}.ph-i{display:block;flex:calc(var(--r)*100) 1 calc(var(--r)*260px);border-radius:var(--r-s);overflow:hidden;background:var(--sc-high);line-height:0}.ph-i img{width:100%;height:auto;transition:transform .3s}.ph-i:hover img{transform:scale(1.03)}.lb{border:0;padding:0;background:transparent;max-width:min(92vw,1100px);max-height:92vh;overflow:visible}.lb::backdrop{background:rgba(0,0,0,.85)}.lb img{display:block;max-width:100%;max-height:88vh;border-radius:var(--r-s)}.lb button{position:absolute;top:-14px;right:-14px;width:44px;height:44px;border-radius:50%;border:0;background:var(--primary);color:var(--on-primary,#fff);font-size:1.6rem;cursor:pointer}.phead.x{min-height:11.05vw}.phead.pj{padding-top:6px;padding-bottom:6px}.mon-w{justify-self:end;align-self:center}.mon{display:block;width:calc(45.346vw - 50.0px);height:auto;color:var(--on-primary-c)}.mon .sc,.mon .layer{opacity:0;transition:opacity .5s}.mon .sc.on,.mon .layer.on{opacity:1}.mon .bl{transition:opacity .15s}.cgrid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:var(--s4)}.cc{display:flex;flex-direction:column;align-items:flex-start;gap:var(--s3);background:var(--sc-high);border-radius:var(--r-xl);padding:var(--s7) var(--s6)}.ci{width:88px;height:88px;padding:18px;border-radius:50%;background:var(--primary-c);color:var(--on-primary-c);box-sizing:border-box}.cc h2{font-size:clamp(1.3rem,1.6vw,1.7rem);margin:var(--s3) 0 0;color:var(--on-variant)}.cv{font:700 clamp(1.4rem,1.9vw,2.1rem)/1.25 "Schibsted Grotesk",sans-serif;margin:0;color:inherit;text-decoration:none;overflow-wrap:anywhere}a.cv:hover{color:var(--primary)}.cc .btn{margin-top:auto;align-self:stretch}.cc .btn .twin{justify-items:center}.ctart{display:block;width:calc(45.346vw - 50px);height:auto}.ctart .pl{animation:ctp 3s linear infinite}@keyframes ctp{from{stroke-dashoffset:0}to{stroke-dashoffset:-100}}.ctart .rg{animation:ctr 2.4s ease-in-out infinite}.ctart .rg:nth-child(2){animation-delay:.3s}@keyframes ctr{0%,100%{opacity:.15}40%{opacity:1}}@media(prefers-reduced-motion:reduce){.ctart .pl,.ctart .rg{animation:none}.ctart .pl{display:none}}
.page{min-height:100dvh;display:flex;flex-direction:column;box-sizing:border-box}main{flex:1 0 auto;align-content:start}.cgrid{grid-template-columns:minmax(0,1fr) minmax(0,1fr) minmax(0,1.7fr)}.mp{position:relative;flex:1;align-self:stretch;min-height:300px;margin-top:var(--s2);border-radius:var(--r-l);overflow:hidden;background:url(../img/map-preview-blur.jpg) center/cover}.mp iframe{position:absolute;inset:0;width:100%;height:100%;border:0}.mp-c{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:var(--s3);padding:var(--s5);text-align:center;background:color-mix(in srgb,var(--surface) 55%,transparent)}.mp-c b{font:700 1.3rem "Schibsted Grotesk",sans-serif}.mp-c p{margin:0;max-width:52ch;font-size:.95rem;line-height:1.5;color:var(--on-variant)}.mp-c a{color:var(--primary);font-weight:700}.mp-c .twin{justify-items:center}
.cm{position:relative;padding:0;min-height:520px;overflow:hidden;background:var(--sc-high);gap:0}.cm .mp{flex:1;margin:0;min-height:0;border-radius:0}.mb{position:absolute;left:0;right:0;bottom:0;z-index:2;padding:var(--s5) var(--s6) var(--s7);display:flex;flex-direction:column}.mb .btn{width:100%}.cm .mp-c{padding-bottom:calc(var(--s7) + 56px + var(--s4))}.cm [hidden]{display:none}.ad{order:-1;align-self:stretch;display:flex;align-items:center;justify-content:space-between;gap:var(--s5);padding:var(--s5) var(--s6)}.ad .al{display:flex;align-items:center;gap:var(--s4)}.ad .ci{width:64px;height:64px;padding:13px}.ad h2{margin:0}.ad p{margin:0;text-align:right;font-size:1.2rem;line-height:1.45;color:inherit}
.tt *,.tt *::before,.tt *::after{transition:none!important}
.legal{max-width:none}.legal h2{font-size:1.4rem;margin:var(--s7) 0 var(--s3)}.legal h3{font-size:1.1rem;margin:var(--s5) 0 var(--s2)}.legal p,.legal li{font-size:1rem;line-height:1.6;max-width:115ch;margin:0 0 var(--s3)}.legal ul{margin:0 0 var(--s4);padding-left:1.4em}.legal>:first-child{margin-top:0}
.lk b{font:700 1.3rem "Schibsted Grotesk",sans-serif}.lk span{color:var(--on-variant)}
.lk:hover{background:var(--primary-c);color:var(--on-primary-c)}.lk:hover span{color:inherit}
.twin{display:grid}.twin>*{grid-area:1/1}.twin>[aria-hidden]{visibility:hidden}
.groups{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:var(--s3)}
.group{padding:clamp(20px,2.2vw,36px);border-radius:var(--r-xl) var(--r-s) var(--r-xl) var(--r-xl)}
.group:nth-child(2){border-radius:var(--r-s) var(--r-xl) var(--r-xl) var(--r-xl)}
.group:nth-child(3){border-radius:var(--r-xl) var(--r-xl) var(--r-s) var(--r-xl)}
.group h3{font-size:clamp(1.5rem,2vw,2rem);margin-bottom:var(--s2)}
.group .intro{font-size:1.15rem;font-weight:700;margin-bottom:var(--s5)}
.g1{background:var(--sc-high)}.g2{background:var(--secondary-c);color:var(--on-secondary-c)}.g3{background:var(--tertiary-c);color:var(--on-tertiary-c)}
.checks{list-style:none;margin:0;padding:0;display:grid;gap:var(--s4)}
.checks li{position:relative;padding-left:var(--s7);font-size:1.15rem;line-height:1.45}
.checks li::before{content:"";position:absolute;left:var(--s3);top:.2em;width:.45em;height:.85em;border:solid currentColor;border-width:0 3px 3px 0;transform:rotate(45deg)}
@media (max-width:980px){.groups,.rsup,.dl{grid-template-columns:1fr}}
'''
BOX = ('.dlcard{', '.hero{', '.phead{', '.card{', '.group{', '.tile{', '.person{', '.contact{', '.gallery figure{')
css = '\n'.join(re.sub(r'border-radius:[^;}]*', 'border-radius:var(--r-l)', l) if l.startswith(BOX) else l
                for l in css.split('\n') if not l.startswith(('.group:nth-child', '.gallery figure:nth-child', '.fab')))
css += open('_mobile.css', encoding='utf-8').read()
open('site.css', 'w', encoding='utf-8').write(css.strip() + '\n')

# ---------- shared JS ----------
body_js = src.rsplit('<script>', 1)[1].split('</script>')[0]
a = body_js.index('/* the logo as animated')
open('art.js', 'w', encoding='utf-8').write(body_js[a:].replace('\nlabel();', '').strip() + '\n')
site_js = body_js[:a].replace('art.colors()', "typeof art!=='undefined'&&art.colors()").strip()
site_js = re.sub(r'function label\(\)\{.*?\}\n',
    "function label(){const de=root.lang==='de',light=root.dataset.theme==='light';btn.setAttribute('aria-label',de?(light?'Zum dunklen Design wechseln':'Zum hellen Design wechseln'):(light?'Switch to dark theme':'Switch to light theme'))}\n",
    site_js, count=1, flags=re.S)
site_js += "\nlabel();\n/* language switch: remember the choice and keep the scroll position so the page does not jump */\ndocument.querySelectorAll('.lang a').forEach(a=>a.addEventListener('click',()=>{try{localStorage.setItem('ics-lang',a.lang);sessionStorage.setItem('ics-scroll',scrollY)}catch(e){}}));\ntry{const y=sessionStorage.getItem('ics-scroll');if(y!==null){sessionStorage.removeItem('ics-scroll');scrollTo({top:+y,behavior:'instant'})}}catch(e){}\n"
assert 'function setTheme(t,save){root.dataset.theme=t;' in site_js
site_js = site_js.replace('function setTheme(t,save){root.dataset.theme=t;', "function setTheme(t,save){root.classList.add('tt');root.dataset.theme=t;setTimeout(()=>root.classList.remove('tt'),60);")
open('site.js', 'w', encoding='utf-8').write(site_js)

TVSYM = open('_tv_symbol.txt', encoding='utf-8').read().replace('{', '{{').replace('}', '}}')

# ---------- texts ----------
T = {
'en': dict(
  nav=[('index','Home'),('ueber-uns','About us'),('projekte','Projects'),('links','Links')], cta='Get in touch', call='Call', skip='Skip to content',
  logo='ICS, Innovative Computersysteme, since 1989', home='ICS Innovative Computersysteme, home', menu='Main menu', langlabel='Language',
  addr='Stadlergutweg 46/2, A-4040 Linz', vat='VAT ID', f_co='Company', f_legal='Legal', f_since='Since 1989', f_l1u='impressum', f_l2u='datenschutz', f_nav='Pages', f_ct='Contact', f_l1='Legal notice', f_l2='Privacy', f_note='All product and company names are trademarks of their respective owners.',
  legal='Legal notice · Privacy · All product and company names mentioned are trademarks of their respective owners. Your light/dark choice is stored in your browser only.',
  title_index='ICSnet | IT systems, networks and support in Linz', desc_index='ICS (Innovative Computer Systeme) plans, installs and maintains servers, networks and cabling for businesses in Linz. Since 1989.',
  h1='Servers, networks and support from a single source', lead='ICS plans, installs and looks after the IT of businesses in Linz. Since 1989, personally, from the first question to the finished solution.',
  art='ICS logo as animated ASCII art',
  s_h='What we do for you', s_p='From the cable to the server, from one source and with clear responsibility.',
  flow='', tabs_label='', t=['Planning &amp; service','Hardware &amp; software','Know-how'],
  intro=['We plan it, build it and look after it.','Computers, servers and software, ready to use.','Experience with the systems you use every day.'],
  help_q='Not sure what you need? Call us, we are happy to advise you.',
  p=[['Project engineering: analysis, planning, implementation, acceptance','Installation, commissioning and system service','Planning and acceptance of structured cabling','Risk analysis, failure simulation and training','Customer care, consulting and training'],
     ['Brand-name PCs and server systems from leading manufacturers','Custom-configured, fault-tolerant servers','Network and cabling components','Standard, communication and internet software','UPS, backup, firewall, virus wall and VPN'],
     ['Windows Server and client, Exchange, IIS, SQL Server','Internet and site-to-site connections','Backup with automatic restore tests','Phone systems for small and medium-sized businesses','Network planning, documentation and emergency plans']],
  r_h='Remote support', r_p='We help you on your own screen, without a visit. We only connect once you approve the session.',
  steps=[('Call us','Tell us you need help. We will guide you.'),('Open the download','Click "Download" next to QuickSupport and start the file.'),('Tell us the ID','Read the number on your screen to us. We connect once you allow it.')],
  dl='Download',
  qs='QuickSupport', qs_p='For quick help, once. Start it, tell us the ID, done.', qs_art='[You] <──────> [ICS]',
  host='Host', host_p='For computers we are allowed to access permanently, for example office PCs and servers.', host_art='[Your PC] <══════> [ICS]',
  title_team='About us | ICSnet', desc_team='Family business in Linz, founded in 1989: Martin, Andreas and Josef Außerwöger.',
  team_h='Who looks after you', team_p='A family business, founded in 1989.',
  people=[('martin5.jpg','Ing. Martin Außerwöger','Martin Außerwöger','Sole owner, technical director',['HTL telecommunications engineering, Linz / Leonding','With the company since 1995','Windows Server, security, phone systems'],'m.ausserwoeger@icsnet.at'),
          ('andreas.jpg','Andreas Ausserwöger','Andreas Ausserwöger','Technician',['Apprenticeship as IT technician','With the company since 2007','Implementation, troubleshooting, pilot installations'],'a.ausserwoeger@icsnet.at'),
          ('josef01.jpg','Ing. Josef Außerwöger','Josef Außerwöger','Company founder',['HTL mechanical engineering, Linz','13 years of industrial experience','Server products, system engineering, routers'],'j.ausserwoeger@icsnet.at')],
  title_links='Links | ICSnet', desc_links='Partners of ICS and the manufacturers behind the products ICS installs and supports.', links_h='Links', links_p='Our partners and the manufacturers behind the products we install and support.', lk_cats={'hw':('Hardware','Servers, PCs and notebooks'),'sw':('Software & backup','Operating systems, data backup and business software'),'sec':('IT security','Firewalls and virus protection for networks and PCs'),'tel':('Telephony','Phone systems for small and medium businesses')}, links_art='Web addresses of our partners and manufacturers, changing every few seconds', lk_pd='Services we use ourselves and recommend.',  links_m='Manufacturers', f_partner='Partners', p_host='Web hosting', p_sms='Text messaging', p_race='Racing and computing', title_proj='Projects | ICSnet', desc_proj='A look at network cabinets and cabling that ICS has built in Linz.', proj_h='Projects', proj_p='Click a photo to enlarge it.',
  figs=[('patchpanels.jpg','Patch panel with green and yellow network cables','Patch panels'),('verteilerschrank.jpg','Open distribution cabinet with grey patch cables','Distribution cabinet'),
        ('verkabelung_hinten.jpg','Cabling at the back of a network cabinet','Cabling'),('usv_leiste_hinten.jpg','UPS and power strip at the back of a cabinet','UPS and power supply')],
  title_contact='Contact | ICSnet', desc_contact='ICS, Ing. Martin Außerwöger, Stadlergutweg 46/2, 4040 Linz. Phone +43 732 700680-0, office@icsnet.at.',
  c_h='Contact', c_p='Calling is the fastest way. We reply personally.', c_big='We look forward to your call', ct=('Phone','Email','Visit us'), cb=('Call now','Write an email',''), mp=('Show the map','The map is provided by Google Maps. Loading it connects your browser to Google and may set cookies. Google’s <a href="https://policies.google.com/terms?hl=en" target="_blank" rel="noopener">Terms of Service</a> and <a href="https://policies.google.com/privacy?hl=en" target="_blank" rel="noopener">Privacy Policy</a> apply.','I agree, load the map','Open in Google Maps')),
'de': dict(
  nav=[('index','Start'),('ueber-uns','Über uns'),('projekte','Projekte'),('links','Links')], cta='Kontakt aufnehmen', call='Anrufen', skip='Zum Inhalt springen',
  logo='ICS, Innovative Computersysteme, seit 1989', home='ICS Innovative Computersysteme, Startseite', menu='Hauptmenü', langlabel='Sprache',
  addr='Stadlergutweg 46/2, A-4040 Linz', vat='UID', f_co='Unternehmen', f_legal='Rechtliches', f_since='Seit 1989', f_l1u='impressum', f_l2u='datenschutz', f_nav='Seiten', f_ct='Kontakt', f_l1='Impressum', f_l2='Datenschutz', f_note='Alle erwähnten Produkt- und Firmennamen sind Marken der jeweiligen Eigentümer.',
  legal='Impressum · Datenschutz · Alle erwähnten Produkt- und Firmennamen sind Marken der jeweiligen Eigentümer. Das gewählte Design (hell/dunkel) wird nur in Ihrem Browser gespeichert.',
  title_index='ICSnet | IT-Systeme, Netzwerke und Support in Linz', desc_index='ICS (Innovative Computer Systeme) plant, installiert und betreut Server, Netzwerke und Verkabelung für Unternehmen in Linz. Seit 1989.',
  h1='Server, Netzwerke und Support aus einer Hand', lead='ICS plant, installiert und betreut die IT von Unternehmen in Linz. Seit 1989, persönlich, von der Problemstellung bis zur Lösung.',
  art='ICS-Logo als animierte ASCII-Grafik',
  s_h='Was wir für Sie tun', s_p='Vom Kabel bis zum Server, aus einer Hand und mit klarer Verantwortung.',
  flow='', tabs_label='', t=['Planung &amp; Service','Hardware &amp; Software','Know-how'],
  intro=['Wir planen, bauen und betreuen.','Computer, Server und Software, fertig eingerichtet.','Erfahrung mit den Systemen, die Sie täglich nutzen.'],
  help_q='Nicht sicher, was Sie brauchen? Rufen Sie uns an, wir beraten Sie gern.',
  p=[['Projekt-Engineering: Analyse, Planung, Realisierung, Abnahme','Installation, Inbetriebnahme und Systemservice','Planung und Abnahme strukturierter Verkabelung','Risikoanalysen, Störfallsimulation und -training','Kundenbetreuung, Beratung und Schulung'],
     ['Marken-PCs und Serversysteme führender Hersteller','Kundenspezifisch konfigurierte, fehlertolerante Server','Netzwerk- und Verkabelungskomponenten','Standard-, Kommunikations- und Internet-Software','USV, Backup, Firewall, Viruswall und VPN'],
     ['Windows Server und Client, Exchange, IIS, SQL Server','Internet- und Standortverbindungen','Backup mit automatischen Restore-Tests','Telefonanlagen für kleine und mittlere Unternehmen','Netzwerkplanung, Dokumentation und Notfallkonzepte']],
  r_h='Fernwartung', r_p='Wir helfen Ihnen direkt an Ihrem Bildschirm, ohne Besuch. Wir verbinden uns erst, wenn Sie die Sitzung freigeben.',
  steps=[('Rufen Sie uns an','Sagen Sie uns, dass Sie Hilfe brauchen. Wir führen Sie durch.'),('Download öffnen','Klicken Sie bei QuickSupport auf „Download“ und starten Sie die Datei.'),('ID durchgeben','Lesen Sie uns die Nummer auf Ihrem Bildschirm vor. Wir verbinden uns, sobald Sie zustimmen.')],
  dl='Download',
  qs='QuickSupport', qs_p='Für schnelle Hilfe, einmalig. Starten, ID durchgeben, fertig.', qs_art='[Sie] <──────> [ICS]',
  host='Host', host_p='Für Rechner, auf die wir dauerhaft zugreifen dürfen, zum Beispiel Büro-PCs und Server.', host_art='[Ihr PC] <══════> [ICS]',
  title_team='Über uns | ICSnet', desc_team='Familienunternehmen in Linz, gegründet 1989: Martin, Andreas und Josef Außerwöger.',
  team_h='Wer Sie betreut', team_p='Ein Familienunternehmen, gegründet 1989.',
  people=[('martin5.jpg','Ing. Martin Außerwöger','Martin Außerwöger','Alleininhaber, technischer Leiter',['HTL Nachrichtentechnik, Linz / Leonding','Im Unternehmen seit 1995','Windows Server, Sicherheit, Telefonanlagen'],'m.ausserwoeger@icsnet.at'),
          ('andreas.jpg','Andreas Ausserwöger','Andreas Ausserwöger','Techniker',['Lehre als EDV-Techniker','Im Unternehmen seit 2007','Implementierung, Fehlersuche, Pilotinstallationen'],'a.ausserwoeger@icsnet.at'),
          ('josef01.jpg','Ing. Josef Außerwöger','Josef Außerwöger','Firmengründer',['HTL Maschinenbau, Linz','13 Jahre Industrieerfahrung','Server-Produkte, System-Engineering, Router'],'j.ausserwoeger@icsnet.at')],
  title_links='Links | ICSnet', desc_links='Partner von ICS und die Hersteller der Produkte, die ICS einsetzt und betreut.', links_h='Links', links_p='Unsere Partner und die Hersteller der Produkte, die wir einsetzen und betreuen.', lk_cats={'hw':('Hardware','Server, PCs und Notebooks'),'sw':('Software & Datensicherung','Betriebssysteme, Datensicherung und Branchensoftware'),'sec':('IT-Sicherheit','Firewalls und Virenschutz für Netzwerke und PCs'),'tel':('Telefonie','Telefonanlagen für kleine und mittlere Unternehmen')}, links_art='Webadressen unserer Partner und Hersteller, die sich alle paar Sekunden ändern', lk_pd='Dienste, die wir selbst nutzen und empfehlen.',  links_m='Hersteller', f_partner='Partner', p_host='Webhosting', p_sms='SMS-Versand', p_race='Racing und Computing', title_proj='Projekte | ICSnet', desc_proj='Einblicke in Netzwerkschränke und Verkabelung, die ICS in Linz umgesetzt hat.', proj_h='Projekte', proj_p='Foto anklicken zum Vergrößern.',
  figs=[('patchpanels.jpg','Patchpanel mit grünen und gelben Netzwerkkabeln','Patchpanels'),('verteilerschrank.jpg','Offener Verteilerschrank mit grauen Patchkabeln','Verteilerschrank'),
        ('verkabelung_hinten.jpg','Verkabelung an der Rückseite eines Netzwerkschranks','Verkabelung'),('usv_leiste_hinten.jpg','USV und Steckerleiste an der Rückseite eines Schranks','USV und Stromversorgung')],
  title_contact='Kontakt | ICSnet', desc_contact='ICS, Ing. Martin Außerwöger, Stadlergutweg 46/2, 4040 Linz. Telefon +43 732 700680-0, office@icsnet.at.',
  c_h='Kontakt', c_p='Anrufen ist der schnellste Weg. Wir melden uns persönlich.', c_big='Wir freuen uns auf Ihren Anruf', ct=('Telefon','E-Mail','Besuchen Sie uns'), cb=('Jetzt anrufen','E-Mail schreiben',''), mp=('Karte anzeigen','Die Karte stammt von Google Maps. Beim Laden verbindet sich Ihr Browser mit Google, und es können Cookies gesetzt werden. Es gelten die <a href="https://policies.google.com/terms?hl=de" target="_blank" rel="noopener">Nutzungsbedingungen</a> und die <a href="https://policies.google.com/privacy?hl=de" target="_blank" rel="noopener">Datenschutzerklärung</a> von Google.','Einverstanden, Karte laden','In Google Maps öffnen')),
}
PAGES = ['index', 'ueber-uns', 'projekte', 'links', 'kontakt', 'impressum', 'datenschutz']
# checked 2026-12-09; Compaq, ZyLAB and ScriptLogic dropped (company gone or renamed), AGFEO/LogInventory use their .de sites
DK = ('AGFEO',)  # dark-ink logo: shown white in dark mode
DV = {'Microsoft':'microsoft-dark.png','Fortinet':'fortinet-dark.svg','G DATA':'gdata-dark.svg','Hewlett Packard Enterprise':'hpe-dark.svg','Trend Micro':'trendmicro-dark.svg','LogInventory':'loginventory-dark.svg','Panda Security':'panda-dark.svg','AVG':'avg-dark.png'}  # dark-mode variants
SYM = ()  # mark only: show the name next to it
LOGO = {'HP':'hp.png','Hewlett Packard Enterprise':'hpe.svg','Fortinet':'fortinet.svg','Fujitsu':'fujitsu.svg','Microsoft':'microsoft.png','Veeam':'veeam.svg','Orlando':'orlando.png','Trend Micro':'trendmicro.svg','LogInventory':'loginventory.svg','AGFEO':'agfeo.svg','AVG':'avg.png','Panda Security':'panda.svg','G DATA':'gdata.svg','FullArmor':'fullarmor.png','World4You':'world4you.svg','WebSMS':'websms.svg','ICS Racing &amp; Computing':'icsracing.png'}
def cls(n):
    c = 'dk' if n in DK else 'dv' if n in DV else 'lb' if n=='FullArmor' else 'sy' if n in SYM else ''
    return f' class={c}' if c else ''
def md(n):
    return f';--md:url(../img/logos/{DV[n]})' if n in DV else ''
def nm(n):
    return f'<b>{n}</b>' if n in SYM else ''
MAKERS = [('HP', 'https://www.hp.com'), ('Hewlett Packard Enterprise', 'https://www.hpe.com'), ('Fortinet', 'https://www.fortinet.com'), ('Fujitsu', 'https://www.fujitsu.com'), ('Microsoft', 'https://www.microsoft.com'), ('Veeam', 'https://www.veeam.com'), ('Orlando', 'https://www.orlando.at'), ('Trend Micro', 'https://www.trendmicro.com'), ('LogInventory', 'https://www.loginventory.de'), ('AGFEO', 'https://www.agfeo.de'), ('AVG', 'https://www.avg.com'), ('Panda Security', 'https://www.pandasecurity.com'), ('G DATA', 'https://www.gdata.de'), ('FullArmor', 'https://www.fullarmor.com')]
PARTNERS = [('World4You', 'https://www.world4you.com/?affid=HF9FEBRZF9A', 'p_host'), ('WebSMS', 'https://partner.websms.com/ics/anmeldung-at', 'p_sms'), ('ICS Racing &amp; Computing', 'http://icsracing.at/', 'p_race')]
CAT = [('hw', ['HP','Hewlett Packard Enterprise','Fujitsu']), ('sw', ['Microsoft','Veeam','Orlando','LogInventory']), ('sec', ['Fortinet','Trend Micro','AVG','Panda Security','G DATA','FullArmor']), ('tel', ['AGFEO'])]

# German-language (Austrian where it exists) pages for the German site; checked 2026-12-09. Fujitsu and Trend Micro have no Austrian page, so Germany's is used; FullArmor is English only
DE_URLS = {'HP': 'https://www.hp.com/at-de/home.html', 'Hewlett Packard Enterprise': 'https://www.hpe.com/at/de/home.html', 'Fujitsu': 'https://global.fujitsu/de-de', 'Microsoft': 'https://www.microsoft.com/de-at/', 'Veeam': 'https://www.veeam.com/de/', 'Trend Micro': 'https://www.trendmicro.com/de_de/business.html', 'AVG': 'https://www.avg.com/de-de/homepage', 'Panda Security': 'https://www.pandasecurity.com/de/', 'Fortinet': 'https://www.fortinet.com/de'}
# English pages for the English site; Orlando and AGFEO have no English site, FullArmor is English only, Microsoft has no Austrian English page
EN_URLS = {'HP': 'https://www.hp.com/us-en/home.html', 'Hewlett Packard Enterprise': 'https://www.hpe.com/int/en/home.html', 'Fujitsu': 'https://global.fujitsu/en-global', 'Microsoft': 'https://www.microsoft.com/en-us/', 'LogInventory': 'https://www.loginventory.de/en/', 'Trend Micro': 'https://www.trendmicro.com/en_us/business.html', 'AVG': 'https://www.avg.com/en-ww/homepage', 'Panda Security': 'https://www.pandasecurity.com/en/', 'G DATA': 'https://www.gdata.de/en', 'World4You': 'https://www.world4you.com/en?affid=HF9FEBRZF9A'}
OTHER = {'en': 'de', 'de': 'en'}
FRAG = lambda s: s.replace('<', '&lt;').replace('>', '&gt;')
SZ = lambda cur, other: f'<span class="sz"><span>{cur}</span><span aria-hidden="true">{other}</span></span>'


def main_html(pg, t, lang):
    if pg == 'index':
        to = T[OTHER[lang]]
        def gbody(tt, i):
            return f'<h3>{tt["t"][i]}</h3><p class="intro">{tt["intro"][i]}</p><ul class="checks">' + ''.join(f'<li>{x}</li>' for x in tt['p'][i]) + '</ul>'
        # the other language is laid out invisibly in the same cell, so both languages give the box the same height
        groups = ''.join(f'<article class="group g{i+1}"><div class="twin"><div>{gbody(t, i)}</div><div aria-hidden="true" inert>{gbody(to, i)}</div></div></article>        ' for i in range(3))
        tw = lambda a, b: f'<span class="tw"><span>{a}</span><span aria-hidden="true">{b}</span></span>'
        steps = ''.join(f'<li><b>{i+1}</b><div class="twin"><div><h3>{h}</h3><p>{p}</p></div><div aria-hidden="true" inert><h3>{h2}</h3><p>{p2}</p></div></div></li>' for i, ((h, p), (h2, p2)) in enumerate(zip(t['steps'], to['steps'])))
        return f'''    <section class="hero">
      <div>
        <h1>{t['h1']}</h1>
        <p>{t['lead']}</p>
      </div>
      <div class="art">
        <canvas id="logo-art" role="img" aria-label="{t['art']}"></canvas>
        <span class="probe" id="pc-base" style="color:var(--on-primary-c)"></span>
        <span class="probe" id="pc-glow" style="color:var(--tertiary)"></span>
      </div>
    </section>

    <section class="card" id="leistungen">
      <div class="sect-h"><h2>{t['s_h']}</h2></div>
      <div class="groups">
        {groups.rstrip()}
      </div>
      <div class="help"><p><b>ICS</b>{t['help_q']}</p><a class="btn btn-fill" href="tel:+437327006800">+43 (732) 700680-0</a><a class="btn btn-tonal" href="mailto:office@icsnet.at">office@icsnet.at</a></div>
    </section>

    <svg width="0" height="0" style="position:absolute" aria-hidden="true"><symbol id="tv-logo" viewBox="0 0 830.73 111.33"><g fill="currentColor">{TVSYM}</g></symbol></svg>
    <section class="card" id="fernwartung">
      <div class="rsup">
        <div class="rs-l"><h2>{t['r_h']}</h2><ol class="steps">{steps}</ol></div>
        <div class="dl">
        <div class="dlcard a"><svg class="tv" viewBox="0 0 830.73 111.33" role="img" aria-label="TeamViewer"><use href="#tv-logo"/></svg><div><h3>{t['qs']}</h3><p>{tw(t['qs_p'], to['qs_p'])}</p></div><a class="btn btn-fill" href="http://get.teamviewer.com/icslinz" target="_blank" rel="noopener">{t['dl']} {t['qs']}</a></div>
        <div class="dlcard b"><svg class="tv" viewBox="0 0 830.73 111.33" role="img" aria-label="TeamViewer"><use href="#tv-logo"/></svg><div><h3>{t['host']}</h3><p>{tw(t['host_p'], to['host_p'])}</p></div><a class="btn btn-fill" href="http://get.teamviewer.com/icslinzhost" target="_blank" rel="noopener">{t['dl']} {t['host']}</a></div>
        </div>
      </div>
    </section>'''
    head = lambda h, p: f'    <section class="phead"><h1>{h}</h1><p>{p}</p></section>\n'
    if pg in ('impressum', 'datenschutz'):
        import _legal as L
        h = {'impressum': ('Legal notice', 'Impressum'), 'datenschutz': ('Privacy policy', 'Datenschutzerklärung')}[pg][lang == 'de']
        return f'    <section class="phead x"><h1>{h}</h1></section>' + chr(10) + '    <section class="card legal" lang="de">' + chr(10) + L.render(L.IMPRESSUM if pg == 'impressum' else L.DATENSCHUTZ) + chr(10) + '    </section>'
    if pg == 'ueber-uns':
        import _about as A
        cur, oth = A.render(lang), A.render(OTHER[lang])
        d, do = (A.DE if lang == 'de' else A.EN), (A.DE if OTHER[lang] == 'de' else A.EN)
        tw = lambda k: f'<div class="twin"><div>{cur[k]}</div><div aria-hidden="true" inert>{oth[k]}</div></div>'
        aria = {'de': 'Zeitleiste: 1989 gegründet, 1995 kommt Martin, 2007 kommt Andreas, bis heute', 'en': 'Timeline: founded in 1989, Martin joins in 1995, Andreas joins in 2007, up to today'}[lang]
        hd = (f'    <section class="phead x ab"><div><h1>{d["h1"]}</h1><p>{t["team_p"]}</p></div>'
              f'<div class="tl-art" role="img" aria-label="{aria}"><pre aria-hidden="true" id="tl"></pre></div></section>' + chr(10) +
              f'    <nav class="jump" aria-label="{d["toc_label"]}"><div class="jump-c">' + tw('toc') + '</div></nav>' + chr(10))
        box = lambda k, c: f'<section class="card" id="{k}">{cur[k] if k == "data" else tw(k)}</section>'
        return (hd + '    ' + box('ics', '') + chr(10) + '    ' + box('data', '') + chr(10) +
                '    <div class="pair">' + box('intent', '') + box('comp', '') + '</div>' + chr(10) +
                f'    <section class="card" id="what">{tw("what")}<div class="svc"><div class="svc-col"><div class="svc-box" id="svc">{tw("svc")}</div><div class="svc-box" id="retail">{tw("retail")}</div></div><div class="svc-box" id="know">{tw("know")}</div></div></section>')
    if pg == 'links':
        to = T[OTHER[lang]]
        URL = dict(MAKERS)
        if lang == 'de': URL.update(DE_URLS)
        if lang == 'en': URL.update(EN_URLS)
        dom = lambda u: u.split("//")[1].removeprefix("www.").split("/")[0]
        mk = lambda n, u, sub, rel: f'<a class="lk" href="{u}" target="_blank" rel="{rel}" aria-label="{n}"><div class="lr"><i{cls(n)} style="--m:url(../img/logos/{LOGO[n]}){md(n)}"></i>{nm(n)}</div><span>{sub}</span></a>'
        def grp(title, titleo, desc, desco, tiles):
            return (f'      <div class="lg"><div class="lg-h"><div class="twin"><div><h2>{title}</h2><p>{desc}</p></div><div aria-hidden="true" inert><h2>{titleo}</h2><p>{desco}</p></div></div></div>'
                    f'<div class="links">{tiles}</div></div>' + chr(10))
        out = grp(t['f_partner'], to['f_partner'], t['lk_pd'], to['lk_pd'], ''.join(mk(n, URL.get(n, u) if n == 'World4You' else u, t[k], 'noopener sponsored') for n, u, k in PARTNERS))
        for key, names in CAT:
            out += grp(t['lk_cats'][key][0], to['lk_cats'][key][0], t['lk_cats'][key][1], to['lk_cats'][key][1], ''.join(mk(n, URL[n], dom(URL[n]), 'noopener') for n in names))
        hd = (f'    <section class="phead x"><div><h1>{t["links_h"]}</h1><p>{t["links_p"]}</p></div>'
              f'<div class="url" role="img" aria-label="{t["links_art"]}"><span class="u-s">https://</span><span class="u-t"></span></div></section>' + chr(10))
        return hd + '    <section class="card">' + chr(10) + out.rstrip() + chr(10) + '    </section>'
    if pg == 'projekte':
        import _projects as P
        from PIL import Image
        k = 1 if lang == 'de' else 0
        items = ''
        for f, *alts in P.PHOTOS:
            w, h = Image.open(f'img/projects/{f}').size
            items += (f'<a class="ph-i" href="../img/projects/{f}" style="--r:{w / h:.4f}"><img src="../img/projects/{f}" alt="{alts[k]}" width="{w}" height="{h}" loading="lazy"></a>')
        aria = {'de': 'Ein Stapel Fotos, die Projektbilder wechseln', 'en': 'A stack of photo prints with changing project pictures'}[lang]
        hd = (f'    <section class="phead x ab pj"><div><h1>{t["proj_h"]}</h1><p>{t["proj_p"]}</p></div>'
              f'<div class="tl-art mon-w" role="img" aria-label="{aria}">' + open('_monitor.svg', encoding='utf-8').read() + '</div></section>' + chr(10))
        return (hd + '    <section class="card"><div class="pgal">' + items + '</div></section>' + chr(10) +
                '<dialog class="lb" id="lb"><img alt=""><button type="button" aria-label="' + ('Schließen' if lang == 'de' else 'Close') + '">×</button></dialog>')
    to = T[OTHER[lang]]
    tw2 = lambda i, k: f'<span class="twin"><span>{t[k][i]}</span><span aria-hidden="true" inert>{to[k][i]}</span></span>'
    ic = ['<path d="M-24 -26 C-30 -10 -10 26 22 30 L30 18 L16 8 L8 14 C0 10 -10 0 -14 -8 L-8 -16 L-18 -30Z"/>',
          '<rect x="-30" y="-20" width="60" height="40" rx="5"/><path d="M-28 -17 L0 6 L28 -17"/>',
          '<path d="M0 32 C-22 8 -24 -4 -24 -12 A24 24 0 0 1 24 -12 C24 -4 22 8 0 32Z"/><circle cy="-12" r="8"/>']
    vals = ['<a class="cv" href="tel:+437327006800">+43 (732) 700680-0</a>',
            '<a class="cv" href="mailto:office@icsnet.at">office@icsnet.at</a>',
            f'<p class="cv">Ing. Martin Außerwöger<br>Stadlergutweg 46/2<br>A-4040 Linz</p>']
    hrefs = ['tel:+437327006800', 'mailto:office@icsnet.at', 'https://www.openstreetmap.org/search?query=Stadlergutweg%2046%2F2%2C%204040%20Linz" target="_blank" rel="noopener']
    mp = lambda k: f'<span class="twin"><span>{t["mp"][k]}</span><span aria-hidden="true" inert>{to["mp"][k]}</span></span>'
    MAP = ('<div class="mp" id="mp"><div class="mp-c"><b>' + mp(0) + '</b><p>' + mp(1) + '</p></div></div>'
           '<div class="mb"><button type="button" class="btn btn-fill" id="mp-go">' + mp(2) + '</button>'
           '</div>'
           '<script>document.getElementById("mp-go").addEventListener("click",function(){var b=document.getElementById("mp"),f=document.createElement("iframe");f.src="' + MAPS_SRC + '";f.title="Google Maps";f.loading="lazy";f.referrerPolicy="strict-origin-when-cross-origin";f.allowFullscreen=true;b.textContent="";b.appendChild(f);this.parentNode.hidden=true})</script>')
    cards = ''.join(f'<article class="cc"><svg class="ci" viewBox="-40 -40 80 80" aria-hidden="true"><g fill="none" stroke="currentColor" stroke-width="5" stroke-linecap="round" stroke-linejoin="round" transform="scale(.9)">{ic[i]}</g></svg><h2>{tw2(i, "ct")}</h2>{vals[i]}' + f'<a class="btn btn-fill" href="{hrefs[i]}">{tw2(i, "cb")}</a></article>' for i in range(2))
    cards += ('<article class="cc cm">' + MAP + '<div class="ad"><div class="al"><svg class="ci" viewBox="-40 -40 80 80" aria-hidden="true"><g fill="none" stroke="currentColor" stroke-width="5" stroke-linecap="round" stroke-linejoin="round" transform="scale(.9)">' + ic[2] + '</g></svg><h2>' + tw2(2, "ct") + '</h2></div><p>Ing. Martin Außerwöger<br>Stadlergutweg 46/2, A-4040 Linz</p></div></article>')
    hd = (f'    <section class="phead x ab pj"><div><h1>{t["c_h"]}</h1><p>{t["c_p"]}</p></div>'
          f'<div class="tl-art mon-w" role="img" aria-label="{t["c_big"]}">' + open('_contact.svg', encoding='utf-8').read() + '</div></section>' + chr(10))
    return hd + '    <section class="cgrid">' + cards + '</section>'


MAPS_SRC = 'https://www.google.com/maps/embed?pb=!1m18!1m12!1m3!1d165.75522100338844!2d14.249396730688485!3d48.339699635880685!2m3!1f0!2f0!3f0!3m2!1i1024!2i768!4f13.1!3m3!1m2!1s0x4773998c6d75dacd%3A0x263b2209143e856e!2sICS%20-%20Ing.%20Martin%20Au%C3%9Ferw%C3%B6ger!5e0!3m2!1sen!2sat!4v1796847617916!5m2!1sen!2sat'
LINKS_JS = '''<script>
(function(){var D=%s,t=document.querySelector('.u-t'),i=Math.floor(Math.random()*D.length);if(!t)return;
t.textContent=D[i];
if(matchMedia('(prefers-reduced-motion: reduce)').matches||!t.animate)return;
/* every 2.6 s the address slides up and fades out, the next one rises in */
function step(){var o=t.animate([{transform:'none',opacity:1},{transform:'translateY(-45%%)',opacity:0}],{duration:320,easing:'ease-in'});
 o.onfinish=function(){i=(i+1)%%D.length;t.textContent=D[i];t.animate([{transform:'translateY(45%%)',opacity:0},{transform:'none',opacity:1}],{duration:380,easing:'ease-out'})}}
setInterval(step,2600)})();
</script>
''' % json.dumps([dom.split('//')[1].removeprefix('www.') if False else 'www.' + u.split('//')[1].removeprefix('www.').split('/')[0] for _, u in MAKERS] + ['www.' + u.split('//')[1].removeprefix('www.').split('/')[0] for _, u, _k in PARTNERS])


LAB = {'de': ['gegründet', 'Martin', 'Andreas', 'heute'], 'en': ['founded', 'Martin', 'Andreas', 'today']}
ABOUT_JS_T = r'''<script>
/* timeline 1989 to today: the line draws from the left, markers appear as it passes them, a > runs along it now and then */
(function(){var L=%s,pre=document.getElementById('tl');if(!pre)return;
var Y0=1989,Y1=new Date().getFullYear(),C=matchMedia('(max-width:760px)').matches?60:76,M=[[1989,L[0]],[1995,L[1]],[2007,L[2]],[Y1,L[3]]];
pre.style.setProperty('--c',C);function pos(y){return Math.round((y-Y0)/(Y1-Y0)*(C-1))}
var reduce=matchMedia('(prefers-reduced-motion: reduce)').matches,n=reduce?C:0,pulse=-1;
function build(){var a=[],b=[],c=[],i,k;for(i=0;i<C;i++){a.push(' ');b.push(i<=n?'-':' ');c.push(' ')}
 for(k=0;k<M.length;k++){var p=pos(M[k][0]);if(p>n)continue;b[p]='#';var y=String(M[k][0]),lab=M[k][1],s0=Math.min(p,C-Math.max(y.length,lab.length));for(i=0;i<y.length;i++)a[s0+i]=y[i];for(i=0;i<lab.length;i++)c[s0+i]=lab[i]}
 if(pulse>=0&&pulse<=n&&b[pulse]==='-')b[pulse]='>';
 pre.textContent=[a.join(''),b.join(''),c.join('')].join(String.fromCharCode(10))}
build();if(reduce)return;
function run(){var x=0,v=setInterval(function(){pulse=x++;build();if(x>=C){clearInterval(v);pulse=-1;build()}},22)}
var t=setInterval(function(){n+=1;build();if(n>=C-1){clearInterval(t);setInterval(run,4200)}},28)})();
</script>
'''

PROJ_JS = '''<script>
(function(){var d=document.getElementById('lb'),i=d.querySelector('img');
document.querySelectorAll('.ph-i').forEach(function(a){a.addEventListener('click',function(e){e.preventDefault();i.src=a.href;i.alt=a.querySelector('img').alt;d.showModal()})});
d.addEventListener('click',function(){d.close()})})();
</script>
'''

def page(lang, pg, out=None):
    t = T[lang]; o = OTHER[lang]; to = T[o]
    title, desc = {'index': (t['title_index'], t['desc_index']), 'ueber-uns': (t['title_team'], t['desc_team']),
                   'projekte': (t['title_proj'], t['desc_proj']), 'links': (t['title_links'], t['desc_links']), 'kontakt': (t['title_contact'], t['desc_contact']),
                   'impressum': (('Legal notice' if lang == 'en' else 'Impressum') + ' | ICSnet', 'ICS, Ing. Martin Außerwöger, Linz.'), 'datenschutz': (('Privacy' if lang == 'en' else 'Datenschutz') + ' | ICSnet', 'ICS, Ing. Martin Außerwöger, Linz.')}[pg]
    cur = ' aria-current="page"'
    nav = ''.join(f'<li><a href="{h}.html"{cur if h == pg else ""}>{SZ(n, n2)}</a></li>' for (h, n), (_, n2) in zip(t['nav'], to['nav'])) + f'<li class="nav-ct"><a href="kontakt.html"{cur if pg == "kontakt" else ""}>{SZ(t["f_ct"], to["f_ct"])}</a></li>'
    lang_sw = ''.join(f'<a lang="{l}" hreflang="{l}" href="../{l}/{pg}.html"' + (' aria-current="true"' if l == lang else '') + f'>{l.upper()}</a>' for l in ('de', 'en'))
    foot_nav = ''.join(f'<a href="{p}.html">{n}</a>' for p, n in t['nav']) 
    extra = '<script src="../art.js"></script>\n' if pg == 'index' else LINKS_JS if pg == 'links' else ABOUT_JS_T % json.dumps(LAB[lang]) if pg == 'ueber-uns' else PROJ_JS + '<script>' + open('_monitor.js', encoding='utf-8').read().replace('__LIST__', json.dumps([p[0] for p in __import__('_projects').PHOTOS])) + '</script>' + chr(10) if pg == 'projekte' else ''
    html = f'''<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="alternate" hreflang="en" href="../en/{pg}.html">
<link rel="alternate" hreflang="de" href="../de/{pg}.html">
<script>
/* set the saved theme before first paint; no saved choice = follow the system */
(function(){{var d=document.documentElement;d.classList.add('js');try{{var t=localStorage.getItem('ics-theme');if(t==='light'||t==='dark')d.dataset.theme=t}}catch(e){{}}
if(!d.dataset.theme)d.dataset.theme=matchMedia('(prefers-color-scheme: light)').matches?'light':'dark'}})();
</script>
<link rel="preload" href="../fonts/Lato-Regular.woff2" as="font" type="font/woff2" crossorigin><link rel="preload" href="../fonts/Lato-Bold.woff2" as="font" type="font/woff2" crossorigin><link rel="preload" href="../fonts/schibsted-grotesk-latin-700-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="../site.css">
</head>
<body>
<a class="skip" href="#main">{t['skip']}</a>
<div class="page">
  <header class="bar">
    <a class="logo" href="index.html" aria-label="{t['home']}"><img src="../img/logo-full.png" alt="{t['logo']}" width="600" height="272"></a>
    <nav aria-label="{t['menu']}"><ul>{nav}</ul></nav>
    <a class="btn btn-fill bar-cta" href="kontakt.html">{SZ(t['cta'], to['cta'])}</a>
    <div class="lang" role="group" aria-label="{t['langlabel']}">{lang_sw}</div>
    <button class="theme-btn" id="theme" type="button" aria-label="">
      <svg class="sun" viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/></svg>
      <svg class="moon" viewBox="0 0 24 24" aria-hidden="true"><path d="M21 12.8A9 9 0 1 1 11.2 3a7 7 0 0 0 9.8 9.8z"/></svg>
    </button>
  </header>
  <main id="main">
{main_html(pg, t, lang)}
  </main>
  <footer class="foot">
    <div class="foot-grid">
      <div class="f-col f-brand"><b>ICS – Innovative Computersysteme</b><p>Ing. Martin Außerwöger<br>{t['addr']}</p><p class="f-ct"><a href="tel:+437327006800">+43 (732) 700680-0</a> · <a href="mailto:office@icsnet.at">office@icsnet.at</a></p></div>
      <div class="f-end"><nav aria-label="{t['f_legal']}"><a href="{t['f_l1u']}.html">{t['f_l1']}</a> · <a href="{t['f_l2u']}.html">{t['f_l2']}</a></nav><p>© ICS · {t['f_since']} · {t['vat']} ATU72504257</p><p class="f-note">{t['f_note']}</p></div>
    </div>
  </footer>
</div>
<script src="../site.js"></script>
{extra}</body>
</html>
'''
    os.makedirs(lang, exist_ok=True)
    if out:
        html = html.replace(f'../{OTHER[lang]}/{pg}.html', f'../{OTHER[lang]}/{out}.html')
    open(f'{lang}/{out or pg}.html', 'w', encoding='utf-8').write(html)


for lang in T:
    for pg in PAGES:
        page(lang, pg)

# start redirect: saved choice, otherwise English for now (German browsers can be added once the German text is final)
open('index.html', 'w', encoding='utf-8').write('''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><title>ICSnet</title>
<meta http-equiv="refresh" content="0;url=en/index.html">
<script>var l='en';try{var s=localStorage.getItem('ics-lang');if(s==='de'||s==='en')l=s}catch(e){}location.replace(l+'/index.html')</script>
</head><body><a href="en/index.html">English</a> · <a href="de/index.html">Deutsch</a></body></html>
''')
