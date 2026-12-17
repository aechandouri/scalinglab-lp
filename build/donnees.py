TITRE = "Scaling Lab' : monte ton agence IA avec Abdé Chan"
DESC = "Une agence IA installe chez des entreprises un assistant qui répond à leurs clients et remplit leur agenda. Abdé Chan, qui en dirige une aux États-Unis, t'aide à monter la tienne, en individuel, pendant 6 mois."

JOURS = {'ma': 'mardi 3 mars', 'me': 'mercredi 4 mars', 'je': 'jeudi 5 mars', 've': 'vendredi 6 mars', 'sa': 'samedi 7 mars'}
def scene(nom, init, contact, url, cli, pat, merci, pub, ferme, q1, r1, q2, r2, creneaux, choix, ok, rappel, fin, sans2, sans3, sans4, sans5, dernier, final, perdu, jf='Samedi', hf='10:00', d4=('cal', 'Rendez-vous', '', '')):
    page = [url, f'Merci {cli}.', merci]
    return {'nom': nom, 'i': init, 'c': contact, 'final': final, 'perdu': perdu,
      'avec': [
        {'j': 'Mardi', 'h': '21:14', 'v': 'page', 'p': page, 't': pub},
        {'j': 'Mardi', 'h': '21:15', 'v': 'sms', 't': ferme, 'm': [['t', "Aujourd'hui 21:15"], ['a', q1]]},
        {'j': 'Mardi', 'h': '21:18', 'v': 'sms', 't': f"L'assistant pose les questions que {pat} aurait posées.", 'm': [['c', r1], ['a', q2]]},
        {'j': 'Mardi', 'h': '21:20', 'v': 'sms', 't': f"La demande est sérieuse. L'assistant propose deux créneaux de l'agenda de {pat}.", 'm': [['c', r2], ['a', creneaux]]},
        {'j': 'Mardi', 'h': '21:22', 'v': 'sms', 't': f"Le rendez-vous est dans l'agenda de {pat}. {pat}, lui, est à table." if pat not in ('Claire',) else f"Le rendez-vous est dans l'agenda de {pat}. {pat}, elle, est à table.", 'm': [['c', choix], ['a', ok]]},
        {'j': jf, 'h': hf, 'v': 'sms', 't': fin, 'm': [['t', rappel[0]], ['a', rappel[1]], ['c', 'Oui, à demain !']]},
      ],
      'sans': [
        {'j': 'Mardi', 'h': '21:14', 'v': 'page', 'p': page, 't': pub},
        {'j': 'Mardi', 'h': '21:15', 'v': 'verrou', 'd': JOURS['ma'], 't': dernier},
        {'j': 'Mardi', 'h': '21:18', 'v': 'page', 'p': sans2[0], 't': sans2[1]},
        {'j': 'Mercredi', 'h': '11:40', 'v': 'verrou', 'd': JOURS['me'], 'n': ['tel', 'Appel manqué', contact, 'maintenant'], 't': sans3},
        {'j': 'Jeudi', 'h': '18:00', 'v': 'verrou', 'd': JOURS['je'], 'n': ['cal', sans4[0], sans4[1], 'maintenant', '5'], 't': sans4[2]},
        {'j': jf, 'h': hf, 'v': 'verrou', 'd': JOURS['sa'] if jf == 'Samedi' else JOURS['ve'], 't': sans5},
      ]}

