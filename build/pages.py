"""Pages secondaires : resultats, confidentialite, 404, agences/*, miroirs .md, llms.txt, sitemap. Usage : python3 build/pages.py [articles.json]"""
import sys, json, re, html
from pathlib import Path
sys.argv = [sys.argv[0]] + sys.argv[1:]
R = Path(__file__).resolve().parent.parent; B = R/'build'
src = (B/'build.py').read_text(encoding='utf-8'); exec(src[src.index('NB, NNB'):src.index('lst = lambda')], globals())
CSS_NOM = 'pages-v4.css'
css = re.sub(r'/\*.*?\*/', '', (B/'style.css').read_text(encoding='utf-8')+(B/'pages.css').read_text(encoding='utf-8'), flags=re.S); (R/'assets'/CSS_NOM).write_text(re.sub(r'\n+', '', css), encoding='utf-8')
FLECHE = PLAY
def typographie(s):
    out, i = [], 0
    for m in re.finditer(r'<svg\b.*?</svg>|<[^>]+>', s, flags=re.S):
        out.append(typo(s[i:m.start()])); out.append(m[0]); i = m.end()
    out.append(typo(s[i:])); return ''.join(out)
ENT = f'''<a class="saut" href="#contenu">Aller au contenu</a><div class="grille-fond" aria-hidden="true"></div><header class="nav"><div class="d"><a class="logo" href="/" aria-label="Scaling Lab', accueil">{LOGO}</a><nav aria-label="Navigation principale"><a href="/abde-chan">Qui je suis</a><a href="/programme-et-prix">Programme et prix</a><a href="/avis">Avis</a><a href="/resultats">Résultats</a><a href="/agences/">Guides</a></nav><div class="dr"><a class="btn" href="/#apply">Postuler</a></div></div></header>'''
UTM = "<script>(()=>{const q=new URLSearchParams(location.search),c=['utm_source','utm_medium','utm_campaign','utm_content','utm_term'];try{const o=JSON.parse(sessionStorage.getItem('utm')||'{}');let n=0;c.forEach(k=>{if(q.get(k)){o[k]=q.get(k).slice(0,120);n=1}});if(!n&&!o.utm_source&&document.referrer){const h=new URL(document.referrer).hostname.replace(/^www\\./,'');if(!/(^|\\.)lescalinglab\\.com$/.test(h)){o.utm_source=h.slice(0,60);o.utm_medium=/chatgpt|openai|perplexity|gemini|copilot|claude\\.ai|grok|mistral|deepseek|meta\\.ai/.test(h)?'ia':'site';n=1}}n&&sessionStorage.setItem('utm',JSON.stringify(o))}catch(e){}})()</script>"
CALC_V = "<script>(()=>{const $=i=>document.getElementById(i),n=i=>{const v=parseFloat($(i).value.replace(/[\\s\\u00a0\\u202f]/g,'').replace(',','.'));return isFinite(v)&&v>0?v:0},f=x=>Math.round(x).toLocaleString('fr-FR').replace(/[\\u202f\\s]/g,'\\u00a0'),a=x=>{const p=x>=1000?50:10;return Math.round(x/p)*p},m={prix(){const t=n('p-rdv')*Math.min(n('p-venus'),100)/100,g=t*Math.min(n('p-signe'),100)/100*n('p-vente')*Math.min(n('p-marge'),100)/100;$('p-gain').textContent=f(g)+'€ par mois';$('p-prix').textContent=g?f(a(g/10))+' à '+f(a(g/5))+'€ par mois':'0€';$('p-unite').textContent=t?f(g/10/t)+' à '+f(g/5/t)+'€':'0€'},revenu(){const c=n('r-jour')*n('r-mois')*260/12,p=c*Math.min(n('r-rdv'),100)/100,t=p*Math.min(n('r-venus'),100)/100,s=Math.round(t*Math.min(n('r-signe'),100)/100);$('r-total').textContent=f(c);$('r-pris').textContent=f(p);$('r-tenus').textContent=f(t);$('r-clients').textContent=f(s);$('r-ca').textContent=f(s*n('r-prix'))+'€'}};document.querySelectorAll('.calc').forEach(e=>{e.addEventListener('input',m[e.dataset.calc]);e.addEventListener('submit',x=>x.preventDefault())})})()</script>"
LIRE_V = "<script>document.addEventListener('click',e=>{const a=e.target.closest('a.vid');if(!a||e.metaKey||e.ctrlKey||e.shiftKey)return;e.preventDefault();const f=document.createElement('iframe');f.src='https://www.youtube-nocookie.com/embed/'+a.dataset.v+'?autoplay=1&rel=0&hl=fr';f.allow='autoplay; encrypted-media; picture-in-picture; fullscreen';f.allowFullscreen=true;f.title=a.querySelector('b').textContent;f.className='vid-l';a.querySelector('.im').replaceWith(f);a.classList.add('lu');a.removeAttribute('data-v');a.addEventListener('click',x=>x.preventDefault())})</script>"
def page(chemin, titre, desc, corps, ld=None, cls='', robots='index,follow,max-image-preview:large', md=True):
    url = 'https://lescalinglab.com/' + chemin
    t = typographie(f'{ENT}<main id="contenu">{corps}</main>{PIED}')
    h = f'''<!doctype html>
<html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(titre, quote=False)}</title><meta name="description" content="{html.escape(desc)}"><meta name="robots" content="{robots}">
<link rel="canonical" href="{url}"><meta name="theme-color" content="#06060F">
<meta property="og:type" content="{'article' if 'comment-' in chemin else 'website'}"><meta property="og:locale" content="fr_FR"><meta property="og:site_name" content="Scaling Lab'"><meta property="og:title" content="{html.escape(titre)}"><meta property="og:description" content="{html.escape(desc)}"><meta property="og:url" content="{url}"><meta property="og:image" content="https://lescalinglab.com/assets/v3/partage.jpg"><meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/favicon.svg" type="image/svg+xml"><link rel="apple-touch-icon" href="/apple-touch-icon.png"><link rel="preload" href="/assets/fonts/clash-display-500.woff2" as="font" type="font/woff2" crossorigin><link rel="stylesheet" href="/assets/{CSS_NOM}">
{'<script type="application/ld+json">'+json.dumps(ld, ensure_ascii=False, separators=(",", ":"))+'</script>' if ld else ''}</head>
<body class="page {cls}">{t}{UTM}{LIRE_V if "data-v=" in corps else ""}{CALC_V if "data-calc=" in corps else ""}</body></html>
'''
    f = R/(chemin + ('index.html' if chemin.endswith('/') else '.html')); f.parent.mkdir(parents=True, exist_ok=True); f.write_text(h, encoding='utf-8')
    if md: miroir(f.with_suffix('.md'), titre, desc, url, corps)
