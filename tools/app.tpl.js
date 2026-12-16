
<script>
{
const $=s=>document.querySelector(s);
const R=__DATA__;
const esc=s=>String(s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const q=s=>encodeURIComponent('Jambutek '+s);
const STORES=[['Beatport',r=>'https://www.beatport.com/search?q='+q(r.t)],['Bandcamp',r=>'https://bandcamp.com/search?q='+q(r.t)],['Spotify',r=>'https://open.spotify.com/search/'+q(r.t)],['Apple Music',r=>'https://music.apple.com/us/search?term='+q(r.t)],['SoundCloud',r=>'https://soundcloud.com/search?q='+q(r.t)]];
const SPOTS=[[0,15.4],[21.6,16.9],[44.4,13.1],[63.5,11],[80.8,19.2]];
const groups=[['All',R],['EPs',R.filter(r=>r.k==='ep')],['Compilations',R.filter(r=>r.k==='va')],['Vinyl',R.filter(r=>r.k==='wax')],['Mixes',R.filter(r=>r.k==='mix')]];
const flow=$('#flow'),trk=$('#trk');
let list=R,cur=R.findIndex(r=>r.cat==='JBTK035'),els=[];
const cols=['#e9414b','#3d6db5','#3fbfa6'];
function build(){
  flow.innerHTML=list.map((r,i)=>`<button class="cv${r.disc?' disc':''}" data-i="${i}" role="option" aria-label="${esc(r.cat+' '+r.t)}" style="${r.img?`background-image:url(img/${r.img})`:`background:${cols[i%3]}`}">${r.num?esc(r.num):''}</button>`).join('');
  els=[...flow.children];trk.setAttribute('aria-valuemax',list.length);lay();
}
function lay(){
  const u=flow.clientWidth/349,H=flow.clientHeight,S=348*u,top=(H-S)/2;
  els.forEach((el,i)=>{const d=i-cur,a=Math.abs(d),g=Math.sign(d);
    el.style.top=top+'px';
    el.style.transform=d===0?'none':`translateY(${g*(246+a*92)*u}px) translateZ(${(-60-a*10)*u}px) rotateX(${-g*48}deg)`;
    el.style.filter=d===0?'none':`grayscale(1) brightness(${Math.max(.5,.95-a*.06)})`;
    el.style.opacity=a>6?0:1;el.style.zIndex=100-a;el.setAttribute('aria-selected',d===0);el.tabIndex=-1;});
  const r=list[cur];
  $('#rtitle').textContent=(r.a?r.a+' - ':'')+(r.k==='mix'?r.cat:r.t);
  $('#rtitle').style.textTransform='uppercase';
  $('#rmeta').textContent=[r.y,r.k==='mix'?'MIX':r.cat].filter(Boolean).join(' / ');
  $('#buy').querySelectorAll('a').forEach(x=>x.remove());
  STORES.forEach(([n,f],k)=>{const x=document.createElement('a');x.href=f(r);x.target='_blank';x.rel='noopener';x.setAttribute('aria-label',n+': search for '+r.t);x.style.left=SPOTS[k][0]+'%';x.style.width=SPOTS[k][1]+'%';$('#buy').appendChild(x)});
  const p=list.length>1?cur/(list.length-1):0;
  $('#fill').style.height=(p*100)+'%';$('#knob').style.top=(p*100)+'%';
  trk.setAttribute('aria-valuenow',cur+1);trk.setAttribute('aria-valuetext',r.cat+' '+r.t);
}
const go=n=>{n=Math.max(0,Math.min(list.length-1,n));if(n!==cur){cur=n;lay()}};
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

/* PARALLAX: start. The characters drift a little slower than the page. At rest in a centred
   section the offset is zero, so the layout matches the design. To remove: delete this block
   and the PARALLAX css lines (or open the site with ?noparallax to compare). */
if(!/[?&]noparallax/.test(location.search)&&!matchMedia('(prefers-reduced-motion: reduce)').matches){
  const desk=matchMedia('(min-width:900px) and (min-aspect-ratio:1/1)'),AMT=46;
  const chars=[...document.querySelectorAll('.ch')].map(el=>({el,sec:el.closest('section,footer')}));
  let tick=false;
  const place=()=>{tick=false;const vh=innerHeight,u=Math.min(innerWidth/1440,vh/900);
    for(const c of chars){
      if(!desk.matches){c.el.style.removeProperty('--py');continue}
      const r=c.sec.getBoundingClientRect(),d=Math.max(-1,Math.min(1,(r.top+r.height/2-vh/2)/vh));
      c.el.style.setProperty('--py',(d*AMT*u).toFixed(1)+'px');}};
  const ask=()=>{if(!tick){tick=true;requestAnimationFrame(place)}};
  addEventListener('scroll',ask,{passive:true});addEventListener('resize',ask);place();
}
/* PARALLAX: end */
}
</script>
</body>
</html>
