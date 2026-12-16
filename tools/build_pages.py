# Génère les pages intérieures du site LFVH et met à jour l'en-tête et le pied de page de index.html.
# Usage : python3 tools/build_pages.py  (depuis la racine du site)
import re, html, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent

EXTRA_ICONS = '''
  <symbol id="i-pin" viewBox="0 0 24 24"><path d="M12 21s-7-6.2-7-11.5A7 7 0 0119 9.5C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/></symbol>
  <symbol id="i-phone" viewBox="0 0 24 24"><path d="M5 4h4l2 5-2.5 1.5a11 11 0 005 5L15 13l5 2v4a2 2 0 01-2 2A16 16 0 013 6a2 2 0 012-2z"/></symbol>
  <symbol id="i-mail" viewBox="0 0 24 24"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3.5 6.5l8.5 6.5 8.5-6.5"/></symbol>
  <symbol id="i-clock" viewBox="0 0 24 24"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3.5 2"/></symbol>
  <symbol id="i-doc" viewBox="0 0 24 24"><path d="M6 3h8l4 4v14H6V3z"/><path d="M14 3v4h4M9 12h6M9 16h6"/></symbol>
  <symbol id="i-lock" viewBox="0 0 24 24"><rect x="5" y="10.5" width="14" height="10" rx="2"/><path d="M8 10.5V7.5a4 4 0 018 0v3"/></symbol>
  <symbol id="i-brief" viewBox="0 0 24 24"><rect x="3" y="7" width="18" height="13" rx="2"/><path d="M9 7V4.5h6V7M3 13h18"/></symbol>
  <symbol id="i-food" viewBox="0 0 24 24"><path d="M7 3v8M5 3v5a2 2 0 004 0V3M7 11v10M16 3c-2 1.5-3 4-3 7h3v11"/></symbol>
  <symbol id="i-heart" viewBox="0 0 24 24"><path d="M12 20s-7.5-4.6-7.5-10A4.3 4.3 0 0112 7.3 4.3 4.3 0 0119.5 10c0 5.4-7.5 10-7.5 10z"/></symbol>
  <symbol id="i-bus" viewBox="0 0 24 24"><rect x="4" y="4" width="16" height="13" rx="2.5"/><path d="M4 11h16M7.5 20v-3M16.5 20v-3"/><circle cx="8" cy="14" r=".8"/><circle cx="16" cy="14" r=".8"/></symbol>
'''

def sprite():
    s = (ROOT/'tools/sprite.html').read_text()
    return s.replace('</svg>', EXTRA_ICONS + '</svg>', 1) if 'i-pin' not in s else s

NAV = [('index.html','Accueil'),('etablissement.html','L’établissement'),('reseau-aefe.html','Réseau AEFE'),('scolarite.html','Scolarité'),('vie-scolaire.html','Vie scolaire'),('contact.html','Contact')]
def hdr(active):
    links = ''.join(f'<a href="{h}"{" class=\"on\"" if h==active else ""}>{t}</a>' for h,t in NAV)
    return f'''<div class="progress" aria-hidden="true"></div>
<p class="demo">Maquette · contenus, chiffres, témoignages et coordonnées fictifs, à remplacer.</p>

<header class="hdr"><div class="w">
  <a class="logo" href="index.html" aria-label="Accueil"><img src="assets/logo_horizontal_bleu.svg" alt="Lycée français Victor Hugo"></a>
  <nav class="nav" id="nav" aria-label="Navigation principale">
    {links}
    <a class="nav-m" href="espace-familles.html">Espace familles</a><a class="nav-m" href="inscriptions.html">Inscriptions</a>
  </nav>
  <div class="hdr-cta"><a class="btn line sm" href="espace-familles.html">Espace familles</a><a class="btn sm" href="inscriptions.html">Inscriptions <svg><use href="#i-arrow"/></svg></a></div>
  <button class="burger" aria-expanded="false" aria-controls="nav" aria-label="Ouvrir le menu"><span></span><span></span></button>
</div></header>
'''

FTR = '''<footer class="ftr" id="contact"><div class="w">
  <div class="fgr">
    <div><img class="flogo" src="assets/logo_horizontal_blanc.svg" alt="Lycée français Victor Hugo"><p>Établissement du réseau AEFE<br>[statut à confirmer]</p></div>
    <div><h4>Contact</h4><ul><li>BP 0000 · [Ville], Mauritanie</li><li>+222 00 00 00 00</li><li>contact@lfvh.example</li><li><a href="contact.html">Nous écrire</a></li></ul></div>
    <div><h4>L’établissement</h4><ul><li><a href="etablissement.html">Projet d’établissement</a></li><li><a href="reseau-aefe.html">Réseau AEFE</a></li><li><a href="etablissement.html#equipes">Équipes</a></li><li><a href="calendrier.html">Calendrier scolaire</a></li><li><a href="recrutement.html">Recrutement</a></li></ul></div>
    <div><h4>Scolarité</h4><ul><li><a href="maternelle.html">Maternelle</a></li><li><a href="elementaire.html">Élémentaire</a></li><li><a href="college.html">Collège</a></li><li><a href="lycee.html">Lycée</a></li><li><a href="inscriptions.html">Inscriptions</a></li></ul></div>
  </div>
  <div class="legal"><span>© 2027 Lycée français Victor Hugo</span><span><a href="#">Facebook</a> · <a href="#">Instagram</a> · <a href="#">YouTube</a></span><span><a href="mentions-legales.html">Mentions légales</a> · <a href="confidentialite.html">Confidentialité</a></span></div>
</div></footer>'''

