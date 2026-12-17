"""Pages secondaires : resultats, confidentialite, 404, agences/*, miroirs .md, llms.txt, sitemap. Usage : python3 build/pages.py [articles.json]"""
import sys, json, re, html
from pathlib import Path
sys.argv = [sys.argv[0]] + sys.argv[1:]
R = Path(__file__).resolve().parent.parent; B = R/'build'
src = (B/'build.py').read_text(encoding='utf-8'); exec(src[src.index('NB, NNB'):src.index('lst = lambda')], globals())
CSS_NOM = 'pages-v3.css'
css = re.sub(r'/\*.*?\*/', '', (B/'style.css').read_text(encoding='utf-8')+(B/'pages.css').read_text(encoding='utf-8'), flags=re.S); (R/'assets'/CSS_NOM).write_text(re.sub(r'\n+', '', css), encoding='utf-8')
FLECHE = PLAY
def typographie(s):
    out, i = [], 0
    for m in re.finditer(r'<svg\b.*?</svg>|<[^>]+>', s, flags=re.S):
        out.append(typo(s[i:m.start()])); out.append(m[0]); i = m.end()
    out.append(typo(s[i:])); return ''.join(out)
ENT = f'''<a class="saut" href="#contenu">Aller au contenu</a><div class="grille-fond" aria-hidden="true"></div><header class="nav"><div class="d"><a class="logo" href="/" aria-label="Scaling Lab', accueil">{LOGO}</a><nav aria-label="Navigation principale"><a href="/#vendre">Ce que tu vends</a><a href="/#fondateur">Qui je suis</a><a href="/#why">Ce que t'as</a><a href="/resultats">Résultats</a><a href="/agences/">Articles</a></nav><div class="dr"><a class="btn" href="/#apply">Postuler</a></div></div></header>'''
UTM = "<script>(()=>{const q=new URLSearchParams(location.search),c=['utm_source','utm_medium','utm_campaign','utm_content','utm_term'];try{const o=JSON.parse(sessionStorage.getItem('utm')||'{}');let n=0;c.forEach(k=>{if(q.get(k)){o[k]=q.get(k).slice(0,120);n=1}});n&&sessionStorage.setItem('utm',JSON.stringify(o))}catch(e){}})()</script>"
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
<body class="page {cls}">{t}{UTM}</body></html>
'''
    f = R/(chemin + ('index.html' if chemin.endswith('/') else '.html')); f.parent.mkdir(parents=True, exist_ok=True); f.write_text(h, encoding='utf-8')
    if md: miroir(f.with_suffix('.md'), titre, desc, url, corps)
def miroir(f, titre, desc, url, corps):
    import markdownify
    c = re.sub(r'<(svg|script|style|dialog|nav)\b.*?</\1>', '', corps, flags=re.S); c = re.sub(r'<img\b[^>]*>', '', c)
    c = re.sub(r'href="/', 'href="https://lescalinglab.com/', c)
    m = markdownify.markdownify(typographie(c), heading_style='ATX', bullets='-'); m = re.sub(r'[ \t]+\n', '\n', m); m = re.sub(r'\n{3,}', '\n\n', m).strip()
    f.write_text(f'---\ntitle: {titre}\ndescription: {desc}\nurl: {url}\n---\n\n{m}\n', encoding='utf-8')
fil = lambda *x: '<p class="fil-ar">' + ' / '.join(f'<a href="{u}">{n}</a>' if u else n for n, u in x) + '</p>'
tete = lambda f, h1, ch: f'<div class="tete-page lueur-g"><div class="d">{f}<h1>{h1}</h1><p class="chapo">{ch}</p></div></div>'
def ariane(*x): return {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": i+1, "name": n, "item": 'https://lescalinglab.com'+u} for i, (n, u) in enumerate(x)]}

# ---- résultats
EL = [
 (ITW[0], "Deux associés, une agence de pub éparpillée entre un restaurant, un escape game et un magasin.", "Entre 5 000 et 7 000€ par mois.", "Ils n'ont gardé que la rénovation et vendent un seul système. Plus de 70 000€ de contrats signés en un mois, plus de 21 000€ encaissés sur leur meilleur mois. Arrivés en septembre 2025, interview en octobre 2026."),
 (ITW[1], "Étudiant, il gérait des pubs pour d'autres.", "Entre 3 000 et 4 000€ par mois.", "Avec un associé, il installe des systèmes d'acquisition chez des centres d'épilation. Plus de 58 000€ générés en deux mois (les deux additionnés, pas chaque mois)."),
 (ITW[2], "Son agence IA tournait, sans décoller.", "Environ 2 500€ par mois.", "Il s'est concentré sur les cliniques esthétiques. Environ 10 000€ encaissés par mois, et jusqu'à 17 000€ signés sur un mois. Interview 8 mois après son arrivée."),
 (ITW[3], "24 ans, ancien informaticien. Son agence vend à des experts-comptables, au Canada.", "Zéro.", "15 000 dollars canadiens encaissés sur un mois, d'après son interview de janvier 2025."),
 (ITW[4], "Deux associés qui ramènent des clients à des coachs et des formateurs avec YouTube.", "Environ 1 000€ par mois.", "9 800€ sur un mois, au bout de 3 mois et demi. Un seul mois, pas encore stabilisé à l'époque : ils le disent eux-mêmes."),
 (ITW[5], "Une agence de réseaux sociaux, jusqu'à 20 clients à petit prix.", "Bloqué autour de 3 000€ par mois pendant plus de 4 ans.", "Il a changé d'offre et s'est concentré sur l'habitat. Plus de 7 300€ sur un mois au moment de l'interview. Depuis, il a passé la barre des 10 000€ par mois."),
]
def eleve(d, qui, av, ap):
    w = 1180 if d['yt'][0] == 'f' else 760
    return f'''<article class="carte eleve"><a class="im" href="https://www.youtube.com/watch?v={d["yt"]}" target="_blank" rel="noopener" aria-label="Voir l'interview de {d["n"]}"><img src="/assets/v3/{d["yt"]}-{w}.webp" srcset="/assets/v3/{d["yt"]}-460.webp 460w, /assets/v3/{d["yt"]}-{w}.webp {w}w" sizes="(max-width:860px) 92vw, 460px" width="{w}" height="{round(w*9/16)}" loading="lazy" decoding="async" alt=""><span class="rond">{PLAY}</span></a><div><h2>{d["n"]}</h2><p class="m">{d["m"]} · interview de {d["d"]}</p><dl class="avap"><dt>Qui</dt><dd>{qui}</dd><dt>Avant</dt><dd>{av}</dd><dt>Après</dt><dd>{ap}</dd></dl>''' + ''.join(f'<blockquote>« {d["cite"+k]} »<br><cite>{d["qui"+k]}</cite></blockquote>' for k in ('', '2', '3') if 'cite'+k in d) + '</div></article>'
caps = []
for r in MUR + [EXTRA]:
    for x in r:
        if x[0] == 'st': caps.append(f'<figure><img src="/assets/img/stories/{x[1]}.webp" width="720" height="1280" loading="lazy" decoding="async" alt="Story Instagram, message envoyé par {x[2]}"><figcaption><b>{x[2]}.</b> {x[4]}</figcaption></figure>')
        else: caps += [f'<figure><img src="/assets/img/message-{f}.webp" width="{w}" height="{h}" loading="lazy" decoding="async" alt="Message envoyé par {q}"><figcaption><b>{q}.</b> {t}</figcaption></figure>' for f, q, t, w, h in x[1]]
T_R, D_R = "Résultats des élèves | Scaling Lab'", "Six interviews filmées et les messages envoyés par les élèves d'Abdé Chan : point de départ, résultat, et nature exacte de chaque chiffre (signé, encaissé, chiffre d'affaires)."
page('resultats', T_R, D_R, tete(fil(('Accueil', '/'), ('Résultats', '')), '<span class="o">Les résultats</span>, avec le détail', "« Signé » veut dire que le client s'est engagé, « encaissé » que l'argent est sur le compte. Chaque chiffre vient d'une interview filmée ou d'un message que tu peux lire ici.")
 + '<div class="d" style="padding-bottom:40px">' + ''.join(eleve(*e) for e in EL) + '</div><div class="d c" style="padding-block:30px 50px"><p class="punch" style="max-width:30ch">Ce sont leurs résultats, avec leur travail et leur marché. Les tiens dépendront des tiens.</p><div class="act" style="margin-top:32px;justify-content:center"><a class="btn" href="/#apply">Postuler au Scaling Lab\'</a></div></div><div class="trait-sec"></div><div class="d" style="padding-top:clamp(56px,6vw,90px)"><h2 style="margin:0"><span class="o">Il pleut</span> au Scaling Lab\'</h2><div class="captures">' + ''.join(caps) + '</div></div>',
 {"@context": "https://schema.org", "@graph": [ariane(('Accueil', '/'), ('Résultats', '/resultats'))] + [x for x in donnees_structurees([])['@graph'] if x['@type'] == 'ItemList']})

# ---- confidentialité
page('confidentialite', "Confidentialité | Scaling Lab'", "Ce qui arrive à tes informations quand tu visites lescalinglab.com ou que tu postules.", tete(fil(('Accueil', '/'), ('Confidentialité', '')), '<span class="o">Tes informations</span>', "Ce qui se passe quand tu visites ce site ou que tu postules. Mis à jour le 17 décembre 2026.") + '''<div class="d" style="padding-block:clamp(56px,6vw,96px)"><div class="texte">
<h2>Sur ce site</h2><p>Ce site ne dépose aucun cookie et n'utilise aucun outil de mesure d'audience ni de publicité. Si tu arrives par un lien qui précise d'où tu viens (une story, une vidéo), cette origine reste dans ton navigateur jusqu'à ce que tu fermes l'onglet, et elle est transmise à Calendly si tu réserves. Notre hébergeur, Vercel, garde des journaux techniques (adresse IP, navigateur) pour la sécurité du site.</p>
<h2>Le calendrier</h2><p>La prise de rendez-vous passe par Calendly, qui se charge quand tu approches du bas de la page d'accueil et peut déposer ses propres cookies. Ce que tu écris dans le formulaire (nom, email, téléphone, situation, budget) arrive chez Calendly et chez moi. Je m'en sers pour préparer l'appel et te recontacter à ce sujet. Voir la <a class="lien" href="https://calendly.com/legal/privacy-notice" target="_blank" rel="noopener">politique de Calendly</a>.</p>
<h2>Les vidéos</h2><p>Les vidéos viennent de YouTube, en mode « confidentialité renforcée ». Rien n'est chargé depuis YouTube tant que tu ne cliques pas sur une vidéo.</p>
<h2>Ce que je ne fais pas</h2><p>Je ne vends pas tes informations et je ne les partage avec personne en dehors des outils cités ici, sauf obligation légale.</p>
<h2>Tes droits</h2><p>Tu peux demander à voir, corriger ou effacer ce que j'ai sur toi, ou t'opposer à son utilisation : écris à <a class="lien" href="mailto:abde@qualifiedappointments.io">abde@qualifiedappointments.io</a>. Si ma réponse ne te convient pas, tu peux saisir l'autorité de protection des données de ton pays (la CNIL en France).</p></div></div>''', md=False)

