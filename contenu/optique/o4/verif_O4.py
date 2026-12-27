"""Contrôle des résultats des exercices O4.1 à O4.7 (lentilles minces, approximation de Gauss)."""
import math

ok = ko = 0


def verifie(nom, a, b, tol=1e-9):
    global ok, ko
    if abs(a - b) <= tol * max(1.0, abs(b)):
        ok += 1
    else:
        ko += 1
        print('ÉCHEC', nom, a, b)


def image(x, f, xo):
    """Position et grandissement de l'image du point d'abscisse xo par la lentille (x, f)."""
    p = xo - x
    pp = 1 / (1 / f + 1 / p)
    return x + pp, pp / p


def systeme(lentilles, xo):
    g = 1.0
    for x, f in lentilles:
        xo, gi = image(x, f, xo)
        g *= gi
    return xo, g


# O4.1 (mm) : loupe du philatéliste
f, D, L, dm, AB, eps, a = 60.0, 36.0, 24.0, 250.0, 0.050, 3.0e-4, 150.0
verifie('O4.1 œil nu', AB / dm, 2.0e-4)
assert AB / dm < eps
verifie('O4.1 angle par la loupe', AB / f, 8.333e-4, 1e-3)
verifie('O4.1 grossissement', (AB / f) / (AB / dm), 4.1667, 1e-4)
y = D * f / (2 * a)
# rayon issu de (-f, y) arrivant au bord h = D/2, puis réfracté : il doit passer par la pupille (a, 0)
pente = (D / 2 - y) / f
pente2 = pente - (D / 2) / f
verifie('O4.1 rayon limite dans l’œil', D / 2 + pente2 * a, 0.0)
verifie('O4.1 diamètre du champ', 2 * y, 14.4)
verifie('O4.1 distance maximale', D * f / L, 90)
a = 90.0
p = 1 / (1 / f + 1 / (dm - a))
verifie('O4.1 position p', p, 43.636, 1e-4)
verifie('O4.1 grossissement accommodé', (dm - a) / p, 1 + (dm - a) / f)
verifie('O4.1 valeur', (dm - a) / p, 3.667, 1e-3)

# O4.2
D = lambda p: p * p / (p - 1)
verifie('O4.2 minimum', D(2), 4)
p1, p2 = [(6 + s * math.sqrt(36 - 24)) / 2 for s in (1, -1)]
verifie('O4.2 Bessel', (36 - (p1 - p2) ** 2) / 24, 1)
verifie('O4.2 grandissements', (-1 / (p1 - 1)) * (-1 / (p2 - 1)), 1)
verifie('O4.2 image', image(0, 1, -2.5)[0] + 2.5, D(2.5))

# O4.3 (mm) : photographier au microscope
f1, f2, De, l, dm = 4.0, 25.0, 160.0, 100.0, 250.0
x = f2 ** 2 / l
verifie('O4.3 recul', x, 6.25)
xa0 = -(f1 + f1 ** 2 / De)
xa1, g1 = image(0.0, f1, xa0)
verifie('O4.3 image intermédiaire', xa1, f1 + De)
x2 = f1 + De + f2 + x
xap, g2 = image(x2, f2, xa1)
verifie('O4.3 image sur le capteur', xap - (x2 + f2), l, 1e-9)
verifie('O4.3 grandissement', g1 * g2, 160)
verifie('O4.3 taille (mm)', 160 * 0.010, 1.6)
e = f2 ** 2 / dm
verifie('O4.3 segment', e, 2.5)
for pos, v in ((f1 + De + e, -dm), ):
    x2 = f1 + De + f2
    xv, _ = image(x2, f2, pos)
    verifie('O4.3 image virtuelle à dm de F’2', xv - (x2 + f2), v, 1e-9)
obj = lambda d1: -(f1 + f1 ** 2 / d1)
delta = abs(obj(De + e) - obj(De))
verifie('O4.3 latitude (mm)', delta, f1 ** 2 * e / (De * (De + e)))
verifie('O4.3 latitude (µm)', delta * 1000, 1.538, 1e-3)
verifie('O4.3 graduations', delta * 1000 / 2.5, 0.615, 1e-3)