HEAD = '''<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title} · Lycée français Victor Hugo</title>
<meta name="description" content="{desc}">
<meta name="theme-color" content="#223B81">
<link rel="icon" href="assets/embleme_bleu.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Raleway:wght@400;500;600;700;800;900&family=Caveat:wght@600;700&family=Cormorant+Garamond:ital,wght@1,500&display=swap" rel="stylesheet">
<link rel="stylesheet" href="style.css">
</head>
<body class="inner">
'''
TAIL = '''
<script src="assets/js/gsap.min.js" defer></script>
<script src="assets/js/ScrollTrigger.min.js" defer></script>
<script src="main.js" defer></script>
</body>
</html>
'''
A = '<svg><use href="#i-arrow"/></svg>'
CHK = '<svg><use href="#i-check"/></svg>'
def ic(name, tone='or'): return f'<span class="ic {tone}"><svg><use href="#i-{name}"/></svg></span>'

def phero(kick, title, lead, img=None, crumbs=(), tone='bl', cta=None):
    cr = ' <span>/</span> '.join([f'<a href="index.html">Accueil</a>'] + [f'<a href="{h}">{t}</a>' for h,t in crumbs] + [f'<b>{re.sub("<[^>]+>","",title)}</b>'])
    vis = f'''<div class="ph-v"><div class="ph-panel {tone}"><div class="panel-pat"></div></div><figure class="ph-door sm"><img src="assets/img/{img}" alt=""></figure><img class="ph-emb" src="assets/embleme_orange.svg" alt="" data-speed="-0.3"></div>''' if img else ''
    c = f'<div class="cta">{cta}</div>' if cta else ''
    return f'''<section class="phero{' noimg' if not img else ''}"><div class="w ph-g">
  <div class="ph-t"><nav class="crumb" aria-label="Fil d’Ariane">{cr}</nav><p class="kick">{kick}</p><h1 class="h1s"><span class="ln"><span>{title}</span></span></h1><p class="lead">{lead}</p>{c}</div>
  {vis}
</div></section>'''

def sec(inner, cls=''): return f'<section class="ps {cls}"><div class="w">{inner}</div></section>'
def sh(kick, title, p=''):
    return f'<div class="sh"><div><p class="kick" data-r>{kick}</p><h2 class="split">{title}</h2></div>{f"<p class=sh-p data-r>{p}</p>" if p else ""}</div>'
def grid(items, cols=3):
    return f'<div class="wg c{cols}" data-stagger>' + ''.join(f'<div class="wi">{ic(i,t)}<h3>{h}</h3><p>{p}</p></div>' for i,t,h,p in items) + '</div>'
def split(img, kick, title, body, checks=(), cta='', rev=False):
    ch = f'<ul class="checks" data-stagger>' + ''.join(f'<li>{CHK}{c}</li>' for c in checks) + '</ul>' if checks else ''
    v = f'<div class="sp-v"><div class="blob sm" data-speed="0.1"></div><figure class="ph-frame" data-r="clip"><img src="assets/img/{img}" alt="" loading="lazy"></figure></div>'
    t = f'<div><p class="kick" data-r>{kick}</p><h2 class="split">{title}</h2>{"".join(f"<p data-r>{b}</p>" for b in body)}{ch}{cta}</div>'
    return f'<div class="g2{" rev" if rev else ""}">{v}{t}</div>'
def banner(kick, title, p, btn, href):
    return f'''<section class="ins"><div class="w"><div class="banner slim" data-r="scale"><img class="bn-emb" src="assets/embleme_blanc.svg" alt=""><div><p class="kick">{kick}</p><h2>{title}</h2><p>{p}</p></div><div class="bn-cta"><a class="btn navy" href="{href}">{btn} {A}</a></div></div></div></section>'''
def steps(items):
    return '<ol class="steps" data-stagger>' + ''.join(f'<li><b>{i+1:02d}</b><h3>{h}</h3><p>{p}</p></li>' for i,(h,p) in enumerate(items)) + '</ol>'
def faq(items):
    return '<div class="faq" data-stagger>' + ''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q,a in items) + '</div>'
def form(fields, btn, note='Démo : aucune donnée n’est envoyée depuis cette maquette.', id_='f'):
    f = ''
    for kind,label,name,*opt in fields:
        full = ' class="full"' if kind in ('textarea','full') else ''
        if kind=='select': f += f'<label>{label}<select name="{name}">' + ''.join(f'<option>{o}</option>' for o in opt[0]) + '</select></label>'
        elif kind=='textarea': f += f'<label class="full">{label}<textarea name="{name}" rows="4"></textarea></label>'
        else: f += f'<label{full}>{label}<input name="{name}" type="{opt[0] if opt else "text"}" required></label>'
    return f'<form class="rdv demo-form" id="{id_}">{f}<button class="btn" type="submit">{btn} {A}</button><p class="msg" role="status" aria-live="polite" data-note="{note}"></p></form>'

