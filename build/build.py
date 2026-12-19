"""Construit index.html depuis build/src.html, style.css et app.js. Usage : python3 build/build.py"""
import re, json, html
from pathlib import Path
R = Path(__file__).resolve().parent.parent; B = R/'build'
NB, NNB = ' ', ' '
logo = (B/'logo.txt').read_text().split('\n')
LOGO = f'<svg viewBox="-10 -800 4600 1060" aria-hidden="true" focusable="false"><defs><linearGradient id="lg" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#EDEBFF"/><stop offset="1" stop-color="#7B6FFF"/></linearGradient></defs><path fill="#EFEEFA" d="{logo[0]}"/><path fill="url(#lg)" d="{logo[1]}"/></svg>'
PLAY = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 3l16 9-16 9z"/></svg>'
PLUS = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 4v16M4 12h16"/></svg>'
FLECHE = '<svg viewBox="0 0 16 16" fill="none" aria-hidden="true"><path d="M3 8h10M9 4l4 4-4 4" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"/></svg>'
IGS = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><rect x="2" y="2" width="20" height="20" rx="5.500"/><circle cx="12" cy="12" r="4.600"/><circle cx="17.600" cy="6.400" r=".7" fill="currentColor"/></svg>'
OK = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 12.500l5.200 5.200L20 6.800"/></svg>'
KO = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 6l12 12M18 6L6 18"/></svg>'

def typo(t):
    for _ in range(2): t = re.sub(r'(\d) (\d{3})(?!\d)', lambda m: m[1]+NB+m[2], t)
    t = re.sub(r"(?<=[A-Za-zÀ-ÿ])'(?=[A-Za-zÀ-ÿ\s«.,:)]|$)", '’', t)
    t = re.sub(r'^ ([:?!;])', NB+r'\1', t)
    t = re.sub(r'(\S) ([%€$:?!;])', lambda m: m[1]+NB+m[2], t)
    t = t.replace('« ', '«'+NB).replace(' »', NB+'»')
    t = re.sub(r'(\d) (k€|k\$|k|h|min|minutes|heures|mois|jours|ans|semaines|clients|messages|rendez-vous|tâches)\b', lambda m: m[1]+NB+m[2], t)
    t = re.sub(r'(\d)\s?h (\d)', lambda m: m[1]+NB+'h'+NB+m[2], t)
    t = re.sub(r'(\bà|\bde|\bet) (\d)', lambda m: m[1]+NB+m[2], t)
    return t
def typo_obj(o):
    if isinstance(o, str): return o if o.startswith(('/assets', 'http')) else typo(o)
    if isinstance(o, list): return [typo_obj(x) for x in o]
    if isinstance(o, dict): return {k: typo_obj(v) for k, v in o.items()}
    return o

exec((B/'donnees.py').read_text(encoding='utf-8'))

