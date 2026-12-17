(()=>{
const $=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
const calme=matchMedia('(prefers-reduced-motion:reduce)'),doux=()=>!calme.matches;
const NB=' ';

/* UTM : gardés d'une page à l'autre, rendus à Calendly */
const CLES=['utm_source','utm_medium','utm_campaign','utm_content','utm_term'];
const lireUtm=()=>{const q=new URLSearchParams(location.search);let o={};try{o=JSON.parse(sessionStorage.getItem('utm')||'{}')}catch(e){}
  let n=false;CLES.forEach(k=>{if(q.get(k)){o[k]=q.get(k).slice(0,120);n=true}});if(n)try{sessionStorage.setItem('utm',JSON.stringify(o))}catch(e){}return o};
const utm=lireUtm();

/* en-tête */
const entete=$('#entete'),ctaOuv=$('#cta-ouv');
new IntersectionObserver(([e])=>entete.classList.toggle('passe',!e.isIntersecting&&e.boundingClientRect.top<80),{rootMargin:'-70px 0px 0px'}).observe(ctaOuv);
new IntersectionObserver(([e])=>entete.classList.toggle('nuit',!e.isIntersecting&&e.boundingClientRect.top<0),{rootMargin:'-72px 0px 0px'}).observe($('.ouv'));

/* fenêtres */
const ouvre=d=>{if(!d.open)d.showModal()};
$$('dialog').forEach(d=>{d.addEventListener('click',e=>{if(e.target===d||e.target.closest('[data-ferme]'))d.close()})});
const volet=$('#volet');$('#ouvrir-menu').addEventListener('click',()=>ouvre(volet));
$$('a',volet).forEach(a=>a.addEventListener('click',()=>volet.close()));
const lecteur=$('#lecteur'),boite=$('#lecteur-v');
const video=(id,titre,t)=>{const f=document.createElement('iframe');f.src='https://www.youtube-nocookie.com/embed/'+id+'?autoplay=1&rel=0&playsinline=1'+(t?'&start='+t:'');f.title=titre;f.allow='autoplay; encrypted-media; picture-in-picture; fullscreen';f.allowFullscreen=true;boite.replaceChildren(f);ouvre(lecteur)};
lecteur.addEventListener('close',()=>boite.replaceChildren());
document.addEventListener('click',e=>{const b=e.target.closest('[data-yt]');if(!b||e.metaKey||e.ctrlKey)return;e.preventDefault();video(b.dataset.yt,b.dataset.titre,b.dataset.debut)});

/* cent points, puis l'éclat */
const opp=$('.opp'),points=$('.points'),choisi=$('.points .choisi'),eclat=$('.eclat'),piste=$('.eclat-piste');
const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting)points.dataset.e=e.target.dataset.e}),{rootMargin:innerWidth<=820?'-78% 0px -20% 0px':'-46% 0px -46% 0px'});
$$('.pas').forEach(p=>io.observe(p));
if(doux()){points.dataset.e='0';
  let prevu=false,vue=false;
  const trace=()=>{prevu=false;const r=piste.getBoundingClientRect(),h=innerHeight,w=eclat.clientWidth,p=Math.min(1,Math.max(0,-r.top/(r.height-h)));
    const c=choisi.getBoundingClientRect(),haut=eclat.getBoundingClientRect().top;
    const x=c.left+c.width/2,y=Math.min(h*1.2,c.top+c.height/2-haut);
    const t=Math.min(1,p/.72),e=t*t*t*(t*(6*t-15)+10),max=Math.hypot(Math.max(x,w-x),Math.max(Math.abs(y),Math.abs(h-y)))+40;
    const r0=p>0?c.width/2:0;eclat.style.setProperty('--x',x+'px');eclat.style.setProperty('--y',y+'px');eclat.style.setProperty('--r',(p>0?r0+(max-r0)*e:0)+'px')};
  const demande=()=>{if(vue&&!prevu){prevu=true;requestAnimationFrame(trace)}};
  new IntersectionObserver(([e])=>{vue=e.isIntersecting;demande()},{rootMargin:'100px'}).observe(piste);
  addEventListener('scroll',demande,{passive:true});addEventListener('resize',demande);
}

