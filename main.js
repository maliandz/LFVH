{
const news=[['fete','Vie scolaire','Fête de fin d’année : les classes sur scène','12 juin 2027'],['classe','Pédagogie','Semaine des langues au primaire','20 mars 2027'],
 ['diplomes2','Examens','Remise des diplômes du baccalauréat','8 juillet 2027'],['prof','Équipe','Formation des enseignants avec le réseau AEFE','4 février 2027'],
 ['parent','Familles','Réunion parents-professeurs du premier trimestre','8 octobre 2026'],['lycee','Orientation','Forum des études supérieures','15 janvier 2027']];
const $=s=>document.querySelector(s),$$=s=>[...document.querySelectorAll(s)];
const tr=$('#track');
tr.innerHTML=news.map(([k,t,h,d])=>`<article class="card"><div class="im"><img src="assets/img/${k}.jpg" alt="" loading="lazy"></div><div class="bd"><span class="tag">${t}</span><h3>${h}</h3><p class="date">${d}</p></div></article>`).join('');
const step=()=>tr.querySelector('.card').offsetWidth+26;
$('.ar.next').addEventListener('click',()=>tr.scrollBy({left:step(),behavior:'smooth'}));
$('.ar.prev').addEventListener('click',()=>tr.scrollBy({left:-step(),behavior:'smooth'}));

// header, menu, progress
const hdr=$('.hdr'),prog=$('.progress');
const onScroll=()=>{const y=scrollY,h=document.documentElement.scrollHeight-innerHeight;hdr.classList.toggle('sc',y>30);prog.style.transform=`scaleX(${h>0?y/h:0})`};
addEventListener('scroll',onScroll,{passive:true});onScroll();
const bur=$('.burger'),nav=$('#nav');
bur.addEventListener('click',()=>{const o=bur.getAttribute('aria-expanded')!=='true';bur.setAttribute('aria-expanded',o);nav.classList.toggle('open',o)});
nav.addEventListener('click',e=>{if(e.target.closest('a')){bur.setAttribute('aria-expanded','false');nav.classList.remove('open')}});
const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting)$$('.nav a').forEach(a=>a.classList.toggle('on',a.getAttribute('href')==='#'+e.target.id))}),{rootMargin:'-45% 0px -50% 0px'});
['top','projet','cycles','actus','contact'].forEach(id=>{const s=document.getElementById(id);s&&io.observe(s)});

// form (demo)
$('#rdv').addEventListener('submit',e=>{e.preventDefault();const f=e.target;$('.msg').textContent=`Merci ${f.n.value.split(' ')[0]} ! Démo : aucune demande n’est envoyée depuis cette maquette.`;f.reset()});

const reduce=matchMedia('(prefers-reduced-motion: reduce)').matches;
const count=el=>{const n=+el.dataset.count,s=el.dataset.suffix||'';if(reduce){el.textContent=n+s;return}let t0;const st=t=>{t0??=t;const p=Math.min(1,(t-t0)/1800),v=Math.round(n*(1-Math.pow(1-p,4)));el.textContent=v+s;if(p<1)requestAnimationFrame(st)};requestAnimationFrame(st)};

// split h2 into words for a masked reveal
$$('h2.split').forEach(h=>{const walk=n=>{[...n.childNodes].forEach(c=>{if(c.nodeType===3){const f=document.createDocumentFragment();c.textContent.split(/(\s+)/).forEach(w=>{if(!w)return;if(/^\s+$/.test(w)){f.append(w);return}const o=document.createElement('span');o.className='wd';const i=document.createElement('span');i.textContent=w;o.append(i);f.append(o)});c.replaceWith(f)}else walk(c)})};walk(h)});

