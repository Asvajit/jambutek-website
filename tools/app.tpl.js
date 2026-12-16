
<script>
{
const $=s=>document.querySelector(s);
const R=__DATA__;
const esc=s=>String(s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const q=s=>encodeURIComponent('Jambutek '+s);
const STORES=[['Beatport',r=>r.bp||'https://www.beatport.com/search?q='+q(r.t)],['Bandcamp',r=>r.bc||'https://bandcamp.com/search?q='+q(r.t)],['Spotify',r=>'https://open.spotify.com/search/'+q(r.t)],['Apple Music',r=>'https://music.apple.com/us/search?term='+q(r.t)],['SoundCloud',r=>r.sc||'https://soundcloud.com/search?q='+q(r.t)]];
const SPOTS=[[0,15.4],[21.6,16.9],[44.4,13.1],[63.5,11],[80.8,19.2]];
const groups=[['All',R],['EPs',R.filter(r=>r.k==='ep')],['Compilations',R.filter(r=>r.k==='va')],['Vinyl',R.filter(r=>r.k==='wax')],['Mixes',R.filter(r=>r.k==='mix')]];
const flow=$('#flow'),trk=$('#trk');
let list=R,cur=R.findIndex(r=>r.cat==='JBTK035'),els=[];
const cols=['#e9414b','#3d6db5','#3fbfa6'];
function build(){
  flow.innerHTML=list.map((r,i)=>`<button class="cv${r.disc?' disc':''}" data-i="${i}" role="option" aria-label="${esc(r.cat+' '+r.t)}" style="${r.img&&!r.rimg?`background-image:url(img/${r.img})`:`background-color:${r.rimg?'#1b1b1b':cols[i%3]}`}">${r.num?esc(r.num):''}</button>`).join('');
  els=[...flow.children];trk.setAttribute('aria-valuemax',list.length);lay();
}
const done=new WeakSet();
function cover(el,r){if(!r.rimg||done.has(el))return;done.add(el);const tryIt=(u,next)=>{const im=new Image();im.onload=()=>{el.style.backgroundImage=`url("${u}")`};im.onerror=next;im.src=u};tryIt('img/'+r.img,()=>tryIt(r.rimg,()=>{el.style.backgroundColor=cols[els.indexOf(el)%3]}))}
function lay(){
  const u=flow.clientWidth/349,H=flow.clientHeight,S=348*u,top=(H-S)/2;
  els.forEach((el,i)=>{const d=i-cur,a=Math.abs(d),g=Math.sign(d);
    el.style.top=top+'px';
    el.style.transform=d===0?'none':`translateY(${g*(246+a*92)*u}px) translateZ(${(-60-a*10)*u}px) rotateX(${-g*48}deg)`;
    el.style.filter=d===0?'none':`grayscale(1) brightness(${Math.max(.5,.95-a*.06)})`;
    if(a<=9)cover(el,list[i]);el.style.opacity=a>6?0:1;el.style.zIndex=100-a;el.setAttribute('aria-selected',d===0);el.tabIndex=-1;});
  const r=list[cur];
  $('#rtitle').textContent=(r.a?r.a+' - ':'')+(r.k==='mix'?r.cat:r.t);
  $('#rtitle').style.textTransform='uppercase';
  $('#rmeta').textContent=[r.y,r.k==='mix'?'MIX':r.cat].filter(Boolean).join(' / ');
  const mx=r.k==='mix';$('#buy').hidden=mx;$('#mixbuy').hidden=!mx;if(mx){$('#mxsc').href=r.sc;$('#mxmc').href=r.mc||'#';$('#mixbuy').classList.toggle('sconly',!r.mc);$('#mxsc').setAttribute('aria-label','SoundCloud: '+r.t);$('#mxmc').setAttribute('aria-label','Mixcloud: '+r.t)}
  $('#buy').querySelectorAll('a').forEach(x=>x.remove());
  STORES.forEach(([n,f],k)=>{const x=document.createElement('a');x.href=f(r);x.target='_blank';x.rel='noopener';x.setAttribute('aria-label',n+': '+r.t);x.style.left=SPOTS[k][0]+'%';x.style.width=SPOTS[k][1]+'%';$('#buy').appendChild(x)});
  const p=list.length>1?cur/(list.length-1):0;
  $('#fill').style.height=(p*100)+'%';$('#knob').style.top=(p*100)+'%';
  trk.setAttribute('aria-valuenow',cur+1);trk.setAttribute('aria-valuetext',r.cat+' '+r.t);
}
// FLICK SOUND: soft click when the selected record changes. Remove this block and the tick() call in go() to drop it (or open with ?nosound).
let actx=null,tbuf=null,tlast=0;const nosound=/[?&]nosound\b/.test(location.search);
const wake=()=>{if(nosound)return;try{actx=actx||new (window.AudioContext||window.webkitAudioContext)();if(actx.state==='suspended')actx.resume()}catch(e){}};
['pointerdown','keydown','touchstart'].forEach(t=>addEventListener(t,wake,{passive:true}));
function tick(){if(!actx)return;if(actx.state!=='running'){actx.resume().then(()=>{if(actx.state==='running')tick()}).catch(()=>{});return}const now=actx.currentTime;if(now-tlast<.035)return;tlast=now;
  if(!tbuf){const n=Math.floor(actx.sampleRate*.03);tbuf=actx.createBuffer(1,n,actx.sampleRate);const d=tbuf.getChannelData(0);for(let i=0;i<n;i++)d[i]=(Math.random()*2-1)*Math.pow(1-i/n,3)}
  const src=actx.createBufferSource();src.buffer=tbuf;src.playbackRate.value=.9+Math.random()*.2;
  const f=actx.createBiquadFilter();f.type='bandpass';f.frequency.value=1900;f.Q.value=1.1;
  const g=actx.createGain();g.gain.value=.11;src.connect(f).connect(g).connect(actx.destination);src.start(now)}
const go=n=>{n=Math.max(0,Math.min(list.length-1,n));if(n!==cur){cur=n;lay();tick()}};
const CW=[[102,14],[102,14],[218,15],[130,9],[130,0]];
$('#chips').innerHTML=groups.map(([n,l],k)=>`<button data-k="${k}" aria-pressed="${k===0}" style="--cw:${CW[k][0]};--cg:${CW[k][1]}">${n} ${l.length}</button>`).join('');
$('#chips').onclick=e=>{const b=e.target.closest('button');if(!b)return;const g=groups[+b.dataset.k];list=g[1];cur=0;for(const x of $('#chips').children)x.setAttribute('aria-pressed',x===b);build()};
let acc=0;flow.addEventListener('wheel',e=>{e.preventDefault();acc+=e.deltaY;if(Math.abs(acc)>45){go(cur+Math.sign(acc));acc=0}},{passive:false});
let py=null,moved=false;
flow.addEventListener('pointerdown',e=>{py=e.clientY;moved=false;flow.setPointerCapture(e.pointerId)});
flow.addEventListener('pointermove',e=>{if(py===null)return;const dy=e.clientY-py;if(Math.abs(dy)>34){go(cur+(dy<0?1:-1));py=e.clientY;moved=true}});
flow.addEventListener('pointerup',e=>{const was=py!==null;py=null;if(!moved&&was){const b=document.elementsFromPoint(e.clientX,e.clientY).find(x=>x.classList&&x.classList.contains('cv'));if(b)go(+b.dataset.i)}});
flow.onkeydown=e=>{if(e.key==='ArrowDown'||e.key==='ArrowRight'){go(cur+1);e.preventDefault()}else if(e.key==='ArrowUp'||e.key==='ArrowLeft'){go(cur-1);e.preventDefault()}};
trk.onkeydown=flow.onkeydown;
$('#fup').onclick=()=>go(cur-1);$('#fdn').onclick=()=>go(cur+1);
const fromY=y=>{const b=trk.getBoundingClientRect();go(Math.round(Math.max(0,Math.min(1,(y-b.top)/b.height))*(list.length-1)))};
let dragT=false;trk.addEventListener('pointerdown',e=>{dragT=true;trk.setPointerCapture(e.pointerId);fromY(e.clientY)});
trk.addEventListener('pointermove',e=>{if(dragT)fromY(e.clientY)});trk.addEventListener('pointerup',()=>dragT=false);
const ro=new ResizeObserver(()=>lay());ro.observe(flow);
build();

/* the lever, pulled from outside the machine */
$('#spin').onclick=()=>{const f=$('#slots');try{f.contentWindow.postMessage('jambutek-spin','*')}catch(e){}};

/* stats: each digit rolls up like a reel when the section comes into view */
const roll=!matchMedia('(prefers-reduced-motion: reduce)').matches;
const stats=[...document.querySelectorAll('.stat b')].map((b,si)=>{
  const txt=b.textContent.trim();b.setAttribute('aria-label',txt);
  b.innerHTML=[...txt].map((ch,di)=>{const d=+ch,n=10*(2+di)+d+1;
    return `<span class="dg" aria-hidden="true"><i data-n="${n}">${Array.from({length:n},(_,k)=>`<span>${k%10}</span>`).join('')}</i></span>`}).join('');
  return [...b.querySelectorAll('i')].map((el,di)=>({el,n:+el.dataset.n,delay:si*120+di*140}));
}).flat();
const setStats=(on,anim)=>stats.forEach(({el,n,delay})=>{
  el.style.transition=anim?`transform ${1.5+delay/1000}s cubic-bezier(.16,.84,.3,1) ${delay}ms`:'none';
  el.style.transform=on?`translateY(${-(n-1)/n*100}%)`:'translateY(0)';});
if(roll){
  setStats(false,false);
  const so=new IntersectionObserver(es=>{for(const en of es){if(en.isIntersecting){setStats(false,false);void document.body.offsetWidth;setStats(true,true)}else setStats(false,false)}},{threshold:.9});
  const row=document.querySelector('.stat');if(row)so.observe(row);
}else setStats(true,false);
// CURSOR TRAIL: the rainbow cursor from cursor-effects by Tim Holman (github.com/tholman/cursor-effects, MIT licence), in pink and white.
// Remove this block to drop it (or open with ?notrail). Only runs with a mouse; the library itself stays off when the device asks for reduced motion.
if(matchMedia('(pointer:fine)').matches&&!/[?&]notrail\b/.test(location.search)){
  const rainbowCursor=function(t){let e,n,i,o=t&&t.element,s=o||document.body,h=window.innerWidth,c=window.innerHeight,l={x:h/2,y:h/2},a=[];const r=t?.length||20,d=t?.colors||["#FE0000","#FD8C00","#FFE500","#119F0B","#0644B3","#C22EDC"],u=t?.size||3;let A=!1;const m=window.matchMedia("(prefers-reduced-motion: reduce)");function g(){if(m.matches)return console.log("This browser has prefers reduced motion turned on, so the cursor did not init"),!1;e=document.createElement("canvas"),n=e.getContext("2d"),e.style.top="0px",e.style.left="0px",e.style.pointerEvents="none",o?(e.style.position="absolute",s.appendChild(e),e.width=s.clientWidth,e.height=s.clientHeight):(e.style.position="fixed",document.body.appendChild(e),e.width=h,e.height=c),s.addEventListener("mousemove",p),window.addEventListener("resize",f),y()}function f(t){h=window.innerWidth,c=window.innerHeight,o?(e.width=s.clientWidth,e.height=s.clientHeight):(e.width=h,e.height=c)}function p(t){if(o){const e=s.getBoundingClientRect();l.x=t.clientX-e.left,l.y=t.clientY-e.top}else l.x=t.clientX,l.y=t.clientY;if(!1===A){A=!0;for(let t=0;t<r;t++)e=l.x,n=l.y,void 0,a.push(new w(e,n))}var e,n}function y(){!function(){n.clearRect(0,0,h,c),n.lineJoin="round";let t=[],e=l.x,i=l.y;a.forEach((function(n,o,s){let h=s[o+1]||s[0];n.position.x=e,n.position.y=i,t.push({x:e,y:i}),e+=.4*(h.position.x-n.position.x),i+=.4*(h.position.y-n.position.y)})),d.forEach(((e,i)=>{n.beginPath(),n.strokeStyle=e,t.length&&n.moveTo(t[0].x,t[0].y+i*(u-1)),t.forEach(((t,e)=>{0!==e&&n.lineTo(t.x,t.y+i*u)})),n.lineWidth=u,n.lineCap="round",n.stroke()}))}(),i=requestAnimationFrame(y)}function v(){e.remove(),cancelAnimationFrame(i),s.removeEventListener("mousemove",p),window.addEventListener("resize",f)}function w(t,e){this.position={x:t,y:e}}return m.onchange=()=>{m.matches?v():g()},g(),{destroy:v}};
  rainbowCursor({length:20,size:3,colors:['#ec166c','#ffffff','#ec166c','#ffffff']});
  const cv=document.body.lastElementChild;if(cv&&cv.tagName==='CANVAS')cv.style.zIndex=9998;
}
}
</script>
</body>
</html>
