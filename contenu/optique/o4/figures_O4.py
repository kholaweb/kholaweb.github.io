"""Schémas des exercices O4.1 à O4.7."""
import io, os

ICI = os.path.dirname(os.path.abspath(__file__))
# Les outils de tracé sont ceux des schémas du chapitre M9.
_source = io.open(os.path.join(ICI, '..', '..', 'mecanique', 'm9', 'figures_M9.py'), encoding='utf-8').read()
exec(_source.split('# M9.1 : ascenseur')[0])
F = os.path.join(ICI, 'figures')


def lentille(d, x, h, conv=True, nom_=None, centre=None):
    if conv:
        composant_fleche(d, (x, 0), (x, h)); composant_fleche(d, (x, 0), (x, -h))
    else:
        composant(d, (x, -h), (x, h))
        for s in (1, -1):
            composant(d, (x, s * h), (x - 1.6, s * (h + 1.8))); composant(d, (x, s * h), (x + 1.6, s * (h + 1.8)))
    if nom_:
        nom(d, (x, h), nom_, 0, 2.8 if conv else 3.6)
    if centre:
        nom(d, (x, 0), centre, -2.8, -2.8)


def axe(d, x0, x1):
    ligne(d, (x0, 0), (x1, 0))
    fx(d, (x1 - 6, 0), (x1, 0))



def chemin(p, pente, lentilles, x_fin):
    """Points successifs d'un rayon traversant des lentilles minces [(x, f'), …]."""
    pts = [p]
    x, y = p
    for xl, f in lentilles:
        y += pente * (xl - x); x = xl
        pts.append((x, y))
        pente -= y / f
    pts.append((x_fin, y + pente * (x_fin - x)))
    return pts


def trajet(d, p, pente, lentilles, x_fin, fleches=(0,)):
    pts = chemin(p, pente, lentilles, x_fin)
    for k, (a, b) in enumerate(zip(pts, pts[1:])):
        if k in fleches:
            rayon(d, a, b)
        else:
            rayon_trait(d, a, b)
    return pts


def objet(d, x, h, n0, n1, dn0=(0, -3.0), dn1=(0, 2.6), pointille=False):
    if pointille:
        virtuel(d, (x, 0), (x, h))
        vect(d, (x, h * .8), (x, h))
    else:
        vect(d, (x, 0), (x, h))
    nom(d, (x, 0), n0, *dn0); nom(d, (x, h), n1, *dn1)


def foyer(d, x, s, dy=-3.0, dx=0.0):
    ligne(d, (x, -.9), (x, .9))
    nom(d, (x, 0), s, dx, dy)


def oeil(d, x):
    """Œil placé à droite de la lentille, qu'il regarde : ouverture et cornée vers la gauche."""
    ligne(d, (x + 5, 0), (x, 3.2)); ligne(d, (x + 5, 0), (x, -3.2))
    arc_pts(d, (x + 6.2, 0), 5.0, PI - .55, PI + .55)


# ------------------------------------------------------------- O4.1 : loupe
d = Dessin()
f, p, h = 22.0, 15.0, 4.6
pp = p * f / (f - p)
hp = h * f / (f - p)
axe(d, -pp - 6, f + 14)
lentille(d, 0, 19, centre='O')
rayon(d, (-p, h), (0, h), .5)
s = -h / f
rayon(d, (0, h), (f, 0), .3)
rayon_trait(d, (f, 0), (f + 9, s * 9))
rayon(d, (-p, h), (0, 0), .5)
rayon_trait(d, (0, 0), (f, -h * f / p))
rayon_trait(d, (-pp, hp), (0, h), True); rayon_trait(d, (-pp, hp), (-p, h), True)
objet(d, -p, h, 'A', 'B', dn1=(-2.4, -2.2))
objet(d, -pp, hp, "A'", "B'", pointille=True)
foyer(d, -f, 'F'); foyer(d, f, "F'", dy=3.0, dx=-1.4)
arc(d, (f, 0), 9, PI, PI - math.atan(h / f))
nom(d, (f - 10.0, 4.4), "α'", couleur=kc.ORANGE)
oeil(d, f + .8)
d.save('O4_1_cor_img1', F)

# ------------------------------------------------------------- O4.2 : D(p) et grandissement
d = Dessin()
g = d.graphe(0, 0, 11.0, 4.6)
d.axes(g, 6.4, 0, 9.6, 'p/f′', 'D/f′')
d.courbe(g, lambda x: x * x / (x - 1), 1.13, 6)
d.asymptote(g, (1, 0), (1, 9.4))
d.asymptote(g, (0, 1), (6, 7))
d.rappel(g, (0, 4), (2, 4)); d.rappel(g, (2, 0), (2, 4))
d.repere(g, x=1, nom='1'); d.repere(g, x=2, nom='2'); d.repere(g, y=4, nom='4')
d.save('O4_2_cor_img1', F)

d = Dessin()
g = d.graphe(0, 0, 11.0, 7.0)
d.axes(g, 6.4, -5.6, 1.0, 'p/f′', 'γ')
d.courbe(g, lambda x: -1 / (x - 1), 1.19, 6)
d.asymptote(g, (1, 0), (1, -5.5))
d.rappel(g, (0, -1), (2, -1)); d.rappel(g, (2, 0), (2, -1))
d.repere(g, x=1, nom='1', cote='h'); d.repere(g, x=2, nom='2', cote='h'); d.repere(g, y=-1, nom='−1')
d.save('O4_2_cor_img2', F)