DEMO = {
 'cuisines': scene('Vendeur de cuisines', 'SC', 'Showroom Cuisines', 'showroom-cuisines', 'Julie', 'Marc',
   "Votre demande de devis est envoyée. Le showroom est ouvert du mardi au samedi, de 10 h à 19 h.",
   "Julie voit la pub d'un showroom depuis son canapé et demande un devis.",
   "Le showroom est fermé. L'assistant IA répond quand même.",
   "Bonjour Julie, ici l'assistant IA du showroom. Merci pour votre demande. Êtes-vous propriétaire ? Et c'est pour quand ?",
   "Oui. Avril si possible", "Noté. Quel budget, électroménager compris ?", "15 000 max",
   "Marc peut vous recevoir jeudi à 18 h ou samedi à 10 h. Vous préférez ?", "Samedi",
   "C'est réservé : samedi à 10 h avec Marc. Je vous envoie un rappel vendredi.",
   ('Vendredi 18:00', "Bonjour Julie, Marc vous attend demain à 10 h. Toujours bon pour vous ?"),
   "Julie pousse la porte. Marc connaît déjà son budget et sa date.",
   (['un-autre-showroom', 'Demande reçue.', "Merci Julie, un conseiller vous rappelle ce soir."], "Julie n'a rien reçu. Elle demande un deuxième devis, ailleurs."),
   "Marc voit le mail, appelle, tombe sur la messagerie.",
   ('Rendez-vous cuisine', "L'autre showroom, 18:00", "Julie a rendez-vous. Chez un concurrent."),
   "Marc attend des clients. Il a payé la pub, un autre vend la cuisine.",
   "Le showroom est fermé. Personne ne répond.",
   "Marc te paie ce rendez-vous 150 €. S'il signe une cliente sur cinq, il t'a versé 750 € pour vendre une cuisine à 15 000 €. (Il ne t'a pas demandé quelle IA tu utilises.)",
   "Marc a payé la pub qui a fait venir Julie. Un autre a encaissé les 15 000 €. (Et Marc pense que « la pub, ça ne marche pas ».)"),
 'solaire': scene('Installateur solaire', 'IS', 'Installateur solaire', 'installateur-solaire', 'Nadia', 'Franck',
   "Votre demande d'étude est envoyée. Nos bureaux ouvrent à 9 h.",
   "Nadia reçoit sa facture d'électricité, voit la pub d'un installateur et demande une étude.",
   "Les bureaux sont fermés. L'assistant IA répond quand même.",
   "Bonjour Nadia, ici l'assistant IA de votre installateur. Merci pour votre demande. Vous êtes propriétaire de la maison ?",
   "Oui depuis 2016", "Très bien. Votre facture d'électricité, c'est environ combien par an ?", "2 100 € à peu près",
   "Merci. Franck peut passer voir votre toit jeudi à 17 h ou samedi à 10 h. Vous préférez ?", "Samedi 10 h",
   "C'est noté : samedi à 10 h avec Franck. Je vous envoie un rappel vendredi.",
   ('Vendredi 18:00', "Bonjour Nadia, Franck passe demain à 10 h. Toujours bon pour vous ?"),
   "Franck monte sur le toit. Il sait que Nadia est propriétaire, et ce qu'elle paie.",
   (['un-autre-installateur', 'Demande reçue.', "Merci Nadia, un technicien vous rappelle ce soir."], "Nadia n'a rien reçu. Elle demande une deuxième étude, ailleurs."),
   "Franck voit le mail entre deux chantiers, appelle, tombe sur la messagerie.",
   ('Visite panneaux solaires', "L'autre installateur, 18:00", "Nadia fait visiter son toit. À un concurrent."),
   "Franck est libre. Il a payé la pub, un autre pose les panneaux.",
   "Les bureaux sont fermés. Personne ne répond.",
   "Franck te paie cette visite 150 €. S'il signe une visite sur cinq, il t'a versé 750 € pour vendre une installation à 12 000 €. (Il ne t'a pas demandé quelle IA tu utilises.)",
   "Franck a payé la pub qui a fait venir Nadia. Un autre a encaissé les 12 000 €. (Et Franck pense que « la pub, ça ne marche pas ».)"),
 'immobilier': scene('Agence immobilière', 'AI', 'Agence immobilière', 'agence-immobiliere', 'Thomas', 'Claire',
   "Votre demande d'estimation est envoyée. L'agence ouvre à 9 h 30.",
   "Thomas se demande combien vaut son appartement et remplit une demande d'estimation.",
   "L'agence est fermée. L'assistant IA répond quand même.",
   "Bonjour Thomas, ici l'assistant IA de l'agence. Merci pour votre demande. Vous vendez d'ici 3 mois, ou vous vous renseignez ?",
   "On veut vendre avant l'été", "D'accord. C'est un appartement de combien de pièces, et dans quelle ville ?", "T3 à Villeurbanne",
   "Merci. Claire peut venir l'estimer jeudi à 18 h 30 ou samedi à 10 h. Vous préférez ?", "Samedi",
   "C'est réservé : samedi à 10 h avec Claire. Je vous envoie un rappel vendredi.",
   ('Vendredi 18:00', "Bonjour Thomas, Claire passe demain à 10 h. Toujours bon pour vous ?"),
   "Claire sonne chez un vrai vendeur, qui veut signer avant l'été.",
   (['une-autre-agence', 'Demande reçue.', "Merci Thomas, une conseillère vous rappelle ce soir."], "Thomas n'a rien reçu. Il demande une deuxième estimation, ailleurs."),
   "Claire voit le mail entre deux visites, appelle, tombe sur la messagerie.",
   ('Estimation appartement', "L'autre agence, 18:00", "Thomas fait estimer son appartement. Par l'autre agence."),
   "Claire cherche des biens à vendre. Celui de Thomas est déjà en vitrine ailleurs.",
   "L'agence est fermée. Personne ne répond.",
   "Claire te paie cette estimation 150 €. Si une sur cinq finit en vente, elle t'a versé 750 € pour gagner une commission de 8 000 €. (Elle ne t'a pas demandé quelle IA tu utilises.)",
   "Claire a payé la pub qui a fait venir Thomas. Une autre agence a encaissé la commission. (Et Claire pense que « la pub, ça ne marche pas ».)"),
 'comptable': scene('Cabinet comptable', 'CC', 'Cabinet comptable', 'cabinet-comptable', 'Sarah', 'Olivier',
   "Votre demande est envoyée. Le cabinet ouvre à 9 h.",
   "Sarah vient de créer sa société. Elle cherche un comptable, le soir, après sa journée.",
   "Le cabinet est fermé. L'assistant IA répond quand même.",
   "Bonjour Sarah, ici l'assistant IA du cabinet. Merci pour votre message. Votre société est déjà créée ?",
   "Oui, une SASU depuis 2 semaines", "Félicitations. Vous pensez faire combien de factures par mois ?", "Une dizaine",
   "Merci. Olivier peut vous recevoir jeudi à 9 h ou vendredi à 14 h. Vous préférez ?", "Vendredi",
   "C'est réservé : vendredi à 14 h avec Olivier. Je vous envoie un rappel jeudi.",
   ('Jeudi 18:00', "Bonjour Sarah, Olivier vous attend demain à 14 h. Toujours bon pour vous ?"),
   "Sarah s'assoit. Olivier a déjà préparé un prix pour dix factures par mois.",
   (['un-autre-cabinet', 'Demande reçue.', "Merci Sarah, le cabinet vous rappelle ce soir."], "Sarah n'a rien reçu. Elle écrit à un deuxième cabinet."),
   "Olivier voit le mail entre deux bilans, appelle, tombe sur la messagerie.",
   ('Rendez-vous comptable', "L'autre cabinet, 18:00", "Sarah a rendez-vous. Chez un concurrent."),
   "Olivier avait de la place. Sarah a signé ailleurs, et elle n'en changera pas de sitôt.",
   "Le cabinet est fermé. Personne ne répond.",
   "Olivier te paie ce rendez-vous 150 €. S'il signe une société sur cinq, il t'a versé 750 € pour un client qui lui rapporte 2 400 € par an. (Il ne t'a pas demandé quelle IA tu utilises.)",
   "Olivier a payé la pub qui a fait venir Sarah. Un autre cabinet facture 2 400 € par an. (Et Olivier pense que « la pub, ça ne marche pas ».)", jf='Vendredi', hf='14:00'),
}

