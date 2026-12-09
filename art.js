/* the logo as animated ASCII art: it decodes in from the left, then a light-blue band sweeps across now and then */
const LOGO=`                            +#%%@@@@@@@@@@@%*
                         =#@@@@@%%%%%%%%%%@@@@-
                        #@@@%+-           =@@@*
                       #@@@+              #@@@-
                      -@@@*            -*@@@%=
                       %@@@%%%%%%%%%%%@@@@%*
                        +%@@@@@@@@@@@@%#*=

                     -+***************+:                         -=++********+++:           -=+*######*+=-
                   =%@@@@@@@@@@@@@@@@@@@=                 =+#%%@@@@@@@@@@@@@@@@%        -*#@@@@@@@@@@@@@@@@%*=
                  +@@@#+============*@@@+            :+#%@@@@@@%%#**+++===+@@@@-      +%@@@@%#+=--:--==+*%@@@@%*-
                 =@@@#             =@@@#          -*%@@@@%#*+-            #@@@=     *@@@@#+                =*%@@@#-
                -@@@%             :%@@%         +%@@@@#+-                *@@@+    =%@@@*                      +%@@@#
                %@@%-             %@@%:       *@@@@#+                   +@@@*    *@@@#:                         +@@@%:
               #@@@=             #@@@=      *@@@@*:                    =@@@#    *@@@*                            -%@@%:
              *@@@+             *@@@+     =%@@@*                      -@@@%    +@@@*                              -@@@%
             +@@@#             +@@@*     #@@@#-                       %@@%    =@@@#              =*#**-            +@@@+
            -@@@#             -@@@#     %@@@*                  -+*##%%@@%-   :%@@%             =%@@@@@@#************@@@#
            %@@%              %@@%     %@@@=               =*%@@@@@@@@@@=    %@@%-            -@@@%=+@@@@@@@@@@@@@@@@@@@
           %@@@-             %@@@-    %@@@=              +%@@@@#*+=-        #@@@=             %@@%   ===================
          #@@@=             #@@@=    *@@@+             +%@@@#=             *@@@*             %@@@-
         *@@@*             *@@@+    -@@@#             #@@@#               +@@@#             #@@@=
        =@@@#             =@@@*     #@@@-            #@@@+               -@@@%             *@@@+
       -@@@%             -@@@#      @@@#            +@@@*                %@@%:            =@@@*
       %@@%:             %@@%      :@@@*            *@@@=             -+%@@@=            -@@@#
      #@@@=             #@@@-       @@@#            -%@@@@@@@@@@@@@@@@@@@@#-             %@@%
     *@@@+             #@@@=        %@@%              =*###############*+-              %@@@-
    +@@@*             *@@@+         *@@@=                                              #@@@=
   =@@@#             =@@@#           %@@%                                             *@@@+
  :%@@%             -@@@%            -@@@%-                                          *@@@*
  %@@%-             %@@%              -%@@%+                                       -#@@@*
 #@@@=             #@@@-                #@@@%+                                   =#@@@%=
*@@@+             #@@@=                  -#@@@@%*+-                       -==+*%@@@@%+
%@@@%%%%%%%%%%%%%@@@@+                      +#@@@@@@@%%%%%%%%%%%%%%%%%@@@@@@@@@@@%*=
-#%@@@@@@@@@@@@@@%#+                           =+*#%%%@@@@@@@@@@@@@@@%%%%###*+=-`.split('\n');
const art=(()=>{
  const cv=document.getElementById('logo-art'),ctx=cv.getContext('2d'),R=LOGO.length,C=Math.max(...LOGO.map(l=>l.length));
  const reduce=matchMedia('(prefers-reduced-motion: reduce)').matches,RAMP=' .:-=+*#%@';
  let base='#fff',glow='#ff0',cw=8,t0=performance.now(),raf=0,visible=true;
  const rnd=(x,y,t)=>{const h=Math.sin(x*12.9898+y*78.233+Math.floor(t/90)*37.719)*43758.5453;return h-Math.floor(h)};
  function colors(){base=getComputedStyle(document.getElementById('pc-base')).color;glow=getComputedStyle(document.getElementById('pc-glow')).color;draw(performance.now())}
  function size(){const w=cv.parentElement.clientWidth,dpr=devicePixelRatio||1;cw=w/C;cv.style.height=(cw*2*R)+'px';cv.width=Math.round(w*dpr);cv.height=Math.round(cw*2*R*dpr);ctx.setTransform(dpr,0,0,dpr,0,0);draw(performance.now())}
  function draw(now){
    const t=(now-t0)/1000,intro=reduce?9:Math.min(t/1.8,1)*1.25,cycle=(t-2.2)%5,band=reduce||cycle<0?-9:cycle/3.2*1.8-.3;
    ctx.clearRect(0,0,cv.width,cv.height);ctx.font=`700 ${cw/.6}px "Cascadia Mono","JetBrains Mono",Consolas,monospace`;ctx.textBaseline='middle';ctx.textAlign='center';
    for(let y=0;y<R;y++){const row=LOGO[y];for(let x=0;x<row.length;x++){const ch=row[x];if(ch===' ')continue;
      const fx=x/C,front=intro-fx;if(front<0)continue;
      let g=ch,col=base,a=.9;
      if(front<.12){g=RAMP[1+Math.floor(rnd(x,y,now)*8)];a=.5}      /* still decoding */
      else{const d=Math.abs(fx+y/R*.45-band);if(d<.09){col=glow;a=1;if(d<.045)g=RAMP[Math.max(1,RAMP.indexOf(ch)-Math.floor(rnd(x,y,now)*3))]}}
      ctx.globalAlpha=a;ctx.fillStyle=col;ctx.fillText(g,x*cw+cw/2,y*cw*2+cw);}}
    ctx.globalAlpha=1}
  function loop(now){draw(now);raf=requestAnimationFrame(loop)}
  function run(on){cancelAnimationFrame(raf);if(on&&!reduce)raf=requestAnimationFrame(loop)}
  new ResizeObserver(size).observe(cv.parentElement);
  new IntersectionObserver(e=>{visible=e[0].isIntersecting;run(visible)}).observe(cv);
  document.fonts.ready.then(()=>{colors();size()});
  return{colors}
})();