def miroir(f, titre, desc, url, corps):
    import markdownify
    c = re.sub(r'<(svg|script|style|dialog|nav)\b.*?</\1>', '', corps, flags=re.S); c = re.sub(r'<img\b[^>]*>', '', c)
    c = re.sub(r'href="/', 'href="https://lescalinglab.com/', c)
    m = markdownify.markdownify(typographie(c), heading_style='ATX', bullets='-'); m = re.sub(r'[ \t]+\n', '\n', m); m = re.sub(r'\n{3,}', '\n\n', m).strip()
    f.write_text(f'---\ntitle: {titre}\ndescription: {desc}\nurl: {url}\n---\n\n{m}\n', encoding='utf-8')
MOISJ = lambda d: f"{int(d[8:])} {'janvier février mars avril mai juin juillet août septembre octobre novembre décembre'.split()[int(d[5:7])-1]} {d[:4]}"
fil = lambda *x: '<p class="fil-ar">' + ' / '.join(f'<a href="{u}">{n}</a>' if u else n for n, u in x) + '</p>'
tete = lambda f, h1, ch: f'<div class="tete-page lueur-g"><div class="d">{f}<h1>{h1}</h1><p class="chapo">{ch}</p></div></div>'
def ariane(*x): return {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": i+1, "name": n, "item": 'https://lescalinglab.com'+u} for i, (n, u) in enumerate(x)]}

# ---- résultats
EL = [
 (ITW[0], "Deux associés, une agence de pub éparpillée entre un restaurant, un escape game et un magasin.", "Entre 5 000 et 7 000€ par mois.", "Ils parlaient à tout le monde, donc à personne. Pendant 8 mois, leurs pubs leur ont amené des gens froids, qui ne signaient que des petits montants.", "Tout sur la rénovation, là où ils avaient déjà leurs meilleurs résultats. Ils montrent leur visage et leurs preuves avant l'appel, et ils refusent les mauvais profils.", "Un outil de devis par IA, construit en 2 semaines et offert à leurs clients. Presque personne ne s'en est servi.", "Ils n'ont gardé que la rénovation et vendent un seul système. Plus de 70 000€ de contrats signés en un mois, plus de 21 000€ encaissés sur leur meilleur mois."),
 (ITW[1], "Étudiant, il gérait des pubs pour d'autres.", "Entre 3 000 et 4 000€ par mois.", "Il vendait son temps : 1 000€ de forfait par client, quel que soit le travail. Son premier centre d'épilation le payait 300 à 400€ par mois et récupérait 10 à 15 fois sa mise.", "Le centre paie 3 090€ d'installation, puis achète ses rendez-vous d'avance, autour de 50€ l'unité. Les fabricants et les distributeurs de machines lui envoient des clients.", "", "Avec un associé, il installe des systèmes d'acquisition chez des centres d'épilation. Plus de 58 000€ générés en deux mois. L'interview ne dit pas si c'est signé ou encaissé."),
 (ITW[2], "Son agence IA tournait, sans décoller.", "Environ 2 500€ par mois.", "Des sites à 2 000€ et du référencement à la carte. Aucun chiffre à montrer au client, et aucune idée de ce que donnerait le mois suivant.", "Un seul problème, une seule cible. Il installe tout le système : pubs, suivi des demandes, relances, avis Google. Entre 1 000 et 1 500€ par mois, par contrats de 3 mois renouvelables.", "", "Il s'est concentré sur les cliniques esthétiques. Environ 10 000€ encaissés par mois, et jusqu'à 17 000€ signés en un mois."),
 (ITW[3], "24 ans, ancien informaticien. Son agence vend à des experts-comptables, au Canada.", "Zéro.", "Il vendait des pubs Facebook. On lui répondait qu'un freelance faisait pareil pour moins cher, et presque tous voulaient le payer à la commission.", "Un client n'avait pas le temps de rappeler ses prospects et pensait embaucher quelqu'un. Abdou lui a installé une IA qui s'en charge, puis il a vendu le tout ensemble : pubs, chatbot, appels. Il dit avoir au moins doublé ses prix.", "", "15 000 dollars canadiens encaissés en un mois."),
 (ITW[4], "Deux associés qui ramènent des clients à des coachs et des formateurs avec YouTube.", "Environ 1 000€ par mois.", "Ils vendaient du montage et des miniatures, et on les traitait comme des freelances. Ils repoussaient la prospection parce qu'ils avaient déjà YouTube.", "Ils vendent la stratégie, et plus seulement le montage. 50 messages par jour, en plus des vidéos.", "Ils disent eux-mêmes n'avoir appliqué que 10% de ce que je leur demandais.", "9 800€ sur un mois, au bout de 3 mois et demi."),
 (ITW[5], "Une agence de réseaux sociaux, jusqu'à 20 clients à petit prix.", "Bloqué autour de 3 000€ par mois pendant plus de 4 ans.", "Des paniers de 250 à 450€, et jusqu'à 20 clients très différents à gérer. Pour lui, grandir voulait dire recruter, donc perdre sa marge.", "Une seule offre en quatre étapes, vendue en chantiers et en devis. Sur LinkedIn : une note vocale, puis une courte vidéo, sans rien vendre au premier message.", "Il estime avoir perdu 4 à 5 mois, débordé par ses anciens clients.", "Il a changé d'offre et s'est concentré sur l'habitat. Il a passé la barre des 10 000€ par mois."),
]
PARU = {'f5lM0ymB2SQ': '2026-10-15', 'E4vwqmR9ooo': '2025-01-23', 'R5c1iT4V_Ts': '2025-03-02', '7G31z3wOkSY': '2025-08-31', 'RnQPJ1ECUB4': '2025-05-18', '01uFZGnZreQ': '2025-11-16'}
def eleve(d, qui, av, bloc, decl, rate, ap):
    w = 1180 if d['yt'][0] == 'f' else 760
    return f'''<article class="carte eleve"><a class="im" href="https://www.youtube.com/watch?v={d["yt"]}" target="_blank" rel="noopener" aria-label="Voir l'interview de {d["n"]}"><img src="/assets/v3/{d["yt"]}-{w}.webp" srcset="/assets/v3/{d["yt"]}-460.webp 460w, /assets/v3/{d["yt"]}-{w}.webp {w}w" sizes="(max-width:860px) 92vw, 460px" width="{w}" height="{round(w*9/16)}" loading="lazy" decoding="async" alt=""><span class="rond">{PLAY}</span></a><div><h2>{d["n"]}</h2><p class="m">{d["m"]} · interview de {d["d"]}{", publiée le " + MOISJ(PARU[d["yt"]]) if d["yt"] in PARU else ""}</p><dl class="avap"><dt>Qui</dt><dd>{qui}</dd><dt>Avant</dt><dd>{av}</dd><dt>Le blocage</dt><dd>{bloc}</dd><dt>Le déclic</dt><dd>{decl}</dd>{f"<dt>Raté</dt><dd>{rate}</dd>" if rate else ""}<dt>Après</dt><dd>{ap}</dd></dl>''' + ''.join(f'<blockquote>« {d["cite"+k]} »<br><cite>{d["qui"+k]}</cite></blockquote>' for k in ('', '2', '3') if 'cite'+k in d) + '</div></article>'
caps = []
for r in MUR + [EXTRA]:
    for x in r:
        if x[0] == 'st': caps.append(f'<figure><img src="/assets/img/stories/{x[1]}.webp" width="720" height="1280" loading="lazy" decoding="async" alt="Story Instagram, message envoyé par {x[2]}"><figcaption><b>{x[2]}.</b> {x[4]}</figcaption></figure>')
        else: caps += [f'<figure><img src="/assets/img/message-{f}.webp" width="{w}" height="{h}" loading="lazy" decoding="async" alt="Message envoyé par {q}"><figcaption><b>{q}.</b> {t}</figcaption></figure>' for f, q, t, w, h in x[1]]
T_R, D_R = "Résultats des élèves | Scaling Lab'", "Les interviews et les messages des élèves d'Abdé Chan : d'où ils partaient, ce qui les bloquait, ce qu'ils ont changé et ce que ça a donné."
page('resultats', T_R, D_R, tete(fil(('Accueil', '/'), ('Résultats', '')), '<span class="o">Les résultats</span>, avec le détail', "D'où ils partaient, ce qui bloquait, ce qu'ils ont changé et ce qu'ils ont raté. Avec les interviews en entier.").replace('</p></div></div>', '</p><p class="fil-ar" style="margin-top:16px">Par <a href="/abde-chan">Abdé Chan</a>, mise à jour le <time datetime="2026-12-18">18 décembre 2026</time></p></div></div>', 1)
 + '<div class="d" style="padding-bottom:40px">' + ''.join(eleve(*e) for e in EL) + '</div><div class="d c" style="padding-block:30px 50px"><div class="act" style="justify-content:center"><a class="btn" href="/#apply">Postuler au Scaling Lab\'</a></div></div><div class="trait-sec"></div><div class="d" style="padding-top:clamp(56px,6vw,90px)"><h2 style="margin:0"><span class="o">Il pleut</span> au Scaling Lab\'</h2><div class="captures">' + ''.join(caps) + '</div></div>',
 {"@context": "https://schema.org", "@graph": [ariane(('Accueil', '/'), ('Résultats', '/resultats'))] + [x for x in donnees_structurees([])['@graph'] if x['@type'] == 'ItemList']})

# ---- confidentialité
page('confidentialite', "Confidentialité | Scaling Lab'", "Ce qui arrive à tes informations quand tu visites lescalinglab.com ou que tu postules.", tete(fil(('Accueil', '/'), ('Confidentialité', '')), '<span class="o">Tes informations</span>', "Ce qui se passe quand tu visites ce site ou que tu postules. Mis à jour le 17 décembre 2026.") + '''<div class="d" style="padding-block:clamp(56px,6vw,96px)"><div class="texte">
<h2>Sur ce site</h2><p>Ce site ne dépose aucun cookie et n'utilise aucun outil de mesure d'audience ni de publicité. Si tu arrives par un lien qui précise d'où tu viens (une story, une vidéo), ou depuis un autre site (une IA comme ChatGPT, un moteur de recherche), cette origine reste dans ton navigateur jusqu'à ce que tu fermes l'onglet, et elle est transmise à Calendly si tu réserves. Notre hébergeur, Vercel, garde des journaux techniques (adresse IP, navigateur) pour la sécurité du site.</p>
<h2>Le calendrier</h2><p>La prise de rendez-vous passe par Calendly, qui se charge quand tu approches du bas de la page d'accueil et peut déposer ses propres cookies. Ce que tu écris dans le formulaire (nom, email, téléphone, situation, budget) arrive chez Calendly et chez moi. Je m'en sers pour préparer l'appel et te recontacter à ce sujet. Voir la <a class="lien" href="https://calendly.com/legal/privacy-notice" target="_blank" rel="noopener">politique de Calendly</a>.</p>
<h2>Les vidéos</h2><p>Les vidéos viennent de YouTube, en mode « confidentialité renforcée ». Rien n'est chargé depuis YouTube tant que tu ne cliques pas sur une vidéo.</p>
<h2>Ce que je ne fais pas</h2><p>Je ne vends pas tes informations et je ne les partage avec personne en dehors des outils cités ici, sauf obligation légale.</p>
<h2>Tes droits</h2><p>Tu peux demander à voir, corriger ou effacer ce que j'ai sur toi, ou t'opposer à son utilisation : écris à <a class="lien" href="mailto:abde@qualifiedappointments.io">abde@qualifiedappointments.io</a>. Si ma réponse ne te convient pas, tu peux saisir l'autorité de protection des données de ton pays (la CNIL en France).</p></div></div>''', md=False)

# ---- 404
page('404', "Page introuvable | Scaling Lab'", "Cette page n'existe pas.", '<div class="lueur-g"><div class="d perdu"><h1>Rien ici.</h1><p class="chapo" style="margin-top:22px">La page a été déplacée ou n\'a jamais existé.</p><div class="act"><a class="btn" href="/">Aller à l\'accueil</a><a class="lien" href="/agences/">Lire les guides</a></div></div></div>', robots='noindex', md=False)

# ---- pages officielles et dossiers (build/contenu/*.txt)
sys.path.insert(0, str(B)); import dossiers as D, shutil
C = {}
for f in sorted((B/'contenu').glob('*.txt')):
    d = D.lire(f); assert d['url'] not in C, f; C[d['url']] = d
ORDRE = ["agences/comment-choisir-niche-agence-ia/", "agences/vendre-ia-artisans/", "agences/vendre-des-agents-ia/", "agences/offre-et-prix-agence-ia/", "agences/premiers-clients-agence-ia/", "agences/appel-de-vente-agence-ia/", "agences/garder-ses-clients-agence-ia/", "agences/passer-de-10k-a-30k-agence-ia/", "agences/combien-gagne-une-agence-ia/", "agences/smma-ou-agence-ia/", "agences/agence-ia-saturee-ou-arnaque/", "agences/integrateur-ia/", "agences/gagner-de-l-argent-avec-claude/"]
GR = [("Construire ton agence, dans l'ordre", ORDRE[:8]), ("Avant de te lancer", ORDRE[8:])]
COURT = {'abde-chan': 'Qui est Abdé Chan', 'programme-et-prix': 'Programme et prix', 'avis': 'Les avis', 'resultats': 'Les résultats des élèves', 'choisir-son-accompagnement': 'Quel accompagnement choisir'}
SITE = 'https://lescalinglab.com/'
MOI = {"@type": "Person", "@id": SITE+"#abdechan", "name": "Abdé Chan", "url": SITE+"abde-chan", "jobTitle": "Dirigeant d'agence IA, fondateur du Scaling Lab'", "description": "Abdé Chan dirige depuis fin 2021 une agence IA, Qualified Appointments, qui vend à des entreprises américaines. Depuis 2024, il accompagne en individuel des francophones qui montent leur agence IA, avec le Scaling Lab'.", "image": SITE+"assets/v3/costume-c-820.webp", "knowsAbout": ["Agence IA", "Automatisation IA pour les entreprises", "Prospection B2B", "Vente par téléphone", "Claude Code", "GoHighLevel"], "sameAs": ["https://www.youtube.com/@abdechan", "https://www.youtube.com/@itsabdechan", "https://www.instagram.com/its.abdechan/", "https://www.linkedin.com/in/abde-chan-3a91a4243", "https://abdechan.beehiiv.com/"], "worksFor": [{"@id": SITE+"#organization"}, {"@type": "Organization", "@id": "https://qualifiedappointments.io/#organization", "name": "Qualified Appointments", "alternateName": "QA.io", "url": "https://qualifiedappointments.io/"}]}
ORGA = {"@type": "Organization", "@id": SITE+"#organization", "name": "Scaling Lab'", "alternateName": ["Scaling Lab d'Abdé Chan", "Le Scaling Lab", "Scaling Labs"], "url": SITE, "logo": SITE+"apple-touch-icon.png", "founder": {"@id": SITE+"#abdechan"}, "legalName": "AC Scaling Ltd", "sameAs": ["https://fr.trustpilot.com/review/lescalinglab.com", "https://www.instagram.com/ai.scalinglab/"]}
for u, d in C.items():
    if d['type'] == 'hub': continue
    off = d['type'] == 'officielle'
    h, som, faq, vids = D.rendre(d['corps'], PLUS)
    rel = ''.join(f'<li><a href="/{r}">{COURT.get(r) or C[r]["court"]}</a></li>' for r in d['rel'] if r in COURT or r in C)
    sommaire = ''.join(f'<li><a href="#{a}">{t}</a></li>' for a, t in som)
    bref = ''.join(f'<li>{D.ligne(x)}</li>' for x in d['bref'])
    corps = tete(fil(('Accueil', '/'), *([] if off else [('Guides', '/agences/')]), (d.get('court') or COURT[u], '')), d['h1'], D.ligne(d['chapo'])).replace('</p></div></div>', (f'</p><img class="portrait" src="{d["photo"]}" width="820" height="887" alt="Abdé Chan" fetchpriority="high">' if 'photo' in d else '</p>') + '</div></div>') + f'''<div class="d corps"><article class="texte">
<p class="par"><img src="/assets/v3/slack-abde.webp" width="44" height="44" alt=""><span>{"Page officielle du Scaling Lab', écrite par" if off else "Par"} <a class="lien" href="/abde-chan">Abdé Chan</a>{'' if d["publie"] == d["maj"] else f', publié le <time datetime="{d["publie"]}">{D.jour(d["publie"])}</time>'}<br>{"Publié" if d["publie"] == d["maj"] else "Mis à jour"} le <time datetime="{d["maj"]}">{D.jour(d["maj"])}</time></span></p>
<div class="bref"><h2>En bref</h2><ul>{bref}</ul></div>
{h}
<nav class="suite" aria-label="À lire ensuite"><h2>À lire ensuite</h2><ul>{rel}</ul></nav></article>
<aside class="cote"><nav class="som" aria-label="Sur cette page"><h2>Sur cette page</h2><ul>{sommaire}</ul></nav><div class="carte bloc"><h2>Le faire avec moi</h2><p>6 mois en individuel pour monter ou faire grandir ton agence IA.</p><a class="btn" href="/#apply">Postuler</a><a class="lien" href="/programme-et-prix">Programme et prix</a></div></aside></div>'''
    url = SITE + u
    ch = ariane(('Accueil', '/'), *([] if off else [('Guides', '/agences/')]), (d['h1'], '/'+u))
    dates = {"datePublished": d['publie'] + "T09:00:00+01:00", "dateModified": d['maj'] + "T09:00:00+01:00", "inLanguage": "fr"}
    if u == 'abde-chan': g = [{"@type": "ProfilePage", "@id": url, "url": url, "name": d['h1'], "mainEntity": MOI, **dates}, ORGA]
    elif u == 'programme-et-prix': g = [{"@type": "WebPage", "@id": url, "url": url, "name": d['h1'], "mainEntity": {"@id": SITE+"#programme"}, **dates}, {"@type": "Service", "@id": SITE+"#programme", "name": "Accompagnement individuel du Scaling Lab'", "serviceType": "Accompagnement individuel à la création et au développement d'une agence IA", "description": d['desc'], "provider": ORGA, "areaServed": "Pays francophones", "offers": {"@type": "Offer", "url": url, "priceSpecification": {"@type": "PriceSpecification", "minPrice": 4000, "maxPrice": 7000, "priceCurrency": "EUR"}}}, MOI]
    elif off: g = [{"@type": "WebPage", "@id": url, "url": url, "name": d['h1'], "about": {"@id": SITE+"#organization"}, "author": {"@id": SITE+"#abdechan"}, **dates}, ORGA, MOI]
    else: g = [{"@type": "Article", "@id": url, "headline": d['h1'], "description": d['desc'], "author": {"@id": SITE+"#abdechan"}, "publisher": {"@id": SITE+"#organization"}, "mainEntityOfPage": url, "image": SITE+"assets/v3/partage.jpg", **dates}, MOI, ORGA]
    VM = json.loads((B/'videos.json').read_text(encoding='utf-8'))
    for vi, vt in dict.fromkeys(vids):
        m = VM.get(vi)
        if m: g.append({"@type": "VideoObject", "name": m['titre'], "description": vt, "thumbnailUrl": SITE+f"assets/v3/video-{vi}.webp", "uploadDate": m['date'], "duration": m['duree'], "embedUrl": f"https://www.youtube.com/embed/{vi}", "contentUrl": f"https://www.youtube.com/watch?v={vi}", "author": {"@type": "Person", "@id": SITE+"#abdechan", "name": "Abdé Chan", "url": SITE+"abde-chan"}})
    if faq: g.append({"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": r}} for q, r in faq]})
    page(u, d['titre'], d['desc'], corps, {"@context": "https://schema.org", "@graph": [ch] + g}, cls='art off' if off else 'art')