ITW = [
 {'n': 'Louis', 'm': "Agence pour centres d'épilation", 'r': "De 3 000 à 4 000 € par mois à gérer des publicités, à plus de 58 000 € en deux mois.", 'yt': 'R5c1iT4V_Ts', 't': 2200, 'min': 52, 'c': "« On a énormément travaillé, on n'a pas compté nos heures. »", 'q': 'Louis, à 36:42', 'img': 'louis-864.webp', 'w': 864, 'h': 1080},
 {'n': 'Rayane et Julien', 'm': 'Agence pour entreprises de rénovation', 'r': "De 5 000 à 7 000 € par mois, éparpillés sur plusieurs métiers, à plus de 70 000 € de contrats signés en un seul mois. Meilleur mois encaissé : 21 000 €.", 'yt': 'f5lM0ymB2SQ', 't': 253, 'min': 34, 'c': "« C'est presque plus des calls [appels] de vente, c'est plus des formalités administratives. Les gars veulent déjà bosser avec toi. »", 'q': 'Rayane, à 4:13', 'img': 'rayane-julien-930.webp', 'w': 930, 'h': 645},
 {'n': 'Dylan', 'm': 'Agence pour cliniques esthétiques', 'r': "De 2 500 € à environ 10 000 € encaissés par mois, et jusqu'à 17 000 € de contrats signés sur un mois.", 'yt': '7G31z3wOkSY', 't': 758, 'min': 25, 'c': "« J'ai des clients tous les mois et j'ai plus cette charge mentale de me dire : le mois prochain, comment ça va se passer ? »", 'q': 'Dylan, à 12:40', 'img': 'dylan-864.webp', 'w': 864, 'h': 1080},
 {'n': 'Arthur et Matys', 'm': 'Agence YouTube pour coachs et formateurs', 'r': "D'environ 1 000 € à 9 800 € sur un mois, en 3 mois et demi.", 'yt': 'RnQPJ1ECUB4', 't': 1338, 'min': 30, 'c': "« C'est dur déjà de tout mettre en place, ça prend du temps. »", 'q': 'Arthur et Matys, à 22:21', 'img': 'arthur-matys-1080.webp', 'w': 1080, 'h': 624},
 {'n': 'Arnaud', 'm': "Agence pour l'habitat", 'r': "Plafonné à 3 000 € par mois pendant plus de 4 ans, avec jusqu'à 20 clients. Plus de 7 300 € sur un mois au moment de l'interview, presque 10 000 € depuis, toute son agence comprise.", 'yt': '01uFZGnZreQ', 't': 2178, 'min': 38, 'c': "« Tu es très disponible par le Slack, tu es très disponible en one to one deux fois par semaine. »", 'q': 'Arnaud, à 36:21', 'img': 'arnaud-864.webp', 'w': 864, 'h': 1080},
]

