(()=>{
const $=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
const doux=!matchMedia('(prefers-reduced-motion:reduce)').matches,petit=()=>innerWidth<=860;
/* UTM */
const CLES=['utm_source','utm_medium','utm_campaign','utm_content','utm_term'],q=new URLSearchParams(location.search);let utm={};
try{utm=JSON.parse(sessionStorage.getItem('utm')||'{}');let n=0;CLES.forEach(k=>{if(q.get(k)){utm[k]=q.get(k).slice(0,120);n=1}});if(!n&&!utm.utm_source&&document.referrer){const h=new URL(document.referrer).hostname.replace(/^www\./,'');if(!/(^|\.)lescalinglab\.com$/.test(h)){utm.utm_source=h.slice(0,60);utm.utm_medium=/chatgpt|openai|perplexity|gemini|copilot|claude\.ai|grok|mistral|deepseek|meta\.ai/.test(h)?'ia':'site';n=1}}if(n)sessionStorage.setItem('utm',JSON.stringify(utm))}catch(e){}
/* grille */
const fond=$('#fond');if(doux){const c=Math.floor(innerWidth/40),l=Math.floor(innerHeight/40),n=petit()?9:24;for(let i=0;i<n;i++){const e=document.createElement('i');e.style.cssText='left:'+(Math.floor(Math.random()*c)*40+1)+'px;top:'+(Math.floor(Math.random()*l)*40+1)+'px;animation-delay:'+(-Math.random()*6.5).toFixed(2)+'s;animation-duration:'+(5+Math.random()*4).toFixed(2)+'s';fond.append(e)}}
/* barre de progression */
const av=$('#avance');let pr=false;addEventListener('scroll',()=>{if(!pr){pr=true;requestAnimationFrame(()=>{pr=false;av.style.transform='scaleX('+scrollY/(document.documentElement.scrollHeight-innerHeight)+')'})}},{passive:true});
/* apparitions, surlignages */
const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}}),{rootMargin:'0px 0px -12% 0px'});$$('.rv,.mq,.pola').forEach(e=>io.observe(e));
const po=$('#pola');new IntersectionObserver((es,o)=>{if(es[0].isIntersecting){o.disconnect();setTimeout(()=>po.classList.add('fini'),1700)}}).observe(po);
/* fenetres */
const ouvre=d=>{if(!d.open)d.showModal()};$$('dialog').forEach(d=>d.addEventListener('click',e=>{if(e.target===d||e.target.closest('[data-ferme]'))d.close()}));
const vol=$('#volet');$('#ouvrir-menu').addEventListener('click',()=>ouvre(vol));$$('a',vol).forEach(a=>a.addEventListener('click',()=>vol.close()));
const lec=$('#lec'),boite=$('#lec-v');lec.addEventListener('close',()=>boite.replaceChildren());
const cap=$('#cap'),mur=$$('#mur button');let ici=0;
const voir=(b,i)=>{const g=$('#cap-i');g.src=b.dataset.img;g.alt='Capture : '+b.dataset.qui;$('#cap-q').textContent=b.dataset.qui;$('#cap-t').textContent=b.dataset.txt;ici=i;$('#cap-f').hidden=i<0;$('#cap-f').style.display=i<0?'none':'';ouvre(cap)};
const tourne=n=>{if(ici<0)return;const i=(ici+n+mur.length)%mur.length;voir(mur[i],i)};
$('#cap-av').addEventListener('click',()=>tourne(-1));$('#cap-ap').addEventListener('click',()=>tourne(1));cap.addEventListener('keydown',e=>{if(e.key==='ArrowLeft')tourne(-1);if(e.key==='ArrowRight')tourne(1)});
document.addEventListener('click',e=>{const v=e.target.closest('[data-yt]'),c=e.target.closest('[data-img]');if(e.metaKey||e.ctrlKey)return;
  if(v){e.preventDefault();const f=document.createElement('iframe');f.src='https://www.youtube-nocookie.com/embed/'+v.dataset.yt+'?autoplay=1&rel=0&playsinline=1';f.title=v.dataset.titre;f.allow='autoplay; encrypted-media; picture-in-picture; fullscreen';f.allowFullscreen=true;boite.replaceChildren(f);ouvre(lec)}
  else if(c){e.preventDefault();voir(c,mur.indexOf(c))}});