lst = lambda l, ico, cls='': f'<ul class="lst{cls}">' + ''.join(f'<li>{ico}<span>{x}</span></li>' for x in l) + '</ul>'
li = lambda l, ico: ''.join(f'<li>{ico}<span>{x}</span></li>' for x in l)
fl = lambda t: t.replace(' → ', ' <svg viewBox="0 0 24 12" width="22" height="11" fill="none" style="display:inline-block;color:#8F87FF;margin:0 4px"><path d="M1 6h21M16.500 1.500L22 6l-5.500 4.500" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg> ')
bandeau = ''.join(f'<span>{n} <b>{fl(t)}</b></span>' for n, t in BANDEAU)
cent = ''.join('<li><div class="pts" aria-hidden="true">' + ''.join('<i class="a"></i>' if i < n else '<i></i>' for i in range(100)) + f'</div><b>{"<em class=e>3</em>" if n == 3 else n}</b><span>{t}</span></li>' for n, t in CENT).replace('class="pts"', 'class="pts" style="grid-template-columns:repeat(10,1fr)"')
etapes = ''.join(f'<button class="etape" type="button" aria-current="{"true" if i == 0 else "false"}"><span class="h">{h}</span><h3>{t}</h3><p>{x}</p><span class="jauge"></span></button>' for i, (h, t, x) in enumerate(ETAPES))
deals = ''.join(f'<li><b>{m}</b><span>{q}</span><button class="voir" type="button" data-img="{i}" data-qui="{html.escape(n)}" data-txt="{html.escape(typo(t))}"><span class="tx-l">Voir la preuve</span><span class="tx-c">Preuve</span><span class="sr"> : {html.escape(m)}</span></button></li>' for m, q, i, n, t in DEALS)
pola = ''.join(f'<div style="--x:{x}px;--y:{y}px;--r:{r}deg;--xm:{xm}px;--ym:{ym}px;--i:{i};z-index:{z}"><img src="/assets/v3/polaroid{n}-480.webp" width="480" height="600" loading="lazy" decoding="async" alt="Photo d\'Abdé Chan"></div>' for i, (n, x, y, r, z, xm, ym) in enumerate(POLA))
une = ''.join(f'<span><img src="/assets/v3/ig-une-{i+1}.webp" width="150" height="150" loading="lazy" decoding="async" alt=""><em>{n}</em></span>' for i, n in enumerate(UNE))
from maquettes import TEL, CHAT, insta
posts = ''.join(f'<img src="/assets/v3/ig-post-{i}.webp" width="360" height="480" loading="lazy" decoding="async" alt="">' for i in range(1, 10))
VERIF = '<svg viewBox="0 0 24 24" aria-label="Compte vérifié" role="img"><path fill="#0095F6" d="M12 1l2.700 2.100 3.400-.3 1 3.300 2.900 1.800-1.200 3.200 1.200 3.200-2.900 1.800-1 3.300-3.400-.3L12 23l-2.700-2.100-3.400.3-1-3.300L2 14.300 3.200 11 2 7.900l2.900-1.800 1-3.300 3.400.3z"/><path fill="none" stroke="#fff" stroke-width="2.200" d="M7.800 12l2.900 2.900 5.600-5.800"/></svg>'
projets = ''.join(f'<li><span>{n}</span><em>{e}</em></li>' for n, e in PROJETS)
patrons = ''.join(f'<li><span>{n}</span><em class="{e.lower()}">{e}</em></li>' for n, e in PATRONS)
debut = ''.join(f'<article class="carte rv"><div class="qui-d"><img src="/assets/v3/{p}.webp" width="480" height="480" loading="lazy" decoding="async" alt="{n} en appel"><div><h3>{n}</h3><p>{a}</p></div></div><ol>{"".join(f"<li><span>{q}</span><p>{x}</p></li>" for q, x in et)}</ol><button type="button" data-img="/assets/img/{m}.webp" data-qui="{n}" data-txt="{html.escape(typo(t))}" aria-label="Lire le message de {n} en grand"><img src="/assets/img/{m}.webp" width="{w}" height="{h}" loading="lazy" decoding="async" alt="Message de {n} sur Slack"></button></article>' for n, p, a, et, m, w, h, t in DEBUTANTS)
aussi = ''.join(f'<article class="carte rv"><h3>{n}</h3><p>{t}</p><span class="au-s">{s}</span><button type="button" data-img="/assets/img/{m}.webp" data-qui="{n}" data-txt="{html.escape(typo(x))}" aria-label="Lire la preuve de {n} en grand" style="--f:{f}"><img src="/assets/img/{m}.webp" width="{w}" height="{h}" loading="lazy" decoding="async" alt="{'Avis Trustpilot' if 'Trustpilot' in s else 'Message Slack'} de {n}"></button></article>' for n, t, m, w, h, s, f, x in AUSSI)
integ = ''.join(f'<li><i>{i}</i><span>{t}</span></li>' for i, t in enumerate(INTEG, 1))
YTS = '<svg class="yts" viewBox="0 0 28 20" aria-hidden="true"><path fill="#FF0033" d="M27.400 3.100A3.500 3.500 0 0 0 25 .6C22.800 0 14 0 14 0S5.200 0 3 .6A3.500 3.500 0 0 0 .6 3.100C0 5.300 0 10 0 10s0 4.700.6 6.900A3.500 3.500 0 0 0 3 19.400c2.200.6 11 .6 11 .6s8.800 0 11-.6a3.500 3.500 0 0 0 2.400-2.500c.6-2.200.6-6.900.6-6.900s0-4.700-.6-6.900z"/><path fill="#fff" d="M11.200 14.300 18.500 10l-7.300-4.300z"/></svg>'
chaines = ''.join(f'<div class="carte chn rv"><a class="chn-h" href="https://www.youtube.com/@{c}" target="_blank" rel="noopener"><img src="/assets/v3/{p}.webp" width="160" height="160" loading="lazy" decoding="async" alt=""><span><strong>{n}</strong><em>{YTS}@{c}</em><small>{nb}</small></span><span class="voir"><span class="tx-l">Voir la chaîne</span><span class="tx-c">Voir</span></span></a><a class="ytc" href="https://www.youtube.com/watch?v={y}" target="_blank" rel="noopener" data-yt="{y}" data-titre="{html.escape(t)}"><span class="mi"><img src="/assets/v3/{m}.webp" width="760" height="428" loading="lazy" decoding="async" alt=""><span class="rond">{PLAY}</span><span class="dur">{du}</span></span><span class="tx"><b>{t}</b><span>{x}</span></span></a></div>' for n, c, nb, p, y, m, du, t, x in CHAINES)
taf = ''.join(f'<li><b>{n}</b><span>{t}</span></li>' for n, t in TAF)
prob = ''.join(f'<article class="carte rv mq"><span class="n">Problème {i+1}</span><h3>{t}</h3><p>{p}</p><div class="sol"><em>Ce qu\'on fait au Scaling Lab\'</em>{x}</div></article>' for i, (t, p, x) in enumerate(PROB))
def module(L, nom):
    g = d = ''
    for i, x in enumerate(L):
        k, t, p, c = x[:4]; corps = c if isinstance(c, str) else f'<h4>{x[4]}</h4>' + lst(c, OK) + (x[5] if len(x) > 5 else '')
        g += f'<button class="ong" type="button" aria-expanded="{"true" if i == 0 else "false"}" aria-controls="{nom}{i}"><span class="k">{k}</span><h3>{t}</h3><p>{p}</p><span class="jauge"></span></button>'
        d += f'<div class="carte pan" id="{nom}{i}"{"" if i == 0 else " hidden"}>{corps}</div>'
    return f'<div>{g}</div><div>{d}</div>'
