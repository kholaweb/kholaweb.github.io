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
        nom(d, (x, h), nom_, 0, 2.8 if conv else 5.0)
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


# ------------------------------------------------------------- O4.1 : la loupe du philatéliste
f, a, R = 22.0, 50.0, 10.0
d = Dessin()
axe(d, -f - 8, a + 12)
lentille(d, 0, R, centre='O')
composant(d, (-f, -7.0), (-f, 7.0), .5); nom(d, (-f, 7), '`timbre`', 0, 2.8)
foyer(d, f, "F'", dy=3.0)
oeil(d, a - 1.2)
cote(d, (-f, -13.0), (0, -13.0), "f'", 'b')
cote(d, (0, -13.0), (a, -13.0), 'a', 'b')
d.save('O4_1_enon_img1', F)

y = R * f / a
d = Dessin()
axe(d, -f - 8, a + 12)
lentille(d, 0, R + 2, centre='O')
composant(d, (-f, -y), (-f, y), .5); nom(d, (-f, y), 'M', -2.2, 1.2)
for s_ in (1, -1):
    rayon(d, (-f, s_ * y), (0, s_ * R), .5)
    rayon(d, (0, s_ * R), (a, 0), .5)
rayon_trait(d, (-f, y), (0, 0))
rayon_trait(d, (0, 0), (20.0, -20.0 * y / f), True)
cote(d, (-f - 4.0, 0), (-f - 4.0, y), 'y', 'g')
cote(d, (2.6, 0), (2.6, R), 'h', 'd')
oeil(d, a - 1.2)
cote(d, (-f, -16.0), (0, -16.0), "f'", 'b')
cote(d, (0, -16.0), (a, -16.0), 'a', 'b')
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

# ------------------------------------------------------------- O4.3 : photographier au microscope
d = Dessin()
axe(d, -16, 96)
lentille(d, 0, 12, nom_='L_1', centre='O_1')
ligne(d, (42, -15), (42, 15), True)
lentille(d, 51, 15, nom_='L_2')
nom(d, (51, 0), 'O_2', 3.0, -3.0)
objet(d, -9, 4.0, 'A_o', 'B_o', dn0=(-1.2, -3.0))
foyer(d, 63, "F'_2", dy=-3.0)
composant(d, (91, -13), (91, 13), .5); nom(d, (91, 13), '`capteur`', 0, 2.8)
cote(d, (42, -18.0), (51, -18.0), 'x', 'b')
cote(d, (63, -18.0), (91, -18.0), 'ℓ', 'b')
d.save('O4_3_enon_img1', F)

d = Dessin()
po, ho, xi, x2 = -7.5, 2.4, 30.0, 48.0
L = [(0, 6.0), (x2, 12.0)]
axe(d, po - 7, 92)
lentille(d, 0, 10, nom_='L_1')
lentille(d, x2, 19, nom_='L_2')
composant(d, (84, -8), (84, 22), .5); nom(d, (84, 22), '`capteur`', 0, 2.8)
trajet(d, (po, ho), 0.0, L, 84, (1,))
trajet(d, (po, ho), -ho / -po, L, 84, (2,))
objet(d, po, ho, 'A_o', 'B_o', dn0=(-1.6, -3.0), dn1=(-1.4, 2.4))
objet(d, xi, -4 * ho, 'A_1', 'B_1', dn0=(-.6, 3.0), dn1=(-.6, -3.4))
objet(d, 84, 8 * ho, "A'", "B'", dn0=(3.0, -2.6), dn1=(3.2, -.8))
foyer(d, 36, 'F_2', dy=3.0, dx=.6); foyer(d, 60, "F'_2", dy=3.0)
d.save('O4_3_cor_img1', F)

# ------------------------------------------------------------- O4.4 : le doubleur de focale
d = Dessin()
L = [(0, 50.0), (35.0, -30.0)]
axe(d, -14, 72)
lentille(d, 0, 15, nom_='L_1', centre='O_1')
lentille(d, 35, 8, conv=False, nom_='L_2')
nom(d, (35, 0), 'O_2', 3.0, -5.6)
composant(d, (65, -9), (65, 9), .5); nom(d, (65, 9), '`capteur`', 0, 2.8)
for y0 in (10.0, -10.0):
    pts = trajet(d, (-12, y0), 0.0, L, 65, (0, 2))
    rayon_trait(d, pts[2], (50, 0), True)