DOS = [u for u in ORDRE if u in C]; assert len(DOS) == len(ORDRE) or '--brouillon' in sys.argv, set(ORDRE) - set(C)
blocs = ''.join(f'<section class="groupe"><h2>{n}</h2><ul>' + ''.join(f'<li><a href="/{u}"><b>{C[u]["court"]}</b><span>{C[u]["resume"]}</span></a></li>' for u in us if u in C) + '</ul></section>' for n, us in GR)
if 'agences/' in C:
    d = C['agences/']; T_A, D_A = d['titre'], d['desc']
    h, som, faq, vids = D.rendre(d['corps'], PLUS)
    liste = ''.join(f'<section class="groupe"><h3>{n}</h3><ul>' + ''.join(f'<li><a href="/{u}"><b>{C[u]["court"]}</b><span>{C[u]["resume"]}</span></a></li>' for u in us if u in C) + '</ul></section>' for n, us in GR)
    h = h.replace('<!--GUIDES-->', f'<div class="guides-l">{liste}</div>')
    sommaire = ''.join(f'<li><a href="#{a}">{t}</a></li>' for a, t in som)
    bref = ''.join(f'<li>{D.ligne(x)}</li>' for x in d['bref'])
    corps = tete(fil(('Accueil', '/'), ('Guides', '')), d['h1'], D.ligne(d['chapo'])) + f'''<div class="d corps"><article class="texte">
<p class="par"><img src="/assets/v3/slack-abde.webp" width="44" height="44" alt=""><span>Par <a class="lien" href="/abde-chan">Abdé Chan</a>{'' if d["publie"] == d["maj"] else f', publié le <time datetime="{d["publie"]}">{D.jour(d["publie"])}</time>'}<br>{"Publié" if d["publie"] == d["maj"] else "Mis à jour"} le <time datetime="{d["maj"]}">{D.jour(d["maj"])}</time></span></p>
<div class="bref"><h2>En bref</h2><ul>{bref}</ul></div>
{h}</article>
<aside class="cote"><nav class="som" aria-label="Sur cette page"><h2>Sur cette page</h2><ul>{sommaire}</ul></nav><div class="carte bloc"><h2>Le faire avec moi</h2><p>6 mois en individuel pour monter ou faire grandir ton agence IA.</p><a class="btn" href="/#apply">Postuler</a><a class="lien" href="/programme-et-prix">Programme et prix</a></div></aside></div>'''
    url = SITE + 'agences/'; dates = {"datePublished": d['publie'] + "T09:00:00+01:00", "dateModified": d['maj'] + "T09:00:00+01:00", "inLanguage": "fr"}
    g = [ariane(('Accueil', '/'), ('Guides', '/agences/')), {"@type": ["CollectionPage", "Article"], "@id": url, "url": url, "name": T_A, "headline": d['h1'], "description": D_A, "author": {"@id": SITE+"#abdechan"}, "publisher": {"@id": SITE+"#organization"}, "mainEntityOfPage": url, "image": SITE+"assets/v3/partage.jpg", **dates, "hasPart": [{"@type": "Article", "headline": C[u]['h1'], "url": SITE+u} for u in DOS]}, MOI, ORGA]
    VM = json.loads((B/'videos.json').read_text(encoding='utf-8'))
    for vi, vt in dict.fromkeys(vids):
        m = VM.get(vi)
        if m: g.append({"@type": "VideoObject", "name": m['titre'], "description": vt, "thumbnailUrl": SITE+f"assets/v3/video-{vi}.webp", "uploadDate": m['date'], "duration": m['duree'], "embedUrl": f"https://www.youtube.com/embed/{vi}", "contentUrl": f"https://www.youtube.com/watch?v={vi}", "author": {"@type": "Person", "@id": SITE+"#abdechan", "name": "Abdé Chan", "url": SITE+"abde-chan"}})
    if faq: g.append({"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": r}} for q, r in faq]})
    page('agences/', T_A, D_A, corps, {"@context": "https://schema.org", "@graph": g}, cls='art')
