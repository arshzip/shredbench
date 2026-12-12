// ShredBench page logic: fills scores, tables and animations from data.js (window.SHRED).
// No prose lives here except short labels; the words are in index.html.
{
const DATA=window.SHRED, $=s=>document.querySelector(s), esc=s=>String(s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
const VERD={pass:'Rebuilt',partial:'Partly',fail:'Failed'};
const pct=v=>Math.round(v*100)+'%', mins=s=>s<120?s+' s':Math.round(s/60)+' min', LV=DATA.levels;
const fill=(root,k,v)=>root.querySelectorAll(`[data-fill="${k}"]`).forEach(e=>e.textContent=v);
$('#feedimg').src=DATA.docA;$('#docA').src=DATA.docA;$('#docB').src=DATA.docB;
fill(document,'full',`${LV.filter(L=>L.word_rec>=.999).length} of ${LV.length}`);
fill(document,'l6',pct(LV[5].word_rec));
let bh='';for(let i=0;i<16;i++)bh+=`<i style="left:${i*6.25}%;width:6.1%;background-image:url(${DATA.docA});background-position:${i/15*100}% 0;--r:${(Math.random()*8-4).toFixed(1)}deg;animation-delay:${(Math.random()*.4).toFixed(2)}s"></i>`;
$('#bin').innerHTML=bh;
$('#ladder').innerHTML=LV.map((L,i)=>`<div class="row"><a href="#${L.id}">Level ${i+1}: ${esc(L.label)}<small>${L.n.toLocaleString()} pieces · ${mins(L.secs)}</small></a>
<div class="bars"><div class="bar"><span>Words recovered</span><div><i data-w="${L.word_rec*100}"></i></div><b>${pct(L.word_rec)}</b></div>
<div class="bar n"><span>Neighbours placed</span><div><i data-w="${L.nbr*100}"></i></div><b>${pct(L.nbr)}</b></div></div>
<span class="chip ${L.verdict}">${VERD[L.verdict]}</span></div>`).join('');
requestAnimationFrame(()=>setTimeout(()=>document.querySelectorAll('.bar i').forEach(e=>e.style.width=e.dataset.w+'%'),150));
$('#files').innerHTML='<thead><tr><th>Level</th><th>Files</th><th>Image type</th><th>Piece size (px)</th><th>Folder size</th><th>Decoy pieces</th></tr></thead><tbody>'+
 LV.map((L,i)=>{const f=L.files;return `<tr><td>${i+1}</td><td>${L.n.toLocaleString()} PNG</td><td>${f.mode=='RGBA'?'RGBA, transparent outside piece':'RGB'}</td><td>${f.wmin}–${f.wmax} x ${f.hmin}–${f.hmax}</td><td>${f.kb>=1024?(f.kb/1024).toFixed(1)+' MB':f.kb+' KB'}</td><td>${L.decoys||'none'}</td></tr>`}).join('')+'</tbody>';
$('#prompt').textContent=DATA.prompt;

function Lvl(i,L,art){
  art.id=L.id;
  fill(art,'title',`Level ${i+1}: ${L.label}`);
  const lead=art.querySelector('[data-fill="lead"]');lead.innerHTML=`<span class="chip ${L.verdict}">${VERD[L.verdict]}</span> ${esc(L.desc)}.`;
  art.querySelector('.stats').outerHTML=`<div class="stats">
<div><b>${pct(L.word_rec)}</b><span>words recovered</span></div>
<div><b>${pct(L.text_sim)}</b><span>text similarity, in order</span></div>
<div><b>${pct(L.nbr)}</b><span>inked neighbour pairs right</span></div>
<div><b>${pct(L.orient)}</b><span>inked pieces turned the right way</span></div>
${L.decoys?`<div><b>${L.decoys_rej} of ${L.decoys}</b><span>decoys thrown out</span></div><div><b>${L.real_disc}</b><span>real pieces wrongly dropped</span></div>`:''}
<div><b>${mins(L.secs)}</b><span>${L.tools} tool calls</span></div>
<div><b>${L.code}% / ${100-L.code}%</b><span>code / looking at images</span></div>
<div><b>${esc(L.conf)}</b><span>agent's own confidence</span></div>
</div><details><summary>Opus's transcription</summary><pre>${esc(L.transcription)}</pre></details>`;
  art.querySelector('.viz').innerHTML=`<div class="stage"><canvas role="img" aria-label="Animation of level ${i+1} pieces moving from a shuffled pile into the model's reconstruction"></canvas>
<div class="ctl"><button class="rp">Replay</button><button class="er" aria-pressed="false">Show mistakes</button>
<div class="key"><span style="--c:#ff5a6e">misplaced or wrongly dropped</span><span style="--c:#e6a63c">decoy kept</span></div></div></div>`;
  const cv=art.querySelector('canvas'),ctx=cv.getContext('2d'),img=new Image();
  let ready=false,started=false,t0=null,done=false,err=false,P=[],W=0,H=0,raf=0;
  const ease=t=>t<.5?4*t*t*t:1-((-2*t+2)**3)/2,lerp=(a,b,t)=>a+(b-a)*t;
  function layout(){
    W=cv.clientWidth;H=Math.round(W*0.92);const d=devicePixelRatio||1;cv.width=W*d;cv.height=H*d;cv.style.height=H+'px';ctx.setTransform(d,0,0,d,0,0);
    const pl=L.pieces.filter(p=>p[4]>=0),ds=L.pieces.filter(p=>p[4]<0);
    const cw=p=>p[4]%180?p[3]:p[2],ch=p=>p[4]%180?p[2]:p[3];
    let x0=1e9,y0=1e9,x1=-1e9,y1=-1e9;pl.forEach(p=>{x0=Math.min(x0,p[6]);y0=Math.min(y0,p[7]);x1=Math.max(x1,p[6]+cw(p));y1=Math.max(y1,p[7]+ch(p))});
    if(!pl.length){x0=y0=0;x1=y1=1}
    const tray=ds.length?W*.24:0,pad=12,aw=W-tray-pad*2-(tray?8:0),ah=H-pad*2,s=Math.min(aw/(x1-x0),ah/(y1-y0)),ox=pad+(aw-(x1-x0)*s)/2,oy=pad+(ah-(y1-y0)*s)/2;
    const n=ds.length,tx=W-tray-pad/2,cell=n?Math.sqrt(tray*(H-pad*2)/n)*.95:0,per=n?Math.max(1,Math.floor(tray/cell)):1;
    const R=k=>{const x=Math.sin(i*977+k*131.7)*43758.5;return x-Math.floor(x)};
    const di=new Map(ds.map((p,j)=>[p,j]));
    P=L.pieces.map((p,k)=>{
      const st={x:R(k)*W,y:R(k+.5)*H,a:(R(k+.3)-.5)*1.2,sx:1,sc:s};let en;
      if(p[4]>=0)en={x:ox+(p[6]-x0+cw(p)/2)*s,y:oy+(p[7]-y0+ch(p)/2)*s,a:-p[4]*Math.PI/180,sx:p[5]?-1:1,sc:s};
      else{const j=di.get(p);en={x:tx+(j%per+.5)*cell,y:pad+(Math.floor(j/per)+.5)*cell,a:0,sx:1,sc:cell*.85/Math.max(p[2],p[3])}}
      return{p,st,en,d:R(k+.7)*1.3}});
    draw(done?99:0);
  }
  function draw(t){
    ctx.fillStyle='#1c1d22';ctx.fillRect(0,0,W,H);if(!ready)return;
    for(const q of P){const e=ease(Math.min(1,Math.max(0,(t-.4-q.d)/1.7))),a=q.st,b=q.en,p=q.p,sc=lerp(a.sc,b.sc,e);
      ctx.save();ctx.translate(lerp(a.x,b.x,e),lerp(a.y,b.y,e));ctx.scale(lerp(a.sx,b.sx,e)*sc,sc);ctx.rotate(lerp(a.a,b.a,e));
      ctx.drawImage(img,p[0],p[1],p[2],p[3],-p[2]/2,-p[3]/2,p[2],p[3]);
      if(err&&e>=1&&(p[8]==2||p[8]==5||p[8]==4)){ctx.fillStyle=p[8]==4?'rgba(230,166,60,.6)':'rgba(255,90,110,.55)';ctx.fillRect(-p[2]/2,-p[3]/2,p[2],p[3])}
      ctx.restore()}
  }
  function frame(ts){if(t0==null)t0=ts;const t=(ts-t0)/1000;draw(t);if(t<3.6)raf=requestAnimationFrame(frame);else{done=true;draw(99)}}
  function start(instant){started=true;cancelAnimationFrame(raf);if(!ready)return;if(instant){done=true;draw(99);return}done=false;t0=null;raf=requestAnimationFrame(frame)}
  img.onload=()=>{ready=true;layout();if(started)start(RM)};img.src=L.atlas;
  art.querySelector('.rp').addEventListener('click',()=>start(false));
  const eb=art.querySelector('.er');eb.addEventListener('click',()=>{err=!err;eb.setAttribute('aria-pressed',err);if(done)draw(99);else start(true)});
  const ro=new ResizeObserver(()=>{if(cv.clientWidth&&cv.clientWidth!==W)layout()});ro.observe(cv);
  const io=new IntersectionObserver(es=>{if(es[0].isIntersecting){io.disconnect();start(RM)}},{threshold:.25});io.observe(cv);
  layout();
}
LV.forEach((L,i)=>{const art=document.querySelector(`article[data-level="${L.id}"]`);if(art)Lvl(i,L,art)});
}
