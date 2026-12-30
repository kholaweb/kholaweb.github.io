"""Compose les pages d'exercice à partir de leurs sources de contenu.

    py scripts/composer-page.py E1.5 E1.6 ...
    py scripts/composer-page.py --toutes

Source : contenu/<discipline>/<chapitre>/<code>.txt ; schémas (kholor_svg) dans
contenu/<discipline>/<chapitre>/figures/. Feuille de style, commune à toutes les
pages composées : scripts/gabarit/page.css (la modifier, puis recomposer).
Le modèle est la page E1.4, validée par l'auteur.

Format d'une source : des blocs ouverts par une ligne commençant par « @ » ; une
ligne vide termine un paragraphe.

    @meta            puis des lignes « clé: valeur » (titre, chapeau, description,
                     motscles, marge: oui|non, figure: 16rem)
    @enonce          début de l'énoncé
    @corrige         début du corrigé
    (texte libre)    un paragraphe ; formules en ligne \\( … \\)
    @q texte         une question (numérotée ; les questions consécutives forment la liste)
    @h2 titre        titre d'une question du corrigé
    @fig fichier.svg | description pour les lecteurs d'écran
    @eq latex        équation détachée ; @eq(3) latex : numérotée
    @res(4) latex    résultat encadré, numéroté
    @num latex       application numérique
    Une équation trop large pour un téléphone : ses deux formes, séparées par
    une ligne « ~~~ » (d'un seul tenant, puis coupée).
"""
import html, json, os, re, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import typo_math   # noqa: E402

RACINE = Path(__file__).resolve().parent.parent
CSS = (RACINE / 'scripts' / 'gabarit' / 'page.css').read_text(encoding='utf-8')
CATALOGUE = json.loads((RACINE / 'data' / 'exercises.json').read_text(encoding='utf-8'))
KATEX = '0.19.0'
sys.stdout.reconfigure(encoding='utf-8', errors='backslashreplace')

# Recueils Kholor, par chapitre (bande de bas de page)
RECUEILS = {
    'E1': ('Lois de Kirchhoff. Réseaux en régime continu', 23, 'https://payhip.com/b/pHb4u'),
    'E2': ('Théorèmes généraux. Réseaux linéaires en régime continu', 25, 'https://payhip.com/b/Z7oAg'),
    'E3': ('Réseaux linéaires du premier et du second ordre en régime transitoire', 41,
           'https://payhip.com/b/Z4YW'),
}
ANCRES = [('electricite', 'Électricité'), ('electromagnetisme', 'Électromagnétisme'),
          ('electronique', 'Électronique'), ('mecanique', 'Mécanique'),
          ('optique', 'Optique'), ('thermodynamique', 'Thermodynamique')]
# hauteur de capitale de LM Roman 10 pt = 9,11 px ; texte de la page = 11 px
REM_PAR_MM = 96 / 25.4 * (11 / 9.11) / 16


def catalogue():
    for d in CATALOGUE['disciplines']:
        for c in d['chapters']:
            for i, e in enumerate(c['exercises']):
                yield d, c, i, e


def trouver(code):
    for d, c, i, e in catalogue():
        if e['code'] == code:
            return d, c, i, e
    sys.exit('code inconnu : %s' % code)


def nom_fichier(code):
    return code.lower().replace('.', '_')


def chemins(discipline, chapitre, code):
    dossier = '%s/%s' % (discipline, chapitre.lower())
    return (RACINE / 'contenu' / dossier / (nom_fichier(code) + '.txt'),
            RACINE / 'contenu' / dossier / 'figures',
            RACINE / 'exercices' / dossier / (nom_fichier(code) + '.html'))


# ------------------------------------------------------------------ texte
FORMULE = re.compile(r'(\\\(.*?\\\))', re.S)