# ---- 404
page('404', "Page introuvable | Scaling Lab'", "Cette page n'existe pas.", '<div class="lueur-g"><div class="d perdu"><h1>Rien ici.</h1><p class="chapo" style="margin-top:22px">La page a été déplacée ou n\'a jamais existé.</p><div class="act"><a class="btn" href="/">Aller à l\'accueil</a><a class="lien" href="/agences/">Lire les articles</a></div></div></div>', robots='noindex', md=False)

# ---- articles
if len(sys.argv) > 1:
    A = json.loads(Path(sys.argv[1]).read_text(encoding='utf-8')); (B/'articles.json').write_text(json.dumps(A, ensure_ascii=False, indent=1), encoding='utf-8')
else: A = json.loads((B/'articles.json').read_text(encoding='utf-8')) if (B/'articles.json').exists() else {}
G = [("Commencer", ['decrocher-premier-client', 'choisir-niche', 'creer-offre', 'eviter-erreurs', 'passer-smma', 'construire-credibilite']),
     ("Trouver des clients", ['generer-trafic', 'prospecter-cold-outreach', 'automatiser-prospection', 'booker-appels-qualifies', 'creer-contenu-b2b', 'creer-landing-page', 'creer-vsl']),
     ("Vendre", ['closer-appels-vente', 'gerer-objection-prix', 'facturer-plus-fort', 'negocier-contrats', 'garantir-resultats-clients']),
     ("Livrer et grandir", ['livrer-clients', 'utiliser-gohighlevel', 'reduire-churn', 'upsell-clients', 'piloter-kpis', 'scaler-agence-ia-50k'])]
