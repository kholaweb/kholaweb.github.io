"""Schémas des exercices EM12 (milieux magnétiques)."""
import math, os, sys
ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(ICI, '..', '..', '..', 'scripts'))
import schemas             # noqa: E402,F401  (chemin de kholor_svg)
from couleurs import colorer  # noqa: E402

F = os.path.join(ICI, 'figures')
os.makedirs(F, exist_ok=True)
colorer(globals())
NOIR = '#000'
ACIER, PRUNE, ROSE, ORANGE = kc.ACIER, kc.PRUNE, kc.VIEUX_ROSE, kc.ORANGE
pi = math.pi
cos, sin = math.cos, math.sin


def pt(x, y):
    return (x, -y)


def courbe(d, pts, couleur=NOIR, largeur=.26, tirets=False):
    c = [pt(*q) for q in pts]
    d.brut(kc.poly(c, color=couleur, width=largeur, dots=tirets), *c)


def trait(d, a, b, couleur=NOIR, largeur=.2):
    d.brut(kc.line(pt(*a), pt(*b), color=couleur, width=largeur), pt(*a), pt(*b))


def rappel(d, a, b):
    d.fil(pt(*a), pt(*b), pointille=True)


def axe(d, a, b):
    d.fleche(pt(*a), pt(*b))


def cote(d, a, b, couleur=ORANGE):
    m = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
    vect(d, m, b, couleur)
    vect(d, m, a, couleur)


def suite(a, b, n=200):
    return [a + (b - a) * i / n for i in range(n + 1)]


def mot(d, x, y, texte, couleur=NOIR, ancre='middle'):
    nom(d, (x, y), '`' + texte + '`', ancre=ancre, couleur=couleur)


def pol(r, a, o=(0, 0)):
    return (o[0] + r * cos(a), o[1] + r * sin(a))


def rond(d, o, r, tirets=False, couleur=NOIR, largeur=.2):
    courbe(d, [pol(r, a, o) for a in suite(0, 2 * pi, 200)], couleur, largeur, tirets)


def piece(d, pts):
    """Pièce de matériau magnétique, vue en coupe."""
    q = [pt(*p) for p in pts]
    fond(d, kc.poly(q, color='none', closed=True, fill=kc.FOND_SOLIDE))
    courbe(d, list(pts) + [pts[0]], PRUNE, .45)


def indice(d, x, y, lettre, ind, couleur=NOIR, anchor='middle'):
    """Lettre à indice variable, en italique ; (x, y) en coordonnées y vers le haut."""
    d.brut(kc.text(x, -y, lettre, ind, it=True, sub_it=True, anchor=anchor, color=couleur),
           (x - 2.5, -y - 3), (x + 4, -y + 2))


def circuit_C(d):
    """Circuit magnétique avec entrefer sur la branche de droite."""
    piece(d, [(52, 24), (52, 42), (0, 42), (0, 0), (52, 0), (52, 18), (42, 18), (42, 10),
              (10, 10), (10, 32), (42, 32), (42, 24)])
    for y in (24, 18):
        rappel(d, (52, y), (58, y))
    cote(d, (56, 18), (56, 24))
    nom(d, (58, 21), 'e', 0, 0, 'start', ORANGE)


def ligne_moyenne(d):
    a, b, c, e = 5.0, 5.0, 47.0, 37.0
    courbe(d, [(a, b), (c, b), (c, e), (a, e), (a, b)], NOIR, .22, True)


# ══ EM12.2 : électroaimant ══════════════════════════════════════════════
def electroaimant(nom_fichier, corrige=False):
    d = Dessin()
    circuit_C(d)
    ligne_moyenne(d)
    for k in range(1, 7):                                  # bobinage
        y = 14 + 2.4 * k
        trait(d, (-1.5, y), (11.5, y - 1.6), NOIR, .35)
    trait(d, (-1.5, 14), (-16, 14), NOIR, .25)
    trait(d, (-1.5, 28.4), (-16, 28.4), NOIR, .25)
    vect(d, (-16, 28.4), (-7, 28.4), NOIR)
    nom(d, (-11.5, 28.4), 'I', 0, 2.8)
    nom(d, (-3, 20), 'N` spires`', ancre='end')
    if corrige:
        vect(d, (22, 37), (32, 37), ACIER)
        nom_vecteur(d, (27, 37), 'H', 0, -5.0, 'middle', ACIER)
        nom(d, (27, 5), 'C', 0, -3.0)
    else:
        nom(d, (27, 5), 'L', 0, -3.0)
        nom(d, (26, 34.3), 'μ_r', 0, 0)
    d.save(nom_fichier, F)


