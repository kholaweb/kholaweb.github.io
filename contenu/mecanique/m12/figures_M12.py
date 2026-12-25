"""Schémas des exercices M12.1 et M12.2 (solide avec frottement)."""
import math, os, sys
ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(ICI, '..', '..', '..', 'scripts'))
from schemas import planche   # noqa: E402
from couleurs import colorer  # noqa: E402

F = os.path.join(ICI, 'figures')
os.makedirs(F, exist_ok=True)
colorer(globals())


def pt(x, y):
    return (x, -y)


def sol(d, x0, x1, y):
    guide(d, (x0, y), (x1, y))
    x = x0 + 1.5
    while x <= x1:
        d.fil(pt(x, y), pt(x - 1.5, y - 1.8))
        x += 3.2


def rappel(d, a, b):
    d.fil(pt(*a), pt(*b), pointille=True)


def cote(d, a, b, nom_, dx=0.0, dy=0.0, ancre='middle'):
    """Cote à double pointe, en noir."""
    m = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
    d.fleche(pt(*m), pt(*a))
    d.fleche(pt(*m), pt(*b))
    nom(d, m, nom_, dx, dy, ancre)


def rentrant(d, c, lettre, dx, dy):
    """Axe perpendiculaire à la figure, dirigé vers l'arrière : cercle barré."""
    x, y = c
    d.brut(kc.circle(pt(x, y), 1.6, fill='#fff'), pt(x - 1.6, y - 1.6), pt(x + 1.6, y + 1.6))
    u = 1.13
    d.fil(pt(x - u, y - u), pt(x + u, y + u))
    d.fil(pt(x - u, y + u), pt(x + u, y - u))
    nom(d, c, lettre, dx, dy)


# ══ M12.1 ═══════════════════════════════════════════════════════════════
A_, C_ = 34, 15           # longueur a et hauteur c du solide


def bloc(d):
    sol(d, -9, A_ + 12, 0)
    rect(d, 0, 0, A_, C_)


# (a) énoncé
d = Dessin()
bloc(d)
d.point(pt(A_, C_), 'A', 'hg')
vect(d, (A_, C_), (A_ + 13, C_))
nom_vecteur(d, (A_ + 9, C_), 'F', dy=2.4)
rappel(d, (0, 0), (0, -9)); rappel(d, (A_, 0), (A_, -9))
cote(d, (0, -7), (A_, -7), 'a', dy=-3.0)
rappel(d, (0, C_), (-7, C_))
cote(d, (-5.5, 0), (-5.5, C_), 'c', dx=-2.4)
o = (A_ + 22, 3)
d.fleche(pt(*o), pt(o[0] + 10, o[1])); d.fleche(pt(*o), pt(o[0], o[1] + 10))
rentrant(d, (o[0] - 2.6, o[1] - 2.6), 'y', -3.4, -.4)
nom(d, (o[0] + 10, o[1]), 'x', 0, -3.0); nom(d, (o[0], o[1] + 10), 'z', 2.4, -.6)
nom(d, (A_ / 2, -13), '`(a)`', 0, -2.0)
d.save('M12_1_enon_img1', F)


def forces(d, xi, avec_F=True):
    """Poids en G, réaction (N, T) au point I d'abscisse xi comptée depuis G."""
    bloc(d)
    g = (A_ / 2, C_ / 2)
    i = (g[0] + xi, 0)
    disque(d, g, .5); nom(d, g, 'G', -2.3, 1.0)
    vect(d, g, (g[0], g[1] - 14)); nom_vecteur(d, (g[0], g[1] - 12), 'P', dx=-2.4, ancre='end')
    vect(d, i, (i[0], 14)); nom_vecteur(d, (i[0], 11), 'N', dx=-1.6, ancre='end')
    vect(d, i, (i[0] - 10, 0)); nom_vecteur(d, (i[0] - (5.0 if avec_F else 8.5), 0), 'T', dy=3.0)
    disque(d, i, .5); nom(d, i, 'I', 2.0, -3.2)
    rappel(d, (g[0], g[1] - 14), (g[0], -15)); rappel(d, i, (i[0], -15))
    cote(d, (g[0], -13.5), (i[0], -13.5), 'x_I', dy=-3.0)
    if avec_F:
        disque(d, (A_, C_), .5); nom(d, (A_, C_), 'A', -1.6, 2.4)
        vect(d, (A_, C_), (A_ + 10, C_)); nom_vecteur(d, (A_ + 7.5, C_), 'F', dy=2.4)


# (b) solide soumis à F : repos ou vitesse constante
d = Dessin()
forces(d, C_ * 20 / 28)         # x_I = c(F+T)/2N
nom(d, (A_ / 2, -20), '`(b)`', 0, -1.0)
d.save('M12_1_cor_img1', F)

# (c) après la suppression de F
d = Dessin()
forces(d, C_ * 10 / 28, avec_F=False)
vect(d, (1, C_ + 6), (13, C_ + 6), kc.PRUNE)
nom_vecteur(d, (13, C_ + 6), 'v', dx=2.4, dy=-.6, ancre='start', couleur=kc.PRUNE)
nom(d, (A_ / 2, -20), '`(c)`', 0, -1.0)
d.save('M12_1_cor_img2', F)