PAGES = {}
def page(fn, title, desc, active, body):
    PAGES[fn] = HEAD.format(title=title, desc=desc) + sprite() + '\n' + hdr(active) + '<main id="top">\n' + body + '\n</main>\n' + FTR + TAIL

# ---------- L'établissement ----------
page('etablissement.html','L’établissement','Projet d’établissement, mot du proviseur et équipes du Lycée français Victor Hugo.','etablissement.html',
 phero('L’établissement','Un lycée français <em>ancré en Mauritanie</em>','De la petite section à la terminale, un projet éducatif exigeant et bienveillant, au sein du réseau AEFE.','porte.jpg',cta=f'<a class="btn" href="inscriptions.html#visite">Visiter le lycée {A}</a><a class="btn line" href="reseau-aefe.html">Réseau AEFE</a>')
 + sec(split('parent.jpg','Projet d’établissement','Trois priorités <em>pour chaque élève</em>',['Le projet d’établissement fixe le cap pour les années à venir. Il est construit avec les équipes, les familles et les élèves. <span class="todo">[Texte à remplacer par le projet officiel.]</span>'],['Réussite de tous les élèves, de la maternelle au baccalauréat','Maîtrise des langues et ouverture au monde','Citoyenneté, bien-être et vie collective']))
 + sec(split('proviseur.jpg','Mot du proviseur','Chers élèves, <em>chers parents</em>',['« Chaque élève qui pousse nos portes doit y trouver la sienne vers le monde. »','Cette année encore, nos élèves se sont distingués aux examens et dans de nombreux projets. Je remercie toute la communauté éducative pour son engagement.','<b>[Prénom Nom]</b>, proviseur'],rev=True),'alt')
 + sec(sh('Notre emblème','Quatre portes, <em>un seul nœud</em>','Dessiné à partir des portes ornées d’Oualata.') + split('fenetre.jpg','Identité','Une forme <em>née d’Oualata</em>',['L’emblème du lycée réunit quatre ouvertures en un seul tracé. Il s’inspire des encadrements de portes d’Oualata, ville du patrimoine mauritanien.']))
 + sec(sh('Les équipes','Une communauté <em>éducative</em>','Organigramme à compléter.') + '<div id="equipes"></div>' + grid([('users','bl','Direction','Proviseur, directeur ou directrice du primaire, proviseur adjoint. [Noms à compléter]'),('book','or','Enseignants','Professeurs des écoles et professeurs du second degré.'),('heart','oa','Vie scolaire','Conseillers principaux d’éducation, assistants d’éducation, infirmerie.'),('doc','az','Administration','Secrétariat, scolarité, gestion et services.'),('globe','sa','Langues','Professeurs d’arabe, d’anglais et d’espagnol.'),('chat','pr','Parents','Représentants élus au conseil d’établissement.')]),'alt')
 + banner('Rentrée 2027 – 2028','Rencontrons-nous','Le bureau des inscriptions vous reçoit sur rendez-vous.','Prendre rendez-vous','inscriptions.html#rdv'))

# ---------- Réseau AEFE ----------
page('reseau-aefe.html','Réseau AEFE','Le Lycée français Victor Hugo, membre du réseau de l’Agence pour l’enseignement français à l’étranger.','reseau-aefe.html',
 phero('Membre du réseau AEFE','Une scolarité française, <em>partout dans le monde</em>','L’Agence pour l’enseignement français à l’étranger (AEFE) est un opérateur public placé sous la tutelle du ministère de l’Europe et des Affaires étrangères.',None,cta=f'<a class="btn line" href="https://www.aefe.gouv.fr" target="_blank" rel="noopener">Site de l’AEFE {A}</a>')
 + sec('<div class="ag"><div class="aefe-v" data-r="left"><div class="aefe-logo"><img src="assets/aefe_logo.svg" alt="Logo de l’AEFE"></div><img class="aefe-emb" src="assets/embleme_orange.svg" alt=""></div><div><p class="kick" data-r>Notre statut</p><h2 class="split">Un établissement <em>du réseau</em></h2><p data-r>Le Lycée français Victor Hugo fait partie du réseau AEFE. <span class="todo">[Statut à confirmer : conventionné ou partenaire.]</span></p><div class="aefe-n" data-stagger><div><b>~600</b><span>établissements</span></div><div><b>~140</b><span>pays</span></div><div><b>~400 000</b><span>élèves</span></div></div><p class="note">Ordres de grandeur, à vérifier sur aefe.gouv.fr avant publication.</p></div></div>')
 + sec(sh('Ce que cela change','Les atouts <em>du réseau</em>') + grid([('book','or','Programmes français','Les mêmes programmes et diplômes qu’en France.'),('users','az','Continuité','Changer de pays sans interrompre sa scolarité.'),('award','sa','Qualité suivie','Inspections et accompagnement pédagogique réguliers.'),('cap','bl','Bourses scolaires','Pour les familles françaises, sous conditions de ressources.'),('globe','oa','Projets en réseau','Rencontres sportives, concours et échanges entre lycées.'),('chat','pr','Formation','Formation continue des enseignants dans la zone.')]),'alt')
 + banner('Inscriptions','Rejoindre le réseau','Découvrez nos modalités d’admission.','Voir les inscriptions','inscriptions.html'))

