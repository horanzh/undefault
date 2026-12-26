#!/usr/bin/env python3
"""Compare a remade page with the original: same words, same controls, same responses.

    python3 compare.py old.html new.html
    python3 compare.py old.html new.html --width 390 320      # default: 1920 1280 390 --steps steps.js --dark

Clicks every control of the old page, repeats the same clicks on the new one, and lists
text that is missing or added after each step. Both pages are scrolled to the end first, so sections
that fade in on scroll count. Icons typed as characters are listed apart. On the new page it also checks sideways scrolling,
contrast (not of text that stands on a picture: look at that yourself), controls that are covered and, below 700px, touch targets under 44px.
The font sizes of both pages are listed; four or five on one screen are enough.

On wide screens it compares the client's priorities: charts that became much smaller, left the
first view or are gone, and headings whose order was turned round. It then lets two minutes pass
in both pages, because a list that grows can push a chart off the screen. It also says when
nothing leads and when many boxes are drawn with lines; these two are rules of thumb.

--shot both.png saves the first view of both pages side by side at a third of the size.

--steps is optional JavaScript for what clicking cannot reach, run after the clicks:
    set('Search', 'invoice'); await shot('search'); click('Send'); await shot('sent', 900);

Needs Chrome, Chromium or Edge, and nothing else. Set CHROME to its path if it is not found.
chrome-headless-shell on the PATH, or in CHROME, is used first: it starts no app in the Dock.
Runs on 127.0.0.1 only. The pages run as they are, so use it on files you trust.
What the old page showed is kept in the temp folder for a day, readable by you only, so later runs take half the time.
"""
from collections import Counter
import argparse, hashlib, http.server, json, os, re, shutil, subprocess, sys, tempfile, threading, time, unicodedata, urllib.parse

PRE = """<script>(()=>{const R=Date,b=%d;window.Date=class extends R{constructor(...a){a.length?super(...a):super(b)}static now(){return b}};Math.random=()=>0;
addEventListener('error',e=>(window.__err=window.__err||[]).push(e.message));
addEventListener('click',e=>{const a=e.target.closest&&e.target.closest('a[href]');if(a&&!a.getAttribute('href').startsWith('#'))e.preventDefault()});
addEventListener('submit',e=>e.preventDefault());window.alert=window.print=()=>{};window.confirm=()=>true;window.prompt=()=>null;window.open=()=>null;
const I=new Map,si=window.setInterval,ci=window.clearInterval;window.setInterval=(f,t,...a)=>{const i=si(f,t,...a);if(typeof f=='function')I.set(i,[()=>f(...a),Math.max(+t||0,50)]);return i};window.clearInterval=i=>{I.delete(i);ci(i)};
/* short timers that still have to fire, so that a click can be waited for instead of guessed */
const P=new Map,st=window.setTimeout,ct=window.clearTimeout;window.setTimeout=(f,t,...a)=>{const i=st((...x)=>{P.delete(i);typeof f=='function'?f(...x):(0,eval)(f)},t,...a);if(!(t>900))P.set(i,1);return i};window.clearTimeout=i=>{P.delete(i);ct(i)};window.__due=()=>[...P.keys()];window.__wait=st;
window.__pass=ms=>{for(let t=50,k=0;t<=ms&&k<6000;t+=50)for(const[i,[f,d]]of[...I])if(Math.floor(t/d)>Math.floor((t-50)/d)&&I.has(i)){k++;try{f()}catch(e){}}}})()</script>"""