# ------------------------------------------------------------- O4.3 : microscope
d = Dessin()
axe(d, -22, 82)
lentille(d, 0, 17, nom_='L_1', centre='O_1'); lentille(d, 56, 17, nom_='L_2', centre='O_2')
objet(d, -15, 4.5, 'A_o', 'B_o')
foyer(d, 12, "F'_1"); foyer(d, 34, 'F_2')
cote(d, (12, 9), (34, 9), 'Δ', 'h')
d.save('O4_3_enon_img1', F)

d = Dessin()
f1, f2, D = 12.0, 20.0, 34.0
po = -f1 * (f1 + D) / D
ho = 3.6
xi, hi = f1 + D, -ho * D / f1
x2 = f1 + D + f2
axe(d, po - 6, x2 + 26)
lentille(d, 0, 16, nom_='L_1', centre='O_1'); lentille(d, x2, 19, nom_='L_2', centre='O_2')
L = [(0, f1), (x2, f2)]
trajet(d, (po, ho), 0.0, L, x2 + 18, (0, 2))
trajet(d, (po, ho), -ho / -po, L, x2 + 18, (0, 2))
objet(d, po, ho, 'A_o', 'B_o', dn0=(-1.4, -3.0))
objet(d, xi, hi, 'A_1', 'B_1', dn0=(-.6, 3.0), dn1=(0, -3.0))
foyer(d, -f1, 'F_1'); foyer(d, f1, "F'_1", dy=3.0, dx=1.0); foyer(d, x2 + f2, "F'_2")
nom(d, (xi, 0), '= F_2', 4.6, 3.0)
d.save('O4_3_cor_img1', F)

# ------------------------------------------------------------- O4.4 : téléobjectif
d = Dessin()
k = .62
f3, f4, x4, film = 100 * k, -37.5 * k, 75 * k, 150 * k
axe(d, -12, film + 10)
lentille(d, 0, 18, nom_='L_3', centre='O_3')
lentille(d, x4, 12, conv=False, nom_='L_1 + L_2')
composant(d, (film, -13), (film, 13)); nom(d, (film, 13), '`pellicule`', 0, 2.8)
for y0 in (14.0, -14.0):
    pts = trajet(d, (-12, y0), 0.0, [(0, f3), (x4, f4)], film, (0, 1, 2))
    rayon_trait(d, pts[2], (f3, 0), True)
foyer(d, f3, "F'_3 = F_2", dy=-5.6, dx=1.0)
nom(d, (x4, 0), 'O_1 = O_2', -5.0, -7.0)
foyer(d, 50 * k, "F'_2")
nom(d, (0, 0), 'F_1', 3.2, -3.0)
nom(d, (film, 0), "F' = F'_1", 7.0, -3.0)
d.save('O4_4_cor_img1', F)

# ------------------------------------------------------------- O4.5 : lunette de Galilée
d = Dessin()
f1, f2, x2 = 44.0, -11.0, 33.0
axe(d, -24, x2 + 34)
lentille(d, 0, 17, nom_='L_1', centre='O_1')
lentille(d, x2, 12, conv=False, nom_='L_2', centre='O_2')
m = -.11
for y0 in (14.52, 0.0, -9.0):
    pts = trajet(d, (-22, y0 - m * 22), m, [(0, f1), (x2, f2)], x2 + 24, (0, 2))
    rayon_trait(d, pts[2], (f1, m * f1), True)
objet(d, f1, m * f1, "F'_1 = F_2", 'B_1', dn0=(5.0, 3.0), dn1=(-.6, -4.0))
arc(d, (0, 0), 20, 0, math.atan(m))
nom(d, (22.5, -1.2), 'α', couleur=kc.ORANGE)
arc(d, (x2, 0), 6, 0, math.atan(4 * m))
nom(d, (x2 + 8.2, -1.6), "α'", couleur=kc.ORANGE)
d.save('O4_5_cor_img1', F)

# ------------------------------------------------------------- O4.6 : principe du téléobjectif
d = Dessin()
f1, f2, x2, film = 24.0, -6.0, 18.6, 72.6
L = [(0, f1), (x2, f2)]
axe(d, -16, film + 9)
lentille(d, 0, 16, nom_='L_1', centre='O_1')
lentille(d, x2, 9, conv=False, nom_='L_2', centre='O_2')
composant(d, (film, -15), (film, 8)); nom(d, (film, 8), '`plaque`', 0, 2.8)
m = -.04
trajet(d, (-14, 0 - m * 14), m, L, film, (0, 2))
b = trajet(d, (-14, 12 - m * 14), m, L, film, (0, 1, 2))
rayon_trait(d, b[2], (f1, m * f1), True)
rayon_trait(d, (x2, m * x2 - .0), (f1, m * f1), True)
objet(d, f1, m * f1, 'A_1', 'B_1', dn0=(1.6, 3.0), dn1=(.8, -3.4))
objet(d, film, m * f1 * 10, "A'", "B'", dn0=(2.8, -2.8), dn1=(2.8, -.6))
d.save('O4_6_cor_img1', F)

planche(F, os.path.join(os.environ.get('TEMP', ICI), 'planche_O4.png'))
print('figures écrites')