electroaimant('EM12_2_enon_img1')
electroaimant('EM12_2_cor_img1', corrige=True)


# ══ EM12.3 : aimant, fer doux, entrefer ═════════════════════════════════
def aimant(nom_fichier):
    d = Dessin()
    circuit_C(d)
    bloc = [(0, 13), (10, 13), (10, 29), (0, 29)]
    q = [pt(*p) for p in bloc]
    fond(d, kc.poly(q, color='none', closed=True, fill=kc.FOND_ASTRE))
    courbe(d, bloc + [bloc[0]], PRUNE, .45)
    for y in (13, 29):
        rappel(d, (0, y), (-6, y))
    cote(d, (-4, 13), (-4, 29))
    nom(d, (-6, 21), 'a', 0, 0, 'end', ORANGE)
    mot(d, 12, 21, 'aimant', ancre='start')
    mot(d, 26, 1.8, 'fer doux')
    ligne_moyenne(d)
    vect(d, (22, 37), (32, 37), NOIR)
    nom(d, (27, 37), 'C', 0, -3.6)
    nom(d, (26, 46), '`section `S')
    d.save(nom_fichier, F)


aimant('EM12_3_enon_img1')

def cycle(nom_fichier, charge):
    d = Dessin()
    X = lambda h: 14.0 * h
    Y = lambda b: 20.0 * b
    axe(d, (X(-3.6), 0), (X(3.8), 0))
    nom(d, (X(3.8), 0), 'H_a', 1.4, -.2, 'start')
    axe(d, (0, Y(-1.3)), (0, Y(1.35)))
    nom(d, (0, Y(1.35)), 'B_a', 2.0, -.5, 'start')
    courbe(d, [(X(h), Y(math.tanh((h + 1) / .7))) for h in suite(-3.4, 3.4, 400)], ACIER, .45)
    courbe(d, [(X(h), Y(math.tanh((h - 1) / .7))) for h in suite(-3.4, 3.4, 400)], ACIER, .45)
    if charge:
        k = 1.2
        bas, haut = -2.0, 0.0
        for _ in range(60):
            m = (bas + haut) / 2
            if math.tanh((m + 1) / .7) + k * m > 0:
                haut = m
            else:
                bas = m
        h0 = m
        trait(d, (X(-.95), Y(k * .95)), (X(.95), Y(-k * .95)), PRUNE, .35)
        nom(d, (X(-.95), Y(k * .95)), 'B_a = −μ_0 (a/e) H_a', -1.4, 1.6, 'end', PRUNE)
        for s, texte, dx, dy in ((1, 'P', -2.6, -1.2), (-1, "P'", 2.6, 1.0)):
            p = (X(s * h0), Y(-s * k * h0))
            disque(d, p, .6)
            nom(d, p, texte, dx, dy)
    disque(d, (X(-1), 0), .5)
    nom(d, (X(-1), 0), '−H_c', -1.6, 2.4, 'end')
    disque(d, (0, Y(math.tanh(1 / .7))), .5)
    nom(d, (0, Y(math.tanh(1 / .7))), 'B_r', 1.6, -3.4, 'start')
    d.save(nom_fichier, F)


cycle('EM12_3_enon_graphe1', False)
cycle('EM12_3_cor_graphe1', True)


