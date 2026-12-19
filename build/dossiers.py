"""Pages de fond (officielles et dossiers) : lit build/contenu/*.txt et rend le HTML. Exécuté par pages.py."""
import re, html
from pathlib import Path
MOIS = 'janvier février mars avril mai juin juillet août septembre octobre novembre décembre'.split()
jour = lambda d: f"{int(d[8:])} {MOIS[int(d[5:7])-1]} {d[:4]}".replace('1 ', '1er ', 1) if d[8:] == '01' else f"{int(d[8:])} {MOIS[int(d[5:7])-1]} {d[:4]}"
def ligne(t):
    t = re.sub(r'\[([^\]]+)\]\((https?://[^)\s]+)\)', r'<a class="lien" href="\2" target="_blank" rel="noopener">\1</a>', t)
    t = re.sub(r'\[([^\]]+)\]\(([^)\s]+)\)', r'<a class="lien" href="\2">\1</a>', t)
    t = re.sub(r'==(.+?)==', r'<mark>\1</mark>', t); t = re.sub(r'__(.+?)__', r"<em class='u'>\1</em>", t)
    return re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', t)
nu = lambda t: html.unescape(re.sub(r'<[^>]+>', '', ligne(t)))
def ancre(t):
    import unicodedata
    t = unicodedata.normalize('NFD', nu(t).lower()).encode('ascii', 'ignore').decode()
    return re.sub(r'[^a-z0-9]+', '-', t).strip('-')[:60].rstrip('-')
def lire(f):
    s = Path(f).read_text(encoding='utf-8'); tete, corps = s.split('\n---\n', 1); m = {}
    for l in tete.strip().split('\n'):
        k, v = l.split(':', 1); m.setdefault(k.strip(), []).append(v.strip())
    d = {k: v if k in ('bref', 'rel', 'ancien') else v[0] for k, v in m.items()}
    d['corps'] = corps.strip('\n'); return d
def video(i, titre, duree, note=''):
    return f'<a class="vid" href="https://www.youtube.com/watch?v={i}" data-v="{i.split("&")[0]}" target="_blank" rel="noopener"><span class="im"><img src="/assets/v3/video-{i.split("&")[0]}.webp" width="760" height="428" loading="lazy" decoding="async" alt=""><span class="rond"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 3l16 9-16 9z"/></svg></span></span><span class="tx"><b>{titre}</b><span>{duree}{" · " + note if note else ""}</span></span></a>'
def champ(i, t, v, u, aide=''):
    return f'<label for="{i}"><span>{t}{f"<small>{aide}</small>" if aide else ""}</span><span class="ch"><input id="{i}" type="text" inputmode="decimal" autocomplete="off" value="{v}"><i>{u}</i></span></label>'