# ---------- Scolarité + cycles ----------
CYC = [('maternelle.html','Maternelle','sa','blocks','hero.jpg','Petite, moyenne et grande section','De 3 à 6 ans, apprendre en jouant, découvrir le langage, les nombres et le monde.'),
       ('elementaire.html','Élémentaire','oa','book','classe.jpg','Du CP au CM2','Lire, écrire, compter, comprendre : les apprentissages fondamentaux, en français et en langues.'),
       ('college.html','Collège','az','flask','college.jpg','De la 6e à la 3e','Approfondir les savoirs, gagner en autonomie et préparer le diplôme national du brevet.'),
       ('lycee.html','Lycée','or','cap','lycee.jpg','De la seconde à la terminale','Choisir ses spécialités, préparer le baccalauréat et construire son projet d’études.')]
cards = '<div class="pc3 c4" data-stagger>' + ''.join(f'<article class="pc"><div class="im"><img src="assets/img/{im}" alt="" loading="lazy"></div><h3>{n}</h3><p>{s}. {d}</p><a href="{fn}">Découvrir {A}</a></article>' for fn,n,t,i,im,s,d in CYC) + '</div>'
page('scolarite.html','Scolarité','Maternelle, élémentaire, collège et lycée : la scolarité au Lycée français Victor Hugo.','scolarite.html',
 phero('Scolarité','De la maternelle <em>au baccalauréat</em>','Un parcours complet et cohérent, conforme aux programmes de l’Éducation nationale française.','classe.jpg',cta=f'<a class="btn" href="inscriptions.html">Inscrire mon enfant {A}</a><a class="btn line" href="langues.html">Les langues</a>')
 + sec(sh('Quatre cycles','Un parcours <em>pour chaque âge</em>') + cards)
 + sec(sh('Au quotidien','Ce qui accompagne <em>la scolarité</em>') + grid([('globe','bl','Langues','Français, arabe, anglais et espagnol.'),('palette','pr','Activités','Clubs, sport et sorties scolaires.'),('food','or','Restauration','Cantine et goûters équilibrés. [À confirmer]'),('bus','az','Transport','Ramassage scolaire. [À confirmer]'),('heart','oa','Santé','Infirmerie et suivi médical.'),('cal','sa','Calendrier','<a href="calendrier.html">Voir le calendrier scolaire</a>')]),'alt')
 + banner('Rentrée 2027 – 2028','Les inscriptions sont ouvertes','Dossiers à déposer avant le 15 mars.','S’inscrire','inscriptions.html'))
for fn,n,t,i,im,s,d in CYC:
    other = ''.join(f'<a class="chip-l" href="{f2}">{n2}</a>' for f2,n2,*_ in CYC if f2!=fn)
    extra = {'maternelle.html':[('palette','sa','Éveil','Arts, musique, motricité et découverte du monde.'),('chat','or','Langage','Le français oral au cœur des apprentissages.'),('globe','az','Langues','Premiers pas en arabe et en anglais.')],
             'elementaire.html':[('book','oa','Lire et écrire','Méthode progressive et lecture quotidienne.'),('blocks','sa','Mathématiques','Calcul, géométrie et résolution de problèmes.'),('globe','az','Langues','Arabe et anglais chaque semaine.')],
             'college.html':[('flask','az','Sciences','SVT, physique-chimie, technologie.'),('globe','bl','Langues','Anglais, arabe, espagnol dès la 5e.'),('award','or','Brevet','Préparation au diplôme national du brevet.')],
             'lycee.html':[('cap','or','Spécialités','Choix des enseignements de spécialité en première. [Liste à confirmer]'),('award','sa','Baccalauréat','Contrôle continu et épreuves finales.'),('brief','az','Orientation','Accompagnement vers les études supérieures.')]}[fn]
    page(fn, n, f'{n} au Lycée français Victor Hugo : {s}.', 'scolarite.html',
     phero(s, f'{n}', d, im, crumbs=[('scolarite.html','Scolarité')], tone=t, cta=f'<a class="btn" href="inscriptions.html">Inscrire mon enfant {A}</a>')
     + sec(sh('Les apprentissages',f'Au programme <em>en {n.lower()}</em>') + grid(extra))
     + sec(split(im,'Une journée type','Des journées <em>bien rythmées</em>',['Horaires indicatifs : accueil à 7 h 45, cours de 8 h à 12 h et de 14 h à 16 h, mercredi après-midi libre ou activités. <span class="todo">[Horaires à confirmer]</span>'],['Effectifs limités par classe','Suivi régulier et livret scolaire numérique','Rencontres parents-enseignants chaque trimestre']),'alt')
     + sec(f'<div class="other"><p class="kick">Autres cycles</p><div>{other}</div></div>')
     + banner('Rentrée 2027 – 2028',f'Inscrire mon enfant en {n.lower()}','Prenez rendez-vous avec le bureau des inscriptions.','Prendre rendez-vous','inscriptions.html#rdv'))

