"""Construit index.html depuis build/src.html, style.css et app.js. Usage : python3 build/build.py"""
import re, json, html
from pathlib import Path
R = Path(__file__).resolve().parent.parent; B = R/'build'
NB, NNB = ' ', ' '
logo = (B/'logo.txt').read_text().split('\n')
LOGO = f'<svg viewBox="-10 -800 4600 1060" aria-hidden="true" focusable="false"><path d="{logo[0]}"/><path d="{logo[1]}"/></svg>'
PLAY = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 3l16 9-16 9z"/></svg>'
PLUS = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 4v16M4 12h16"/></svg>'
FLG = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M20 12H4M11 5l-7 7 7 7"/></svg>'; FLD = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 12h16M13 5l7 7-7 7"/></svg>'
MOINS = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 12h16"/></svg>'

def typo(t):
    for _ in range(2): t = re.sub(r'(\d) (\d{3})(?!\d)', lambda m: m[1]+NB+m[2], t)
    t = re.sub(r"(?<=[A-Za-zÀ-ÿ])'(?=[A-Za-zÀ-ÿ\s«]|$)", '’', t)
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

# points
pts = []
for i in range(100):
    c = 's' if i < 7 else 'u' if i < 58 else ''
    if i == 34: c += ' choisi'
    pts.append(f'<i class="{c}" style="--d:{i}"></i>' if c else '<i></i>')
metiers = ''.join(f'<label><input type="radio" name="metier" value="{k}"{" checked" if k=="cuisines" else ""}>{v["nom"]}</label>' for k, v in DEMO.items())
fil = ''.join((f'<time>{x[1]}</time>' if x[0] == 't' else f'<p class="{x[0]}">{x[1]}</p>') for s in DEMO['cuisines']['avec'][1:5] for x in s.get('m', []))
noms = ''.join(f'<li><button type="button" aria-pressed="{"true" if i==0 else "false"}"><b>{d["n"]}</b><small>{d["m"]}</small><span class="plus"><span><span>{d["r"]}</span></span></span></button></li>' for i, d in enumerate(ITW))
photos = ''.join(f'<img class="{"on" if i==0 else ""}" src="/assets/img/{d["img"]}" width="{d["w"]}" height="{d["h"]}" loading="lazy" decoding="async" alt="{d["n"]} pendant l\'interview">' for i, d in enumerate(ITW))
def carte(x):
    if x[0] == 'st':
        _, f, qui, gros, txt = x
        return f'<li class="st"><button type="button" data-img="/assets/img/stories/{f}.webp" data-qui="{qui}" data-txt="{html.escape(typo(txt))}"><img src="/assets/img/stories/{f}-s.webp" srcset="/assets/img/stories/{f}-s.webp 300w, /assets/img/stories/{f}.webp 720w" sizes="(max-width:820px) 186px, 242px" width="300" height="534" loading="lazy" decoding="async" alt=""><span><small>{qui}</small>{gros}<em class="sr">. Ouvrir en grand</em></span></button></li>'
    return '<li class="ms">' + ''.join(f'<button type="button" data-img="/assets/img/message-{f}.webp" data-qui="{qui}" data-txt="{html.escape(typo(txt))}" aria-label="{html.escape(("Message d'" if qui[0] in "AEIOUÉ" else "Message de ")+qui)}. Ouvrir en grand"><img src="/assets/img/message-{f}.webp" width="{w}" height="{h}" loading="lazy" decoding="async" alt=""></button>' for f, qui, txt, w, h in x[1]) + '</li>'
mur = ''.join('<ul>' + ''.join(carte(x) for x in r) + '</ul>' for r in MUR)
rail = '\n'.join(f'<figure><img src="/assets/img/{n}-560.webp" srcset="/assets/img/{n}-560.webp 560w, /assets/img/{n}-960.webp 960w" sizes="(max-width:820px) 300px, 420px" width="{w}" height="{h}" loading="lazy" decoding="async" alt="{alt}"><figcaption>{leg}</figcaption></figure>' for n, w, h, alt, leg in RAIL)
faq = ''.join(f'<details{" open" if i==0 else ""}><summary>{q}{PLUS}</summary><div>' + ''.join(f'<p>{x}</p>' for x in r) + '</div></details>' for i, (q, r) in enumerate(FAQ))

src = (B/'src.html').read_text(encoding='utf-8')
for k, v in {'__POINTS__': ''.join(pts), '__METIERS__': metiers, '__FIL__': fil, '__NOMS__': noms, '__PHOTOS_ITW__': photos, '__MUR__': mur, '__RAIL__': rail, '__FAQ__': faq, '__PIED__': PIED, '__LOGO__': LOGO, '__PLAY__': PLAY, '__FL_G__': FLG, '__FL_D__': FLD, '__I_YT__': ITW[0]['yt'], '__I_T__': str(ITW[0]['t']), '__I_N__': ITW[0]['n'], '__I_MIN__': str(ITW[0]['min']), '__I_C__': ITW[0]['c'], '__I_Q__': ITW[0]['q'], '__PLUS__': PLUS, '__MOINS__': MOINS}.items():
    src = src.replace(k, v)
def typographie(s):
    out, i = [], 0
    for m in re.finditer(r'<svg\b.*?</svg>|<[^>]+>', s, flags=re.S):
        out.append(typo(s[i:m.start()])); out.append(m[0]); i = m.end()
    out.append(typo(s[i:])); return ''.join(out)
corps = typographie(src)
css = re.sub(r'/\*.*?\*/', '', (B/'style.css').read_text(encoding='utf-8'), flags=re.S); css = re.sub(r'\n+', '', css)
js = (B/'app.js').read_text(encoding='utf-8').replace('__DONNEES__', json.dumps(typo_obj(DEMO), ensure_ascii=False, separators=(',', ':'))).replace('__INTERVIEWS__', json.dumps(typo_obj([{k: d[k] for k in ('n', 'yt', 't', 'min', 'c', 'q')} for d in ITW]), ensure_ascii=False, separators=(',', ':')))
js = re.sub(r'(?m)^/\*.*?\*/\n', '', js)
plat = lambda r: html.unescape(re.sub(r'<[^>]+>', '', ' '.join(r)))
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
<meta name="theme-color" content="#3B2FE8">
<meta property="og:type" content="website"><meta property="og:locale" content="fr_FR"><meta property="og:site_name" content="Scaling Lab'">
<meta property="og:title" content="{TITRE}"><meta property="og:description" content="{DESC}"><meta property="og:url" content="https://lescalinglab.com/">
<meta property="og:image" content="https://lescalinglab.com/assets/img/partage.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:image:alt" content="Abdé Chan, fondateur du Scaling Lab'">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/favicon.svg" type="image/svg+xml"><link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="preload" href="/assets/fonts/special-gothic-var.woff2" as="font" type="font/woff2" crossorigin>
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