/* demonstration */
const demo=$('#demo'),et=$$('.etape',demo),vu=$$('.vue',demo);let k=0,jeu=null,main=false;
const va=i=>{k=i;et.forEach((b,j)=>b.setAttribute('aria-current',i===j));vu.forEach((v,j)=>v.classList.toggle('on',i===j));if(demo.classList.contains('joue')){demo.classList.remove('joue');void demo.offsetWidth;demo.classList.add('joue')}};
const arrete=()=>{clearInterval(jeu);jeu=null;demo.classList.remove('joue')};
et.forEach((b,i)=>b.addEventListener('click',()=>{main=true;arrete();va(i);if(innerWidth<861)$('.tel').scrollIntoView({block:'start',behavior:doux?'smooth':'instant'})}));
if(doux)new IntersectionObserver(([e])=>{if(main)return;if(e.isIntersecting&&!jeu){demo.classList.add('joue');va(k);jeu=setInterval(()=>va((k+1)%4),4800)}else if(!e.isIntersecting)arrete()},{threshold:.35}).observe($('.tel'));
/* modules a onglets : panneau a droite, ou sous le bouton sur mobile */
$$('[data-mod]').forEach(m=>{const g=m.firstElementChild,d=m.lastElementChild,bs=$$('.ong',m),ps=$$('.pan',m);
  const pose=()=>bs.forEach((b,i)=>petit()?b.after(ps[i]):d.append(ps[i]));
  const montre=(i,bascule)=>{const ouvert=bs[i].getAttribute('aria-expanded')==='true';const y=bs[i].getBoundingClientRect().top;bs.forEach((b,j)=>{const o=j===i&&!(bascule&&ouvert);b.setAttribute('aria-expanded',o);ps[j].hidden=!o});if(petit())scrollBy({top:bs[i].getBoundingClientRect().top-y,behavior:'instant'})};
  let auto=null;const halte=()=>{clearInterval(auto);auto=null;m.classList.remove('defile')};
  bs.forEach((b,i)=>b.addEventListener('click',()=>{m.dataset.main=1;halte();montre(i,petit())}));
  if(doux)new IntersectionObserver(([e])=>{if(petit()||m.dataset.main)return;if(e.isIntersecting&&!auto){m.classList.add('defile');auto=setInterval(()=>{const i=(bs.findIndex(b=>b.getAttribute('aria-expanded')==='true')+1)%bs.length;montre(i);m.classList.remove('defile');void m.offsetWidth;m.classList.add('defile')},6500)}else if(!e.isIntersecting)halte()},{threshold:.4}).observe(m);pose();let l=petit();addEventListener('resize',()=>{if(l!==petit()){l=petit();pose();if(!l&&!bs.some(b=>b.getAttribute('aria-expanded')==='true'))montre(0)}})});
/* mur */
const M=$('#mur'),rg=$$('ul',M);const glisse=()=>{const r=M.getBoundingClientRect(),t=(innerHeight-r.top)/(innerHeight+r.height),p=Math.min(1,Math.max(0,(t-.3)/.42));rg.forEach((u,i)=>{const x=Math.max(0,u.scrollWidth-innerWidth*.93);u.style.transform='translate3d('+(i%2?-x+x*p:-x*p)+'px,0,0)'})};
rg.forEach(u=>u.addEventListener('focusin',e=>{if(petit()||!e.target.matches(':focus-visible'))return;const r=e.target.getBoundingClientRect(),m=new DOMMatrix(getComputedStyle(u).transform).m41,d=r.left<40?40-r.left:r.right>innerWidth-40?innerWidth-40-r.right:0;if(d)u.style.transform='translate3d('+(m+d)+'px,0,0)'}));
if(!petit()){glisse();if(doux){let a=false,on=false;const go=()=>{if(on&&!a){a=true;requestAnimationFrame(()=>{a=false;glisse()})}};new IntersectionObserver(([e])=>{on=e.isIntersecting;go()},{rootMargin:'200px'}).observe(M);addEventListener('scroll',go,{passive:true})}}
/* calendly */
const base='https://calendly.com/qualifiedappointments/scale-ton-agence-icia-a-30k-m-en-1-to-1-yt',plein=new URL(base);Object.entries(utm).forEach(([c,v])=>plein.searchParams.set(c,v));$('#agenda-lien').href=$('#agenda-ouvrir').href=plein.href;
let charge=false;const cal=()=>{if(charge)return;charge=true;const s=document.createElement('script');s.src='https://assets.calendly.com/assets/external/widget.js';s.async=true;s.onload=()=>{const z=document.createElement('div');z.className='calendly-inline-widget';$('#agenda').append(z);const n={utm_source:'utmSource',utm_medium:'utmMedium',utm_campaign:'utmCampaign',utm_content:'utmContent',utm_term:'utmTerm'},u={};Object.entries(utm).forEach(([c,v])=>u[n[c]]=v);window.Calendly.initInlineWidget({url:base+'?hide_gdpr_banner=1&hide_event_type_details=1&hide_landing_page_details=1&background_color=0c0c1e&text_color=ffffff&primary_color=8f87ff',parentElement:z,utm:u,resize:true})};document.head.append(s)};
addEventListener('message',e=>{if(e.origin==='https://calendly.com'&&e.data&&e.data.event==='calendly.event_type_viewed'){const a=$('.att');if(a)a.remove()}});
new IntersectionObserver((es,o)=>{if(es[0].isIntersecting){o.disconnect();cal()}},{rootMargin:'1100px 0px'}).observe($('#apply'));$$('a[href="#apply"]').forEach(a=>a.addEventListener('pointerdown',cal,{once:true,passive:true}));
})();