foyer(d, 50, "F'_1", dy=3.4, dx=.6)
nom(d, (65, 0), "F'", 2.6, -3.0)
cote(d, (35, -12.0), (50, -12.0), 's', 'b')
d.save('O4_4_cor_img1', F)

# ------------------------------------------------------------- O4.5 : jumelles et œil myope
d = Dessin()
x2 = 36.2
L = [(0, 60.0), (x2, -20.0)]
axe(d, -16, 68)
lentille(d, 0, 16, nom_='L_1', centre='O_1')
lentille(d, x2, 10, conv=False, nom_='L_2')
nom(d, (x2, 0), 'O_2', 3.0, -6.4)
for y0 in (12.0, -12.0):
    pts = trajet(d, (-12, y0), 0.0, L, x2 + 22, (0, 2))
    rayon_trait(d, pts[2], (60, 0), True)
    (xa, ya), (xb, yb) = pts[2], pts[3]
    rayon_trait(d, (xa, ya), (6.0, ya - (yb - ya) / (xb - xa) * (xa - 6.0)), True)
foyer(d, 60, "F'_1", dy=3.0)
cote(d, (0, -18.0), (x2, -18.0), 'e', 'b')
cote(d, (x2, -18.0), (60, -18.0), 's', 'b')
d.save('O4_5_cor_img1', F)

# ------------------------------------------------------------- O4.6 : un zoom à deux lentilles
# Les abscisses sont comprimées d'un même facteur K : les rayons restent exacts.
K = .55
d = Dessin()
for y_axe, e, q in ((20.0, 30.0, 100.0), (-22.0, 45.0, 6.25)):
    L = [(0, 50.0), (e, -25.0)]
    ligne(d, (-14 * K, y_axe), (138 * K, y_axe))
    composant_fleche(d, (0, y_axe), (0, y_axe + 14)); composant_fleche(d, (0, y_axe), (0, y_axe - 14))
    composant(d, (e * K, y_axe - 9), (e * K, y_axe + 9))
    for sg in (1, -1):
        composant(d, (e * K, y_axe + sg * 9), (e * K - 1.4, y_axe + sg * 10.8))
        composant(d, (e * K, y_axe + sg * 9), (e * K + 1.4, y_axe + sg * 10.8))
    nom(d, (0, y_axe + 14), 'L_1', 0, 2.8); nom(d, (e * K, y_axe + 9), 'L_2', 0, 5.0)
    fin_ = e + q
    composant(d, (fin_ * K, y_axe - 7), (fin_ * K, y_axe + 7), .5)
    nom(d, (fin_ * K, y_axe + 7), "F'", 2.6, 1.6)
    for h in (9.0, -9.0):
        p = [(x * K, y + y_axe) for x, y in chemin((-12, h), 0.0, L, fin_)]
        rayon(d, p[0], p[1], .5); rayon_trait(d, p[1], p[2])
        (rayon if q > 50 else rayon_trait)(d, p[2], p[3])
        rayon_trait(d, p[2], (50.0 * K, y_axe), True)
    cote(d, (0, y_axe - 16.0), (e * K, y_axe - 16.0), 'e = %d `mm`' % (2 * e), 'b')
d.save('O4_6_cor_img1', F)

# ------------------------------------------------------------- O4.7 : réticule et globule
d = Dessin()
cercle(d, (0, 0), 25.0)
astre(d, (0, 2.0), 6.4)
cercle(d, (0, 2.0), 2.8)
ligne(d, (-23.6, -8.0), (23.6, -8.0))
for k_ in range(-2, 4):
    x = -6.4 + 8.0 * k_
    ligne(d, (x, -8.0), (x, -4.4))
for x in (-6.4, 6.4):
    ligne(d, (x, 2.0), (x, -8.0), True)
cote(d, (-6.4, 12.0), (6.4, 12.0), '1,6 `div`', 'h')
cote(d, (1.6, -12.5), (9.6, -12.5), 'u', 'b')
d.save('O4_7_enon_img1', F)

planche(F, os.path.join(os.environ.get('TEMP', ICI), 'planche_O4.png'))
print('figures écrites')