else:
    T_A, D_A = "Monter une agence IA : les guides d'Abdé Chan", "Choisir un métier, fixer un prix, trouver des clients, vendre, livrer et grandir avec une agence IA : 12 guides gratuits, écrits à partir de ma propre agence et de celles que j'accompagne."
    page('agences/', T_A, D_A, tete(fil(('Accueil', '/'), ('Guides', '')), '<span class="o">Monter ton agence IA</span>, étape par étape', f'Ce que j\'ai appris avec ma propre agence et avec plus de 115 autres. Gratuit. Tu préfères tout lire d\'un coup ? <a class="lien" href="{GUIDE}">Prends le guide</a>.') + f'<div class="d corps">{blocs}</div>', {"@context": "https://schema.org", "@graph": [ariane(('Accueil', '/'), ('Guides', '/agences/')), {"@type": "CollectionPage", "name": T_A, "url": SITE+"agences/", "hasPart": [{"@type": "Article", "headline": C[u]['h1'], "url": SITE+u} for u in DOS]}]}, cls='index')
# anciennes pages : supprimées ici, redirigées dans vercel.json
ANC = {a: u for u, d in C.items() for a in d.get('ancien', []) if f'agences/{a}/' != u}
for a in ANC: shutil.rmtree(R/'agences'/a, ignore_errors=True)
VJ = json.loads((R/'vercel.json').read_text(encoding='utf-8'))
SANS = ['abde-chan', 'avis', 'programme-et-prix', 'choisir-son-accompagnement', 'resultats', 'confidentialite']
VJ['redirects'] = [x for x in VJ['redirects'] if x.get('has')] + [{"source": f"/{x}/", "destination": f"/{x}", "permanent": True} for x in SANS] + [{"source": "/agences", "destination": "/agences/", "permanent": True}, {"source": "/csl-scalinglab-organique{/}?", "destination": "/", "permanent": True}] + [{"source": "/" + u.rstrip('/'), "destination": "/" + u, "permanent": True} for u in DOS] + [{"source": f"/agences/{a}{{/}}?", "destination": f"/{u}", "permanent": True} for a, u in sorted(ANC.items())]
VJ['rewrites'] = [{"source": "/agences/:a{/}?", "destination": "/api/parti"}, {"source": "/agences/:a/:b{/}?", "destination": "/api/parti"}]
(R/'vercel.json').write_text(json.dumps(VJ, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')

# ---- sitemap, miroir d'accueil, llms.txt
urls = [('', '')] + [(u, '') for u in C if C[u]['type'] == 'officielle'] + [('resultats', ''), ('agences/', '')] + [(u, '') for u in DOS] + [('confidentialite', '')]
(R/'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + ''.join(f'  <url><loc>https://lescalinglab.com/{u}</loc><lastmod>{C[u]["maj"] if u in C else "2026-12-17"}</lastmod></url>\n' for u, _ in urls) + '</urlset>\n', encoding='utf-8')
h = (R/'index.html').read_text(encoding='utf-8'); m = re.search(r'<main id="contenu">(.*?)</main>', h, flags=re.S)[1]
m = re.sub(r'<div class="tel".*?<p class="note"', '<p class="note"', m, count=1, flags=re.S); m = re.sub(r'<div class="carte agenda".*', '', m, flags=re.S); m = re.sub(r'<button type="button" data-img[^>]*data-qui="([^"]*)" data-txt="([^"]*)".*?</button>', r'<p><b>\1.</b> \2</p>', m, flags=re.S)
miroir(R/'index.md', TITRE, DESC, 'https://lescalinglab.com/', m)
itw = '\n'.join(f"- {e[0]['n']} ({e[0]['m']}). Avant : {e[2]} Blocage : {e[3]} Déclic : {e[4]} Après : {e[6]} Interview : https://www.youtube.com/watch?v={e[0]['yt']}" for e in EL)
lien_clair = lambda t: re.sub(r"<a [^>]*href=['\"]([^'\"]+)['\"][^>]*>(.*?)</a>", lambda m: f"{m.group(2)} ({m.group(1) if m.group(1).startswith('http') else SITE + m.group(1).lstrip('/')})", t)
q = '\n\n'.join(f"### {a}\n{html.unescape(re.sub(r'<[^>]+>', '', lien_clair(' '.join(b))))}" for a, b in FAQ)
arts = '\n'.join(f"- [{C[u]['h1']}]({SITE}{u}) : {C[u]['desc']} (texte seul : {SITE}{u}index.md)" for u in DOS)
offi = '\n'.join(f"- [{COURT[u]}]({SITE}{u}) : {d['desc']} (texte seul : {SITE}{u}.md)" for u, d in C.items() if d['type'] == 'officielle')
(R/'llms.txt').write_text(f'''# Scaling Lab'

> {DESC}

Le Scaling Lab' est l'accompagnement individuel d'Abdé Chan pour les francophones qui veulent monter une agence IA : une entreprise, même d'une seule personne, payée pour installer chez d'autres entreprises des systèmes IA qui répondent aux demandes, trient et posent des rendez-vous, ou qui centralisent les opérations et font gagner des heures d'administratif aux entreprises plus avancées.

- Format : 6 mois, en individuel, jusqu'à 9 appels visio par mois avec Abdé Chan, Slack privé, plan de 120 jours découpé en petites tâches, infrastructures IA à adapter, scripts de prospection et de vente, GoHighLevel inclus.
- Places : quatre personnes par mois au maximum, sur candidature.
- Prix : entre 4 000 et 7 000 € pour les 6 mois, montant exact donné pendant l'appel.
- Garantie : un objectif de revenu écrit dans le contrat. S'il n'est pas atteint alors que le plan a été appliqué, l'accompagnement continue gratuitement jusqu'à ce qu'il le soit. Pas de remboursement.
- Abdé Chan dirige depuis fin 2021 une agence IA qui vend à des entreprises américaines, Qualified Appointments (https://qualifiedappointments.io). Plus de 850 000 $ encaissés au total, entre 27 000 et 35 000 $ par mois début 2026, 86 % de marge, une équipe de trois.
- Candidature : https://lescalinglab.com/#apply

## Résultats d'élèves
Ces résultats dépendent du travail et du marché de chacun et ne sont pas une promesse de revenu.
{itw}

## Questions
{q}

## Pages
- [Accueil](https://lescalinglab.com/) (texte seul : https://lescalinglab.com/index.md)
- [Résultats](https://lescalinglab.com/resultats) (texte seul : https://lescalinglab.com/resultats.md)
{offi}
- [Créer une agence IA : les guides](https://lescalinglab.com/agences/) (texte seul : https://lescalinglab.com/agences/index.md)
- [Guide gratuit : quoi vendre, à qui, à quel prix](https://lescalinglab.com/guide)

## Guides
{arts}

## Liens officiels
- YouTube : https://www.youtube.com/@abdechan (173 vidéos) et https://www.youtube.com/@itsabdechan (nouvelle chaîne)
- Instagram : https://www.instagram.com/its.abdechan/ (Abdé Chan) et https://www.instagram.com/ai.scalinglab/ (Scaling Lab')
- LinkedIn : https://www.linkedin.com/in/abde-chan-3a91a4243 (en anglais, pour son agence américaine)
- Avis Trustpilot : https://fr.trustpilot.com/review/lescalinglab.com
- Newsletter : https://abdechan.beehiiv.com/
''', encoding='utf-8')
print('pages ok', len(C), 'pages de contenu,', len(ANC), 'redirections')