# ══ EM12.4 : montage et oscillogramme ═══════════════════════════════════
d = Dessin()
d.tension(pt(0, 0), pt(0, 34), 'e', 'g')
d.fil(pt(0, 34), pt(20, 34), pt(27.9, 24.1))
d.fil(pt(27.9, 9.9), pt(20, 0))
d.res(pt(0, 0), pt(20, 0), 'R_0', 'b')
d.masse(pt(0, 0))
rond(d, (35, 17), 10)
rond(d, (47, 17), 10)
disque(d, (27, 27.4), .9)
disque(d, (55, 27.4), .9)
d.fil(pt(54.1, 24.1), pt(62, 34), pt(66, 34))
d.res(pt(66, 34), pt(80, 34), 'R', 'h')
d.fil(pt(80, 34), pt(84, 34))
d.cond(pt(84, 34), pt(84, 0), 'C', 'd')
d.fil(pt(84, 0), pt(62, 0), pt(54.1, 9.9))
d.masse(pt(84, 0))
d.noeud(pt(0, 0))
d.noeud(pt(20, 0))
d.noeud(pt(84, 34))
d.noeud(pt(84, 0))
d.courant(pt(6, 34), pt(18, 34), 'i_1', 'b')
d.courant(pt(64, 0), pt(78, 0), 'i_2', 'b')
vect(d, (19, 8), (19, 27), NOIR)
nom(d, (19, 17), 'u_1', -1.6, 0, 'end')
vect(d, (63, 8), (63, 27), NOIR)
nom(d, (63, 17), 'u_2', 1.6, 0, 'start')
vect(d, (20, 0), (27, -7), NOIR)
nom(d, (27, -7), 'x', 2.0, -1.0, 'start')
vect(d, (84, 34), (91, 41), NOIR)
nom(d, (91, 41), 'y', 2.0, 0, 'start')
d.save('EM12_4_enon_img1', F)

U = 9.0                                    # côté d'un carreau


def haut_bas(x, s):
    """Branches du cycle (en carreaux) : s = +1 branche supérieure, −1 inférieure."""
    m = 3 * math.tanh(x / 1.25)
    ec = 1.3 * (math.exp(-(x / 1.3)**2) - math.exp(-(4 / 1.3)**2))
    return m + s * ec


def oscillogramme(nom_fichier, corrige=False):
    d = Dessin()
    if corrige:
        xs = suite(-4, 4, 300)
        bord = [pt(U * x, U * haut_bas(x, 1)) for x in xs] + [pt(U * x, U * haut_bas(x, -1)) for x in reversed(xs)]
        fond(d, kc.poly(bord, color='none', closed=True, fill=kc.FOND_SOLIDE))
    for i in range(-5, 6):
        courbe(d, [(U * i, -3 * U), (U * i, 3 * U)], '#999999', .14, True)
    for j in range(-3, 4):
        courbe(d, [(-5 * U, U * j), (5 * U, U * j)], '#999999', .14, True)
    axe(d, (-5 * U - 3, 0), (5 * U + 5, 0))
    nom(d, (5 * U + 5, 0), 'v_x', 1.4, -.2, 'start')
    axe(d, (0, -3 * U - 3), (0, 3 * U + 6))
    indice(d, 2.0, 3 * U + 5.5, 'v', 'y', anchor='start')
    for s in (1, -1):
        courbe(d, [(U * x, U * haut_bas(x, s)) for x in suite(-4, 4, 300)], ACIER, .45)
    if corrige:
        disque(d, (0, U * 1.3), .5)
        nom(d, (0, U * 1.3), 'B_r', -2.0, 1.4, 'end')
        disque(d, (-U * .5, 0), .5)
        nom(d, (-U * .5, 0), '−H_c', -1.6, 2.6, 'end')
        nom(d, (U * 2.5, U * .5), '`aire : 6 carreaux`', 0, 0, couleur=PRUNE)
        trait(d, (U * 1.2, U * .8), (U * .4, U * .3), PRUNE, .2)
    d.save(nom_fichier, F)


oscillogramme('EM12_4_enon_graphe1')
oscillogramme('EM12_4_cor_graphe1', corrige=True)