trouve = lambda k: next((s for s in A if s.startswith('comment-'+k)), None)
for s, a in A.items():
    rel = ''.join(f'<li><a href="/agences/{r}/">{A[r]["h1"]}</a></li>' for r in a['rel'] if r in A and r != s)
    corps = tete(fil(('Accueil', '/'), ('Articles', '/agences/')), a['h1'], a['intro']) + f'''<div class="d corps"><div class="texte">
<p class="dit">{a["prob"][0]}</p><ul class="puces">{"".join(f"<li>{x}</li>" for x in a["prob"][1:])}</ul>
<h2>{a["h2"]}</h2><ol class="etapes">{"".join(f"<li><div><h3>{t}</h3><p>{x}</p></div></li>" for t, x in a["steps"])}</ol>''' + (f'''<h2>En vidéo</h2><div class="videos">{"".join(f'<a href="{u}" target="_blank" rel="noopener">{PLAY}<span>{t}</span></a>' for u, t in a["videos"])}</div>''' if a['videos'] else '') + f'''
<h2>Questions</h2><div class="faq">{"".join(f"<details class='carte'><summary>{q}{PLUS}</summary><div><p>{r}</p></div></details>" for q, r in a["faq"])}</div></div>
<aside class="cote"><div class="carte bloc"><h2>Le faire avec moi</h2><p>J'ai ma propre agence IA aux États-Unis et j'aide des francophones à monter la leur, en 1-1, pendant 6 mois.</p><a class="btn" href="/#apply">Postuler</a></div><nav aria-label="À lire ensuite"><h2>À lire ensuite</h2><ul style="margin-top:14px">{rel}</ul></nav></aside></div>'''
    u = f'/agences/{s}/'
    page(u[1:], a['title'], a['desc'], corps, {"@context": "https://schema.org", "@graph": [ariane(('Accueil', '/'), ('Articles', '/agences/'), (a['h1'], u)), {"@type": "Article", "headline": a['h1'], "description": a['desc'], "inLanguage": "fr", "dateModified": "2026-12-17", "author": {"@id": "https://lescalinglab.com/#abdechan", "@type": "Person", "name": "Abdé Chan"}, "publisher": {"@type": "Organization", "name": "Scaling Lab'", "url": "https://lescalinglab.com/"}, "mainEntityOfPage": "https://lescalinglab.com"+u}, {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": r}} for q, r in a['faq']]}]}, cls='art')
if A:
    restants = set(A)
    blocs = ''
    for n, ks in G:
        ss = [trouve(k) for k in ks]; assert all(ss), ks; restants -= set(ss)
        blocs += f'<section class="groupe"><h2>{n}</h2><ul>' + ''.join(f'<li><a href="/agences/{s}/"><b>{A[s]["h1"]}</b><span>{A[s]["desc"]}</span></a></li>' for s in ss) + '</ul></section>'
    assert not restants, restants
    page('agences/', "Articles pour monter une agence IA | Scaling Lab'", "24 articles gratuits pour choisir un métier, construire une offre, trouver des clients, vendre et livrer avec une agence IA.", tete(fil(('Accueil', '/'), ('Articles', '')), '<span class="o">24 articles</span>, gratuits', f'Une question par article, dans l\'ordre où elles arrivent. Tu préfères tout lire d\'un coup ? <a class="lien" href="{GUIDE}">Prends le guide</a>.') + f'<div class="d corps">{blocs}</div>', {"@context": "https://schema.org", "@graph": [ariane(('Accueil', '/'), ('Articles', '/agences/')), {"@type": "CollectionPage", "name": "Articles pour monter une agence IA", "url": "https://lescalinglab.com/agences/", "hasPart": [{"@type": "Article", "headline": A[s]['h1'], "url": f"https://lescalinglab.com/agences/{s}/"} for s in A]}]}, cls='index')

# ---- sitemap, miroir d'accueil, llms.txt
urls = [('', 'index.html')] + [('resultats', ''), ('agences/', '')] + [(f'agences/{s}/', '') for s in sorted(A)] + [('confidentialite', '')]
(R/'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + ''.join(f'  <url><loc>https://lescalinglab.com/{u}</loc><lastmod>2026-12-17</lastmod></url>\n' for u, _ in urls) + '</urlset>\n', encoding='utf-8')
h = (R/'index.html').read_text(encoding='utf-8'); m = re.search(r'<main id="contenu">(.*?)</main>', h, flags=re.S)[1]
m = re.sub(r'<div class="tel".*?<p class="note"', '<p class="note"', m, count=1, flags=re.S); m = re.sub(r'<div class="carte agenda".*', '', m, flags=re.S); m = re.sub(r'<button type="button" data-img[^>]*data-qui="([^"]*)" data-txt="([^"]*)".*?</button>', r'<p><b>\1.</b> \2</p>', m, flags=re.S)
miroir(R/'index.md', TITRE, DESC, 'https://lescalinglab.com/', m)
itw = '\n'.join(f"- {e[0]['n']} ({e[0]['m']}). Avant : {e[2]} Après : {e[3]} Interview : https://www.youtube.com/watch?v={e[0]['yt']}" for e in EL)
q = '\n\n'.join(f"### {a}\n{html.unescape(re.sub(r'<[^>]+>', '', ' '.join(b)))}" for a, b in FAQ)
arts = '\n'.join(f"- [{a['h1']}](https://lescalinglab.com/agences/{s}/) : {a['desc']}" for s, a in sorted(A.items()))
(R/'llms.txt').write_text(f'''# Scaling Lab'

> {DESC}

Le Scaling Lab' est l'accompagnement individuel d'Abdé Chan pour les francophones qui veulent monter une agence IA : une entreprise, même d'une seule personne, payée pour installer chez d'autres entreprises des systèmes IA qui répondent aux demandes, trient et posent des rendez-vous.

- Format : 6 mois, en individuel, jusqu'à 9 appels visio par mois avec Abdé Chan, Slack privé, plan de 120 jours découpé en petites tâches, infrastructures IA à adapter, scripts de prospection et de vente, GoHighLevel inclus.
- Places : quatre personnes par mois au maximum, sur candidature.
- Prix : plusieurs milliers d'euros, fourchette donnée dans le formulaire de réservation.
- Garantie : un objectif de revenu écrit dans le contrat. S'il n'est pas atteint alors que le plan a été appliqué, l'accompagnement continue gratuitement jusqu'à ce qu'il le soit.
- Abdé Chan dirige une agence IA qui vend à des entreprises américaines depuis 2021. Plus de 850 000 $ encaissés au total, 86 % de marge, une équipe de trois.
- Candidature : https://lescalinglab.com/#apply

## Résultats d'élèves
Ces résultats dépendent du travail et du marché de chacun et ne sont pas une promesse de revenu.
{itw}

## Questions
{q}

## Pages
- [Accueil](https://lescalinglab.com/) (texte seul : https://lescalinglab.com/index.md)
- [Résultats](https://lescalinglab.com/resultats) (texte seul : https://lescalinglab.com/resultats.md)
- [Articles](https://lescalinglab.com/agences/)
- [Guide gratuit : quoi vendre, à qui, à quel prix](https://lescalinglab.com/guide)

## Articles
{arts}

## Liens officiels
- YouTube : https://www.youtube.com/@abdechan (173 vidéos) et https://www.youtube.com/@itsabdechan (nouvelle chaîne)
- Instagram : https://www.instagram.com/its.abdechan/
''', encoding='utf-8')
print('pages ok', len(A), 'articles')