def typographie(t):
    """Apostrophe courbe et espaces insécables, hors des formules ; formule liée à la
    ponctuation qui la suit."""
    morceaux = FORMULE.split(t)
    formules = [f.replace('<', '&lt;') for f in morceaux[1::2]]   # « < » ouvrirait une balise
    # les formules sont mises de côté, pour qu'un passage en gras ou en italique
    # puisse en contenir
    m = '\x00'.join(morceaux[0::2]).replace("'", '\u2019')
    m = re.sub(r' ([;:!?»])', '\u00a0\\1', m)
    m = m.replace('« ', '«\u00a0')
    m = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', m)
    m = re.sub(r'\*(.+?)\*', r'<em>\1</em>', m)
    hors = m.split('\x00')
    morceaux = [hors[0]]
    for f, h in zip(formules, hors[1:]):
        morceaux += [f, h]
    out = ''
    k = 0
    while k < len(morceaux):
        out += morceaux[k]
        if k + 1 < len(morceaux):
            formule = morceaux[k + 1]
            suite = morceaux[k + 2] if k + 2 < len(morceaux) else ''
            p = re.match(r'^(\u00a0[;:!?]|[,.;:)]+)', suite)
            if p:
                out += '<span class="lie">%s%s</span>' % (formule, p.group(1))
                morceaux[k + 2] = suite[p.end():]
            else:
                out += formule
        k += 2
    return out


def avertir(code, texte):
    """Contrôles de rédaction des ouvrages : ce qu'un script sait voir."""
    hors = FORMULE.sub(' X ', texte)
    verbes = ('nous|notons|posons|faisons|effectuons|obtenons|considérons|avons|pouvons|remarquons|'
              'écrivons|appliquons|déterminons|calculons|supposons|montrons|vérifions|allons|devons')
    for motif, quoi in ((r'(?i)\b(%s)\b' % verbes, 'première personne du pluriel'),
                        (r'\s[\u2014\u2013]\s', 'tiret en incise'),
                        (r'\b(Commentaire|Remarque)\b', 'libellé de commentaire')):
        for m in re.finditer(motif, hors):
            print('  à examiner (%s) : « %s »  [%s]' % (quoi, m.group(0).strip(), code))


# ------------------------------------------------------------------ schémas
def schema(dossier, nom, description, role, marge):
    s = (dossier / nom).read_text(encoding='utf-8')
    m = re.search(r'width="([\d.]+)mm" height="[\d.]+mm"', s)
    largeur_mm = float(m.group(1))
    s = re.sub(r' width="[\d.]+mm" height="[\d.]+mm"', '', s, count=1)
    s = re.sub(r'<style>.*?</style>', '', s, flags=re.S)
    s = s.replace('class="s d"', 'class="ks-s ks-d"').replace('class="s"', 'class="ks-s"').replace('class="n"', 'class="ks-n"')
    for fixe, theme in (('#000000', 'currentColor'), ('#000"', 'currentColor"'), ('#000;', 'currentColor;'),
                        ('#222222', 'currentColor'), ('#A10808', 'var(--bordeaux)'), ('#fff', 'var(--papier)'),
                        # couleurs de la charte (voir scripts/couleurs.py)
                        ('#A10115', 'var(--bordeaux)'), ('#845867', 'var(--f-prune)'), ('#613942', 'var(--f-prune-fonce)'),
                        ('#A8494F', 'var(--f-rose)'), ('#446B8C', 'var(--f-acier)'), ('#E25623', 'var(--f-orange)'),
                        ('#FF0000', 'var(--f-rouge)'), ('#D6942B', 'var(--f-ocre)'), ('#800080', 'var(--f-violet)'),
                        ('#EBDFDF', 'var(--fond-solide)'), ('#E6E0FF', 'var(--fond-astre)'), ('#F0EFEA', 'var(--fond-region)')):
        s = s.replace(fixe, theme)
    s = s.replace('<svg ', '<svg role="img" aria-label="%s" ' % html.escape(description.replace("'", '\u2019'), quote=True), 1)
    classes = 'schema schema-enonce' if role == 'enonce' else 'schema'
    style = '' if (role == 'enonce' and marge) else ' style="--l:%.1frem"' % (largeur_mm * REM_PAR_MM)
    return '  <figure class="%s"%s>\n%s\n  </figure>' % (classes, style, s)


# ------------------------------------------------------------------ blocs
def formule_bloc(latex):
    formes = [f.strip().replace('<', '&lt;') for f in re.split(r'^~~~\s*$', latex, flags=re.M)]
    return formes


def equation(latex, numero, classe=''):
    formes = formule_bloc(latex)
    etiquette = '\n    <span class="eq-num">(%s)</span>' % numero if numero else ''
    if len(formes) == 1:
        return '  <div class="eq%s">\n    <div class="eq-corps">\\[ %s \\]</div>%s\n  </div>' % (classe, formes[0], etiquette)
    return '\n'.join(
        '  <div class="eq %s%s">\n    <div class="eq-corps">\\[ %s \\]</div>%s\n  </div>' % (nom, classe, f, etiquette)
        for nom, f in zip(('une-ligne', 'coupee'), formes))