# ══ M12.2 ═══════════════════════════════════════════════════════════════
R = 4.0
P0 = (52, 4.5 - R)        # centre de la poulie
XB = P0[0] + R            # brin vertical
SOL = -32


def table(d):
    sol(d, 38, 74, SOL)
    guide(d, (-9, 0), (50, 0))
    guide(d, (48, 0), (48, SOL))
    d.fil(pt(50, 0), pt(*P0))
    cercle(d, P0, R, plein=True)
    disque(d, P0, .5)


def masse_a(d, x0):
    rect(d, x0, 0, x0 + 11, 9)
    c = (x0 + 5.5, 4.5)
    disque(d, c, .5); nom(d, c, 'A', -2.3, .6)
    return c


def masse_b(d, y0):
    rect(d, XB - 4, y0, XB + 4, y0 + 6)
    c = (XB, y0 + 3)
    disque(d, c, .5); nom(d, c, 'B', -2.3, -.4)
    return c


def hauteur(d, y0):
    rappel(d, (XB + 4, y0), (XB + 13, y0))
    cote(d, (XB + 11.5, SOL), (XB + 11.5, y0), 'h', dx=2.4)


def tension_(d, p, indice, dx, dy, ancre='middle'):
    """Nom d'une tension : indice en italique (nom d'un point)."""
    x, y = p[0] + dx, -(p[1] + dy) + 1.1
    d.brut(kc.vlabel(x - (1.8 if ancre == 'middle' else 0), y, 'F', indice, color=kc.VIEUX_ROSE,
                     sub_it=True), (x - 2.4, y - 4.4), (x + 4.0, y + 1.6))


def forces_a(d, a):
    vect(d, a, (a[0], a[1] - 14)); nom_vecteur(d, (a[0], a[1] - 12), 'P', dx=-1.8, ancre='end')
    vect(d, (a[0] + 3, 0), (a[0] + 3, 14)); nom_vecteur(d, (a[0] + 3, 13), 'N', dx=1.8, ancre='start')
    vect(d, (a[0] + 3, 0), (a[0] - 3, 0)); nom_vecteur(d, (a[0] - 8, 0), 'T', dy=3.0)


def reperes(d):
    o = (64, 17)
    d.fleche(pt(*o), pt(o[0] + 10, o[1])); d.fleche(pt(*o), pt(o[0], o[1] - 10))
    rentrant(d, (o[0] - 2.6, o[1] + 2.6), 'z', -3.4, -.4)
    nom(d, (o[0] + 10, o[1]), 'x', 1.0, 2.0); nom(d, (o[0], o[1] - 10), 'y', 2.4, .2)


# (a) énoncé
d = Dessin()
table(d)
a = masse_a(d, 6)
d.fil(pt(17, 4.5), pt(P0[0], 4.5))
d.fil(pt(XB, P0[1]), pt(XB, -13))
masse_b(d, -19)
hauteur(d, -19)
nom(d, (28, SOL), '`(a)`', 0, 2.0)
d.save('M12_2_enon_img1', F)

# (b) première phase : fil tendu
d = Dessin()
table(d)
x0 = 6
a = masse_a(d, x0)
d.fil(pt(17, 4.5), pt(P0[0], 4.5))
d.fil(pt(XB, P0[1]), pt(XB, -13))
b = masse_b(d, -19)
hauteur(d, -19)
forces_a(d, a)
vect(d, (17, 4.5), (27, 4.5)); tension_(d, (23, 4.5), 'A', 0, 2.6)
vect(d, (XB, -13), (XB, -3)); tension_(d, (XB, -7), 'B', 1.8, 0, 'start')
vect(d, b, (XB, b[1] - 14)); nom_vecteur(d, (XB, b[1] - 11), 'P', dx=1.8, ancre='start')
reperes(d)
nom(d, (28, SOL), '`(b)`', 0, 2.0)
d.save('M12_2_cor_img1', F)

# (c) seconde phase : B est au sol, le fil est détendu
d = Dessin()
table(d)
a = masse_a(d, 22)
d.brut('<path class="s" d="M 33 -4.5 Q 42.5 1.0 %g -4.5"/>' % P0[0], pt(33, 1.5), pt(P0[0], 4.5))
d.brut('<path class="s" d="M %g %g C %g 8 %g 16 %g %g"/>'
       % (XB, -P0[1], XB + 3.5, XB - 3.5, XB, -(SOL + 6)), pt(XB - 2, SOL + 6), pt(XB + 2, P0[1]))
masse_b(d, SOL)
forces_a(d, a)
vect(d, (a[0] - 5, 20), (a[0] + 7, 20), kc.PRUNE)
nom_vecteur(d, (a[0] + 7, 20), 'v', dx=2.4, dy=-.6, ancre='start', couleur=kc.PRUNE)
reperes(d)
nom(d, (28, SOL), '`(c)`', 0, 2.0)
d.save('M12_2_cor_img2', F)

planche(F, os.path.join(os.environ.get('TEMP', ICI), 'planche_M12.png'))
print('figures écrites')