/* démonstration */
const D=__DONNEES__;
const ui={jour:$('#jour'),h:$('#heure'),recit:$('#recit'),temps:$('#temps'),fil:$('#fil'),barre:$('#barre'),ht:$('#heure-tel'),page:$('#v-page'),verrou:$('#v-verrou'),sms:$('#v-sms'),notif:$('#notif'),final:$('#final'),ann:$('#annonce'),rej:$('#rejouer')};
let metier='cuisines',mode='avec',k=4,jeu=null,touche=false,suite=false;
const p=(c,t,neuf)=>{const e=document.createElement('p');e.className=c+(neuf?' neuf':'');e.textContent=t;return e};
const rend=(anime)=>{const m=D[metier],s=m[mode][k];
  ui.jour.textContent=s.j;ui.h.textContent=s.h;ui.ht.textContent=s.h;ui.recit.textContent=s.t;ui.temps.value=k;ui.temps.style.setProperty('--p',k*20+'%');ui.temps.setAttribute('aria-valuetext',s.j+' '+s.h+'. '+s.t);
  const v=s.v;ui.page.classList.toggle('on',v==='page');ui.verrou.classList.toggle('on',v==='verrou');ui.sms.classList.toggle('on',v==='sms');ui.barre.style.color=v==='verrou'?'#fff':'#000';
  if(v==='page'){$('#p-url').textContent=s.p[0];$('#p-titre').textContent=s.p[1];$('#p-texte').textContent=s.p[2]}
  if(v==='verrou'){$('#l-jour').textContent=s.d;$('#l-heure').textContent=s.h;ui.notif.hidden=!s.n;if(s.n){ui.notif.classList.toggle('cal',s.n[0]==='cal');$('i',ui.notif).innerHTML=s.n[0]==='cal'?s.n[4]:TELSVG;$('#n-titre').textContent=s.n[1];$('#n-texte').textContent=s.n[2];$('#n-quand').textContent=s.n[3]}}
  if(v==='sms'){$('#s-init').textContent=m.i;$('#s-nom').textContent=m.c;const l=[];for(let i=1;i<=k;i++)(m.avec[i].m||[]).forEach(x=>l.push([x,i===k]));
    const avant=ui.fil.childElementCount;ui.fil.replaceChildren(...l.map(([x,n])=>{if(x[0]==='t'){const t=document.createElement('time');t.textContent=x[1];return t}return p(x[0],x[1],anime&&n)}))}
  ui.final.textContent=mode==='avec'?m.final:m.perdu;$('#final-note').style.visibility=mode==='avec'?'':'hidden'};
const TELSVG=$('#notif i').innerHTML;
const choisir=v=>{mode=v;$('[name=mode][value='+v+']').checked=true};
const icone=e=>{$('span',ui.rej).textContent=e==='joue'?'Pause':e==='pause'?'Reprendre':'Rejouer la scène';$('path',ui.rej).setAttribute('d',e==='joue'?'M6 4h4v16H6zM14 4h4v16h-4z':'M6 4l14 8-14 8z')};
let pause=false;
const stop=()=>{clearTimeout(jeu);jeu=null;suite=false;pause=false;icone('fini')};
const pas=()=>{jeu=setTimeout(()=>{if(k<5){k++;rend(true);pas()}else if(suite){suite=false;choisir('avec');k=0;rend(true);pas()}else{stop();ui.ann.textContent=ui.recit.textContent+' '+ui.final.textContent}},k===5?2000:mode==='sans'?1450:2300)};
const joue=deux=>{stop();suite=!!deux;if(deux)choisir('sans');k=0;rend(true);icone('joue');pas()};
ui.rej.addEventListener('click',()=>{touche=true;if(jeu){clearTimeout(jeu);jeu=null;pause=true;icone('pause')}else if(pause){pause=false;icone('joue');pas()}else joue(true)});
ui.temps.addEventListener('input',()=>{touche=true;stop();k=+ui.temps.value;rend(true)});
$$('[name=metier]').forEach(r=>r.addEventListener('change',()=>{touche=true;metier=r.value;doux()?joue():rend();r.parentElement.scrollIntoView({block:'nearest',inline:'center',behavior:doux()?'smooth':'auto'})}));
$$('[name=mode]').forEach(r=>r.addEventListener('change',()=>{touche=true;stop();mode=r.value;rend(true);ui.ann.textContent=ui.recit.textContent}));
const voulu=new URLSearchParams(location.search).get('metier');
if(voulu&&D[voulu]){metier=voulu;$('[name=metier][value='+voulu+']').checked=true;rend()}
if(doux()){const o=new IntersectionObserver(([e])=>{if(e.isIntersecting&&!touche){o.disconnect();joue(true)}},{threshold:.55});choisir('sans');k=0;rend();o.observe($('.tel'));
  new IntersectionObserver(([e])=>{if(!e.isIntersecting&&jeu){stop();choisir('avec');k=5;rend()}}).observe($('.demo'))}