def blocs(texte):
    """[(genre, argument, corps)] dans l'ordre de la source."""
    out, courant = [], None
    for ligne in texte.split('\n'):
        m = re.match(r'^@(\w+)(?:\((\w+)\))?\s?(.*)$', ligne)
        if m:
            if courant:
                out.append(courant)
            courant = [m.group(1), m.group(2), m.group(3)]
        elif not ligne.strip():
            if courant:
                out.append(courant)
            courant = None
        elif courant:
            courant[2] += ('\n' if courant[2] else '') + ligne
        else:
            courant = ['p', None, ligne]
    if courant:
        out.append(courant)
    return out


def corps(liste, figures, role, marge, code):
    out, questions, numerotees = [], [], [0]

    def vider():
        if not questions:
            return
        # la numérotation continue quand une figure sépare deux questions
        suite = ' style="counter-reset:q %d"' % numerotees[0] if numerotees[0] else ''
        out.append('  <ol class="questions"%s>\n' % suite + '\n'.join('    <li>%s</li>' % q for q in questions) + '\n  </ol>')
        numerotees[0] += len(questions)
        questions.clear()

    for genre, arg, c in liste:
        if genre == 'q':
            avertir(code, c)
            questions.append(typographie(c))
            continue
        vider()
        if genre == 'p':
            avertir(code, c)
            if c.startswith('- '):   # liste à puces : une ligne « - » par élément
                elements = [typographie(x.strip()) for x in re.split(r'(?m)^- ', c) if x.strip()]
                out.append('  <ul class="liste">\n%s\n  </ul>' % '\n'.join('    <li>%s</li>' % x for x in elements))
            else:
                out.append('  <p>%s</p>' % typographie(c))
        elif genre == 'rem':
            avertir(code, c.replace('Remarque', ''))
            out.append('  <p class="remarque"><strong>Remarque\u00a0:</strong> <em>%s</em></p>' % typographie(c))
        elif genre == 'note':
            pass                     # note de travail : reste dans la source
        elif genre == 'h2':
            out.append('  <h2>%s</h2>' % typographie(c))
        elif genre == 'fig':
            nom, description = [x.strip() for x in c.split('|', 1)]
            out.append(schema(figures, nom, description, role, marge))
        elif genre == 'eq':
            out.append(equation(c, arg))
        elif genre == 'res':
            out.append('  <div class="encadre">\n%s\n  </div>' % equation(c, arg))
        elif genre == 'num':
            out.append(equation(c, arg, ' numerique'))
        else:
            sys.exit('%s : bloc inconnu @%s' % (code, genre))
    vider()
    return '\n\n'.join(out)


# ------------------------------------------------------------------ navigation
def cible(voisin, discipline, chapitre):
    if voisin.get('contentFile'):
        return os.path.basename(voisin['contentFile'])
    if chemins(discipline['id'], chapitre['code'], voisin['code'])[0].exists():
        return nom_fichier(voisin['code']) + '.html'
    return '../../../' + voisin['externalUrl'].split('hdehaan.free.fr/', 1)[1]


