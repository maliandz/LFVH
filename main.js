{
const news=[['fete','Vie scolaire','Fête de fin d’année : les classes sur scène','12 juin 2027'],['classe','Pédagogie','Semaine des langues au primaire','20 mars 2027'],
 ['diplomes','Examens','Remise des diplômes du baccalauréat','8 juillet 2027'],['prof','Équipe','Formation des enseignants avec le réseau AEFE','4 février 2027'],
 ['parent','Familles','Réunion parents-professeurs du premier trimestre','8 octobre 2026'],['diplomes2','Orientation','Forum des études supérieures','15 janvier 2027']];
const cyc=[['parent','#F2B134','Maternelle','Petite, moyenne et grande section.'],['classe','#1F8A70','Élémentaire','Du CP au CM2.'],
 ['college','#3B7DD8','Collège','De la 6e à la 3e, diplôme national du brevet.'],['lycee','#E8692B','Lycée','De la seconde à la terminale, baccalauréat français.']];
const acts=['Football','Natation','Théâtre','Échecs','Robotique','Chorale','Arts plastiques','Club lecture','Basket-ball','Journal du lycée','Débat','Cinéma'];
const $=s=>document.querySelector(s),$$=s=>[...document.querySelectorAll(s)];
$('#track').innerHTML=news.map(([k,t,h,d])=>`<article class="card"><div class="im"><img src="assets/img/${k}.jpg" alt="" loading="lazy"></div><div class="bd"><span class="tag">${t}</span><h3>${h}</h3><p class="date">${d}</p></div></article>`).join('');
$('#cg').innerHTML=cyc.map(([k,c,n,s])=>`<a class="cy reveal" href="#cycles" style="--c:${c}"><div class="im"><img src="assets/img/${k}.jpg" alt="" loading="lazy"></div><div class="bd"><h3>${n}</h3><p>${s}</p><span>Découvrir →</span></div></a>`).join('');
const li=acts.map(a=>`<li>${a}</li>`).join('');$('#mq1').innerHTML=li+li;$('#mq2').innerHTML=li+li;

// header, menu, progress, sticky
const hdr=$('.hdr'),prog=$('.progress'),st=$('.sticky');
const onScroll=()=>{const y=scrollY,h=document.documentElement.scrollHeight-innerHeight;hdr.classList.toggle('sc',y>40);prog.style.transform=`scaleX(${h>0?y/h:0})`;st.classList.toggle('on',y>innerHeight*.6)};
addEventListener('scroll',onScroll,{passive:true});onScroll();
const bur=$('.burger'),nav=$('#nav');
bur.addEventListener('click',()=>{const o=bur.getAttribute('aria-expanded')!=='true';bur.setAttribute('aria-expanded',o);nav.classList.toggle('open',o)});
nav.addEventListener('click',e=>{if(e.target.closest('a')){bur.setAttribute('aria-expanded','false');nav.classList.remove('open')}});
const secs=['bienvenue','cycles','actus','espaces','contact'].map(id=>document.getElementById(id));
const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){$$('.nav a').forEach(a=>a.classList.toggle('on',a.getAttribute('href')==='#'+e.target.id))}}),{rootMargin:'-45% 0px -50% 0px'});
secs.forEach(s=>s&&io.observe(s));

// form
$('#rdv').addEventListener('submit',e=>{e.preventDefault();const f=e.target;$('.msg').textContent=`Merci ${f.n.value.split(' ')[0]} ! Démo : aucune demande n’est envoyée depuis cette maquette.`;f.reset()});

const reduce=matchMedia('(prefers-reduced-motion: reduce)').matches;
const count=el=>{const n=+el.dataset.count,s=el.dataset.suffix||'';if(reduce){el.textContent=n+s;return}let t0;const step=t=>{t0??=t;const p=Math.min(1,(t-t0)/1600),v=Math.round(n*(1-Math.pow(1-p,3)));el.textContent=v+s;if(p<1)requestAnimationFrame(step)};requestAnimationFrame(step)};