# ══ EM12.6 : pince ampèremétrique ═══════════════════════════════════════
def coupe(nom_fichier, champ=False):
    d = Dessin()
    a, b = 16.0, 13.0
    for s in (-1, 1):
        carre = [(s * b, -a / 2), (s * (b + a), -a / 2), (s * (b + a), a / 2), (s * b, a / 2)]
        q = [pt(*p) for p in carre]
        fond(d, kc.poly(q, color='none', closed=True, fill=kc.FOND_SOLIDE))
        courbe(d, carre + [carre[0]], NOIR, .35)
        vect(d, (s * (b + 4), -a / 2), (s * (b + 12), -a / 2), NOIR)     # i, côté bas
        vect(d, (s * (b + 12), a / 2), (s * (b + 4), a / 2), NOIR)       # i, côté haut
        nom(d, (s * (b + a / 2), -a / 2), 'i(t)', 0, -3.6)
    trait(d, (0, -22), (0, 27), NOIR, .45)
    vect(d, (0, 6), (0, 20), NOIR)
    nom(d, (0, 19), 'I(t)', 2.0, 0, 'start')
    if champ:
        for s, sortant_ in ((-1, True), (1, False)):
            c = (s * (b + a / 2), 0)
            rond(d, c, 2.4, couleur=ACIER, largeur=.3)
            if sortant_:
                d.brut(kc.point(pt(*c), 1.4, ACIER), pt(*c))
            else:
                for u in (1, -1):
                    trait(d, (c[0] - 1.6, c[1] - 1.6 * u), (c[0] + 1.6, c[1] + 1.6 * u), ACIER, .3)
            d.brut(kc.vlabel(c[0] + 3.4, 1.0, 'H', 'I', sub_it=True, anchor='start', color=ACIER),
                   (c[0] + 3.4, -4), (c[0] + 8, 2))
    else:
        nom(d, (-(b + a / 2), 0), 'μ')
        nom(d, (b + a / 2, 0), 'μ')
    for x in (-(b + a), -b):
        rappel(d, (x, a / 2), (x, a / 2 + 7))
    cote(d, (-(b + a), a / 2 + 5), (-b, a / 2 + 5))
    nom(d, (-(b + a / 2), a / 2 + 5), 'a', 0, 2.8, couleur=ORANGE)
    cote(d, (0, -a / 2 - 8), (b, -a / 2 - 8))
    rappel(d, (b, -a / 2), (b, -a / 2 - 10))
    nom(d, (b / 2, -a / 2 - 8), 'b', 0, -3.2, couleur=ORANGE)
    d.save(nom_fichier, F)


coupe('EM12_6_enon_img1')
coupe('EM12_6_cor_img1', champ=True)

d = Dessin()                                              # vue de dessus
r1, r2 = 13.0, 29.0
ext = [pol(r2, t) for t in suite(0, 2 * pi, 200)]
inte = [pol(r1, t) for t in suite(2 * pi, 0, 200)]
fond(d, kc.poly([pt(*q) for q in ext + inte], color='none', closed=True, fill=kc.FOND_SOLIDE))
courbe(d, ext, PRUNE, .45)
courbe(d, inte, PRUNE, .45)
for k in range(24):
    t = 2 * pi * k / 24 + .08
    trait(d, pol(r1 - 1.2, t), pol(r2 + 1.2, t + .07), NOIR, .25)
rond(d, (0, 0), 21, tirets=True, largeur=.35)
t = 1.25
vect(d, pol(21, t), pol(21, t + .3), NOIR)
nom(d, pol(23.6, -.27), 'C', 0, 0)
for k in range(24):                                       # i descend : vu de dessus, il s'éloigne
    q = pol(r1 - 1.2, 2 * pi * k / 24 + .08)
    rond(d, q, 1.0, largeur=.18)
    for u in (1, -1):
        trait(d, (q[0] - .7, q[1] - .7 * u), (q[0] + .7, q[1] + .7 * u), NOIR, .18)
rond(d, (0, 0), 2.0, largeur=.3)
disque(d, (0, 0), .9)
nom(d, (0, 0), 'I(t)', 6.2, -2.6)
vect(d, (0, 0), pol(21, 3.6), ORANGE)
nom(d, pol(8.5, 3.6), 'r', 0, 2.6, couleur=ORANGE)
d.save('EM12_6_cor_img2', F)

d = Dessin()                                              # circuit équivalent
d.fil(pt(0, 0), pt(0, 16), pt(62, 16), pt(62, 0), pt(54, 0))
d.res(pt(0, 0), pt(22, 0), 'R', 'h')
d.tension(pt(22, 0), pt(38, 0), None, 'b', fleche=True)
d.tension(pt(38, 0), pt(54, 0), None, 'b', fleche=True)
indice(d, 30, -9.6, 'e', 'i')
indice(d, 46, -9.6, 'e', 'I')
d.courant(pt(20, 0), pt(24, 0), 'i', 'h')
vect(d, (18, -6), (4, -6), NOIR)
nom(d, (11, -6), 'u', 0, -3.2)
d.save('EM12_6_cor_img3', F)

print('figures EM12 écrites')