# titres abrégés de la navigation, quand le titre entier ne tient pas sur la ligne
TITRES_COURTS = {'E1.10': 'Jauges', 'E1.11': 'Dérivations', 'EM3.11': 'Câble coaxial', 'EM3.12': 'Atmosphère', 'EM4.4': 'Charge et dipôle', 'EM6.9': 'Ligne de champ', 'EM7.4': 'Solénoïde', 'EM7.5': 'Éclair', 'M2.12': 'Ballon-sonde', 'M2.14': 'Palet et tapis', 'M3.17': 'Cercle tournant', 'M3.18': 'Cohésion d’un solide',
                 'M4.8': 'Frottement enregistré', 'M5.6': 'Holweck-Lejay', 'M6.8': 'Cavendish', 'M7.9': 'Moteur ionique',
                 'M7.10': 'Vers Mars', 'M9.29': 'Le rotor',
                 'E2.2': 'Réseau équivalent', 'E3.14': 'Découplage', 'E3.16': 'Clignotant', 'E3.17': 'Capacités commutées', 'EM10.10': 'Microphone', 'EM10.11': 'Aimant dans un tube', 'EM10.12': 'Moteur synchrone', 'EM10.13': 'Deux largeurs de rails', 'E3.1': 'Charge sans perte', 'E3.5': 'Oscillation amortie', 'E4.2': 'Accord d’une station', 'EM11.1': 'Onde entre deux plans', 'EM11.2': 'Onde stationnaire', 'EM11.3': 'Réflexion métallique',
                 'EM11.4': 'Modes TM', 'EM11.6': 'Ondes et plasma', 'EM11.7': 'Dispersion plasma',
                 'EM8.1': 'Champ d’une spire', 'EM10.1': 'Cadre et fil infini', 'EM10.2': 'Aimant et bobine',
                 'EM10.3': 'Aimant suspendu', 'EM10.4': 'Spires coulissantes', 'EM10.5': 'Aimant retourné',
                 'EM10.6': 'Spire supraconductrice', 'EM10.7': 'Spire au creux d’un champ',
                 'MF5.1': 'Plaque oscillante', 'MF5.2': 'Cylindre oscillant', 'MF7.2': 'Tuyau d’évacuation',
                 'MF7.3': 'Chariot et jet', 'MF7.4': 'Déflexion d’un jet',
                 'MS1.2': 'Plateau circulaire', 'MS1.3': 'Tiges articulées', 'MS1.4': 'Disque et losange',
                 'MS2.2': 'Cylindre et arête', 'MS2.3': 'Tapis roulant', 'MS3.1': 'Deux barres', 'MS3.2': 'Cerceau lesté',
                 'MS3.3': 'Volant sur un guide', 'E2.4': 'Superposition des états', 'E2.16': 'Pont de jauges',
                 'E3.2': 'Facteur de qualité', 'E3.4': 'Circuit de Wien', 'E3.6': 'Courant dans un électroaimant',
                 'E3.10': 'Réponse à un échelon', 'E4.6': 'Courants d’un circuit RLC', 'E4.8': 'Courant dans une maille', 'E3.12': 'Décharge dans un RLC',
                 'M1.3': 'Limaçon', 'M1.7': 'Point sur une parabole', 'M1.8': 'Spirale sur un cône',
                 'M1.9': 'Point sur une sextique', 'M1.10': 'Trajectoire gauche', 'M1.11': 'Spirale et accélération',
                 'M2.3': 'Sphère dans un liquide', 'M2.5': 'Gouttelettes et air', 'M2.6': 'Point freiné',
                 'M2.7': 'Cerceau avec frottements', 'M2.9': 'Anneau et contrepoids', 'M2.10': 'Centre tournant',
                 'M3.1': 'Charge sur plan incliné', 'M3.2': 'Force de frottement', 'M3.3': 'Force non conservative', 'M3.4': 'Ressort et bifurcation', 'M3.5': 'Trajectoire elliptique', 'M3.6': 'Puits de potentiel', 'M3.7': 'Système masse-ressort', 'M3.8': 'Énergie et stabilité', 'M3.9': 'Petites oscillations', 'M3.10': 'Pendule électrostatique', 'M3.11': 'Pendule déguisé', 'M3.12': 'Force en 1/r³', 'M3.13': 'Champ Ep = kxy', 'M3.14': 'Puissance constante', 'M3.15': 'Particule en cuvette', 'M3.16': 'Point dans un cône',
                 'M4.1': 'Association de ressorts', 'M4.2': 'Oscillateurs couplés', 'M4.3': 'Mesure de viscosité', 'M4.4': 'Force atomique', 'M4.5': 'Gravimètre à ressort', 'M4.6': 'Élastique et pendule', 'M4.7': 'Force atomique (II)',
                 'M5.1': 'Amortisseur', 'M5.2': 'Excitation par le support', 'M5.3': 'Sans suspension', 'M5.4': 'Route ondulée', 'M5.5': 'Résonateur',
                 'M6.1': 'Pendule conique', 'M6.2': 'Oscillations circulaires', 'M6.3': 'Gravimètre à ressort', 'M6.4': 'Lois de force', 'M6.5': 'Champ Ep = kxy', 'M6.6': 'Lois de Binet', 'M6.7': 'Sismographe',
                 'M7.1': 'Orbite elliptique', 'M7.2': 'Orbite hyperbolique', 'M7.3': 'Météorite', 'M7.4': 'Freinage', 'M7.5': 'Rencontre orbitale', 'M7.6': 'Vie d\'un satellite', 'M7.7': 'Comètes', 'M7.8': 'Hipparcos',
                 'M8.1': 'Balle et plateau', 'M8.2': 'Deux barres', 'M8.3': 'Droite tournante', 'M8.4': 'Roue', 'M8.5': 'Cerceau tournant', 'M8.6': 'Triangle tournant', 'M8.7': 'Bielle-biellette', 'M8.8': 'Tourniquet', 'M8.9': 'Tige et ellipse', 'M8.10': 'Plateaux', 'M8.11': 'Tige en rotation',
                 'M9.1': 'Ascenseur', 'M9.2': 'Sismographe', 'M9.3': 'Tige tournante', 'M9.4': 'Tige et ressort', 'M9.5': 'Tige inclinée', 'M9.6': 'Plateau vibrant', 'M9.7': 'Glaçon', 'M9.8': 'Tube tournant', 'M9.9': 'Attache mobile', 'M9.10': 'Équilibre relatif', 'M9.11': 'Anneau et cerceau', 'M9.12': 'Cerceau vertical', 'M9.13': 'Travail de la réaction', 'M9.14': 'Bifurcation', 'M9.15': 'Frottement', 'M9.16': 'Droite mobile', 'M9.17': 'Équilibre sur tige', 'M9.18': 'Wagon', 'M9.19': 'Demi-sphère', 'M9.20': 'Pendule paramétrique', 'M9.21': 'Cercle tournant', 'M9.22': 'Attache accélérée',
                 'M10.1': 'Balle de fusil', 'M10.2': 'Chute libre', 'M10.3': 'Limite de Roche', 'M10.4': 'Usure des rails', 'M10.5': 'Foucault',
    'M11.1': 'Support mobile', 'M11.2': 'Poulie et ressort', 'M11.3': 'Théorèmes de Koenig', 'M11.4': 'Sablier', 'M11.5': 'Chute vers le Soleil', 'M11.6': 'Diffusion α', 'M11.7': 'Runge-Lenz', 'M11.8': 'Potentiel de Morse', 'M11.9': 'Loi de Rutherford',
    'O1.1': 'Prisme à π/2', 'O1.2': 'Mesure d\'indice', 'O1.3': 'Émergence', 'O1.4': 'Prisme isocèle', 'O1.5': 'Arc-en-ciel', 'O2.1': 'Miroirs à 90°', 'O2.2': 'Lame à faces parallèles', 'O2.3': 'Aberration sphérique', 'O2.4': 'Plans principaux', 'O2.5': 'Périscope', 'O3.1': 'Télescope Cassegrain', 'O3.2': 'Miroirs concentriques', 'O3.3': 'Miroir sphérique', 'O4.1': 'Loupe de philatéliste', 'O4.2': 'Vergence', 'O4.3': 'Photomicrographie', 'O4.4': 'Doubleur de focale', 'O4.5': 'Jumelles de théâtre', 'O4.6': 'Zoom', 'O4.7': 'Globule au réticule', 'O5.1': 'Trous d’Young', 'O5.2': 'Trois fentes', 'O5.3': 'Distance stellaire', 'O5.4': 'Cohérence spatiale', 'O5.5': 'Cohérence temporelle', 'O5.6': 'Michelson', 'O5.7': 'Miroirs orthogonaux', 'O6.1': 'Fentes larges', 'O6.2': 'Réseau', 'O6.3': 'Podisation', 'O6.4': 'Apodisation', 'T1.1': 'Effusion', 'T1.2': 'Fuite de cabine', 'T1.3': 'Équation d’état (1)', 'T1.4': 'Équation d’état (2)', 'T1.5': 'Échauffement isochore', 'T1.6': 'Pression cinétique', 'T1.7': 'Gaz de Dieterici', 'T1.8': 'Coefficients', 'T1.9': 'Thermomètres à gaz', 'T1.10': 'Piston pesant', 'T1.11': 'Oscillations', 'T2.1': 'Cloche renversée', 'T2.2': 'Bouchon', 'T2.3': 'Enceinte tournante', 'T2.4': 'Étoile', 'T2.5': 'Étoile polytropique', 'T2.6': 'Bol retourné', 'T2.7': 'Barrage', 'T2.8': 'Barrage courbe', 'T2.9': 'Canalisation', 'T2.10': 'Troposphère', 'T2.11': 'Atmosphères', 'T2.12': 'Brunt-Väisälä', 'T2.13': 'Aérostat', 'T2.14': 'Sphère flottante', 'T2.15': 'Cube flottant', 'T2.16': 'Deux boules', 'T2.17': 'Liquide tournant', 'T2.18': 'Densimètre', 'T3.1': 'Deux compartiments', 'T3.2': 'Freinage', 'T3.3': 'Cycle', 'T3.4': 'Cycle rectangulaire', 'T3.5': 'Ressort', 'T3.6': 'Polytropique', 'T3.7': 'Travail de pression', 'T3.8': 'Cycle de Lenoir', 'T3.9': 'Compression brusque', 'T3.10': 'Compression', 'T3.11': 'Van der Waals', 'T3.12': 'Cycle moteur', 'T3.13': 'Chauffage électrique', 'T3.14': 'Tube en U', 'T3.15': 'Effet Joule', 'T3.16': 'Deux étapes', 'T3.17': 'Remplissage', 'T4.1': 'Détente dans le vide', 'T4.2': 'Piston diathermane', 'T4.3': 'Bilans entropiques', 'T4.4': 'Ruchard', 'T4.5': 'Rinkel', 'T4.6': 'Compression', 'T4.7': 'Réversibilité', 'T4.8': 'Compresseur', 'T4.9': 'γ variable', 'T4.10': 'Entrée d’air', 'T4.11': 'Mélange', 'T4.12': 'Variables S, P', 'T5.1': 'Pompe à chaleur', 'T5.2': 'Cycle Diesel', 'T5.3': 'Pseudo-sources', 'T5.4': 'Cycle à états', 'T5.5': 'Beau de Rochas', 'T5.6': 'Stirling ΔU, ΔS', 'T5.7': 'Cycle d’Ericsson', 'T5.8': 'Climatiseur', 'T5.9': 'Cycle de Joule', 'T5.10': 'Cycle moteur', 'T5.11': 'Deux blocs', 'T5.12': 'Cycle de Stirling', 'T5.13': 'Raveau', 'T5.14': 'Diesel chiffré', 'T5.15': 'Diesel littéral', 'T5.16': 'Clausius', 'T5.17': 'Réfrigérateur', 'T5.18': 'Pompe à air', 'T6.1': 'Vaporisation', 'T6.2': 'Eau-glace', 'T6.3': 'Vapeur saturante', 'T6.4': 'Titre en vapeur', 'T6.5': 'Machine à vapeur', 'T6.6': 'Fréon', 'T6.7': 'Machine de Linde', 'T8.1': 'Soluté et veine', 'T8.2': 'Sédimentation', 'T8.3': 'Neutrons', 'T8.4': 'Sous-sol', 'T8.5': 'Barreau d’uranium', 'T8.6': 'Ailette', 'T8.7': 'Géothermie', 'T8.8': 'Double vitrage', 'T8.9': 'Résistances', 'T8.10': 'Semi-conducteur', 'T8.11': 'Autodiffusion', 'T8.12': 'Radial', 'AO1.1': 'Gain réglable', 'AO1.2': 'Soustracteur', 'AO1.3': 'Appareil de mesure', 'AO1.4': 'Stabilité', 'AO2.1': 'Dérive', 'AO2.2': 'Intégrateur réel', 'AO3.1': 'Dérivateur', 'AO4.1': 'Hystérésis', 'AO5.1': 'Générateur', 'AO5.2': 'Générateur inverseur', 'AO5.3': 'Astable', 'AO6.1': 'Redresseur sans seuil', 'AO6.2': 'Redresseur amplifié', 'AO7.1': 'Pont de Wien', 'AO7.2': 'Résistance négative', 'EM1.1': 'Anneau ouvert', 'EM1.2': 'Demi-sphère', 'EM1.3': 'Cône', 'EM1.4': 'Disque', 'EM1.5': 'Segment', 'EM1.6': 'Demi-sphère sur l’axe', 'EM1.7': 'Deux charges', 'EM2.1': 'Disque en 1/r', 'EM2.2': 'Demi-sphère et potentiel', 'EM2.3': 'Cône et potentiel', 'EM2.4': 'Lignes de champ', 'EM3.1': 'Atome d’hydrogène', 'EM3.2': 'Cylindre chargé', 'EM3.3': 'Couche traversée', 'EM3.4': 'Plan percé', 'EM3.5': 'Cavité sphérique', 'EM3.6': 'Demi-sphère : direction', 'EM3.7': 'Boule inhomogène', 'EM3.8': 'Près d’un cerceau', 'EM3.9': 'Sphère creuse', 'EM3.10': 'Entre deux plans', 'EM4.1': 'Quadripôle', 'EM4.2': 'Dipôle et anneau', 'EM4.3': 'Distributions linéiques', 'EM5.1': 'Champ et ressort', 'EM5.2': 'Champ et frottement', 'EM5.3': 'Cycloïde', 'EM5.4': 'Proton dans un liquide', 'EM5.5': 'Champ uniforme', 'EM5.6': 'Déflexion magnétique', 'EM5.7': 'Cylindre chargé', 'EM6.1': 'Spire carrée', 'EM6.2': 'Plan d’une spire', 'EM6.3': 'Sphère bobinée', 'EM6.4': 'Fil en V', 'EM6.5': 'Fils et demi-spires', 'EM6.6': 'Deux demi-spires', 'EM6.7': 'Deux circuits', 'EM6.8': 'Solénoïde carré', 'EM7.1': 'Demi-couche', 'EM7.2': 'Tore', 'EM7.3': 'Champ et courants'}