RUN = r"""<script>addEventListener('load',async()=>{
const CFG=__CFG__,S={},A=new Set,F=[],SEQ=[],wait=t=>new Promise(r=>__wait(r,t)),n=s=>(s||'').replace(/\s+/g,'');
const vis=e=>{if(!e.checkVisibility({opacityProperty:true,visibilityProperty:true}))return false;const r=e.getBoundingClientRect();if(!(r.width>0&&r.height>0))return false;
 if(r.top>=innerHeight-2||r.bottom<=2||r.left>=innerWidth-2||r.right<=2)for(let q=e;q;q=q.parentElement){const c=getComputedStyle(q);if(q!==e&&/auto|scroll/.test(c.overflowX+c.overflowY)){const b=q.getBoundingClientRect();/* further down in an app's own scroll area: within reach */if(b.top<innerHeight-2&&b.bottom>2&&b.left<innerWidth-2&&b.right>2)return true}if(q!==e&&/hidden|clip/.test(c.overflowY)){const b=q.getBoundingClientRect();/* a sheet that waits below the screen of an app */if(r.top>=b.bottom-2||r.bottom<=b.top+2)return false}if(c.position=='fixed')return false}return true};
const skip=/^(SCRIPT|STYLE|OPTION|TITLE|NOSCRIPT)$/;
const texts=()=>{const o=[],w=document.createTreeWalker(document.body,4);while(w.nextNode()){const t=w.currentNode,p=t.parentElement;if(t.data.trim()&&!skip.test(p.tagName)&&vis(p))o.push([t.data.trim(),p])}return o};
const grab=()=>{const o=texts().map(x=>x[0]);for(const e of document.querySelectorAll('input,textarea,select')){if(!vis(e))continue;if(e.tagName=='SELECT')o.push(...[...e.options].map(x=>x.text));else if(e.placeholder&&!e.value)o.push(e.placeholder);else if(e.value&&!/checkbox|radio|range|file|color/.test(e.type))o.push(e.value)}return o};
const C='button,summary,label,a[href],[role=button],[role=switch],[role=checkbox],[role=radio],[role=option],[role=tab],[role=menuitem],[onclick],input[type=checkbox],input[type=radio],input[type=submit]';
const own=e=>n(e.getAttribute('aria-label')||e.value&&e.type=='submit'&&e.value||''),txt=e=>n(e.textContent),name=e=>own(e)||txt(e);
const all=()=>[...document.querySelectorAll(C)].filter(vis);
const bits=e=>{const o=[own(e),...(e.getAttribute('aria-label')||'').split(/\s+/)],w=document.createTreeWalker(e,4);while(w.nextNode())o.push(...w.currentNode.data.split(/[^\p{L}\p{N}%+.,:-]+/u));return[...new Set(o.map(n).filter(x=>/[\p{L}\p{N}]/u.test(x)))]};
const find=(t,b)=>{t=n(t);const L=all(),short=(a,b)=>txt(a).length-txt(b).length;let e=L.find(e=>own(e)==t||txt(e)==t);if(e)return e;
 if(!b)return L.filter(e=>own(e).includes(t)||txt(e).includes(t)).sort(short)[0];if(!b.length)return;
 /* whole words only, or "Confirm" would land on "To confirm" */
 const tot=b.reduce((s,x)=>s+x.length,0);let best=.6;for(const c of L){const w=bits(c),h=own(c)+'|'+txt(c),k=b.reduce((s,x)=>s+(w.some(y=>y==x||y.split(/\s/).includes(x))||x.length>3&&h.includes(x)?x.length:0),0)/tot-h.length/1e4;if(k>best){best=k;e=c}}return e};
const click=(t,b)=>{const e=find(t,b);if(!e){F.push(t);return false}e.scrollIntoView({block:'center',behavior:'instant'});const r=e.getBoundingClientRect(),h=document.elementFromPoint(r.x+r.width/2,r.y+r.height/2);if(h&&h!==e.control&&!e.contains(h)&&!h.contains(e)&&!(e.labels&&[...e.labels].some(l=>l.contains(h))))A.add('covered: '+t.slice(0,30));(e.click?e.click():e.dispatchEvent(new MouseEvent('click',{bubbles:true,cancelable:true})));return true};
const field=t=>{t=n(t);return[...document.querySelectorAll('input,textarea,select')].filter(vis).find(e=>[e.placeholder,e.getAttribute('aria-label'),e.id,e.name,...[...(e.labels||[])].map(l=>l.textContent)].some(x=>n(x)&&n(x).includes(t)))};
const set=(t,v)=>{const e=field(t);if(!e){F.push('field '+t);return}const P={TEXTAREA:HTMLTextAreaElement,SELECT:HTMLSelectElement}[e.tagName]||HTMLInputElement;Object.getOwnPropertyDescriptor(P.prototype,'value').set.call(e,v);for(const k of['input','change'])e.dispatchEvent(new Event(k,{bubbles:true}));return e};
const enter=t=>{const e=field(t);if(e)e.dispatchEvent(new KeyboardEvent('keydown',{key:'Enter',bubbles:true,cancelable:true}))};
let moved=0;new MutationObserver(()=>moved=performance.now()).observe(document.documentElement,{subtree:true,childList:true,characterData:true,attributes:true});
/* until the short timers this click started have fired, transitions have ended and nothing has changed for a moment; a page that never rests gets 700 ms */
const rest=async()=>{const t0=performance.now();await wait(80);const mine=__due();for(let left=mine;left.length&&performance.now()-t0<1100;){await wait(30);const now=new Set(__due());left=mine.filter(i=>now.has(i))}await wait(40);while(performance.now()-t0<700){const run=document.getAnimations().some(a=>a.playState=='running'&&a.effect&&a.effect.getComputedTiming().endTime<=1000);if(!run&&performance.now()-moved>60)return;await wait(30)}};
const shot=async(k,t)=>{await(t==null?rest():wait(t));S[k]=grab()};
const cv=document.createElement('canvas');cv.width=cv.height=1;const g=cv.getContext('2d',{willReadFrequently:true}),px=s=>{g.clearRect(0,0,1,1);g.fillStyle='#000';g.fillStyle=s;g.fillRect(0,0,1,1);const d=g.getImageData(0,0,1,1).data;return[d[0],d[1],d[2],d[3]/255]};
const mix=(a,b)=>[0,1,2].map(i=>a[i]*a[3]+b[i]*(1-a[3])),lum=c=>{const f=c.map(v=>(v/=255)<=.03928?v/12.92:((v+.055)/1.055)**2.4);return .2126*f[0]+.7152*f[1]+.0722*f[2]};
const audit=k=>{const w=innerWidth,sw=document.documentElement.scrollWidth;if(sw>w+1)A.add('scrolls sideways: page is '+sw+'px wide');
 /* text that stands on a picture beside it in the markup: its contrast cannot be read from background colours */
 const pics=[...document.querySelectorAll('svg,canvas,img,video,picture')].filter(vis).map(e=>[e,e.getBoundingClientRect()]).filter(x=>x[1].width>=200&&x[1].height>=120);
 /* or on a layer that is painted by ::before or ::after */
 const layer=new Map,painted=q=>{if(!layer.has(q))layer.set(q,['::before','::after'].some(k=>{const c=getComputedStyle(q,k);return c.content!='none'&&/absolute|fixed/.test(c.position)&&parseFloat(c.width)>=200&&parseFloat(c.height)>=40&&(c.backgroundImage!='none'||px(c.backgroundColor)[3]>.1)}));return layer.get(q)};
 /* or on a block that is its neighbour in the markup and not its parent: words laid over a coloured panel, a bar that floats over the page */
 const blocks=[...document.querySelectorAll('body *')].filter(e=>!(e instanceof SVGElement)&&e.offsetWidth>=200&&e.offsetHeight>=120).map(e=>[e,getComputedStyle(e)]).filter(([e,c])=>(c.backgroundImage!='none'||px(c.backgroundColor)[3]>.1)&&vis(e)).map(([e,c])=>[e,e.getBoundingClientRect(),c.backgroundImage!='none',px(c.backgroundColor)]);
 const seen=new Set;for(const[t,p]of texts()){if(seen.has(p))continue;seen.add(p);const b0=p.getBoundingClientRect(),cx=b0.x+b0.width/2,cy=b0.y+b0.height/2;let op=1,img=pics.some(([e,b])=>!e.contains(p)&&!p.contains(e)&&cx>b.left&&cx<b.right&&cy>b.top&&cy<b.bottom);const st=[],floats=(()=>{for(let q=p;q;q=q.parentElement){const c=getComputedStyle(q);if(/fixed|sticky/.test(c.position)||c.position!='static'&&+c.zIndex>0)return true}})();const near=blocks.filter(([e,b])=>!e.contains(p)&&!p.contains(e)&&cx>b.left&&cx<b.right&&cy>b.top&&cy<b.bottom&&(floats||e.compareDocumentPosition(p)&4)).reverse();for(let q=p;q;q=q.parentElement){const c=getComputedStyle(q);op*=+c.opacity;if(!st.done){for(const n of near)if(q.contains(n[0])){if(n[2])img=true;if(n[3][3]>0)st.push(n[3]);if(n[3][3]>.99){st.done=true;break}}if(st.done)continue;if(c.backgroundImage!='none'||painted(q))img=true;const b=px(c.backgroundColor);if(b[3]>0)st.push(b);if(b[3]>.99)st.done=true}}
  if(img||op<.98||p.closest(':disabled,[aria-disabled=true]'))continue;let b=[255,255,255];for(const q of[...st].reverse())b=mix(q,b);const c=getComputedStyle(p),x=lum(mix(px(c.color),b)),y=lum(b),r=(Math.max(x,y)+.05)/(Math.min(x,y)+.05),fs=parseFloat(c.fontSize);if(r<(fs>=24||fs>=18.6&&+c.fontWeight>=700?3:4.5))A.add('contrast '+r.toFixed(1)+': '+t.slice(0,30))}
 if(w<700)for(const e of all().concat([...document.querySelectorAll('input:not([type=checkbox]):not([type=radio]):not([type=range]):not([type=file]),select')].filter(vis))){if(e.tagName=='LABEL'&&(!e.control||vis(e.control)))continue;const pd=getComputedStyle(e);if(e.tagName=='A'&&pd.display=='inline')continue;const r=e.getBoundingClientRect();let h=r.height,v=r.width;
   for(const s of['::before','::after']){const q=getComputedStyle(e,s);if(q.content!='none'&&q.position=='absolute'){h=Math.max(h,parseFloat(q.height)||0);v=Math.max(v,parseFloat(q.width)||0)}}
   const l=e.closest('label')||e.labels&&e.labels[0];if(l){const q=l.getBoundingClientRect();h=Math.max(h,q.height);v=Math.max(v,q.width)}
   const pa=e.parentElement,same=[...pa.children].filter(x=>x.tagName==e.tagName);const ph=pa.getBoundingClientRect().height;if(same.length>1&&same.length==pa.children.length&&ph-r.height<=6.5)h=Math.max(h,ph);
   if(/^(INPUT|SELECT)$/.test(e.tagName))h=Math.max(h,e.parentElement.getBoundingClientRect().height<64?e.parentElement.getBoundingClientRect().height:0);
   if(h<43.5||v<31.5)A.add('small target '+Math.round(v)+'x'+Math.round(h)+': '+(e.getAttribute('aria-label')||e.placeholder||e.textContent).trim().slice(0,24))}};
const T={};let V=null,L=null;
/* charts: a large svg or canvas, or a row of columns made of boxes; small: a sparkline */
const charts=()=>{const o=[],add=(e,k)=>{const b=e.getBoundingClientRect(),h=Math.max(0,Math.min(b.bottom,innerHeight)-Math.max(b.top,0)),w=Math.max(0,Math.min(b.right,innerWidth)-Math.max(b.left,0));o.push({k,area:Math.round(b.width*b.height),seen:Math.round(w*h/(b.width*b.height)*100)/100})};
 for(const e of document.querySelectorAll('svg,canvas')){const bt=e.closest('button,a');if(!vis(e)||e.parentElement.closest('svg')||bt&&!bt.textContent.trim()/* a thumbnail or an icon */)continue;const b=e.getBoundingClientRect();if(b.width>=160&&b.height>=70)add(e,'chart');else if(b.width>=40&&b.height>=12&&(b.width/b.height>=1.5||e.querySelectorAll('rect').length>=5))add(e,'small')}
 const fill=e=>{const c=getComputedStyle(e);return!e.textContent.trim()&&(c.backgroundImage!='none'||px(c.backgroundColor)[3]>.1)};
 for(const e of document.querySelectorAll('body *')){if(e.children.length<5||e.closest('svg,button,a')||e.querySelector('button,a')||!vis(e))continue;const b=e.getBoundingClientRect();if(b.width<160||b.height<60)continue;
  const c=[...e.children].map(k=>[k,...k.querySelectorAll('*')].filter(fill).map(x=>x.getBoundingClientRect()).filter(x=>x.height>2).sort((p,q)=>q.bottom-p.bottom)[0]).filter(Boolean);if(c.length<5||c.length<e.children.length*.8)continue;
  const v=f=>Math.max(...c.map(f))-Math.min(...c.map(f));if(v(x=>x.width)<3&&v(x=>x.bottom)<3&&v(x=>x.left)>80&&(v(x=>x.height)>=6||c[0].height>=40/* equal while Math.random is fixed */))add(e,'chart')}
 return o};
const heads=()=>[...document.querySelectorAll('h1,h2,h3,h4')].filter(vis).slice(0,40).map(e=>{const b=e.getBoundingClientRect(),w=document.createTreeWalker(e,4);let t='';while(w.nextNode()&&!t)t=w.currentNode.data.trim();return[n(t),Math.round(b.top+scrollY),Math.round(b.bottom+scrollY)]});
const view=()=>{const by={};let peak=0,count=0;for(const[t,p]of texts()){const b=p.getBoundingClientRect();if(b.top>=innerHeight)continue;const z=parseFloat(getComputedStyle(p).fontSize);by[z]=(by[z]||0)+t.length;peak=Math.max(peak,z);count++}
 const body=+(Object.entries(by).sort((a,b)=>b[1]-a[1])[0]||[16])[0];let boxes=0;for(const e of document.querySelectorAll('body *')){const b=e.getBoundingClientRect();if(b.top>=innerHeight||b.width<120||b.height<60&&b.width<innerWidth*.3||!vis(e))continue;const c=getComputedStyle(e);if(['Top','Right','Bottom','Left'].some(s=>parseFloat(c['border'+s+'Width'])>0&&px(c['border'+s+'Color'])[3]>0))boxes++}
 return{lead:Math.round(peak/body*10)/10,peak,body,boxes,count,charts:charts(),heads:heads(),room:innerWidth*innerHeight}};
/* sections that fade in on scroll do not exist for a reader until then: walk down once, then go back */
const walk=async()=>{let d=document.documentElement;if(d.scrollHeight<=innerHeight+4){d=[...document.querySelectorAll('body *')].filter(e=>e.scrollHeight>e.clientHeight+4&&/auto|scroll/.test(getComputedStyle(e).overflowY)&&e.clientWidth*e.clientHeight>innerWidth*innerHeight*.35)[0];if(!d)return}const go=y=>d.scrollTo({top:y,behavior:'instant'});for(let y=0,k=0;y<d.scrollHeight&&k<60;y+=innerHeight*.7,k++){go(y);await wait(50)}go(d.scrollHeight);await wait(900);go(0);await wait(250)};
try{await wait(900);await walk();await shot('start',0);audit();V=view();if(CFG.later){window.__pass(CFG.later);await wait(700);scrollTo(0,0);L=charts()}for(const[t,p]of texts()){const z=Math.round(parseFloat(getComputedStyle(p).fontSize)*10)/10;(T[z]=T[z]||[0,t.slice(0,18)])[0]++}
 if(CFG.seq)for(const[t,b]of CFG.seq){if(click(t,b))await shot('click '+t);else S['click '+t]=null}
 else{const done=new Set,q=[],add=front=>{const L=all().filter(e=>!(e.tagName=='LABEL'&&!e.control)&&!(e.tagName=='INPUT'&&e.labels&&e.labels.length)).map(name).filter(x=>x&&x.length<60&&!done.has(x)&&!q.includes(x));const u=[...new Set(L)];front?q.unshift(...u):q.push(...u)};add();
  while(q.length&&SEQ.length<CFG.max){const t=q.shift();if(done.has(t))continue;done.add(t);if(!find(t))continue;const e=find(t);if(name(e)!=t)continue;SEQ.push([t,bits(e)]);click(t);await shot('click '+t);add(true)}}
 audit();__STEPS__
}catch(e){F.push('script error: '+e.message)}
audit();fetch('/__done?'+CFG.id,{method:'POST',body:JSON.stringify({S,T,V,L,A:[...A],F,SEQ,E:window.__err||[]})})})</script>"""

