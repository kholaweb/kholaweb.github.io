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

RACINE = Path(__file__).resolve().parent.parent
CSS = (RACINE / 'scripts' / 'gabarit' / 'page.css').read_text(encoding='utf-8')
CATALOGUE = json.loads((RACINE / 'data' / 'exercises.json').read_text(encoding='utf-8'))
KATEX = '0.19.0'
sys.stdout.reconfigure(encoding='utf-8', errors='backslashreplace')

# Recueils Kholor, par chapitre (bande de bas de page)
RECUEILS = {
    'E1': ('Lois de Kirchhoff. Réseaux en régime continu', 23, 'https://payhip.com/b/pHb4u'),
    'E2': ('Théorèmes généraux. Réseaux linéaires en régime continu', 25, 'https://payhip.com/b/Z7oAg'),
    'E3': ('Réseaux linéaires du premier et du second ordre en régime transitoire', 40,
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
    for k in range(0, len(morceaux), 2):
        m = morceaux[k].replace("'", '\u2019')
        m = re.sub(r' ([;:!?»])', '\u00a0\\1', m)
        m = m.replace('« ', '«\u00a0')
        m = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', m)
        m = re.sub(r'\*(.+?)\*', r'<em>\1</em>', m)
        morceaux[k] = m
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
                        ('#222222', 'currentColor'), ('#A10808', 'var(--bordeaux)'), ('#fff', 'var(--papier)')):
        s = s.replace(fixe, theme)
    s = s.replace('<svg ', '<svg role="img" aria-label="%s" ' % html.escape(description.replace("'", '\u2019'), quote=True), 1)
    classes = 'schema schema-enonce' if role == 'enonce' else 'schema'
    style = '' if (role == 'enonce' and marge) else ' style="--l:%.1frem"' % (largeur_mm * REM_PAR_MM)
    return '  <figure class="%s"%s>\n%s\n  </figure>' % (classes, style, s)


# ------------------------------------------------------------------ blocs
def formule_bloc(latex):
    formes = [f.strip() for f in re.split(r'^~~~\s*$', latex, flags=re.M)]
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
            out.append('  <p>%s</p>' % typographie(c))
        elif genre == 'rem':
            avertir(code, c.replace('Remarque', ''))
            out.append('  <p class="remarque"><strong>Remarque\u00a0:</strong> <em>%s</em></p>' % typographie(c))
        elif genre == 'note':
            out.append('  <!-- %s -->' % c.replace('--', '-'))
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
TITRES_COURTS = {'E2.4': 'Superposition des états', 'E2.16': 'Pont de Wheatstone',
                 'E3.2': 'Facteur de qualité', 'E3.4': 'Circuit de Wien',
                 'E3.10': 'Réponse à un échelon', 'E4.6': 'Courants d’un circuit RLC', 'E4.8': 'Courant dans une maille', 'E3.12': 'Décharge dans un RLC'}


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
<link rel="canonical" href="https://www.kholaweb.com/{url}">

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
    <a href="../../../index.htm#kholor">Kholor</a> ·
    <a href="mailto:kholaweb@free.fr">Contact</a>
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
