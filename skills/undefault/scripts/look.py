#!/usr/bin/env python3
"""Look at a page: one command, a few pictures, a few facts. Use it instead of writing screenshot scripts.

    python3 look.py page.html --out DIR                       # first.png, page.png, phone.png, widths.png
    python3 look.py page.html --out DIR --old original.html   # and both.png, old beside new, small
    python3 look.py page.html --out DIR --app                 # a phone app: phone.png, and small.png at 320, 390 and 440
    python3 look.py page.html --out DIR --do "click('Add to cart')" --do "click('Menu')"   # and states.png
    python3 look.py page.html --facts                         # no pictures
    --dark    in dark mode        --width 1280    the desktop width, default 1920

first.png  the first view, large        page.png   the whole page, screen by screen
phone.png  the page at 390 px, screen by screen      states.png  the page after each --do, on both widths
widths.png  the first view in a tall narrow window, a flat laptop and a tall one: words that clear a
            picture in one window can land on it in the next, because a picture that fills grows with the height

In --do, click(text), set(field, value), go(selector) and wait(ms) are there; it may use await.
Movement is switched off in the pictures, so they show where things end up.

The facts: how much of each screen is picture, the colours that cover the page, the face, how the
section headings are built, and which looks in assets/looks.json (pages this skill made before) it
comes close to. Words that stand on a picture are measured against what is painted behind them, in the
first view of six windows and after each --do; letters that are drawn are not. On a phone
it also compares the strip that iPhone Safari paints behind the clock with the top of the page, and says when an
app stops short of the edges of a large phone. With --app, lines that begin with "finish" say what makes an app look
unfinished: a flat block of colour, too much bold, bare date fields, line icons for the current tab. --record "Name" adds this page to that list; --looks FILE uses a list of your own.
A first line about "what counts as current" means that references/now.md is older than 90 days.

Needs Chrome, Chromium or Edge, and nothing else. Opens local files only.
"""
import argparse, base64, datetime, html, json, math, os, re, shutil, subprocess, sys, tempfile, urllib.parse

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from compare import find_chrome  # noqa: E402

LOOKS = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "assets", "looks.json")

NOW = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "references", "now.md")
KEEPS = 90  # days for which references/now.md is trusted

# Windows people have besides the full screen: half of a wide monitor, a flat laptop, a tall laptop, a wide one.
WINDOWS = ((1024, 1000), (1280, 720), (1440, 900), (1600, 850))

# What each frame runs. S finds what scrolls: the page, or the largest area inside an app.
KIT = r"""const W=f.contentWindow,D=W.document,wait=t=>new Promise(r=>setTimeout(r,t)),n=s=>(s||'').replace(/\s+/g,'');
const still=D.createElement('style');still.textContent='*,*::before,*::after{transition-duration:0s!important;transition-delay:0s!important;scroll-behavior:auto!important}';D.head.append(still);
const S=()=>{const r=D.scrollingElement;if(r.scrollHeight>W.innerHeight+4)return r;let b=r,a=0;for(const e of D.querySelectorAll('body *'))if(e.scrollHeight>e.clientHeight+4&&/auto|scroll/.test(W.getComputedStyle(e).overflowY)&&e.clientWidth*e.clientHeight>a){a=e.clientWidth*e.clientHeight;b=e}return a>W.innerWidth*W.innerHeight*.35?b:r};
const seen=e=>e.checkVisibility({opacityProperty:true,visibilityProperty:true})&&e.getBoundingClientRect().width>0;
const click=t=>{t=n(t);const L=[...D.querySelectorAll('button,a,label,summary,input,[role],[onclick],[tabindex]')].filter(seen),k=e=>[n(e.getAttribute('aria-label')),n(e.textContent),n(e.value)];
 const e=L.find(e=>k(e).includes(t))||L.filter(e=>k(e).some(x=>x.includes(t))).sort((a,b)=>k(b).some(x=>x.startsWith(t))-k(a).some(x=>x.startsWith(t))||k(a)[1].length-k(b)[1].length)[0];if(!e){f.parentNode.insertAdjacentHTML('beforeend','<b>not found: '+t+'</b>');return}const b=e.getBoundingClientRect();if(b.top<0||b.bottom>W.innerHeight||b.left<0||b.right>W.innerWidth)e.scrollIntoView({block:S()===D.scrollingElement?'center':'nearest'});(e.click?e.click():e.dispatchEvent(new W.MouseEvent('click',{bubbles:true,cancelable:true})))};
/* entrances and fades jump to their end */
const end=()=>{for(const d of[D,...[...D.querySelectorAll('*')].filter(e=>e.shadowRoot).map(e=>e.shadowRoot)])for(const a of d.getAnimations())if(a.effect&&a.effect.getComputedTiming().endTime<Infinity)try{a.finish()}catch(e){}};
const set=(t,v)=>{t=n(t);const e=[...D.querySelectorAll('input,textarea,select')].filter(seen).find(e=>[e.placeholder,e.getAttribute('aria-label'),e.id,e.name,...[...(e.labels||[])].map(l=>l.textContent)].some(x=>n(x).includes(t)));if(!e)return;const p={TEXTAREA:W.HTMLTextAreaElement,SELECT:W.HTMLSelectElement}[e.tagName]||W.HTMLInputElement;Object.getOwnPropertyDescriptor(p.prototype,'value').set.call(e,v);for(const k of['input','change'])e.dispatchEvent(new W.Event(k,{bubbles:true}))};
const go=q=>{const e=D.querySelector(q);if(e){e.scrollIntoView({block:'start',behavior:'instant'});for(const t of[W,D,S()])t.dispatchEvent(new W.Event('scroll'))}};"""