def titre_court(e):
    return TITRES_COURTS.get(e['code'], e['title']).split('. ')[0].rstrip('.').replace("'", '\u2019')


def navigation(d, c, i):
    liens = []
    if i > 0:
        v = c['exercises'][i - 1]
        liens.append('    <a href="%s">← %s<span class="titre-exo"> %s</span></a>'
                     % (cible(v, d, c), v['code'], titre_court(v)))
    if i + 1 < len(c['exercises']):
        v = c['exercises'][i + 1]
        liens.append('    <a href="%s">%s<span class="titre-exo"> %s</span> →</a>'
                     % (cible(v, d, c), v['code'], titre_court(v)))
    return '\n'.join(liens)


def bande(chapitre):
    if chapitre not in RECUEILS:
        return ''
    titre, nombre, lien = RECUEILS[chapitre]
    return '''
<section class="kholor">
  <div class="colonne">
    <p class="surtitre">Recueil Kholor</p>
    <h2>Le même chapitre, d’autres exercices.</h2>
    <p>Le recueil <em>%s · %s</em> réunit
       %d exercices inédits, différents de ceux publiés ici, tous corrigés dans le détail.</p>
    <a class="lire" href="%s">Voir le recueil %s</a>
  </div>
</section>
''' % (chapitre, titre, nombre, lien, chapitre)


