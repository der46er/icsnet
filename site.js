/* tabs */
const tabs=[...document.querySelectorAll('[role=tab]')];
function pick(t){tabs.forEach(b=>{const on=b===t;b.setAttribute('aria-selected',on);b.tabIndex=on?0:-1;document.getElementById(b.getAttribute('aria-controls')).hidden=!on});t.focus()}
tabs.forEach((b,i)=>{b.onclick=()=>pick(b);b.onkeydown=e=>{const d={ArrowRight:1,ArrowLeft:-1}[e.key];if(d){e.preventDefault();pick(tabs[(i+d+tabs.length)%tabs.length])}}});

/* theme switch: follows the system until the visitor picks one, then remembers it in localStorage */
const root=document.documentElement,btn=document.getElementById('theme'),mq=matchMedia('(prefers-color-scheme: light)');
function label(){const de=root.lang==='de',light=root.dataset.theme==='light';btn.setAttribute('aria-label',de?(light?'Zum dunklen Design wechseln':'Zum hellen Design wechseln'):(light?'Switch to dark theme':'Switch to light theme'))}
function setTheme(t,save){root.classList.add('tt');root.dataset.theme=t;setTimeout(()=>root.classList.remove('tt'),60);if(save)try{localStorage.setItem('ics-theme',t)}catch(e){}label();typeof art!=='undefined'&&art.colors()}
btn.onclick=()=>setTheme(root.dataset.theme==='light'?'dark':'light',true);
mq.onchange=e=>{let s=null;try{s=localStorage.getItem('ics-theme')}catch(x){}if(!s)setTheme(e.matches?'light':'dark',false)};
label();
/* language switch: remember the choice and keep the scroll position so the page does not jump */
document.querySelectorAll('.lang a').forEach(a=>a.addEventListener('click',()=>{try{localStorage.setItem('ics-lang',a.lang);sessionStorage.setItem('ics-scroll',scrollY)}catch(e){}}));
try{const y=sessionStorage.getItem('ics-scroll');if(y!==null){sessionStorage.removeItem('ics-scroll');scrollTo({top:+y,behavior:'instant'})}}catch(e){}