FACTS = r"""const H=W.innerHeight,V=W.innerWidth,s=S(),T=s.scrollHeight,at=e=>{const b=e.getBoundingClientRect();return[b.left,b.top+(s===D.scrollingElement?W.scrollY:s.scrollTop),b.width,b.height]};
for(let y=0,k=0;y<T&&k<60;y+=H*.7,k++){s.scrollTop=y;await wait(40)}s.scrollTop=0;await wait(300);end();
const c=D.createElement('canvas');c.width=c.height=1;const g=c.getContext('2d',{willReadFrequently:true}),px=v=>{g.clearRect(0,0,1,1);g.fillStyle='#000';g.fillStyle=v;g.fillRect(0,0,1,1);return[...g.getImageData(0,0,1,1).data]},hex=v=>'#'+v.slice(0,3).map(x=>x.toString(16).padStart(2,'0')).join('');
const all=[...D.querySelectorAll('body,body *')].filter(seen),N=Math.max(1,Math.ceil(T/H-.05)),pic=Array(N).fill(0),ground={},ink={},face={},mac={};
for(const e of all){const[x,y,w,h]=at(e),q=W.getComputedStyle(e),m=/^(svg|IMG|CANVAS|VIDEO)$/i.test(e.tagName)&&!(e.parentElement.closest('svg'))||/url\(/.test(q.backgroundImage);
 if(m&&w*h>=2500)for(let i=0;i<N;i++){const v=Math.max(0,Math.min(y+h,(i+1)*H)-Math.max(y,i*H));pic[i]+=v*Math.max(0,Math.min(x+w,V)-Math.max(x,0))/(V*H)}
 if(!e.closest('svg')){const b=px(q.backgroundColor);if(b[3]>250&&w>=V*.8&&h>=H*.25){const k=hex(b);ground[k]=(ground[k]||0)+w*Math.min(h,T)}
  const t=[...e.childNodes].filter(z=>z.nodeType==3).map(z=>z.data.trim()).join('');if(t){const k=hex(px(q.color));ink[k]=(ink[k]||0)+t.length;const z=q.fontFamily.split(',')[0].replace(/["']/g,'');face[z]=(face[z]||0)+t.length;const m=/[\u4e00-\u9fff]/.test(t)&&/Song|Ming|Serif (SC|TC|CJK)|Kai|Yuanti|Xingkai|Libian|Baoli|Hannotate|HanziPen|Wawati|Weibei|Yuppy|Lantinghei/i.exec(q.fontFamily);if(m&&![...D.fonts].some(x=>q.fontFamily.includes(x.family.replace(/["']/g,''))))mac[z]=(mac[z]||0)+t.length}}}
const accent={};for(const e of D.querySelectorAll('button,a,[role=button],[role=tab],input[type=submit]')){if(!seen(e))continue;const b=px(W.getComputedStyle(e).backgroundColor);if(b[3]<250||Math.max(...b.slice(0,3))-Math.min(...b.slice(0,3))<40)continue;const r=at(e),k=hex(b);accent[k]=(accent[k]||0)+r[2]*r[3]}
const heads=[...D.querySelectorAll('h2')].filter(seen).map(e=>{const z=parseFloat(W.getComputedStyle(e).fontSize);const parts=[...e.children].filter(x=>x.textContent.trim()&&x.textContent.trim().length<e.textContent.trim().length&&W.getComputedStyle(x).color!=W.getComputedStyle(e).color);if(parts.length)return'two inks in one heading';const p=e.previousElementSibling;if(p&&p.textContent.trim()&&p.textContent.trim().length<24&&parseFloat(W.getComputedStyle(p).fontSize)<z*.6)return'small label above';const q=e.nextElementSibling;if(q&&Math.abs(q.getBoundingClientRect().top-e.getBoundingClientRect().top)<z&&q.textContent.trim().length<40&&!q.querySelector('button,a,input'))return'small label beside';return'heading alone'});
const top=o=>Object.entries(o).sort((a,b)=>b[1]-a[1]).map(x=>x[0]);
out({screens:N,pic:pic.map(x=>Math.min(1,Math.round(x*100)/100)),ground:top(ground).slice(0,4),ink:top(ink).slice(0,3),accent:top(accent).slice(0,2),face:top(face).slice(0,2),mac:top(mac).slice(0,2),heads,title:D.title,height:T})"""