IC = {'appel': '<path d="M15 10l5-3v10l-5-3M4 6h9a2 2 0 0 1 2 2v8a2 2 0 0 1-2 2H4a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2z"/>', 'cible': '<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="5"/><circle cx="12" cy="12" r="1"/>', 'plan': '<path d="M4 5h16v15H4zM4 10h16M8 3v4M16 3v4M8 15l2.500 2.500L16 13"/>', 'message': '<path d="M21 12a8 8 0 0 1-11.600 7.100L4 20l1-5.100A8 8 0 1 1 21 12z"/><path d="M9 11h7M9 14h4"/>', 'signer': '<path d="M4 20h16M6 16l9.500-9.500a2.100 2.100 0 0 1 3 3L9 19l-4 1z"/>', 'systeme': '<rect x="8" y="8" width="8" height="8" rx="1.500"/><path d="M12 2v6M12 16v6M2 12h6M16 12h6M5 5l3 3M19 5l-3 3M5 19l3-3M19 19l-3-3"/>', 'bouclier': '<path d="M12 3l8 3v6c0 4.500-3.200 7.800-8 9-4.800-1.200-8-4.500-8-9V6z"/><path d="M8.500 12l2.500 2.500L16 9.500"/>'}
ic = lambda n: f'<svg viewBox="0 0 24 24" aria-hidden="true">{IC[n]}</svg>'
def livrable(i, t, p, l, c):
    tete = f'<span class="k">{ic(i)}</span><h3>{t}</h3><p class="ss">{p}</p>{lst(l, OK)}'
    corps = f'<div class="in4"><div>{tete}</div>{CHAT if "chat" in c else DOCS}</div>' if c[:2] in ('x4', 'x6') else tete
    return f'<div class="carte rv {c}">{corps}</div>'
livr = ''.join(livrable(*x) for x in LIVRABLES)
vs = ''.join(f'<div><p>{a}</p><p><span>{b}</span></p><p><span>{c}</span></p></div>' for a, b, c in VS)
plan = ''.join(f'<article class="carte rv"><span class="n">{m}</span><h3>{t}</h3>{lst(l, OK)}<p class="fin">{f}</p></article>' for m, t, l, f in PLAN)
def interview(i, d):
    gd = i == 0; w = 1180 if gd else 760
    return f'<a class="carte itw{" gd" if gd else ""} rv" href="https://www.youtube.com/watch?v={d["yt"]}" target="_blank" rel="noopener" data-yt="{d["yt"]}" data-titre="Interview de {d["n"]}"><span class="mi"><img src="/assets/v3/{d["yt"]}-{w}.webp" srcset="/assets/v3/{d["yt"]}-460.webp 460w, /assets/v3/{d["yt"]}-{w}.webp {w}w" sizes="(max-width:860px) 92vw, {"760px" if gd else "370px"}" width="{w}" height="{round(w*9/16)}" loading="lazy" decoding="async" alt="Miniature de l\'interview de {d["n"]}"><span class="rond">{PLAY}</span><span class="dur">{PLAY}{d["d"]}</span></span><div class="bd"><h3>{d["n"]}</h3><span class="me">{d["m"]}</span>' + ''.join(f'<blockquote{" class=deux" if k else ""}>« {d["cite"+k]} »<cite>{d["qui"+k]}</cite></blockquote>' for k in ('', '2', '3') if 'cite'+k in d) + f'<span class="res"><s>{d["de"]}</s>{FL}{d["a"]}</span><span class="pr">{d["p"]}</span></div></a>'