page('langues.html','Langues','Les langues enseignées au Lycée français Victor Hugo.','scolarite.html',
 phero('Langues','Quatre langues, <em>une ouverture</em>','Le français est la langue de scolarisation. L’arabe, l’anglais et l’espagnol complètent le parcours.','eleve.jpg',crumbs=[('scolarite.html','Scolarité')],tone='az')
 + sec(grid([('chat','bl','Français','Langue de scolarisation, de la maternelle à la terminale.'),('book','oa','Arabe','Enseigné dès la maternelle. [Volume horaire à confirmer]'),('globe','az','Anglais','Dès le primaire, renforcé au collège et au lycée.'),('globe','or','Espagnol','Proposé à partir de la 5e. [À confirmer]')],4))
 + banner('Scolarité','Découvrir les cycles','De la maternelle au lycée.','Voir la scolarité','scolarite.html'))

# ---------- Vie scolaire / actualités ----------
NEWS = [('fete-fin-annee','fete','Vie scolaire','Fête de fin d’année : les classes sur scène','12 juin 2027'),('semaine-des-langues','classe','Pédagogie','Semaine des langues au primaire','20 mars 2027'),
        ('remise-diplomes','diplomes2','Examens','Remise des diplômes du baccalauréat','8 juillet 2027'),('formation-enseignants','prof','Équipe','Formation des enseignants avec le réseau AEFE','4 février 2027'),
        ('reunion-parents','parent','Familles','Réunion parents-professeurs du premier trimestre','8 octobre 2026'),('forum-orientation','lycee','Orientation','Forum des études supérieures','15 janvier 2027')]
def ncard(slug,im,t,h,d): return f'<a class="card" href="actualite-{slug}.html"><div class="im"><img src="assets/img/{im}.jpg" alt="" loading="lazy"></div><div class="bd"><span class="tag">{t}</span><h3>{h}</h3><p class="date">{d}</p></div></a>'
page('actualites.html','Actualités','Les actualités du Lycée français Victor Hugo.','vie-scolaire.html',
 phero('Vie scolaire','Dernières <em>actualités</em>','Projets, événements, examens et vie de l’établissement.',None,crumbs=[('vie-scolaire.html','Vie scolaire')])
 + sec('<div class="ng3" data-stagger>' + ''.join(ncard(*n) for n in NEWS) + '</div>'))
for i,(slug,im,t,h,d) in enumerate(NEWS):
    nxt = NEWS[(i+1)%len(NEWS)]
    page(f'actualite-{slug}.html', h, h, 'vie-scolaire.html',
     phero(f'{t} · {d}', h, 'Article d’exemple : le texte et les photos sont à remplacer par les contenus réels de l’établissement.', f'{im}.jpg', crumbs=[('actualites.html','Actualités')])
     + sec(f'<article class="prose" data-r><p><b>Article d’exemple.</b> Ce paragraphe présente l’événement : qui, quoi, quand, où. Il sera remplacé par le texte rédigé par l’équipe communication.</p><figure class="ph-frame flat"><img src="assets/img/{im}.jpg" alt=""></figure><p>Deuxième paragraphe : déroulé, temps forts, citations d’élèves ou d’enseignants recueillies avec leur accord.</p><p>Troisième paragraphe : remerciements et prochaines étapes.</p></article>')
     + sec(f'<div class="other"><p class="kick">À lire aussi</p><div class="ng3 two">{ncard(*nxt)}{ncard(*NEWS[(i+2)%len(NEWS)])}</div><p><a class="btn line" href="actualites.html">Toutes les actualités {A}</a></p></div>','alt'))

page('vie-scolaire.html','Vie scolaire','Activités, clubs, restauration et santé au Lycée français Victor Hugo.','vie-scolaire.html',
 phero('Vie scolaire','Apprendre, grandir, <em>s’épanouir</em>','Sport, arts, sciences, engagement : la vie au lycée ne s’arrête pas à la salle de classe.','fete.jpg',tone='or',cta=f'<a class="btn" href="actualites.html">Actualités {A}</a>')
 + sec(sh('Activités périscolaires','Des clubs <em>pour tous</em>','Liste indicative, à confirmer chaque année.') + '<ul class="tags" data-stagger>' + ''.join(f'<li>{a}</li>' for a in ['Football','Natation','Théâtre','Échecs','Robotique','Chorale','Arts plastiques','Club lecture','Basket-ball','Journal du lycée','Débat','Cinéma']) + '</ul>')
 + sec(grid([('food','or','Restauration','Repas équilibrés préparés sur place. [À confirmer]'),('heart','oa','Santé','Infirmerie ouverte pendant les heures de cours.'),('bus','az','Transport','Circuits de ramassage. [À confirmer]'),('users','bl','Délégués','Élèves élus, conseil de vie collégienne et lycéenne.'),('globe','sa','Sorties','Voyages scolaires et visites culturelles.'),('award','pr','Concours','Olympiades, concours de langues et rencontres sportives.')]),'alt')
 + sec(sh('Actualités','À la une') + '<div class="ng3" data-stagger>' + ''.join(ncard(*n) for n in NEWS[:3]) + '</div><p class="ctr"><a class="btn line" href="actualites.html">Toutes les actualités ' + A + '</a></p>'))