# The words of the first view against a picture of the same view with its words taken out.
BLANK = "const z=D.createElement('style');z.textContent='*,*::before,*::after,*::placeholder{color:transparent!important;-webkit-text-fill-color:transparent!important;text-shadow:none!important;text-decoration-color:transparent!important;caret-color:transparent!important}';D.head.append(z);await wait(60)"
# A picture is taken when the time is up, so the measuring waits as long: a countdown or a toast is over on both.
WORDS = r"""await wait(Math.max(0,8300-performance.now()));const P=await SHOT,o=f.getBoundingClientRect(),low=[],cv=D.createElement('canvas');cv.width=cv.height=1;const g=cv.getContext('2d',{willReadFrequently:true}),px=v=>{g.clearRect(0,0,1,1);g.fillStyle='#000';g.fillStyle=v;g.fillRect(0,0,1,1);return[...g.getImageData(0,0,1,1).data]};
const lin=v=>(v/=255)<=.03928?v/12.92:((v+.055)/1.055)**2.4,lum=(r,g,b)=>.2126*lin(r)+.7152*lin(g)+.0722*lin(b),walk=D.createTreeWalker(D.body,4);
const foot=e=>{for(;e;e=e.parentElement)if(/fixed|sticky/.test(W.getComputedStyle(e).position))return true};
for(let t;t=walk.nextNode();){const s=t.data.trim(),p=t.parentElement;if(!s||!p||p.closest('svg,script,style,noscript,:disabled,[aria-disabled=true]')||!seen(p))continue;let op=1;for(let q=p;q;q=q.parentElement)op*=+W.getComputedStyle(q).opacity;if(op<.5)continue;
 const c=W.getComputedStyle(p),ink=px(c.webkitTextFillColor||c.color),size=parseFloat(c.fontSize),limit=size>=24||size>=18.6&&+c.fontWeight>=700?3:4.5;if(ink[3]<128)continue;ink[3]=ink[3]/255*op;
 const r=D.createRange();r.selectNodeContents(t);let worst=99;for(const b of r.getClientRects())for(let x=b.left;x<b.right-size*.3;x+=size){const w=Math.min(size,b.right-x),mx=x+w/2,my=b.top+b.height/2;if(mx<1||my<1||mx>W.innerWidth-1||my>W.innerHeight-1)continue;
  /* rows fade out behind the bar at the foot of an app: that is meant */if(APP&&my>W.innerHeight-112&&!foot(p))continue;
  const hit=D.elementFromPoint(mx,my);if(hit&&hit!=p&&!p.contains(hit)&&!hit.contains(p)&&c.pointerEvents!='none')continue;
  const d=P.getImageData(Math.round(o.left+x),Math.round(o.top+my-size*.4),Math.max(1,Math.round(w)),Math.max(1,Math.round(size*.8))).data,v=[];for(let i=0;i<d.length;i+=12){const a=lum(d[i],d[i+1],d[i+2]),z=lum(...[0,1,2].map(k=>ink[k]*ink[3]+d[i+k]*(1-ink[3])));v.push((Math.max(a,z)+.05)/(Math.min(a,z)+.05))}
  v.sort((a,b)=>a-b);worst=Math.min(worst,v[v.length>>1])}
 if(worst<limit*.98)low.push([Math.round(worst*10)/10,s.slice(0,24)])}
ALL[LABEL]=low;
// iPhone Safari paints the strip behind the clock from what is fixed to the top edge, or else from the body
const V=W.innerWidth,H=W.innerHeight,hex=v=>'#'+[...v].slice(0,3).map(x=>x.toString(16).padStart(2,'0')).join(''),bg=e=>px(W.getComputedStyle(e).backgroundColor);
if(V<500){let strip=[D.body,D.documentElement].map(bg).find(v=>v[3]>250)||[255,255,255];for(const e of D.querySelectorAll('body *')){const q=W.getComputedStyle(e),b=e.getBoundingClientRect();if(/fixed|sticky/.test(q.position)&&b.top<=1&&b.bottom>=6&&b.width>=V*.8&&!(+q.zIndex<0)&&q.visibility!='hidden'&&bg(e)[3]>250){const was=e.style.pointerEvents;e.style.pointerEvents='auto';const hit=D.elementFromPoint(V/2,3);e.style.pointerEvents=was;if(hit===e||e.contains(hit))strip=bg(e)}}
 const d=P.getImageData(Math.round(o.left)+2,Math.round(o.top)+1,V-4,1).data,row=[];for(let i=0;i<d.length;i+=4)row.push(d.slice(i,i+3));row.sort((a,b)=>lum(...a)-lum(...b));ALL['edge '+LABEL]=[hex(strip),hex(row[row.length>>1])];
 let gap=0;for(let e=D.elementFromPoint(V/2,H/2);e&&e!==D.body&&e!==D.documentElement;e=e.parentElement){const b=e.getBoundingClientRect(),q=W.getComputedStyle(e);if(b.height>=H*.75&&b.left>2&&b.right<V-2&&(bg(e)[3]>250||q.backgroundImage!='none'||q.overflowX!='visible'))gap=Math.round(b.left)}
 ALL['side '+LABEL]=gap
 /*finish*/}
out(ALL)"""