squash = lambda s: re.sub(r"\s+", "", s)
SPLIT = re.compile(r"[·•|/：，;；、。（）()\s]+|(?<!\d)[,:]|[,:](?!\d)")
NUMBER = re.compile(r"\d[\d.,:]*")


def pieces(text):
    """Words and numbers, without icons, arrows and separators."""
    plain = "".join(" " if unicodedata.category(c) in ("So", "Sk", "Cs", "Co", "Mn", "Cf") or c in "›‹»«→←↑↓×" else c for c in text)
    return [p for p in SPLIT.split(plain) if p and any(c.isalnum() for c in p)]


def difference(old, new):
    """Text of `old` that `new` does not show, and icons it no longer shows as characters.

    A string split into columns still counts as shown. A number has to match as a whole."""
    there = squash("".join(new))
    numbers = {x.rstrip(".,:") for t in new for x in NUMBER.findall(t)}
    words, icons = [], []
    for t in dict.fromkeys(old):
        parts = pieces(t)
        if not parts:
            if squash(t) not in there:
                icons.append(t)
        elif not all((p.rstrip(".,:") in numbers) if NUMBER.fullmatch(p) else squash(p) in there for p in parts):
            words.append(t)
    return words, icons


def find_chrome():
    """A headless build first: it is quicker, and on a Mac it does not make the Dock icon jump at every picture."""
    names = [os.environ.get("CHROME"), "chrome-headless-shell", "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
             "/Applications/Chromium.app/Contents/MacOS/Chromium", "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge",
             "google-chrome", "google-chrome-stable", "chromium", "chromium-browser", "msedge", "chrome"]
    for n in filter(None, names):
        p = n if os.path.isfile(n) else shutil.which(n)
        if p:
            return p