# ---------- Inscriptions ----------
page('inscriptions.html','Inscriptions','Inscriptions au Lycée français Victor Hugo pour la rentrée 2027 – 2028 : étapes, documents et rendez-vous.','',
 phero('Rentrée 2027 – 2028','Les inscriptions <em>sont ouvertes</em>','Du lundi au jeudi de 8 h à 16 h, le vendredi de 8 h à 12 h. Dossiers à déposer avant le 15 mars.','famille.jpg',tone='or',cta=f'<a class="btn" href="#rdv">Prendre rendez-vous {A}</a><a class="btn line" href="#visite">Visiter le lycée</a>')
 + sec(sh('Étapes','Comment <em>s’inscrire</em> ?') + steps([('Prendre rendez-vous','Contactez le bureau des inscriptions ou remplissez le formulaire ci-dessous.'),('Déposer le dossier','Formulaire, pièces justificatives et bulletins des deux dernières années.'),('Rencontre et évaluation','Entretien avec la famille et, selon le niveau, évaluation de l’élève.'),('Confirmation','Réponse écrite, puis règlement des frais pour confirmer la place.')]))
 + sec(split('parent.jpg','Pièces à fournir','Le dossier <em>d’inscription</em>',['Liste indicative, à confirmer par le bureau des inscriptions.'],['Formulaire d’inscription complété et signé','Copie de l’acte de naissance ou du passeport','Bulletins scolaires des deux dernières années','Certificat de radiation de l’ancien établissement','Photos d’identité et carnet de vaccination']),'alt')
 + sec('<div id="visite"></div>' + sh('Portes ouvertes','Visiter <em>le lycée</em>','Samedi 6 mars, de 9 h à 12 h. [Date à confirmer]') + grid([('cal','sa','Portes ouvertes','Visite libre et rencontre avec les équipes.'),('users','az','Visite sur rendez-vous','Tout au long de l’année, en semaine.'),('doc','or','Frais de scolarité','Grille tarifaire remise lors du rendez-vous. [À publier]')]))
 + sec(sh('Questions fréquentes','FAQ') + faq([('Faut-il parler français pour s’inscrire ?','En maternelle, non. Pour les autres niveaux, un accompagnement en français langue seconde peut être proposé. [À confirmer]'),('Peut-on s’inscrire en cours d’année ?','Oui, dans la limite des places disponibles.'),('Les élèves d’un autre lycée AEFE sont-ils prioritaires ?','La continuité de scolarité dans le réseau est facilitée. [Règles à confirmer]')]),'alt')
 + sec('<div id="rdv"></div><div class="g2 frm">' + '<div><p class="kick" data-r>Rendez-vous</p><h2 class="split">Demander <em>un rendez-vous</em></h2><p data-r>Le bureau des inscriptions vous rappelle sous 48 heures ouvrées.</p><ul class="contact-l" data-stagger><li>' + ic('phone','or') + '+222 00 00 00 00</li><li>' + ic('mail','az') + 'inscriptions@lfvh.example</li><li>' + ic('clock','sa') + 'Lun.–jeu. 8 h–16 h, ven. 8 h–12 h</li></ul></div>'
       + form([('text','Nom du parent','n'),('tel','Téléphone','t','tel'),('full','E-mail','e','email'),('select','Niveau souhaité','c',['Maternelle','Élémentaire','Collège','Lycée']),('select','Rentrée','r',['2027 – 2028','En cours d’année']),('textarea','Message','m')],'Envoyer la demande', id_='rdv-f') + '</div>'))

# ---------- Espaces ----------
page('espace-familles.html','Espace familles','Accès des familles : vie scolaire, notes, calendrier et documents.','',
 phero('Espace familles','Bienvenue <em>aux familles</em>','Notes, emplois du temps, absences et informations : tout se trouve dans l’espace numérique de l’établissement.',None)
 + sec('<div class="g2 frm"><div class="login" data-r="left">' + ic('lock','bl') + '<h2>Se connecter</h2><p class="note">Maquette : le lien de connexion réel (Pronote ou ENT) sera ajouté ici. Ne saisissez aucun identifiant réel.</p><a class="btn" href="#">Accéder à l’espace numérique ' + A + '</a></div>'
       + '<div><p class="kick" data-r>Ressources</p><h2 class="split">Documents <em>utiles</em></h2>' + grid([('cal','sa','Calendrier scolaire','<a href="calendrier.html">Consulter</a>'),('food','or','Menus de la cantine','[À publier]'),('doc','az','Règlement intérieur','[PDF à ajouter]'),('chat','oa','Circulaires','Informations envoyées aux familles.')],2) + '</div></div>')
 + banner('Une question ?','Contacter la vie scolaire','Notre équipe vous répond en semaine.','Nous écrire','contact.html'))