# How finished an app looks, as far as it can be measured (references/app-finish.md): on every 390 view, so once per tab with --do.
FINISH = r"""if(APP&&V===390){const F={},on=e=>{const b=e.getBoundingClientRect();return b.width>0&&b.bottom>1&&b.top<H-1&&b.right>1&&b.left<V-1&&seen(e)},cs=e=>W.getComputedStyle(e);
const tone=c=>{const[r,g,b]=[...c].slice(0,3).map(lin),l=Math.cbrt(.4122214708*r+.5363325363*g+.0514459945*b),m=Math.cbrt(.2119034982*r+.6806995451*g+.1073969566*b),s=Math.cbrt(.0883024619*r+.2817188376*g+.6299787005*b);return[100*(.2104542553*l+.793617785*m-.0040720468*s),100*Math.hypot(1.9779984951*l-2.428592205*m+.4505937099*s,.0259040371*l+.7827717662*m-.808675766*s)]};
const I=P.getImageData(Math.round(o.left),Math.round(o.top),V,H).data,tally={};let all=0;for(let y=3;y<H;y+=6)for(let x=3;x<V;x+=6){const i=(y*V+x)*4,k=[I[i],I[i+1],I[i+2]].map(v=>v>>1<<1).join();tally[k]=(tally[k]||0)+1;all++}
for(const[k,v]of Object.entries(tally).sort((a,b)=>b[1]-a[1]).slice(0,3)){const c=k.split(',').map(Number),[l,q]=tone(c);if(v/all>=.25&&q>4.5&&l>30){F.flat=[hex(c),Math.round(v/all*100)];break}}
let bold=0,sum=0;const big=[],one=[],A=[...D.querySelectorAll('body *')].filter(e=>!e.closest('svg,script,style,noscript')&&on(e));
for(const e of A){const t=[...e.childNodes].filter(z=>z.nodeType==3).map(z=>z.data.trim()).join('');if(!t)continue;const q=cs(e),z=parseFloat(q.fontSize);if(+q.opacity<.1)continue;sum+=t.length;if(+q.fontWeight>=600)bold+=t.length;if(z>=28&&!/^[^\p{L}\p{N}]+$/u.test(t)&&!e.closest('[data-art],[aria-hidden=true]'))big.push([Math.round(z),t.slice(0,12)]);
 if(/^\p{L}$/u.test(t)&&!/[一二三四五六日MTWFS]/.test(t)){let b=e;for(let k=0;k<2&&b;k++,b=b.parentElement){const r=b.getBoundingClientRect(),w=cs(b);if(r.width>=24&&r.width<=64&&Math.abs(r.width-r.height)<6&&b.textContent.trim()===t&&(px(w.backgroundColor)[3]>10||w.backgroundImage!='none')){one.push(t);break}}}}
if(sum>40&&bold/sum>.25)F.bold=Math.round(bold/sum*100);if(big.length>1)F.big=big.sort((a,b)=>b[0]-a[0]).slice(0,4);if(new Set(one).size>1)F.one=[...new Set(one)].slice(0,6);
const raw=A.filter(e=>{let v=1;for(let q=e;q;q=q.parentElement)v*=+cs(q).opacity;return v>.1&&(e.tagName=='INPUT'&&/date|time|month|week/.test(e.type)||e.tagName=='SELECT'&&cs(e).appearance!='none')}).length;if(raw)F.raw=raw;
/* the bar at the bottom: is the icon of the current place drawn solid? */
const bar=A.filter(e=>{const b=e.getBoundingClientRect();return b.top>H*.8&&b.width>V*.5&&b.height<130&&e.querySelectorAll('svg').length>=3}).sort((a,b)=>b.getBoundingClientRect().width*b.getBoundingClientRect().height-a.getBoundingClientRect().width*a.getBoundingClientRect().height)[0];
if(bar){const now=bar.querySelector('[aria-current]:not([aria-current=false]),[aria-selected=true],[aria-pressed=true],.active,.is-active,.on:not(svg),.current,.sel,.selected'),g=now&&[...now.querySelectorAll('svg')].find(on);
 if(g){const solid=(e,near)=>{if(!/^(path|rect|circle|ellipse|polygon)$/i.test(e.tagName))return false;let v='';for(let q=e;q&&!v&&!/^(symbol|svg)$/i.test(q.tagName);q=q.parentElement)v=q.getAttribute('fill')||q.style&&q.style.fill||'';if(!v)v=near||cs(e).fill;return!/none|transparent/.test(v)},parts=[...g.querySelectorAll('*')].some(e=>{if(e.tagName.toLowerCase()!='use')return solid(e);const t=D.querySelector(e.getAttribute('href')||e.getAttribute('xlink:href')||'#-');return t&&[t,...t.querySelectorAll('*')].some(x=>solid(x,cs(e).fill))});if(!parts)F.line=1}}
/* surfaces: a card without an edge or a shadow is a hole in the page */
const S2=A.filter(e=>{const b=e.getBoundingClientRect(),q=cs(e);return b.width>=140&&b.height>=56&&b.width*b.height>=12000&&b.height<H*.7&&parseFloat(q.borderTopLeftRadius)>=10&&px(q.backgroundColor)[3]>8&&!/^(BUTTON|INPUT|TEXTAREA)$/.test(e.tagName)});
const bare=S2.filter(e=>{const q=cs(e);for(let k=0,b=e;k<3&&b;k++,b=b.parentElement)if(/drop-shadow/.test(cs(b).filter))return false;return q.boxShadow=='none'&&!(parseFloat(q.borderTopWidth)>0&&px(q.borderTopColor)[3]>5)&&q.backgroundImage=='none'}).length;if(S2.length>=3&&bare/S2.length>.6)F.bare=[bare,S2.length];
ALL['finish '+LABEL]=F}
"""


