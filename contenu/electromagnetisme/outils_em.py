"""Outils communs aux figures d'électromagnétisme."""
import math, os, sys
ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(ICI, '..', '..', 'scripts'))
from schemas import Dessin, planche, line, head, arrow, point, poly, COURBES, rich, morceaux   # noqa: E402,F401
import schemas                                                                     # noqa: E402
from couleurs import k as kc                                                       # noqa: E402

PRUNE, ROSE, ACIER, ORANGE, PALE = kc.PRUNE, kc.VIEUX_ROSE, kc.ACIER, kc.ORANGE, kc.FOND_SOLIDE


def couleur_de(lettre):
    """Couleur d'un vecteur d'après sa lettre : champ, vitesse, autre."""
    base = lettre.strip('`')[:1]
    return ACIER if base in 'EB' else PRUNE if base == 'v' else ROSE

cos, sin, pi, sqrt = math.cos, math.sin, math.pi, math.sqrt


def courbe(d, pts, couleur=None, epais=None, pointille=False):
    """Ligne brisée passant par pts, sans marques."""
    for a, b in zip(pts, pts[1:]):
        d.brut(line(a, b, dashed=pointille, color=couleur, width=epais), a, b)


def ellipse(d, c, rx, ry, a0=0.0, a1=360.0, couleur=None, epais=None, pointille=False):
    """Arc d'ellipse, angles en degrés comptés dans le sens trigonométrique à l'écran."""
    n = max(8, int(abs(a1 - a0) / 3))
    pts = [(c[0] + rx * cos(math.radians(a0 + (a1 - a0) * k / n)),
            c[1] - ry * sin(math.radians(a0 + (a1 - a0) * k / n))) for k in range(n + 1)]
    if pointille:                                    # un tiret sur deux
        for k in range(0, n, 3):
            courbe(d, pts[k:k + 3], couleur, epais)
    else:
        courbe(d, pts, couleur, epais)


def vec(d, a, b, nom=None, dx=0.0, dy=0.0, couleur=None, ancre='middle'):
    """Vecteur de a vers b, avec son nom posé près de l'extrémité."""
    couleur = couleur or (ACIER if nom is None or nom == 'd`E`' else couleur_de(nom))
    d.brut(arrow(a, b, color=couleur, width=.35), a, b)
    if nom == 'd`E`':
        nom_vecteur(d, b[0] + dx, b[1] + dy, 'E', '`d`')
    elif nom:
        d.texte(b[0] + dx, b[1] + dy, nom, ancre, couleur)


def nom_vecteur(d, x, y, lettre, avant='', couleur=None):
    """Nom d'un vecteur centré en x : préfixe droit, puis la lettre fléchée."""
    couleur = couleur or couleur_de(lettre)
    wa = rich(0, 0, morceaux(avant), 'start')[1] if avant else 0
    wl = rich(0, 0, morceaux(lettre), 'start')[1]
    x0 = x - (wa + wl) / 2
    if avant:
        d.texte(x0, y, avant, 'start', couleur)
    d.texte(x0 + wa, y, lettre, 'start', couleur)
    a, b = (x0 + wa + .1, y - 3.0), (x0 + wa + wl + .4, y - 3.0)
    d.brut(line(a, b, color=couleur, width=.18), a, b)
    d.brut(line((b[0] - .8, b[1] - .45), b, color=couleur, width=.18), b)
    d.brut(line((b[0] - .8, b[1] + .45), b, color=couleur, width=.18), b)


def axe(d, a, b, nom=None, dx=0.0, dy=0.0):
    d.brut(arrow(a, b), a, b)
    if nom:
        d.texte(b[0] + dx, b[1] + dy, nom)


def marque(d, p, nom=None, dx=0.0, dy=0.0, ancre='middle'):
    d.brut(point(p), p)
    if nom:
        d.texte(p[0] + dx, p[1] + dy, nom, ancre)


def angle(d, c, r, a0, a1, nom, rn=None):
    """Angle étudié : de la direction fixe a0 vers a1, où se place la pointe (degrés)."""
    extremites = [(c[0] + r * cos(math.radians(a0 + (a1 - a0) * i / 12)),
                   c[1] - r * sin(math.radians(a0 + (a1 - a0) * i / 12))) for i in range(13)]
    d.brut(kc.arc(c, r, a0, a1, color=ORANGE, width=.25, fleche=r * math.radians(abs(a1 - a0)) > 2.6),
           *extremites)
    m = math.radians((a0 + a1) / 2)
    rn = rn or r + 2.6
    d.texte(c[0] + rn * cos(m), c[1] - rn * sin(m) + 1.1, nom, 'middle', ORANGE)


def fond(d, pts, couleur=PALE):
    """Fond d'un corps (polygone sans contour), placé sous les traits déjà tracés."""
    d.corps.insert(len(getattr(d, 'fonds', [])), poly(pts, color='none', closed=True, fill=couleur))
    d.fonds = getattr(d, 'fonds', []) + [1]
    for p in pts:
        d.brut('', p)


def arc_de(c, rx, ry, a0=0.0, a1=360.0, n=90):
    """Points d'un arc d'ellipse, pour délimiter un fond."""
    return [(c[0] + rx * cos(math.radians(a0 + (a1 - a0) * i / n)),
             c[1] - ry * sin(math.radians(a0 + (a1 - a0) * i / n))) for i in range(n + 1)]


def charge(d, p, nom=None, dx=0.0, dy=0.0, ancre='middle'):
    """Charge ponctuelle ou particule : point matériel."""
    d.brut(kc.point_materiel(p, 1.8), (p[0] - .9, p[1] - .9), (p[0] + .9, p[1] + .9))
    if nom:
        d.texte(p[0] + dx, p[1] + dy, nom, ancre)