/* interviews */
const I=__INTERVIEWS__,noms=$$('#noms button'),cadre=$('#itw'),ecranI=$('.ecran-itw'),photos=$$('img',cadre);
const montre=i=>{noms.forEach((b,j)=>b.setAttribute('aria-pressed',i===j));photos.forEach((g,j)=>{if(i===j)g.loading='eager';g.classList.toggle('on',i===j)});const d=I[i];cadre.dataset.yt=d.yt;cadre.href='https://www.youtube.com/watch?v='+d.yt;cadre.dataset.debut=d.t;cadre.dataset.titre=d.n+', interview';$('#itw-bouton').textContent='Voir l’interview ('+d.min+NB+'min)';$('#itw-cite').textContent=d.c;$('#itw-qui').textContent=d.q};
if(innerWidth<=820)noms[0].parentElement.append(ecranI);
noms.forEach((b,i)=>b.addEventListener('click',()=>{montre(i);if(innerWidth<=820){const y=b.getBoundingClientRect().top;b.parentElement.append(ecranI);scrollBy({top:b.getBoundingClientRect().top-y,behavior:'instant'})}}));

/* photos */
const rail=$('#rail'),rA=$('#r-av'),rP=$('#r-ap'),bord=()=>{rA.disabled=rail.scrollLeft<8;rP.disabled=rail.scrollLeft>rail.scrollWidth-rail.clientWidth-8};
rA.addEventListener('click',()=>rail.scrollBy({left:-rail.clientWidth*.7,behavior:doux()?'smooth':'auto'}));rP.addEventListener('click',()=>rail.scrollBy({left:rail.clientWidth*.7,behavior:doux()?'smooth':'auto'}));
rail.addEventListener('scroll',bord,{passive:true});bord();

/* mur de stories */
const mur=$('#mur'),rangs=$$('#mur ul'),vue=$('#vue'),cartes=$$('#mur button');let ici=0;
const voir=i=>{ici=(i+cartes.length)%cartes.length;const b=cartes[ici];const g=$('#vue-img');g.src=b.dataset.img;g.alt='Capture : '+b.dataset.qui;$('#vue-qui').textContent=b.dataset.qui;$('#vue-txt').textContent=b.dataset.txt;ouvre(vue)};
cartes.forEach((b,i)=>b.addEventListener('click',()=>voir(i)));
$('#vue-av').addEventListener('click',()=>voir(ici-1));$('#vue-ap').addEventListener('click',()=>voir(ici+1));
vue.addEventListener('keydown',e=>{if(e.key==='ArrowLeft')voir(ici-1);if(e.key==='ArrowRight')voir(ici+1)});
rangs.forEach(u=>u.addEventListener('focusin',e=>{if(innerWidth<=820||!e.target.matches(':focus-visible'))return;const r=e.target.getBoundingClientRect(),m=new DOMMatrix(getComputedStyle(u).transform).m41,d=r.left<40?40-r.left:r.right>innerWidth-40?innerWidth-40-r.right:0;if(d)u.style.transform='translate3d('+(m+d)+'px,0,0)'}));
const glisse=()=>{const r=mur.getBoundingClientRect(),t=(innerHeight-r.top)/(innerHeight+r.height),q=Math.min(1,Math.max(0,(t-.34)/.36));rangs.forEach((u,i)=>{const ex=u.scrollWidth-innerWidth*.93;const d=Math.max(0,ex);u.style.transform='translate3d('+(i%2?-d+d*q:-d*q)+'px,0,0)'})};
if(innerWidth>820){glisse();if(doux()){let a=false,on=false;const go=()=>{if(on&&!a){a=true;requestAnimationFrame(()=>{a=false;glisse()})}};new IntersectionObserver(([e])=>{on=e.isIntersecting;go()},{rootMargin:'200px'}).observe(mur);addEventListener('scroll',go,{passive:true})}}