def lab(c):
    """OKLab of '#rrggbb', times 100."""
    r, g, b = (((v / 12.92) if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4) for v in (int(c[i:i + 2], 16) / 255 for i in (1, 3, 5)))
    l, m, s = (0.4122214708 * r + 0.5363325363 * g + 0.0514459945 * b) ** (1 / 3), (0.2119034982 * r + 0.6806995451 * g + 0.1073969566 * b) ** (1 / 3), (0.0883024619 * r + 0.2817188376 * g + 0.6299787005 * b) ** (1 / 3)
    return (100 * (0.2104542553 * l + 0.793617785 * m - 0.0040720468 * s), 100 * (1.9779984951 * l - 2.428592205 * m + 0.4505937099 * s), 100 * (0.0259040371 * l + 0.7827717662 * m - 0.808675766 * s))


def apart(a, b):
    return sum((x - y) ** 2 for x, y in zip(lab(a), lab(b))) ** 0.5


def plain(c):
    """White, black and the greys: no choice to compare."""
    l, a, b = lab(c)
    return (a * a + b * b) ** 0.5 < 0.35


def alike(a, b, limit):
    """Close, and of one family: a pale rose and a pale sea green can be as near in numbers as two pale greens."""
    (_, p, q), (_, r, s) = lab(a), lab(b)
    turn = abs((math.degrees(math.atan2(q, p) - math.atan2(s, r)) + 180) % 360 - 180)
    return apart(a, b) < limit and turn < 30


def near(facts, looks):
    """Earlier pages whose ground, ink or accent this one repeats."""
    out = []
    for k in looks:
        if k.get("ink") and k["ink"][:1] == facts["ink"][:1] and (k["ground"] == facts["ground"] or any(x == y and not plain(x) for x in k["ground"] for y in facts["ground"])):
            continue  # the very same values: the record of this page, or another page of this product
        same = []
        for what, limit in (("ground", 2.4), ("ink", 3), ("accent", 5)):
            pairs = [(x, y) for x in facts[what][:3] for y in k.get(what, [])[:3] if not plain(x) and not plain(y) and alike(x, y, limit)]
            if pairs:
                same.append((what, min(pairs, key=lambda p: apart(*p))))
        # an ink is almost black everywhere, so alone it says little
        if any(w != "ink" for w, _ in same):
            out.append((k["name"], same))
    return sorted(out, key=lambda x: -len(x[1]))