const start=()=>{
 if(reduce||!window.gsap){$$('[data-count]').forEach(count);return}
 gsap.registerPlugin(ScrollTrigger);
 const E='power3.out';

 // hero intro
 const tl=gsap.timeline({defaults:{ease:'power4.out'}});
 tl.from('.panel',{clipPath:'polygon(100% 0,100% 0,100% 100%,100% 100%)',duration:1.3,ease:'power3.inOut'},0)
   .from('.panel-emb',{scale:.3,rotate:-120,opacity:0,duration:1.6,ease:'back.out(1.4)'},.5)
   .from('.ph-door',{yPercent:18,opacity:0,duration:1.2},.55)
   .from('.ph-door img',{scale:1.3,duration:1.8,ease:'power2.out'},.55)
   .from('.badge',{y:20,opacity:0,duration:.8},.2)
   .from('h1 .ln>span',{yPercent:115,duration:1.1,stagger:.12},.3)
   .from('.hl path',{strokeDasharray:260,strokeDashoffset:260,duration:1,ease:'power2.inOut'},1.1)
   .from('.lead,.cta>*,.ticks li',{y:26,opacity:0,duration:.8,stagger:.07},.8)
   .from('.fcard',{scale:.4,opacity:0,y:30,duration:.9,stagger:.15,ease:'back.out(1.8)'},1.2)
   .from('.doodle',{scale:0,opacity:0,rotate:-90,duration:1,stagger:.2,ease:'back.out(2)'},1.3);
 // idle float of hero cards
 $$('.fcard').forEach((c,i)=>gsap.to(c,{y:i%2?10:-10,duration:2.4+i*.4,repeat:-1,yoyo:true,ease:'sine.inOut',delay:2+i*.3}));
 gsap.to('.doodle.d1',{rotate:360,duration:24,repeat:-1,ease:'none'});
 gsap.to('.panel-emb',{rotate:90,ease:'none',scrollTrigger:{trigger:'.hero',start:'top top',end:'bottom top',scrub:true}});

 // parallax
 $$('[data-speed]').forEach(el=>{const s=+el.dataset.speed,sec=el.closest('section')||el.parentElement;
  gsap.fromTo(el,{y:()=>-s*120},{y:()=>s*120,ease:'none',scrollTrigger:{trigger:sec,start:'top bottom',end:'bottom top',scrub:true,invalidateOnRefresh:true}})});

 // h2 word reveal
 $$('h2.split').forEach(h=>gsap.from(h.querySelectorAll('.wd>span'),{yPercent:110,rotate:4,duration:1,stagger:.06,ease:E,scrollTrigger:{trigger:h,start:'top 88%'}}));

 // single reveals: data-r = up (default) | left | right | scale | clip
 $$('[data-r]').forEach(el=>{const k=el.dataset.r||'up',st={trigger:el,start:'top 88%'};
  if(k==='clip'){gsap.fromTo(el,{clipPath:'inset(0 100% 0 0 round 28px)'},{clipPath:'inset(0 0% 0 0 round 28px)',duration:1.4,ease:'power4.inOut',scrollTrigger:st});gsap.from(el.querySelector('img'),{scale:1.35,duration:1.8,ease:E,scrollTrigger:st});return}
  const from={opacity:0,duration:1,ease:E,scrollTrigger:st};
  if(k==='up')from.y=50;if(k==='left')from.x=-70;if(k==='right')from.x=70;if(k==='scale'){from.scale=.9;from.y=60;from.duration=1.2}
  gsap.from(el,from)});

 // staggered groups
 $$('[data-stagger]').forEach(g=>gsap.from(g.children,{y:60,opacity:0,scale:.96,duration:.9,stagger:.1,ease:E,scrollTrigger:{trigger:g,start:'top 85%'}}));
 $$('.pc').forEach((p,i)=>gsap.from(p.querySelector('.im img'),{scale:1.25,duration:1.6,ease:E,scrollTrigger:{trigger:p,start:'top 85%'}}));

 // handwriting underline + blob morph
 gsap.from('.hand svg path',{strokeDasharray:130,strokeDashoffset:130,duration:1.2,delay:.4,ease:'power2.inOut',scrollTrigger:{trigger:'.hand',start:'top 85%'}});
 gsap.to('.blob',{borderRadius:'58% 42% 55% 45%/45% 58% 42% 55%',rotate:6,duration:6,repeat:-1,yoyo:true,ease:'sine.inOut'});
 gsap.to('.sun',{rotate:180,ease:'none',scrollTrigger:{trigger:'.proj',start:'top bottom',end:'bottom top',scrub:true}});
 gsap.from('.checks svg',{scale:0,duration:.6,stagger:.12,ease:'back.out(3)',scrollTrigger:{trigger:'.checks',start:'top 85%'}});

 // feature icons bounce
 gsap.from('.fi .ic',{scale:0,rotate:-30,duration:.8,stagger:.08,ease:'back.out(2.2)',scrollTrigger:{trigger:'.fg6',start:'top 85%'}});

 // stats: emblem spin + count-up
 gsap.to('.st-emb',{rotate:120,ease:'none',scrollTrigger:{trigger:'.stats',start:'top bottom',end:'bottom top',scrub:true}});
 $$('[data-count]').forEach(el=>ScrollTrigger.create({trigger:el,start:'top 88%',once:true,onEnter:()=>count(el)}));
 gsap.from('.sg>div',{y:40,opacity:0,stagger:.1,duration:.9,ease:E,scrollTrigger:{trigger:'.sg',start:'top 88%'}});

 // espaces emblems + banner emblem
 $$('.dc img,.bn-emb').forEach(el=>gsap.fromTo(el,{rotate:-60},{rotate:60,ease:'none',scrollTrigger:{trigger:el.parentElement,start:'top bottom',end:'bottom top',scrub:true}}));

 addEventListener('load',()=>ScrollTrigger.refresh());
};
if(document.readyState==='complete')start();else addEventListener('load',start);
}