res = lambda *x: ''.join(f'<div{" class=gros" if g else ""}><dt>{t}</dt><dd id="{i}">{v}</dd></div>' for i, t, v, g in x)
CALC = {
 'prix': '<form class="calc" data-calc="prix" aria-label="Calculateur de prix"><div class="ent">' + champ('p-vente', "Ce que vaut une vente pour ton client", '10 000', '€') + champ('p-marge', 'Ce qui lui reste dessus', '30', '%', 'sa marge') + champ('p-rdv', 'Les rendez-vous que tu lui amènes', '20', 'par mois') + champ('p-venus', 'Les gens qui viennent vraiment', '70', '%') + champ('p-signe', "Les rendez-vous qu'il signe", '20', '%') + '</div><dl class="sor" aria-live="polite">' + res(('p-prix', 'Ton prix', '840 à 1 700€ par mois', 1), ('p-gain', 'Ce que ça lui rapporte', '8 400€ par mois', 0), ('p-unite', 'Soit, par rendez-vous tenu', '60 à 120€', 0)) + '</dl></form>',
 'revenu': '<form class="calc" data-calc="revenu" aria-label="Calculateur de revenu"><div class="ent">' + champ('r-jour', 'Nouveaux patrons contactés par jour', '22,5', 'patrons', 'du lundi au vendredi') + champ('r-mois', 'Pendant combien de temps', '2', 'mois') + champ('r-rdv', 'Rendez-vous pris pour 100 patrons', '4', 'sur 100', '2 au début, 4 à 7 quand ton message est bon') + champ('r-venus', 'Les gens qui viennent vraiment', '70', '%') + champ('r-signe', 'Les rendez-vous que tu signes', '15', '%') + champ('r-prix', 'Ce que te paie un client', '1 500', '€ par mois') + '</div><dl class="sor" aria-live="polite">' + res(('r-ca', 'Facturé par mois', '6 000€', 1), ('r-clients', 'Clients signés', '4', 0), ('r-tenus', 'Rendez-vous qui ont lieu', '27', 0), ('r-pris', 'Rendez-vous pris', '39', 0), ('r-total', 'Patrons contactés', '975', 0)) + '</dl></form>',
}
def rendre(c, PLUS):
    """Renvoie (html, sommaire, faq, videos)."""
    out, som, faq, vids, i, L = [], [], [], [], 0, c.split('\n')
    def bloc(pref):
        nonlocal i; r = []
        while i < len(L) and L[i].startswith(pref): r.append(L[i][len(pref):].strip()); i += 1
        return r
    while i < len(L):
        l = L[i]
        if not l.strip(): i += 1; continue
        if l.startswith('## '): t = l[3:]; a = ancre(t); som.append((a, nu(t))); out.append(f'<h2 id="{a}">{ligne(t)}</h2>'); i += 1
        elif l.startswith('### '): out.append(f'<h3>{ligne(l[4:])}</h3>'); i += 1
        elif l.startswith('- '): out.append('<ul class="puces">' + ''.join(f'<li>{ligne(x)}</li>' for x in bloc('- ')) + '</ul>')
        elif l.startswith('# '): out.append('<ol class="etapes">' + ''.join('<li><div><h3>%s</h3><p>%s</p></div></li>' % tuple(ligne(y) for y in x.split(' | ', 1)) for x in bloc('# ')) + '</ol>')
        elif l.startswith('| '):
            R = [[ligne(x.strip()) for x in r.rstrip().removesuffix('|').split('|')] for r in bloc('| ')]; n = len(R[0]); assert all(len(r) == n for r in R), R
            out.append(f'<div class="cadre-tab" tabindex="0" role="region" aria-label="Tableau"><table class="comp c{n}"><thead><tr>' + ''.join(f'<th scope="col">{x}</th>' for x in R[0]) + '</tr></thead><tbody>' + ''.join(f'<tr><th scope="row">{r[0]}</th>' + ''.join(f'<td data-t="{html.escape(re.sub("<[^>]+>", "", R[0][j+1]))}">{x}</td>' for j, x in enumerate(r[1:])) + '</tr>' for r in R[1:]) + '</tbody></table></div>')
        elif l.startswith('> '):
            for x in bloc('> '):
                p = x.split(' | '); src = ligne(p[1]) if len(p) > 1 else ''; out.append(f'<blockquote class="cit"><p>« {ligne(p[0])} »</p>' + (f'<cite>{src}</cite>' if src else '') + '</blockquote>')
        elif l.startswith('!video '): p = l[7:].split(' | '); vids.append((p[0], nu(p[1]) + (f'. Dans la vidéo : {nu(p[3])}.' if len(p) > 3 and p[3].strip() else ''))); out.append(video(p[0], ligne(p[1]), p[2], ligne(p[3]) if len(p) > 3 else '')); i += 1
        elif l.startswith('!img '): p = l[5:].split(' | '); out.append(f'<figure class="img-d {p[4] if len(p) > 4 else ""}"><img src="{p[0]}" width="{p[1]}" height="{p[2]}" loading="lazy" decoding="async" alt="{html.escape(nu(p[3]))}"><figcaption>{ligne(p[3])}</figcaption></figure>'); i += 1
        elif l.startswith('!imgs '): out.append('<div class="imgs-d">' + ''.join(f'<figure><a href="{p[0]}" target="_blank" rel="noopener" aria-label="Ouvrir l’image en grand"><img src="{p[0]}" width="{p[1]}" height="{p[2]}" loading="lazy" decoding="async" alt="{html.escape(nu(p[3]))}"></a><figcaption>{ligne(p[3])}</figcaption></figure>' for p in (x.split(' | ') for x in l[6:].split(' || '))) + '</div>'); i += 1
        elif l.strip() == '!guides': out.append('<!--GUIDES-->'); i += 1
        elif l.startswith('!note '): out.append(f'<p class="note">{ligne(l[6:])}</p>'); i += 1
        elif l.startswith('!cta '): p = l[5:].split(' | '); out.append(f'<div class="appel"><p>{ligne(p[0])}</p><a class="btn" href="{p[2]}">{p[1]}</a></div>'); i += 1
        elif l.startswith('!calc '): out.append(CALC[l[6:].strip()]); i += 1
        elif l.startswith('!fort '): out.append(f'<p class="fort">{ligne(l[6:])}</p>'); i += 1
        elif l.startswith('? '):
            Q = []
            while i < len(L) and L[i].startswith('? '):
                q = L[i][2:]; i += 1; r = []
                while i < len(L) and L[i].strip() and not L[i].startswith(('? ', '## ')): r.append(L[i]); i += 1
                while i < len(L) and not L[i].strip(): i += 1
                Q.append((q, r)); faq.append((nu(q), nu(' '.join(r))))
            out.append('<div class="faq">' + ''.join(f"<details class='carte'><summary><h3>{ligne(q)}</h3>{PLUS}</summary><div>" + ''.join(f'<p>{ligne(x)}</p>' for x in r) + '</div></details>' for q, r in Q) + '</div>')
        else: out.append(f'<p>{ligne(l)}</p>'); i += 1
    return '\n'.join(out), som, faq, vids