const start=()=>{
 if(reduce||!window.gsap){$$('[data-count]').forEach(count);return}
 document.documentElement.classList.add('js');
 gsap.registerPlugin(ScrollTrigger);
 // hero intro
 const tl=gsap.timeline({defaults:{ease:'power4.out'}});
 tl.from('.hero-bg img',{scale:1.18,duration:2.2,ease:'power2.out'},0)
   .from('.hero h1 .line>span',{yPercent:110,duration:1.1,stagger:.12},.2)
   .from('.hero .kick,.hero .lead,.hero .cta,.hero-chips span',{y:30,opacity:0,duration:.9,stagger:.08},.6)
   .from('.float',{scale:0,rotate:-90,opacity:0,duration:1.2,stagger:.15,ease:'back.out(1.6)'},.5);
 // generic parallax
 $$('[data-speed]').forEach(el=>{const s=+el.dataset.speed;const sec=el.closest('section')||el.parentElement;
  gsap.fromTo(el,{yPercent:-s*40},{yPercent:s*40,ease:'none',scrollTrigger:{trigger:sec,start:'top bottom',end:'bottom top',scrub:true}})});
 gsap.to('.f1',{rotate:180,ease:'none',scrollTrigger:{trigger:'.hero',start:'top top',end:'bottom top',scrub:true}});
 gsap.to('.hero-in',{opacity:0,y:-80,ease:'none',scrollTrigger:{trigger:'.hero',start:'center center',end:'bottom top',scrub:true}});
 // reveals
 $$('.reveal').forEach(el=>gsap.to(el,{opacity:1,y:0,duration:1,ease:'power3.out',scrollTrigger:{trigger:el,start:'top 88%'}}));
 // door clip reveal
 gsap.fromTo('.door.clip',{clipPath:'inset(100% 0 0 0)'},{clipPath:'inset(0% 0 0 0)',duration:1.4,ease:'power3.inOut',scrollTrigger:{trigger:'.door',start:'top 80%'}});
 // story emblem
 gsap.fromTo('.story-emb',{rotate:-90,scale:.5,opacity:0},{rotate:0,scale:1,opacity:1,ease:'none',scrollTrigger:{trigger:'.story',start:'top 80%',end:'center center',scrub:true}});
 gsap.from('.story-in > :not(.story-emb)',{y:50,opacity:0,stagger:.12,duration:1,ease:'power3.out',scrollTrigger:{trigger:'.story-in',start:'top 70%'}});
 // numbers
 $$('[data-count]').forEach(el=>ScrollTrigger.create({trigger:el,start:'top 85%',once:true,onEnter:()=>count(el)}));
 // actus horizontal pin
 const mm=gsap.matchMedia();
 mm.add('(min-width: 801px)',()=>{const tr=$('#track');const dist=()=>Math.max(0,tr.scrollWidth-innerWidth+48);
  gsap.to(tr,{x:()=>-dist(),ease:'none',scrollTrigger:{trigger:'.actus',pin:'.actus-pin',start:'top top',end:()=>'+='+dist(),scrub:1,invalidateOnRefresh:true}})});
 mm.add('(max-width: 800px)',()=>{$('#track').parentElement.style.overflowX='auto'});
 // proviseur photo zoom
 gsap.fromTo('.mot-ph .zoom img',{scale:1.25},{scale:1,ease:'none',scrollTrigger:{trigger:'.mot',start:'top bottom',end:'bottom top',scrub:true}});
 // marquees driven by scroll
 const m1=gsap.to('#mq1',{xPercent:-50,repeat:-1,duration:40,ease:'none'});
 const m2=gsap.fromTo('#mq2',{xPercent:-50},{xPercent:0,repeat:-1,duration:46,ease:'none'});
 ScrollTrigger.create({trigger:'.act',start:'top bottom',end:'bottom top',onUpdate:s=>{const v=Math.min(4,1+Math.abs(s.getVelocity())/600);gsap.to([m1,m2],{timeScale:v,duration:.3,overwrite:true});gsap.to([m1,m2],{timeScale:1,duration:1.2,delay:.3})}});
 // duo / inscriptions
 gsap.fromTo('.ins-emb',{rotate:-45,scale:.6},{rotate:45,scale:1,ease:'none',scrollTrigger:{trigger:'.ins',start:'top bottom',end:'bottom top',scrub:true}});
 gsap.from('.ins-in > *',{y:40,opacity:0,stagger:.1,duration:1,ease:'power3.out',scrollTrigger:{trigger:'.ins-in',start:'top 75%'}});
 addEventListener('load',()=>ScrollTrigger.refresh());
};
if(document.readyState==='complete')start();else addEventListener('load',start);
}
