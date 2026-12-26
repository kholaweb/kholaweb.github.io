"""Schémas des exercices O4.13, O4.19, O4.20 et O4.25."""
import io, os

ICI = os.path.dirname(os.path.abspath(__file__))
# Mêmes outils que les autres schémas du chapitre.
_source = io.open(os.path.join(ICI, 'figures_O4.py'), encoding='utf-8').read()
exec(_source.split('# ------------------------------------------------------------- O4.1')[0])


def lettre(d, x, y, s):
    nom(d, (x, y), '`(%s)`' % s)


def lentille(d, x, h, conv=True, nom_=None, centre=None, _base=lentille):
    """Comme dans figures_O4, le nom d'une lentille divergente placé au-dessus des chevrons."""
    _base(d, x, h, conv, None, centre)
    if nom_:
        nom(d, (x, h), nom_, 0, 2.8 if conv else 4.8)


def cotation(d, x0, x1, y, s, dy=2.8):
    fx(d, ((x0 + x1) / 2, y), (x0, y)); fx(d, ((x0 + x1) / 2, y), (x1, y))
    nom(d, ((x0 + x1) / 2, y), s, 0, dy)


def zone(d, x0, x1):
    """Portion hachurée de l'axe : positions des objets vus nettement."""
    x = x0
    while x + 1.6 <= x1 + .01:
        virtuel_plein(d, (x, -1.4), (x + 1.6, 1.4))
        x += 1.6


def virtuel_plein(d, a, b):
    d.brut(kc.line((a[0], -a[1]), (b[0], -b[1]), color=kc.VIEUX_ROSE, width=.25), (a[0], -a[1]), (b[0], -b[1]))


# ---------------------------------------------------- O4.13 : l'œil
d = Dessin()
axe(d, -52, 62)
zone(d, -50, -26)
zone(d, 38, 58)
lentille(d, 0, 12, centre='O')
composant(d, (15, -12), (15, 12)); nom(d, (15, 12), '`rétine`', 0, 2.8)
foyer(d, -26, 'P'); foyer(d, 38, 'R'); nom(d, (15, 0), 'E', 2.4, -3.0)
nom(d, (-38, 0), '`objets réels`', 0, 5.0)
nom(d, (49, 0), '`objets virtuels`', 0, 5.0)
d.save('O4_13_cor_img1', F)

# ---------------------------------------------------- O4.19 : objet, image et angle
def oeil(d, x):
    """Œil placé à droite de la lentille, qu'il regarde : ouverture et cornée vers la gauche."""
    ligne(d, (x + 5, 0), (x, 3.2)); ligne(d, (x + 5, 0), (x, -3.2))
    arc_pts(d, (x + 6.2, 0), 5.0, math.pi - .55, math.pi + .55)


d = Dessin()
axe(d, -44, 48)
lentille(d, 0, 15, centre='O')
a, a1, h = -17.5, -35.0, 4.0
objet(d, a1, 2 * h, 'A_1', 'B_1', pointille=True)
objet(d, a, h, 'A', 'B', dn0=(1.6, -3.0), dn1=(0.6, 4.2))
rayon(d, (a, h), (0, 0), .5)
rayon_trait(d, (0, 0), (10, -10 * h / -a))
rayon_trait(d, (a1, 2 * h), (a, h), True)
rayon(d, (a, h), (0, h), .55)
rayon(d, (0, h), (35, 0), .4)
rayon_trait(d, (35, 0), (42, -h / 35 * 7))
rayon_trait(d, (a1, 2 * h), (0, h), True)
foyer(d, 35, "F'", dy=3.2)
arc(d, (0, 0), 11, math.pi, math.pi - math.atan(h / -a), 'α', 2.6, pointe=True)
oeil(d, 3)
d.save('O4_19_cor_img1', F)

# ---------------------------------------------------- O4.20 : photocopieur
def photocopieur(d, x1, x2, f1conv, n1, n2, repere):
    axe(d, -6, 90)
    composant(d, (0, -11), (0, 11)); nom(d, (0, 11), '`document`', 0, 2.8)
    composant(d, (84, -11), (84, 11)); nom(d, (84, 11), '`écran` E', 0, 2.8)
    lentille(d, x1, 14, conv=f1conv, nom_=n1, centre='O_1')
    lentille(d, x2, 14, conv=not f1conv, nom_=n2, centre='O_2')
    cotation(d, 0, x1, -18, 'd'); cotation(d, x2, 84, -18, 'd')
    cotation(d, 0, 84, -25, 'D')
    lettre(d, -14, 0, repere)


d = Dessin()
photocopieur(d, 37, 47, True, 'L_1', 'L_2', 'a')
foyer(d, 0, 'A_o', dx=2.6); foyer(d, 84, 'A_i', dx=-2.6)
d.save('O4_20_enon_img1', F)

d = Dessin()
photocopieur(d, 37, 47, False, 'L_3', "L_4 + L_2", 'b')
d.save('O4_20_cor_img1', F)

# ---------------------------------------------------- O4.25 : méthode de Badal
f1, xl, x2, f2, dep, h = 16.0, 14.0, 39.0, 25.0, 13.0, 7.0
for etape, repere in ((1, 'a'), (2, 'b')):
    d = Dessin()
    axe(d, -40, 88)
    lentille(d, 0, 14, nom_='L_1')
    lentille(d, x2, 14, nom_='L_2')
    foyer(d, -f1, 'A = F_1', dy=-3.4 if etape == 1 else -6.6, dx=0.0 if etape == 1 else -3.0)
    foyer(d, x2 + f2, "F_2'", dy=-3.4 if etape == 1 else 6.8)
    if etape == 1:
        foyer(d, xl, 'F_2', dy=-3.4)
        for s in (1, -1):
            rayon(d, (-f1, 0), (0, s * h), .55)
            rayon(d, (0, s * h), (x2, s * h), .45)
            rayon(d, (x2, s * h), (x2 + f2, 0), .5)
            rayon_trait(d, (x2 + f2, 0), (x2 + f2 + 8, -s * h * 8 / f2))
    else:
        lentille(d, xl, 12, conv=False, nom_='L')
        nom(d, (xl, 0), 'O = F_2', 6.2, -3.4)
        fv = xl - 48.0                                  # foyer image virtuel de L
        y2 = h * (x2 - fv) / 48.0
        for s in (1, -1):
            rayon(d, (-f1, 0), (0, s * h), .55)
            rayon(d, (0, s * h), (xl, s * h), .6)
            rayon(d, (xl, s * h), (x2, s * y2), .5)
            rayon(d, (x2, s * y2), (x2 + f2 + dep, 0), .5)
            rayon_trait(d, (fv, 0), (xl, s * h), True)
        foyer(d, fv, "F'", dy=-3.4)
        nom(d, (x2 + f2 + dep, 0), "A'", 0, 3.4)
        cotation(d, x2 + f2, x2 + f2 + dep, -12, 'D', -3.6)
        ligne(d, (x2 + f2, -7), (x2 + f2, -13), True); ligne(d, (x2 + f2 + dep, 0), (x2 + f2 + dep, -13), True)
    if etape == 1:
        nom(d, (x2 + f2, 0), "A'", 0, 3.4)
    lettre(d, -46, 8, repere)
    d.save('O4_25_cor_img%d' % etape, F)

planche(F, os.path.join(os.environ.get('TEMP', ICI), 'planche_O4b.png'))
print('figures écrites')