M = lambda f, qui, txt, w, h: (f, qui, txt, w, h)
MUR = [[
 ('st', 'r12-02', 'Yannis', '17 540 € signés en 2 mois et demi', "Parti de zéro. 17 540 € de contrats signés et 9 000 € encaissés en 2 mois et demi."),
 ('ms', [M('p020', 'Dylan', "5 clients signés en 3 semaines, à 1 500 € chacun, après avoir changé d'offre.", 900, 344), M('p049', 'Anthony', "Son deuxième contrat signé. Il travaille avec des installateurs de panneaux solaires.", 679, 359)]),
 ('st', 'r11-06', 'Rayane et Julien', '7 000 € et 5 000 € payés', "Deux clients signés, 7 000 € et 5 000 € payés d'avance, avec une garantie de 80 et 60 demandes de chantier."),
 ('ms', [M('p024', 'Max', "De 0 à 7 000 € par mois en 4 mois, dans son avis Trustpilot. « Vous allez devoir travailler. »", 739, 432)]),
 ('st', 'r11-07', 'Fodé', '1 000 € reçus, 2 000 € signés', "Un premier paiement de 1 000 € reçu et un deuxième client signé à 2 000 € la veille, trouvés avec LinkedIn."),
 ('ms', [M('p028', 'Felix', "Son agence est passée au-dessus de 20 000 €, après plus de 2 ans bloquée sous 10 000 €, dans son avis Trustpilot.", 900, 807)]),
],[
 ('ms', [M('p035', 'Anthony', "2 500 € de pub dépensés, 25 000 € de ventes en 2 mois pour son client, un installateur de panneaux solaires. (Le chiffre du client, pas celui d'Anthony.)", 900, 323), M('p039', 'Arthur', "Un client accepte de lui donner 15 % de son chiffre d'affaires.", 812, 258)]),
 ('st', 'r12-03', 'Yannis', 'Devis à 9 990 € signé', "Un devis à 9 990 € signé, et 7 rendez-vous livrés à une cliente sur le mois, soit 700 €."),
 ('st', 'r11-03', 'Un abonné YouTube', '1 735 €, sans accompagnement', "Son premier système vendu, 1 735 €, uniquement avec mes vidéos YouTube gratuites."),
 ('ms', [M('p026', 'Adam', "Ses premiers 10 000 € en partant débutant, dans son avis Trustpilot.", 900, 570)]),
 ('st', 'r11-04', 'Arnaud', 'Presque 10 000 € sur un mois', "Presque 10 000 € sur le mois, en comptant toute son agence."),
 ('st', 'r12-06', 'Yannis et Simon', '2 000 € + 150 € le rendez-vous', "Yannis signe un client venu par recommandation : 2 000 € d'installation, puis 150 € par rendez-vous. Au-dessus, Simon signe un nouveau client à 1 400 €."),
]]
EXTRA = [('st', 'r11-08', 'Yannis', '', "Un devis signé à 6 000 € + 350 € par mois, en moins d'un mois d'accompagnement."), ('st', 'r12-01', 'Simon', '', "Parti de zéro. Son premier client à 3 000 €, après 5 semaines d'accompagnement."), ('st', 'r11-05', 'Rayane et Julien', '', "Un client existant prend une offre à 30 000 € par an : 150 demandes de chantier et le système IA qui les trie."), ('st', 'r10-07', 'Arnaud', '', "Deux clients validés le même jour, 680 € et 1 190 €, le second engagé sur 3 mois. Avant, il vendait des sites web."), ('st', 'r12-04', 'Thomas', '', "900 000 vues en 10 jours sur des vidéos pour entreprises, et son premier client signé grâce à Instagram, à 800 € par mois (il le dit dans sa note vocale).")]