def tell(facts, looks, app):
    print(f"{facts['screens']} screens; share of each that is picture: " + " ".join(f"{round(p * 100)}%" for p in facts["pic"]))
    run, start = 0, 0
    for i, p in enumerate(facts["pic"] + [1]):
        if p < 0.06:
            start, run = (i, 1) if not run else (start, run + 1)
        else:
            if run >= 3 and not app:
                print(f"  screens {start + 1} to {start + run} have no picture, chart or object: does one of them decide something for the reader?")
            run = 0
    print("grounds", " ".join(facts["ground"]) or "white", "| ink", " ".join(facts["ink"][:2]), "| buttons", " ".join(facts["accent"]) or "neutral", "| face", ", ".join(facts["face"]))
    if facts.get("mac"):
        print(f"  Chinese words in {', '.join(facts['mac'])}: iPhones do not have it and show PingFang instead (mobile.md, Rules)")
    kinds = {k: facts["heads"].count(k) for k in dict.fromkeys(facts["heads"])}
    if kinds:
        print("section headings:", ", ".join(f"{v} {k}" for k, v in kinds.items()))
        common = max(kinds, key=kinds.get)
        before = [k["name"] for k in looks if k.get("heads") == common]
        if common != "heading alone" and kinds[common] >= 3 and before:
            print(f"  same way as in {', '.join(before[:4])}: let what the label says decide where it goes")
    for name, same in near(facts, looks)[:4]:
        print(f"  close to {name}: " + ", ".join(f"{w} {a} beside {b}" for w, (a, b) in same) + ". Keep it only if this subject asks for it")


def finish_lines(f):
    """What the measuring of an app says, in words. Each is a question; references/app-finish.md has the answers."""
    out = []
    if f.get("flat"):
        out.append(f"a flat block of {f['flat'][0]} covers {f['flat'][1]}% of the screen. Near white or near black, with light at the top, looks better made")
    if f.get("bold"):
        out.append(f"{f['bold']}% of the characters are bold; about 15% is enough. Grey the neighbour before you go bolder")
    if f.get("big"):
        out.append("more than one large text: " + ", ".join(f"{t!r} {z}" for z, t in f["big"]) + ". One figure leads, titles are 20 to 24")
    if f.get("one"):
        out.append("one character as a picture: " + " ".join(f["one"]) + ". Fine for a person's initial, otherwise a solid icon in a tile")
    if f.get("raw"):
        out.append(f"{f['raw']} bare date, time or select field: show your own words and lay the field over them (.pick in app-kit.css)")
    if f.get("line"):
        out.append("the icon of the current tab is a line like the others: use the solid one (name-on in app-icons.svg)")
    if f.get("bare"):
        out.append(f"{f['bare'][0]} of {f['bare'][1]} surfaces have no edge and no shadow (--lift in app-kit.css)")
    return out