# ------------------------------------------------------------------ page
def composer(code):
    d, c, i, e = trouver(code)
    source, figures, page = chemins(d['id'], c['code'], code)
    liste = blocs(source.read_text(encoding='utf-8'))
    meta, enonce, corrige, ou = {}, [], [], None
    for b in liste:
        if b[0] == 'meta':
            ou = None
            for ligne in b[2].split('\n'):
                if ':' in ligne:
                    cle, valeur = ligne.split(':', 1)
                    meta[cle.strip()] = valeur.strip()
        elif b[0] == 'enonce':
            ou = enonce
        elif b[0] == 'corrige':
            ou = corrige
        else:
            ou.append(b)
    marge = meta.get('marge') == 'oui'
    titre = typographie(meta.get('titre', e['title'].rstrip('.')))
    dis = d['name']
    lien_dis = '../../../index.htm#%s' % d['id']
    menu = '\n'.join('      <a href="../../../index.htm#%s">%s</a>' % a for a in ANCRES)
    figure = '  --figure:%s;\n' % meta['figure'] if marge else ''
    style = CSS.replace('  --figure:16rem;\n', figure) if 'figure' in meta else CSS
    sortie = '''<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="utf-8">
<!-- free.fr sert aussi le site, sans chiffrement, à l'adresse hdehaan.free.fr :
     ces visites passent à l'adresse https. -->
<script>if (location.hostname === 'hdehaan.free.fr') location.replace('https://hdehaan.pages-perso.free.fr' + location.pathname + location.search + location.hash);</script>
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{code} {titre} — corrigé · KholaWeb</title>
<meta name="author" content="Hubert de Haan — KholaWeb">
<meta name="description" content="{description}">
<meta name="keywords" content="{motscles}">
<meta name="color-scheme" content="light dark">

<!-- Pas de cache : la page affichée doit toujours être celle du serveur. -->
<meta http-equiv="Cache-Control" content="no-cache, no-store, must-revalidate">
<meta http-equiv="Pragma" content="no-cache">
<meta http-equiv="Expires" content="0">
<link rel="canonical" href="https://hdehaan.pages-perso.free.fr/{url}">

<!-- Page composée par scripts/composer-page.py depuis {source} : modifier la
     source ou scripts/gabarit/page.css, puis recomposer. -->

<!-- KaTeX — rendu des formules côté client -->
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/katex@{katex}/dist/katex.min.css">
<script defer src="https://cdn.jsdelivr.net/npm/katex@{katex}/dist/katex.min.js"></script>
<script defer src="https://cdn.jsdelivr.net/npm/katex@{katex}/dist/contrib/auto-render.min.js"
  onload="renderMathInElement(document.body,{{
    delimiters:[
      {{left:'\\\\[',right:'\\\\]',display:true}},
      {{left:'\\\\(',right:'\\\\)',display:false}}
    ],
    throwOnError:false
  }});"></script>

<style>{style}</style>

<link rel="stylesheet" href="../../../css/protection.css">
</head>
<body{classe}>

<header class="bandeau">
  <div class="enveloppe">
    <a class="marque" href="../../../index.htm">Khola<em>Web</em></a>
    <nav class="menu">
{menu}
      <a class="vers-kholor" href="../../../index.htm#kholor">Kholor</a>
    </nav>
  </div>
</header>

<nav class="ariane colonne" aria-label="Fil d’ariane">
  <a href="../../../index.htm">Accueil</a>
  <span class="sep">›</span>
  <a href="{lien_dis}">{dis}</a>
  <span class="sep">›</span>
  <a href="{lien_dis}">{chapitre} — {titre_chapitre}</a>
  <span class="sep">›</span>
  {code}
</nav>

<div class="entete colonne">
  <p class="surtitre">{dis} · {code}</p>
  <h1>{titre}</h1>
  <p class="chapeau">{chapeau}</p>
</div>

<!-- ══════════════ ÉNONCÉ ══════════════ -->
<section class="partie colonne">
  <p class="titre-partie">Énoncé</p>

{enonce}
</section>

<!-- ══════════════ CORRIGÉ ══════════════ -->
<section class="partie colonne">
  <details class="corrige">
  <summary>Corrigé<span class="appel"></span><span class="chevron" aria-hidden="true"></span></summary>

{corrige}

  </details>

  <nav class="suite" aria-label="Navigation entre exercices">
{suite}
  </nav>
</section>
{bande}
<footer class="pied">
  <div class="colonne">
    Hubert de Haan · www.kholaweb.com ·
    <a href="../../../index.htm">Accueil</a> ·
    <a href="../../../index.htm#kholor">Kholor</a>
  </div>
</footer>

<script src="../../../scripts/protection.js"></script>

</body>
</html>
'''.format(code=code, titre=titre, description=html.escape(meta.get('description', ''), quote=True),
           motscles=html.escape(meta.get('motscles', ''), quote=True),
           url=page.relative_to(RACINE).as_posix(), source=source.relative_to(RACINE).as_posix(),
           katex=KATEX, style=style, classe=' class="avec-marge"' if marge else '', menu=menu,
           lien_dis=lien_dis, dis=dis, chapitre=c['code'], titre_chapitre=c['title'].replace("'", '\u2019'),
           chapeau=typographie(meta.get('chapeau', '')),
           enonce=corps(enonce, figures, 'enonce', marge, code),
           corrige=corps(corrige, figures, 'corrige', marge, code),
           suite=navigation(d, c, i), bande=bande(c['code']))
    sortie = typo_math.page(sortie)
    page.parent.mkdir(parents=True, exist_ok=True)
    page.write_text(sortie, encoding='utf-8', newline='\n')
    print('%s → %s' % (code, page.relative_to(RACINE).as_posix()))


if __name__ == '__main__':
    if '--toutes' in sys.argv:
        codes = [e['code'] for d, c, i, e in catalogue() if chemins(d['id'], c['code'], e['code'])[0].exists()]
    else:
        codes = sys.argv[1:]
    for code in codes:
        composer(code)