page('espace-eleves.html','Espace élèves','Orientation, examens, CDI et clubs pour les élèves.','',
 phero('Espace élèves','Tout pour <em>réussir</em>','Orientation, examens, CDI, clubs et projets : les ressources du quotidien.','eleve.jpg',tone='az',cta=f'<a class="btn" href="espace-familles.html">Espace numérique {A}</a>')
 + sec(grid([('brief','or','Orientation','Rendez-vous avec le psychologue de l’Éducation nationale et forum des études.'),('award','sa','Examens','Calendrier du brevet et du baccalauréat.'),('book','az','CDI','Centre de documentation et d’information, prêt de livres.'),('palette','pr','Clubs','<a href="vie-scolaire.html">Voir les activités</a>'),('users','bl','Délégués','Élections et conseils de vie lycéenne.'),('heart','oa','Bien-être','Écoute et accompagnement à l’infirmerie.')])))

# ---------- Recrutement ----------
JOBS = [('Professeur ou professeure des écoles','Élémentaire','Rentrée 2027'),('Professeur ou professeure de mathématiques','Collège et lycée','Rentrée 2027'),('Assistant ou assistante d’éducation','Vie scolaire','Dès que possible'),('Professeur ou professeure d’anglais','Collège et lycée','Rentrée 2027')]
page('recrutement.html','Recrutement','Offres d’emploi du Lycée français Victor Hugo : enseignants et personnels.','',
 phero('Recrutement','Rejoignez <em>notre équipe</em>','Enseignants, encadrants et personnels administratifs : rejoignez un établissement du réseau AEFE.','prof.jpg',tone='or',cta=f'<a class="btn" href="#candidature">Candidater {A}</a>')
 + sec(sh('Offres','Postes <em>à pourvoir</em>','Offres d’exemple, à remplacer.') + '<div class="jobs" data-stagger>' + ''.join(f'<a class="job" href="#candidature">{ic("brief","or")}<div><h3>{t}</h3><p>{s} · {d}</p></div><span>{A}</span></a>' for t,s,d in JOBS) + '</div>')
 + sec('<div id="candidature"></div><div class="g2 frm"><div><p class="kick" data-r>Candidature</p><h2 class="split">Envoyer <em>votre candidature</em></h2><p data-r>Joignez votre CV et une lettre de motivation par e-mail à recrutement@lfvh.example, ou laissez vos coordonnées.</p></div>'
       + form([('text','Nom','n'),('full','E-mail','e','email'),('select','Poste','p',[j[0] for j in JOBS]+['Candidature spontanée']),('textarea','Message','m')],'Envoyer', id_='job-f') + '</div>','alt'))

# ---------- Contact / calendrier / légal ----------
page('contact.html','Contact','Coordonnées et formulaire de contact du Lycée français Victor Hugo.','contact.html',
 phero('Contact','Nous <em>contacter</em>','Le secrétariat vous répond du lundi au jeudi de 8 h à 16 h et le vendredi de 8 h à 12 h.',None)
 + sec('<div class="g2 frm"><div><ul class="contact-l big" data-stagger><li>' + ic('pin','or') + 'BP 0000 · [Ville], Mauritanie</li><li>' + ic('phone','az') + '+222 00 00 00 00</li><li>' + ic('mail','sa') + 'contact@lfvh.example</li><li>' + ic('clock','oa') + 'Lun.–jeu. 8 h–16 h, ven. 8 h–12 h</li></ul><div class="map" data-r>' + ic('pin','or') + '<p>Plan d’accès<br><small>[Carte à intégrer]</small></p></div></div>'
       + form([('text','Nom','n'),('full','E-mail','e','email'),('select','Objet','o',['Inscriptions','Vie scolaire','Recrutement','Autre']),('textarea','Message','m')],'Envoyer', id_='ct-f') + '</div>'))
CAL = [('Rentrée des élèves','[Date] septembre 2027'),('Vacances d’automne','[Dates] octobre – novembre 2027'),('Vacances de fin d’année','[Dates] décembre 2027 – janvier 2028'),('Vacances d’hiver','[Dates] février 2028'),('Vacances de printemps','[Dates] avril 2028'),('Fin des cours','[Date] juin 2028')]
page('calendrier.html','Calendrier scolaire','Calendrier scolaire 2027 – 2028 du Lycée français Victor Hugo.','',
 phero('Calendrier','Année scolaire <em>2027 – 2028</em>','Dates indicatives, à confirmer par l’établissement. Les fêtes nationales et religieuses sont précisées chaque année.',None)
 + sec('<ol class="tl" data-stagger>' + ''.join(f'<li><b>{h}</b><span>{d}</span></li>' for h,d in CAL) + '</ol>'))