itw = ''.join(interview(i, d) for i, d in enumerate(ITW))
def carte(x):
    if x[0] == 'st':
        _, f, qui, gros, txt = x
        return f'<li class="st"><button type="button" data-img="/assets/img/stories/{f}.webp" data-qui="{qui}" data-txt="{html.escape(typo(txt))}"><img src="/assets/img/stories/{f}-s.webp" srcset="/assets/img/stories/{f}-s.webp 300w, /assets/img/stories/{f}.webp 720w" sizes="(max-width:860px) 212px, 270px" width="300" height="534" loading="lazy" decoding="async" alt=""><span><small>{qui}</small>{gros}<em class="sr">. Ouvrir en grand</em></span></button></li>'
    return '<li class="ms">' + ''.join(f'<button type="button" data-img="/assets/img/message-{f}.webp" data-qui="{qui}" data-txt="{html.escape(typo(txt))}" aria-label="{html.escape(("Message d\'" if qui[0] in "AEIOUÉ" else "Message de ")+qui)}. Ouvrir en grand"><img src="/assets/img/message-{f}.webp" width="{w}" height="{h}" loading="lazy" decoding="async" alt=""></button>' for f, qui, txt, w, h in x[1]) + '</li>'
mur = ''.join('<ul>' + ''.join(carte(x) for x in r) + '</ul>' for r in MUR)
faq = ''.join(f'<details class="carte"{" open" if i==0 else ""}><summary>{q}{PLUS}</summary><div>' + ''.join(f'<p>{x}</p>' for x in r) + '</div></details>' for i, (q, r) in enumerate(FAQ))
N = [(240, 78, '1', 'On te connaît', 'middle', 0, -32), (394, 190, '2', 'Ils signent', 'start', 30, 5), (335, 371, '3', 'Tes prix montent', 'middle', 18, 44), (145, 371, '4', 'Tu délègues', 'middle', -10, 44), (86, 190, '5', 'Tu recommences', 'end', -30, 5)]
CYCLE = '<svg viewBox="-70 20 620 430" style="width:100%;overflow:visible"><defs><path id="orb" d="M240,78 A162,162,0,0,1,240,402 A162,162,0,0,1,240,78"/><radialGradient id="cg"><stop stop-color="#6055FF" stop-opacity=".5"/><stop offset="1" stop-color="#3B2FE8" stop-opacity="0"/></radialGradient></defs><circle cx="240" cy="240" r="200" fill="url(#cg)"/><circle cx="240" cy="240" r="162" fill="none" stroke="#5A50E8" stroke-width="2"/><circle cx="240" cy="240" r="58" fill="#0A0A1C" stroke="#6055FF" stroke-width="1.500"/><text x="240" y="256" text-anchor="middle" font-size="46" fill="#C8C4FF">∞</text>' + ''.join(f'<circle cx="{x}" cy="{y}" r="22" fill="#14133A" stroke="#8F87FF" stroke-width="2"/><text x="{x}" y="{y+6}" text-anchor="middle" font-size="17" font-weight="700" fill="#fff">{n}</text><text x="{x+dx}" y="{y+dy}" text-anchor="{an}" font-size="17" font-weight="600" fill="#ECEBF8">{t}</text>' for x, y, n, t, an, dx, dy in N) + '<circle r="6" fill="#C8C4FF"><animateMotion dur="9s" repeatCount="indefinite"><mpath href="#orb"/></animateMotion></circle></svg>'