def prepare(page, cfg, steps, now, dark, run=True):
    if dark:
        page = re.sub(r"\(\s*prefers-color-scheme\s*:\s*dark\s*\)", "(min-width:0px)", page)
    m = re.search(r"<head[^>]*>", page, re.I)
    pre = PRE % now
    page = page[:m.end()] + pre + page[m.end():] if m else pre + page
    if not run:
        return page
    run = RUN.replace("__CFG__", json.dumps(cfg).replace("</", "<\\/")).replace("__STEPS__", steps)
    i = page.lower().rfind("</body>")
    return page + run if i < 0 else page[:i] + run + page[i:]


def tall(width):
    """What is left of the screen for a page: full screen on 1920 x 1080, a small laptop, a phone."""
    return 950 if width >= 1600 else 720 if width >= 1000 else 844


class Bench:
    def __init__(self, chrome, old, new):
        self.chrome, self.pages, self.got, self.dirs = chrome, {}, {}, {"old": os.path.dirname(old), "new": os.path.dirname(new)}
        bench = self

        class Handler(http.server.SimpleHTTPRequestHandler):
            def log_message(self, *a):
                pass

            def do_POST(self):
                bench.got[self.path.split("?")[-1]] = json.loads(re.sub(r"http://127\.0\.0\.1:\d+/(?:old|new)/\w+\.html", "(the address of the page)", self.rfile.read(int(self.headers["Content-Length"])).decode("utf-8")))
                self.send_response(204)
                self.end_headers()

            def do_GET(self):
                path = urllib.parse.unquote(self.path.split("?")[0])
                if path in bench.pages:
                    body = bench.pages[path].encode()
                    self.send_response(200)
                    self.send_header("Content-Type", "text/html; charset=utf-8")
                    self.send_header("Content-Length", str(len(body)))
                    self.end_headers()
                    self.wfile.write(body)
                else:
                    super().do_GET()

            def list_directory(self, path):
                self.send_error(404)

            def translate_path(self, path):
                side, _, rest = path.lstrip("/").partition("/")
                for d in (bench.dirs.get(side), bench.dirs["new"]):
                    self.directory = d or bench.dirs["new"]
                    p = super().translate_path("/" + rest)
                    if os.path.isfile(p):
                        return p
                return os.path.join(bench.dirs["new"], "__missing__")

        self.server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), Handler)
        threading.Thread(target=self.server.serve_forever, daemon=True).start()

    def run(self, jobs, limit):
        """jobs: {id: (side, page, width)}"""
        procs, homes, port = [], [], self.server.server_port
        try:
            for i, (side, page, width) in jobs.items():
                self.pages[f"/{side}/{i}.html"] = page
                self.pages[f"/{i}.frame"] = f'<body style="margin:0"><iframe src="/{side}/{i}.html" width={width} height={tall(width)} style="border:0" allow="clipboard-write"></iframe>'
                homes.append(tempfile.mkdtemp())
                procs.append(subprocess.Popen([self.chrome, "--headless=new", "--disable-gpu", "--no-first-run", f"--user-data-dir={homes[-1]}",
                                               f"--window-size={max(width, 500) + 20},{tall(width) + 60}", f"http://127.0.0.1:{port}/{i}.frame"],
                                              stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL))
            end = time.time() + limit
            while time.time() < end and not all(i in self.got for i in jobs):
                time.sleep(0.1)
        finally:
            for p in procs:
                p.terminate()
            for p in procs:
                try:
                    p.wait(5)
                except subprocess.TimeoutExpired:
                    p.kill()
            for h in homes:
                shutil.rmtree(h, ignore_errors=True)


    def shot(self, old, new, now, dark, out):
        third = 'width=1920 height=1080 style="border:0;position:absolute;top:0;transform:scale(.3334);transform-origin:0 0;left:'
        for side, page in (("old", old), ("new", new)):
            self.pages[f"/{side}/shot.html"] = prepare(page, {}, "", now, dark, run=False)
        self.pages["/shot.frame"] = f'<body style="margin:0;background:#888"><iframe src="/old/shot.html" {third}0"></iframe><iframe src="/new/shot.html" {third}656px"></iframe>'
        home = tempfile.mkdtemp()
        try:
            subprocess.run([self.chrome, "--headless=new", "--disable-gpu", "--no-first-run", "--hide-scrollbars", f"--user-data-dir={home}", "--window-size=1296,360",
                            "--virtual-time-budget=5000", f"--screenshot={out}", f"http://127.0.0.1:{self.server.server_port}/shot.frame"],
                           stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=40)
        except subprocess.TimeoutExpired:
            pass
        finally:
            shutil.rmtree(home, ignore_errors=True)