RAIL = [
 ('mouton', 960, 1280, "Abdé accroupi dans un pré, la main sur la tête d'un mouton", "Un mouton. Il écoute très bien."),
 ('avion', 960, 1280, "Abdé dans un avion de ligne, coussin de voyage autour du cou", "Le jet privé. (Avec 300 autres personnes.)"),
 ('soir', 960, 1275, "Abdé travaille le soir, seul à une grande table", "Le bureau, la plupart des jours."),
 ('islande', 960, 1280, "Abdé au téléphone, traversant un ruisseau sur une passerelle en bois", "Le bureau, les autres jours."),
 ('cabane', 960, 1280, "Abdé travaille dans une cabane en bois, une prairie derrière la fenêtre", "Open space."),
 ('nuit', 960, 1440, "Abdé en visio le soir, le visage éclairé par l'écran", "Mes clients sont aux États-Unis. Mes soirées aussi."),
 ('salon', 960, 1437, "Abdé penché sur son ordinateur, dans un fauteuil, devant une cheminée", "Trois personnes dans l'agence. Voilà la première."),
]

GUIDE = 'https://scalinglab-guide-ia.vercel.app/?utm_source=lescalinglab&utm_medium=site&utm_content='
FAQ = [
 ("Combien ça coûte ?", ["Plusieurs milliers d'euros. La fourchette est écrite dans le formulaire de réservation, avant que tu confirmes. Le montant exact dépend de ta situation, je te le donne pendant l'appel.", f"Si ça te met dans le rouge, ne postule pas. <a class=\"lien\" href=\"{GUIDE}faq-prix\">Le guide est gratuit</a> et toutes mes vidéos aussi."]),
 ("Et si ça ne marche pas ?", ["Il y a ton travail, ton marché et tes heures là-dedans : rien n'est automatique. Ma garantie porte sur mon travail à moi. Si tu appliques le plan et que l'objectif écrit dans ton contrat n'est pas atteint à la fin, je continue à t'accompagner gratuitement.", "Lis les conditions avant de signer, et pose-moi la question en appel."]),
 ("Il y a d'autres frais ?", ["Oui : ton abonnement Claude, parce que Claude Code en a besoin, et un ou deux outils selon ta façon de trouver des clients. Le logiciel de suivi est inclus. La publicité de ton client, c'est ton client qui la paie."]),
 ("Il faut savoir coder ?", ["Non. Claude Code, une IA, écrit le programme à partir de ce que tu lui décris en français, et tu pars des systèmes déjà construits pour mon agence. Kaim, un élève qui n'avait aucun business avant, a fait monter son premier système par un freelance pour 90 $."]),
 ("Combien de temps avant un premier client ?", ["Yannis a signé en moins d'un mois, Simon après 5 semaines. Moi, il m'a fallu près de 3 mois. Aux taux de débutant, compte environ 240 messages par client signé. Et un message rapporte souvent 2 à 4 semaines après être parti."]),
 ("Tout le monde fait de l'IA. Le marché n'est pas déjà plein ?", ["De gens qui « font de l'IA », oui. Ils vendent presque tous un outil.", "Côté patrons, 7 petites entreprises sur 100 ont vraiment organisé l'IA dans leur activité. C'est pour ça qu'on choisit un métier précis et un résultat chiffré : « 15 demandes de devis par mois pour les poseurs de bornes de recharge », un patron comprend tout de suite. « Je fais de l'IA », non."]),
 ("Quels métiers viser ?", ["Ceux où un seul client rapporte beaucoup, avec de bonnes marges : rénovation haut de gamme, panneaux solaires, cuisines, paysagistes, immobilier, experts-comptables, industriels. On évite les commerces qui n'ont pas de quoi te payer."]),
 ("C'est quoi la différence avec une formation ?", ["Mes formations sont déjà gratuites sur ma chaîne YouTube. Ici, on construit ton agence ensemble : on choisit ton métier, on écrit ton offre, on monte ton système, on réécoute tes rendez-vous. Et c'est moi au bout du fil."]),
 ("Je peux le faire seul, à côté de mes études ou de mon travail ?", ["Oui. Tu peux démarrer seul, et Louis était encore étudiant quand il a commencé. Il te faut 2 heures par jour, du lundi au samedi. Si tu as un salaire, garde-le tant que ton agence ne le remplace pas."]),
 ("Ça marche depuis quel pays ?", ["Tout se fait en visio et par messages. Il te faut une bonne connexion et des clients que tu peux appeler : France, Belgique, Suisse, Luxembourg, Canada, Maroc, ou les États-Unis si tu parles anglais."]),
]