# O4.4 (mm) : doubleur de focale
f1, f2, D, w = 100.0, -60.0, 40.0, 36.0
s_ = -f2 / 2
x2 = f1 - s_
xi, g = image(x2, f2, f1)
verifie('O4.4 image deux fois plus grande', g, 2)
verifie('O4.4 O1O2', x2, 70)
verifie('O4.4 capteur', xi, 130)
verifie('O4.4 champ sans', math.degrees(2 * math.atan(w / 200)), 20.41, 1e-3)
verifie('O4.4 champ avec', math.degrees(2 * math.atan(w / 400)), 10.29, 1e-3)
verifie('O4.4 nombre d’ouverture', (200 / D) / (100 / D), 2)
verifie('O4.4 diamètre', D * s_ / f1, 12)
alpha = 18 / 200.0
verifie('O4.4 bord du champ : centre du faisceau', alpha * x2, 6.3)
verifie('O4.4 bord du champ : diamètre', 2 * (alpha * x2 + D * s_ / f1 / 2), 24.6)
y_capteur = alpha * x2 + (alpha - alpha * x2 / f2) * (xi - x2)
verifie('O4.4 le rayon central arrive au bord du capteur', y_capteur, 18.0)

# O4.5 (cm) : jumelles
f1, f2, dlt = 12.0, -4.0, 25.0
verifie('O4.5 écartement normal', f1 + f2, 8)
s_ = 1 / (1 / -f2 - 1 / dlt)
verifie('O4.5 distance s', s_, 4.7619, 1e-4)
e = f1 - s_
verifie('O4.5 écartement myope', e, 7.2381, 1e-4)
xv, _ = image(e, f2, f1)
verifie('O4.5 image à δ', xv - e, -dlt)
verifie('O4.5 grossissement myope', f1 / s_, 2.52, 1e-3)
xa, _ = image(0.0, f1, -500.0)
verifie('O4.5 image de l’acteur', xa, 12.295, 1e-4)
verifie('O4.5 écartement acteur', xa + f2, 8.295, 1e-4)
verifie('O4.5 course', xa + f2 - e, 1.057, 1e-3)

# O4.6 (mm) : zoom
f1, f2 = 100.0, -50.0
for e, fp, tot in ((60.0, 500.0, 260.0), (90.0, 125.0, 102.5)):
    xi, g = image(e, f2, f1)
    verifie('O4.6 focale équivalente', f1 * g, fp)
    verifie('O4.6 formule', f1 * -f2 / (e - (f1 + f2)), fp)
    verifie('O4.6 encombrement', xi, tot)
verifie('O4.6 avance de L1', 260 - 102.5, 157.5)
verifie('O4.6 avance de L2', (260 - 60) - (102.5 - 90), 187.5)

# O4.7 (mm) : globule au réticule
f1, f2, De, u, n, dm, eps = 8.0, 20.0, 160.0, 0.10, 1.6, 250.0, 3.0e-4
d = n * u * f1 / De
verifie('O4.7 diamètre (µm)', d * 1000, 8.0)
verifie('O4.7 angle', n * u / f2, 8.0e-3)
verifie('O4.7 angle à l’œil nu', d / dm, 3.2e-5)
assert d / dm < eps
verifie('O4.7 grossissement', (n * u / f2) / (d / dm), De * dm / (f1 * f2))
verifie('O4.7 valeur du grossissement', De * dm / (f1 * f2), 250)
verifie('O4.7 incertitude (µm)', 0.2 * u * f1 / De * 1000, 1.0)
verifie('O4.7 incertitude, objectif 4 mm', 0.2 * u * 4.0 / De * 1000, 0.5)
reel = 20.5 * u / 0.100
verifie('O4.7 grandissement réel', reel, 20.5)
verifie('O4.7 diamètre corrigé (µm)', n * u / reel * 1000, 7.8, 1e-3)

print(ok, 'vérifications réussies,', ko, 'en échec')