LEG = '<p class="todo">Texte juridique à rédiger et valider par l’établissement.</p>'
page('mentions-legales.html','Mentions légales','Mentions légales du site du Lycée français Victor Hugo.','',
 phero('Informations','Mentions <em>légales</em>','Éditeur, hébergement et propriété intellectuelle.',None)
 + sec('<article class="prose"><h3>Éditeur</h3><p>Lycée français Victor Hugo, BP 0000, [Ville], Mauritanie. Directeur ou directrice de la publication : [Nom].</p><h3>Hébergement</h3><p>[Hébergeur, adresse]</p><h3>Propriété intellectuelle</h3><p>Logo, emblème et contenus : © Lycée français Victor Hugo. Le logo AEFE appartient à l’AEFE. Photos d’illustration : Pexels et Wikimedia Commons, selon leurs licences.</p>' + LEG + '</article>'))
page('confidentialite.html','Confidentialité','Politique de confidentialité du site du Lycée français Victor Hugo.','',
 phero('Informations','Politique de <em>confidentialité</em>','Comment les données transmises via ce site sont utilisées.',None)
 + sec('<article class="prose"><h3>Données collectées</h3><p>Les formulaires recueillent uniquement les informations nécessaires pour vous répondre.</p><h3>Durée de conservation</h3><p>[À préciser]</p><h3>Vos droits</h3><p>Pour exercer vos droits, écrivez à contact@lfvh.example.</p>' + LEG + '</article>'))

for fn, s in PAGES.items():
    (ROOT/fn).write_text(s)

# ---- index : en-tête, pied de page, liens des boutons ----
ix = (ROOT/'index.html').read_text()
ix = re.sub(r'<!--SPRITE-->.*?<!--/SPRITE-->', lambda m: '<!--SPRITE-->'+sprite()+'<!--/SPRITE-->', ix, flags=re.S)
ix = re.sub(r'<!--HDR-->.*?<!--/HDR-->', lambda m: '<!--HDR-->'+hdr('index.html')+'<!--/HDR-->', ix, flags=re.S)
ix = re.sub(r'<!--FTR-->.*?<!--/FTR-->', lambda m: '<!--FTR-->'+FTR+'<!--/FTR-->', ix, flags=re.S)
REP = [('<a class="btn" href="#inscriptions">Prendre rendez-vous','<a class="btn" href="inscriptions.html#rdv">Prendre rendez-vous'),
 ('<a class="btn line" href="#projet">Découvrir le lycée','<a class="btn line" href="etablissement.html">Découvrir le lycée'),
 ('<a class="btn" href="#pourquoi" data-r>En savoir plus','<a class="btn" href="etablissement.html" data-r>En savoir plus'),
 ('<a href="#inscriptions">Inscrire mon enfant','<a href="inscriptions.html">Inscrire mon enfant'),
 ('<a href="#espaces">Espace élèves','<a href="espace-eleves.html">Espace élèves'),
 ('<a href="#espaces">Nous rejoindre','<a href="recrutement.html">Nous rejoindre'),
 ('href="https://www.aefe.gouv.fr" target="_blank" rel="noopener" data-r>Découvrir l’AEFE','href="reseau-aefe.html" data-r>Découvrir l’AEFE'),
 ('<a class="btn line" href="#inscriptions" data-r>Visiter le lycée','<a class="btn line" href="inscriptions.html#visite" data-r>Visiter le lycée'),
 ('<a class="btn white" href="#">Se connecter','<a class="btn white" href="espace-familles.html">Se connecter'),
 ('<a class="btn navy" href="#">Postuler','<a class="btn navy" href="recrutement.html">Postuler')]
for a,b in REP:
    if a in ix: ix = ix.replace(a,b)
for fn,n,*_ in CYC: ix = ix.replace(f'<a href="#parcours" class="fi"><span class="ic {_[0]}"><svg><use href="#i-{_[1]}"/></svg></span><h3>{n}</h3>', f'<a href="{fn}" class="fi"><span class="ic {_[0]}"><svg><use href="#i-{_[1]}"/></svg></span><h3>{n}</h3>')
ix = ix.replace('<a href="#parcours" class="fi"><span class="ic bl"><svg><use href="#i-globe"/></svg></span><h3>Langues','<a href="langues.html" class="fi"><span class="ic bl"><svg><use href="#i-globe"/></svg></span><h3>Langues')
ix = ix.replace('<a href="#parcours" class="fi"><span class="ic pr"><svg><use href="#i-palette"/></svg></span><h3>Activités','<a href="vie-scolaire.html" class="fi"><span class="ic pr"><svg><use href="#i-palette"/></svg></span><h3>Activités')
if 'actualites.html' not in ix.split('<!--FTR-->')[0]:
    ix = ix.replace('<div class="track" id="track" data-stagger></div>','<div class="track" id="track" data-stagger></div>\n  <div class="w ctr"><a class="btn line" href="actualites.html">Toutes les actualités '+A+'</a></div>')
(ROOT/'index.html').write_text(ix)
print(len(PAGES),'pages')