src = (B/'src.html').read_text(encoding='utf-8')
for k, v in {'__BANDEAU__': bandeau, '__CENT__': cent, '__ETAPES__': etapes, '__DEALS__': deals, '__POLA__': pola, '__TEL__': TEL, '__INSTA__': insta(une, posts, VERIF), '__PROJETS__': projets, '__PATRONS__': patrons, '__DEBUTANTS__': debut, '__AUSSI__': aussi, '__TAF__': taf, '__INTEG__': integ, '__CHAINES__': chaines, '__PROB__': prob, '__SYSTEME__': module(SYSTEME, 'sys'), '__LIVRABLES__': livr, '__BOUCLIER__': ic('bouclier'), '__NON__': li(NON, KO), '__VS__': vs, '__PLAN__': plan, '__ITW__': itw, '__MUR__': mur, '__OUI__': li(LOUI, OK), '__PASOUI__': li(LNON, KO), '__APRES__': li(APRES, OK), '__FAQ__': faq, '__CYCLE__': CYCLE, '__PIED__': PIED, '__LOGO__': LOGO, '__PLAY__': PLAY, '__FLECHE__': FLECHE, '__IG__': IGS}.items():
    src = src.replace(k, v)
def typographie(s):
    out, i = [], 0
    for m in re.finditer(r'<svg\b.*?</svg>|<[^>]+>', s, flags=re.S):
        out.append(typo(s[i:m.start()])); out.append(m[0]); i = m.end()
    out.append(typo(s[i:])); return ''.join(out)
corps = typographie(src)
corps = corps.replace(' en 1-1', ' en'+NB+'1-1')
corps = re.sub(r'>[^<]*1-1[^<]*<', lambda m: m[0].replace('1-1', '<span class="nb">1-1</span>'), corps)
css = re.sub(r'/\*.*?\*/', '', (B/'style.css').read_text(encoding='utf-8'), flags=re.S); css = re.sub(r'\n+', '', css)
js = (B/'app.js').read_text(encoding='utf-8')
js = re.sub(r'(?m)^/\*.*?\*/\n', '', js)
plat = lambda r: html.unescape(re.sub(r'<[^>]+>', '', re.sub(r'<a [^>]*href="([^"]+)"[^>]*>(.*?)</a>', lambda m: m.group(2) + ' (' + ('https://lescalinglab.com' + m.group(1) if m.group(1).startswith('/') else m.group(1)) + ')', ' '.join(r))))
ld = json.dumps(donnees_structurees([(q, plat(r)) for q, r in FAQ]), ensure_ascii=False, separators=(',', ':'))
TITRE, DESC = typo(TITRE), typo(DESC)
page = f'''<!doctype html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{TITRE}</title>
<meta name="description" content="{DESC}">
<meta name="author" content="Abdé Chan">
<meta name="robots" content="index,follow,max-image-preview:large,max-snippet:-1,max-video-preview:-1">
<link rel="canonical" href="https://lescalinglab.com/">
<meta name="theme-color" content="#06060F">
<meta property="og:type" content="website"><meta property="og:locale" content="fr_FR"><meta property="og:site_name" content="Scaling Lab'">
<meta property="og:title" content="{TITRE}"><meta property="og:description" content="{DESC}"><meta property="og:url" content="https://lescalinglab.com/">
<meta property="og:image" content="https://lescalinglab.com/assets/v3/partage.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:image:alt" content="Abdé Chan, fondateur du Scaling Lab'">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/favicon.svg" type="image/svg+xml"><link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="preload" href="/assets/fonts/clash-display-500.woff2" as="font" type="font/woff2" crossorigin><link rel="preload" href="/assets/fonts/barlow-400-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="alternate" type="text/markdown" href="/index.md">
<script>document.documentElement.className='js'</script>
<style>{css}</style>
<script type="application/ld+json">{ld}</script>
</head>
<body>
{corps}
<script>{js}</script>
</body>
</html>
'''
(R/'index.html').write_text(page, encoding='utf-8')
(B/'app-construit.js').write_text(js, encoding='utf-8')
txt = re.sub(r'<(script|style|svg)\b.*?</\1>', ' ', corps, flags=re.S)
txt = re.sub(r'<(p|li|h[1-6]|div|figcaption|dd|dt|blockquote|summary|details|b|button|small|label|a)\b[^>]*>', '\n', txt)
txt = html.unescape(re.sub(r'<[^>]+>', '', txt)); txt = '\n'.join(l.strip() for l in txt.splitlines() if l.strip())
(B/'texte-visible.txt').write_text(txt, encoding='utf-8')
print('index.html', len(page.encode())//1024, 'Ko | mots visibles', len(txt.split()))