def stale(path=None, today=None):
    """What counts as current goes out of date: one line when references/now.md has, or nothing."""
    try:
        with open(path or NOW, encoding="utf-8") as f:
            day = datetime.date.fromisoformat(re.search(r"^Checked: *(\d{4}-\d\d-\d\d)", f.read(), re.M).group(1))
    except (OSError, AttributeError, ValueError):
        return ""
    age = ((today or datetime.date.today()) - day).days
    return f"what counts as current was last checked {age} days ago, on {day}: look again before you design (references/now.md)" if age > KEEPS else ""


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("page")
    ap.add_argument("--out", help="folder for the pictures")
    ap.add_argument("--old", help="the original, for both.png")
    ap.add_argument("--app", action="store_true")
    ap.add_argument("--dark", action="store_true")
    ap.add_argument("--facts", action="store_true")
    ap.add_argument("--do", action="append", default=[], metavar="JS")
    ap.add_argument("--width", type=int, default=1920)
    ap.add_argument("--from", type=int, default=1, dest="first", help="first screen in page.png, for long pages")
    ap.add_argument("--looks", default=LOOKS)
    ap.add_argument("--record", metavar="NAME")
    a = ap.parse_args(argv)
    chrome = find_chrome()
    if not chrome:
        print("No Chrome, Chromium or Edge found. Set CHROME, or look by hand and say so in the report.")
        return 2
    if not a.facts and not a.out and not a.record:
        ap.error("--out DIR or --facts")
    if stale():
        print(stale())
    home = tempfile.mkdtemp()
    drop = []
    try:
        def url(path):
            path = os.path.abspath(path)
            if a.dark:  # a copy beside the page, so that its own files still load
                with open(path, encoding="utf-8") as f:
                    text = re.sub(r"\(\s*prefers-color-scheme\s*:\s*dark\s*\)", "(min-width:0px)", f.read())
                copy = os.path.join(os.path.dirname(path), f".look-{os.getpid()}-{len(drop)}.html")
                drop.append(copy)
                with open(copy, "w", encoding="utf-8") as f:
                    f.write(text)
                path = copy
            return "file://" + urllib.parse.quote(path)

        def frame(src, w, h, k, js):
            run = html.escape("(async f=>{" + KIT + "try{await wait(500);end();" + js + ";await wait(60);end();await wait(120);end()}catch(e){f.parentNode.insertAdjacentHTML('beforeend','<b>'+e.message+'</b>')}})(this)")
            return f'<div style="width:{round(w * k)}px;height:{round(h * k)}px"><iframe src="{src}" style="width:{w}px;height:{h}px;transform:scale({k:.4f})" onload="{run}"></iframe></div>'

        def start(name, cols, cells, size, dump=False, head="", folder=None):
            page = os.path.join(home, name + ".html")
            with open(page, "w", encoding="utf-8") as f:
                f.write('<meta charset="utf-8"><style>body{margin:8px;background:#8a8a8a;display:grid;gap:8px;grid-template-columns:' + cols + '}div{overflow:hidden;position:relative;background:#fff}iframe{border:0;transform-origin:0 0}b{position:absolute;left:0;top:0;background:#c00;color:#fff;font:14px sans-serif;padding:4px}</style>' + head + "".join(cells) + '<pre id="facts" hidden></pre>')
            cmd = [chrome, "--headless=new", "--disable-gpu", "--no-first-run", "--hide-scrollbars", "--allow-file-access-from-files", f"--user-data-dir={os.path.join(home, name)}",
                   f"--window-size={size[0]},{size[1]}", "--virtual-time-budget=9000"]
            cmd += ["--dump-dom"] if dump else [f"--screenshot={os.path.join(os.path.abspath(folder or a.out), name + '.png')}"]
            p = subprocess.Popen(cmd + ["file://" + urllib.parse.quote(page)], stdout=subprocess.PIPE if dump else subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            p.again = lambda: start(name, cols, cells, size, dump, head, folder)
            p.done = lambda text: b'<pre id="facts" hidden="">{' in text if dump else os.path.isfile(os.path.join(folder or a.out, name + ".png"))
            return p

        def finish(p, last=False):
            """Chrome sometimes stalls on a busy machine: try a second time."""
            try:
                text = p.communicate(timeout=30)[0] or b""
            except subprocess.TimeoutExpired:
                p.kill()
                p.wait()
                text = b""
            return text if last or p.done(text) else finish(p.again(), True)

        src, w = url(a.page), 390 if a.app else a.width
        h = 844 if a.app else 950 if w >= 1600 else 720
        report = "const out=o=>{document.getElementById('facts').textContent=JSON.stringify(o)};"
        jobs = [start("facts", "auto", [frame(src, w, h, 1, report + FACTS)], (w + 40, h + 40), True)]
        if not a.app:
            jobs.append(start("tall", "auto", [frame(src, 390, 844, 1, report + "for(const s=S();;){out({height:s.scrollHeight});break}")], (520, 900), True))
        got = []
        for p in jobs:
            m = re.search(r'<pre id="facts"[^>]*>(.*?)</pre>', finish(p).decode("utf-8", "replace"), re.S)
            got.append(json.loads(html.unescape(m.group(1))) if m and m.group(1).strip() else None)
        facts = got[0]
        if not facts:
            print("The page did not finish loading.")
            return 2
        looks = []
        if os.path.isfile(a.looks):
            with open(a.looks, encoding="utf-8") as f:
                looks = json.load(f)
        if a.record:
            heads = facts["heads"]
            looks = [k for k in looks if k["name"] != a.record] + [{"name": a.record, "ground": facts["ground"], "ink": facts["ink"][:1], "accent": facts["accent"], "heads": max(set(heads), key=heads.count) if len(heads) > 2 else ""}]
            with open(a.looks, "w", encoding="utf-8") as f:
                f.write("[\n" + ",\n".join(json.dumps(k, ensure_ascii=False) for k in looks) + "\n]\n")
            print(f"recorded {a.record}")
            return 0
        tell(facts, looks, a.app)
        if a.facts:
            return 0
        os.makedirs(a.out, exist_ok=True)
        for n in ("first", "page", "phone", "small", "widths", "both", "states"):  # nothing from an earlier run
            f = os.path.join(a.out, n + ".png")
            os.path.exists(f) and os.remove(f)

        def sheet(name, w, h, cols, height, most):
            screens = max(1, -(-(height - h * 0.05) // h))
            count = int(min(most, screens - a.first + 1)) if a.first <= screens else 1
            cols = min(cols, count)
            k = min(1, (1900 - 8 * (cols - 1)) / cols / w)
            cells = [frame(src, w, h, k, f"const s=S();for(let y=0;y<{(i + 1) * h};y+={h * 0.7}){{s.scrollTop=y;await wait(20)}}s.scrollTop={i * h};await wait(300);end();s.scrollTop={i * h}") for i in range(a.first - 1, a.first - 1 + count)]
            rows = -(-count // cols)
            if screens > a.first - 1 + count:
                print(f"{name}.png ends at screen {a.first - 1 + count} of {int(screens)}: --from {a.first + count} shows the rest")
            return start(name, f"repeat({cols},{round(w * k)}px)", cells, (round(cols * (w * k + 8) + 8), round(rows * (h * k + 8) + 8)))

        if a.app:
            jobs = [sheet("phone", 390, 844, 5, facts["height"], 10)]
            jobs.append(start("small", "480px 480px 443px", [frame(src, 320, 640, 1.5, ""), frame(src, 390, 520, 1.23, ""), frame(src, 440, 956, 1.0067, "")], (1435, 978)))
        else:
            jobs = [start("first", "auto", [frame(src, w, h, 1880 / w, "")], (1896, round(h * 1880 / w) + 16)), sheet("page", w, h, 2, facts["height"], 8)]
            jobs.append(sheet("phone", 390, 844, 7, (got[1] or facts)["height"], 14))
        # the same views with their words taken out, for the measuring below
        views = [("at 390", 390, 844, ""), ("at 320", 320, 640, ""), ("at 440", 440, 956, "")] if a.app else [(f"at {v} x {t}", v, t, "") for v, t in WINDOWS + ((w, h), (390, 844))]
        views += [(f"after {js}" + ("" if a.app else f" at {v}"), v, t, js + ";await wait(700)") for js in a.do for v, t in ([(390, 844)] if a.app else [(1280, 800), (390, 844)])]
        size = (max(v[1] for v in views) + 16, sum(v[2] + 8 for v in views) + 8)
        jobs.append(start("words", "auto", [frame(src, v, t, 1, js + ";" + BLANK) for _, v, t, js in views], size, folder=home))
        for p in jobs:
            finish(p)
        shot = os.path.join(home, "words.png")
        if os.path.isfile(shot):
            with open(shot, "rb") as f:
                head = "<script>const ALL={},SHOT=new Promise(r=>{const i=new Image;i.onload=()=>{const c=document.createElement('canvas');c.width=i.width;c.height=i.height;const g=c.getContext('2d',{willReadFrequently:true});g.drawImage(i,0,0);r(g)};i.src='data:image/png;base64," + base64.b64encode(f.read()).decode() + "'})</script>"
            p = start("read", "auto", [frame(src, v, t, 1, js + ";" + report + "const LABEL=" + json.dumps(label) + ";const APP=" + json.dumps(a.app) + ";" + WORDS.replace("/*finish*/", FINISH)) for label, v, t, js in views], size, True, head)
            m = re.search(r'<pre id="facts"[^>]*>(.*?)</pre>', finish(p).decode("utf-8", "replace"), re.S)
            low = json.loads(html.unescape(m.group(1))) if m and m.group(1).strip() else {}
            for label, words in low.items():
                if label.startswith("side "):
                    if words and a.app:
                        print(f"not filled {label[5:]}: {words}px of bare page on both sides of the app. Large phones are 402 to 440 wide (mobile.md, Rules)")
                elif label.startswith("edge "):
                    if apart(*words) > 5 and label not in ("edge at 320", "edge at 440"):
                        print(f"strip behind the clock {label[5:]}: {words[0]} above {words[1]} on an iPhone (mobile.md, Rules)")
                elif label.startswith("finish "):
                    for line in finish_lines(words):
                        print(f"finish {label[7:]}: {line}")
                elif words:
                    print(f"hard to read {label}: " + ", ".join(f"{t!r} {r}" for r, t in sorted(words)[:6]) + (f" and {len(words) - 6} more" if len(words) > 6 else ""))
        jobs = []
        if not a.app:
            jobs.append(start("widths", "repeat(2,max-content)", [frame(src, v, t, 480 / t, "") for v, t in WINDOWS], (round(sum(max(v * 480 / t for v, t in WINDOWS[i::2]) + 8 for i in (0, 1))) + 8, 984)))
        if a.old:
            old, k = url(a.old), 0.95 if a.app else 940 / w
            jobs.append(start("both", f"{round(w * k)}px {round(w * k)}px", [frame(old, w, h, k, ""), frame(src, w, h, k, "")], (round(w * k) * 2 + 24, round(h * k) + 16)))
        if a.do:
            kinds = [(390, 844, 0.95)] if a.app else [(1280, 800, 0.98), (390, 844, 0.929)]
            cells = [frame(src, vw, vh, k, js + ";await wait(700)") for js in a.do for vw, vh, k in kinds]
            cols = 4 if a.app else 2
            jobs.append(start("states", " ".join(f"{round(vw * k)}px" for vw, _, k in (kinds * 4 if a.app else kinds)), cells, (1520 if a.app else 1640, round(-(-len(cells) // cols) * (844 * 0.95 + 8)) + 8)))
        for p in jobs:
            finish(p)
        names = ["phone", "small"] if a.app else ["first", "page", "phone", "widths"]
        names += ["both"] * bool(a.old) + ["states"] * bool(a.do)
        made = [n + ".png" for n in names if os.path.isfile(os.path.join(a.out, n + ".png"))]
        print("read:", " ".join(os.path.join(a.out, n) for n in made))
        for n in names:
            if n + ".png" not in made:
                print(f"{n}.png was not made: Chrome did not finish twice")
        return 0 if len(made) == len(names) else 1
    finally:
        for f in drop:
            os.path.exists(f) and os.remove(f)
        shutil.rmtree(home, ignore_errors=True)


if __name__ == "__main__":
    sys.exit(main())