def sizes(found):
    """'5 (13 15 17 30 68)' from {size: [count, sample]}"""
    return f"{len(found)} ({' '.join(f'{float(z):g}' for z in sorted(found, key=float))})"


def first_view(v):
    return f"largest text {v['lead']:g} times the body size, {v['boxes']} boxes drawn with lines, {v['count']} texts"


def big(charts):
    return sorted((c for c in charts if c["k"] == "chart"), key=lambda c: -c["area"])


def looks(v, width, was=None):
    """What a wide first view suggests. Thresholds come from pages that were liked or rejected, so treat them as questions."""
    if not v or width < 1000:
        return []
    out = []
    chart = big(v.get("charts", []))
    leads = v["lead"] >= 2.5 or chart and chart[0]["area"] * chart[0]["seen"] > 0.12 * v["room"] or was and v["lead"] >= was["lead"] * 0.9
    if v["count"] > 70 and not leads:
        out.append(f"nothing leads: {v['count']} texts and the largest is {v['peak']:g}px beside {v['body']:g}px body")
    if v["boxes"] > 10:
        out.append(f"{v['boxes']} boxes drawn with lines: group with surfaces and space instead")
    return out


def priorities(was, now, width):
    """What the client gave room or put first, and the new page does not."""
    if not was or not now or width < 1000:
        return []
    out, a, b = [], big(was["charts"]), big(now["charts"])
    if len(b) < len(a):
        out.append(f"{len(a)} charts before, {len(b)} now")
    if a and b and b[0]["area"] < 0.6 * a[0]["area"]:
        out.append(f"the largest chart has {round(100 * b[0]['area'] / a[0]['area'])}% of the area it had")
    if sum(c["seen"] >= 0.5 for c in b) < min(len(b), sum(c["seen"] >= 0.5 for c in a)):
        out.append("a chart that was in the first view is now below it")
    few = [sum(c["k"] == "small" for c in x["charts"]) for x in (was, now)]
    if few[1] < few[0]:
        out.append(f"{few[0]} small charts before, {few[1]} now")
    # a name that stands in two sections, such as a dish that is told and then priced, says nothing about order
    twice = {t for x in (was, now) for t, n in Counter(h[0] for h in x["heads"]).items() if n > 1}
    place = {t: (top, end) for t, top, end in now["heads"] if t and t not in twice}
    old = [h for h in was["heads"] if h[0] in place]
    for i, (t, _, end) in enumerate(old):
        for u, top, _ in old[i + 1:]:
            if top >= end + 24 and place[u][1] + 24 <= place[t][0]:
                out.append(f"{u!r} came after {t!r} and now comes before it")
    return out