PIED = f'''<footer class="pied f-encre"><div class="dans"><div class="cols">
<div><a class="logo" href="/" aria-label="Scaling Lab', accueil">{LOGO}</a></div>
<div><h3>Le Scaling Lab'</h3><ul><li><a href="/#opportunite">L'opportunité</a></li><li><a href="/#accompagnement">L'accompagnement</a></li><li><a href="/resultats">Résultats des élèves</a></li><li><a href="/#apply">Postuler</a></li></ul></div>
<div><h3>Gratuit</h3><ul><li><a href="{GUIDE}pied">Guide : quoi vendre, à qui</a></li><li><a href="/agences/">24 articles pour agences IA</a></li><li><a href="https://www.youtube.com/@abdechan" target="_blank" rel="noopener">YouTube</a></li><li><a href="https://www.instagram.com/its.abdechan/" target="_blank" rel="noopener">Instagram</a></li></ul></div>
<div><h3>À savoir</h3><ul><li><a href="/confidentialite">Confidentialité</a></li></ul></div></div>
<div class="fine"><p class="note">Les résultats cités sont ceux de ces personnes, à un moment donné. Ils dépendent de leur travail, de leur marché et de leur point de départ, et ne sont pas une promesse de revenu.</p><p class="note">© 2026 Scaling Lab', Abdé Chan</p></div></div></footer>'''