/* calcul */
const C={obj:5000,prix:1500,mois:2},B={obj:[1000,30000,1000],prix:[500,5000,250],mois:[1,3,1]};
const nb=n=>String(n).replace(/\B(?=(\d{3})+$)/g,NB);let dit;
const calcule=()=>{const cli=Math.ceil(C.obj/C.prix),tenus=Math.ceil(cli/.15),pris=Math.ceil(tenus/.7),msg=Math.ceil(pris/.04),j=Math.ceil(msg/(C.mois*21.67));
  $$('#calcul button').forEach(b=>{const c=b.dataset.c;b.disabled=b.dataset.s==='1'?C[c]>=B[c][1]:C[c]<=B[c][0]});$('#c-obj').textContent=nb(C.obj)+NB+'€';$('#c-prix').textContent=nb(C.prix)+NB+'€';$('#c-mois').textContent=C.mois+NB+'mois';$('#c-cli').textContent=cli;$('#c-msg').textContent=nb(j);
  $('#c-note').textContent='Taux de débutant, pas des promesses : 4 rendez-vous pour 100 messages, 7 patrons sur 10 qui viennent, 15'+NB+'% qui signent. Pour '+cli+(cli>1?' clients':' client')+', ça fait '+nb(msg)+' messages et '+nb(pris)+' rendez-vous pris. '+(j>60?'À ce rythme, un humain seul ne tient pas : vise un client qui paie plus cher, ou donne-toi plus de temps.':'Montants facturés, avant impôts, cotisations et logiciels.');
  clearTimeout(dit);dit=setTimeout(()=>$('#c-annonce').textContent=cli+' clients, '+j+' messages par jour',450)};
$$('#calcul button').forEach(b=>b.addEventListener('click',()=>{const c=b.dataset.c,[a,z,s]=B[c];C[c]=Math.min(z,Math.max(a,C[c]+s*b.dataset.s));calcule()}));

/* Calendly : chargé à l'approche, jamais avant */
const base='https://calendly.com/qualifiedappointments/scale-ton-agence-icia-a-30k-m-en-1-to-1-yt',plein=new URL(base);
Object.entries(utm).forEach(([c,v])=>plein.searchParams.set(c,v));$('#agenda-lien').href=$('#agenda-ouvrir').href=plein.href;
const agenda=$('#agenda');let charge=false;
const calendly=()=>{if(charge)return;charge=true;const s=document.createElement('script');s.src='https://assets.calendly.com/assets/external/widget.js';s.async=true;
  s.onload=()=>{const z=document.createElement('div');z.className='calendly-inline-widget';agenda.append(z);
    const n={utm_source:'utmSource',utm_medium:'utmMedium',utm_campaign:'utmCampaign',utm_content:'utmContent',utm_term:'utmTerm'},u={};Object.entries(utm).forEach(([c,v])=>u[n[c]]=v);
    window.Calendly.initInlineWidget({url:base+'?hide_gdpr_banner=1&hide_event_type_details=1&hide_landing_page_details=1&background_color=ffffff&text_color=0b0a1e&primary_color=3b2fe8',parentElement:z,utm:u,resize:true})};
  document.head.append(s)};
addEventListener('message',e=>{if(e.origin==='https://calendly.com'&&e.data&&e.data.event==='calendly.event_type_viewed'){const a=$('.attente',agenda);if(a)a.remove()}});
new IntersectionObserver((es,o)=>{if(es[0].isIntersecting){o.disconnect();calendly()}},{rootMargin:'1100px 0px'}).observe($('#apply'));
$$('a[href="#apply"]').forEach(a=>a.addEventListener('pointerdown',calendly,{once:true,passive:true}));
})();