def counts(texts, states):
    """The values of a clock or a countdown: many short numbers of one shape, each on the page for a moment only."""
    by, brief = {}, max(2, len(states) // 8)
    for t in texts:
        if len(t) < 30 and re.search(r"\d", t):
            by.setdefault(re.sub(r"\d+", "0", t), []).append(t)
    return [v for v in by.values() if sum(sum(t in s for s in states if s) <= brief for t in v) > 4]


def after_a_while(first, later):
    """Charts of one page that were in view at the start and are not two minutes later."""
    a, b = (sum(c["seen"] >= 0.5 for c in big(x or [])) for x in (first, later))
    return [f"after two minutes of running, {b} of {a} charts are still in view: a list that grows pushes them away. Let the list scroll in its own area"] if b < a else []


def read(path):
    with open(path, encoding="utf-8") as f:
        return f.read()


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("old")
    ap.add_argument("new")
    ap.add_argument("--width", type=int, nargs="+", default=[1920, 1280, 390])
    ap.add_argument("--steps", help="JavaScript file, see above")
    ap.add_argument("--dark", action="store_true", help="show both pages in dark mode")
    ap.add_argument("--shot", help="save the first view of both pages side by side in this PNG file")
    ap.add_argument("--fresh", action="store_true", help="look at the old page again instead of using what an earlier run saw")
    ap.add_argument("--max", type=int, default=40, help="most controls to click (default 40)")
    a = ap.parse_args(argv)
    chrome = find_chrome()
    if not chrome:
        print("No Chrome, Chromium or Edge found. Set CHROME, or compare by hand and say so in the report.")
        return 2
    old, new, steps = (read(p) if p else "" for p in (a.old, a.new, a.steps))
    limit = 25 + a.max * 0.6
    # the original does not change between two runs: keep what was seen for a day, clock included
    with open(__file__, encoding="utf-8") as f:
        me = f.read()  # a result of an earlier version of this script is not reused
    key = hashlib.sha256(json.dumps([old, steps, a.max, a.dark, me, os.path.dirname(os.path.abspath(a.old))]).encode()).hexdigest()[:24]
    store = os.path.join(tempfile.gettempdir(), f"undefault-{os.getuid() if hasattr(os, 'getuid') else 0}")
    kept, memo = {}, os.path.join(store, key + ".json")
    if os.path.isfile(memo) and time.time() - os.path.getmtime(memo) < 86400 and not a.fresh:
        try:
            with open(memo, encoding="utf-8") as f:
                kept = json.load(f)
        except (OSError, ValueError):
            pass
    now = kept.get("now") or int(time.time() * 1000)
    bench = Bench(chrome, os.path.abspath(a.old), os.path.abspath(a.new))
    # each width of the new page is measured against the same width of the old one: a menu the old page folds away on a phone is not lost
    bench.run({f"old{w}": ("old", prepare(old, {"id": f"old{w}", "seq": None, "max": a.max}, steps, now, a.dark), w) for w in a.width if f"old{w}" not in kept}, limit)
    bench.got.update({k: v for k, v in kept.items() if k != "now"})
    bases = {w: bench.got[f"old{w}"] for w in a.width if f"old{w}" in bench.got}
    if len(bases) < len(a.width):
        print("The old page did not finish. Try --max 15.")
        return 2
    try:
        os.makedirs(store, mode=0o700, exist_ok=True)
        with open(memo + f".{os.getpid()}", "w", encoding="utf-8") as f:
            json.dump({"now": now, **{k: v for k, v in bench.got.items() if k.startswith("old")}}, f)
        os.replace(memo + f".{os.getpid()}", memo)
    except OSError:
        pass
    if a.shot:
        bench.shot(old, new, now, a.dark, os.path.abspath(a.shot))
        print(f"{a.shot}: old at the left, new at the right")
    jobs = {f"new{w}": ("new", prepare(new, {"id": f"new{w}", "seq": bases[w]["SEQ"], "max": a.max}, steps, now, a.dark), w) for w in a.width}
    wide = next((w for w in a.width if w >= 1000), None)
    if wide:
        jobs["later"] = ("new", prepare(new, {"id": "later", "seq": [], "max": 0, "later": 120000}, "", now, a.dark), wide)
    bench.run(jobs, limit)
    bad = False
    broken = list(dict.fromkeys(x for b in bases.values() for x in b["F"] + b["E"]))
    if broken:
        print("On the old page itself:", "; ".join(broken))
    for w in a.width:
        r, base = bench.got.get(f"new{w}"), bases[w]
        print(f"\n== {w}px: {len(base['SEQ'])} controls clicked, {len(base['S'])} states compared" + (", in dark mode" if a.dark else ""))
        if not r:
            print("  did not finish")
            bad = True
            continue
        print(f"  font sizes: {sizes(base['T'])} before, {sizes(r['T'])} now")
        if w >= 1000 and r.get("V") and base.get("V"):
            print(f"  first view: {first_view(base['V'])} before\n              {first_view(r['V'])} now")
        missing, added, icons = {}, {}, []
        # an answer that comes a little sooner than before is not new text: look in every state of the old page
        ever = [t for v in base["S"].values() if v for t in v]
        order = list(base["S"])
        for state, was in base["S"].items():
            has = r["S"].get(state)
            if has is None or was is None:
                continue
            words, gone = difference(was, has)
            icons += [t for t in gone if t not in icons]
            for t in words:
                if t in missing:
                    continue
                after = next((s for s in order[order.index(state) + 1:] if r["S"].get(s) and not difference([t], r["S"][s])[0]), None)
                missing[t] = state + (f"; there after {after}" if after else "")
            for t in difference(difference(has, was)[0], ever)[0]:
                added.setdefault(t, state)
        for run in counts(missing, list(base["S"].values())):
            for t in run:
                del missing[t]
            missing[" ".join(run[:4])] = f"and {len(run) - 4} more values of one running count, fine if the count still runs"
        look = priorities(base.get("V"), r.get("V"), w) + looks(r.get("V"), w, base.get("V"))
        if w == wide and bench.got.get("later"):
            look += after_a_while(bench.got["later"]["V"]["charts"], bench.got["later"]["L"])
        checks = [c for c in r["A"] if not (c.startswith("covered") and c in base["A"])]
        lost = [f for f in r["F"] if f not in base["F"]]
        for title, items in (("missing text", [f"{t[:80]!r} ({s})" for t, s in missing.items()]), ("added text", [f"{t[:80]!r} ({s})" for t, s in added.items()]),
                             ("control not found", lost), ("page error", r["E"]), ("check", checks), ("look", look)):
            for x in items[:30]:
                print(f"  {title}: {x}")
            if len(items) > 30:
                print(f"  {title}: and {len(items) - 30} more")
            bad = bad or bool(items)
        if lost:
            print("  (a control that is not found changes every later state, so look at that first)")
        if icons:
            print("  icons drawn as characters that are gone, fine if redrawn or decorative:", " ".join(icons))
        if not (missing or added or lost or r["E"] or checks or look):
            print("  nothing missing, nothing added, checks pass")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