def donnees_structurees(faq):
    S = 'https://lescalinglab.com/'; P = S + '#abdechan'; O = S + '#organization'
    vids = [("YzsNBmc2vDE", "La présentation du Scaling Lab'", "Abdé Chan présente son accompagnement individuel pour agences IA.", "2026-03-20", "PT13M52S"),
     ("f5lM0ymB2SQ", "Interview de Rayane et Julien", "Leur agence pour entreprises de rénovation : plus de 70 000 € de contrats signés en un mois.", "2026-10-15", "PT34M33S"),
     ("R5c1iT4V_Ts", "Interview de Louis", "Son agence pour centres d'épilation : plus de 58 000 € en deux mois.", "2025-03-02", "PT52M23S"),
     ("7G31z3wOkSY", "Interview de Dylan", "Son agence pour cliniques esthétiques : environ 10 000 € encaissés par mois.", "2025-08-31", "PT25M2S"),
     ("RnQPJ1ECUB4", "Interview d'Arthur et Matys", "Leur agence YouTube : d'environ 1 000 € à 9 800 € sur un mois, en 3 mois et demi.", "2025-05-18", "PT29M59S"),
     ("01uFZGnZreQ", "Interview d'Arnaud", "Son agence pour l'habitat, après plus de 4 ans de plafond.", "2025-11-16", "PT38M4S")]
    return {"@context": "https://schema.org", "@graph": [
     {"@type": "WebSite", "@id": S+"#website", "url": S, "name": "Scaling Lab'", "alternateName": ["Le Scaling Lab", "Scaling Lab"], "inLanguage": "fr", "publisher": {"@id": O}},
     {"@type": "Person", "@id": P, "name": "Abdé Chan", "url": S, "jobTitle": "Fondateur du Scaling Lab', dirigeant d'une agence IA", "image": S+"assets/img/partage.jpg", "sameAs": ["https://www.instagram.com/its.abdechan/", "https://www.youtube.com/@abdechan"], "worksFor": {"@id": O}},
     {"@type": "Organization", "@id": O, "name": "Scaling Lab'", "url": S, "logo": S+"apple-touch-icon.png", "founder": {"@id": P}},
     {"@type": "Service", "@id": S+"#service", "name": "Accompagnement individuel pour monter une agence IA", "serviceType": "Accompagnement d'entrepreneurs", "provider": {"@id": O}, "description": DESC, "audience": {"@type": "Audience", "audienceType": "Débutants, salariés, freelances et patrons de petites agences francophones"}, "availableChannel": {"@type": "ServiceChannel", "serviceUrl": S+"#apply"}},
     {"@type": "FAQPage", "@id": S+"#faq", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": r}} for q, r in faq]},
     {"@type": "ItemList", "name": "Vidéos du Scaling Lab'", "itemListElement": [{"@type": "ListItem", "position": i+1, "item": {"@type": "VideoObject", "name": n, "description": d, "uploadDate": u, "duration": t, "thumbnailUrl": f"https://i.ytimg.com/vi/{v}/maxresdefault.jpg", "contentUrl": f"https://www.youtube.com/watch?v={v}", "embedUrl": f"https://www.youtube.com/embed/{v}"}} for i, (v, n, d, u, t) in enumerate(vids)]}]}
