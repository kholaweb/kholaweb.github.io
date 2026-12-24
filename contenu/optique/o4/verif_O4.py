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


# O4.1 (mm) : lentille en 0, œil en F' = 40
f, dm = 40.0, 200.0
for p, attendu in ((32.0, -200.0), ):
    x, g = image(0, f, -p)
    verifie('O4.1 image à δmin de l’œil', x - f, attendu)
verifie('O4.1 latitude', f ** 2 / dm, 8)
for p in (32.0, 36.0):
    x, g = image(0, f, -p)
    ap = g * .2 / (f - x)
    verifie('O4.1 angle indépendant de p', ap, .2 / f)
    verifie('O4.1 grossissement', ap / (.2 / (p + f)), 1 + p / f)

# O4.2
D = lambda p: p * p / (p - 1)
verifie('O4.2 minimum', D(2), 4)
p1, p2 = [(6 + s * math.sqrt(36 - 24)) / 2 for s in (1, -1)]
verifie('O4.2 Bessel', (36 - (p1 - p2) ** 2) / 24, 1)
verifie('O4.2 grandissements', (-1 / (p1 - 1)) * (-1 / (p2 - 1)), 1)
verifie('O4.2 image', image(0, 1, -2.5)[0] + 2.5, D(2.5))

# O4.3
f1, f2, De = 4.0, 25.0, 160.0
po = -f1 * (f1 + De) / De
x, g = image(0, f1, po)
verifie('O4.3 image au foyer de l’oculaire', x, f1 + De)
verifie('O4.3 grandissement', g, -De / f1)
x2 = f1 + De + f2
x, g = image(x2, f2, 0.0)
verifie('O4.3 position du cercle oculaire', x - x2, f2 * (f1 + De + f2) / (f1 + De))
verifie('O4.3 diamètre', abs(g), f2 / (f1 + De))

# O4.4 (mm)
f4 = 1 / (1 / 75 - 1 / 25)
verifie('O4.4 focale équivalente', f4, -37.5)
L = [(0, 100), (75, f4)]
x, g = systeme(L, -1e12)
verifie('O4.4 foyer sur la pellicule', x, 150, 1e-6)
x, g = systeme(L, -3e6)
verifie('O4.4 image de la tour', g * 6e4, -6, 1e-3)
verifie('O4.4 lentille unique', 6 * 3e6 / 6e4, 300)

# O4.5 (cm)
x, g = systeme([(0, 20), (15, -5)], -2e5)
verifie('O4.5 grossissement', (g * 1000 / (x - 15)) / (1000 / -2e5), 4, 1e-3)
m = .01
y1 = m * 15
verifie('O4.5 pente émergente', (m - 0 / 20) - y1 / -5, 4 * m)

# O4.6 (cm)
x, g = systeme([(0, 20), (15.5, -5)], -3e9)      # objet à l'infini : h/d = 0,01
verifie('O4.6 encombrement', x, 60.5, 1e-5)
verifie('O4.6 taille (mm)', abs(g) * 3e9 * .01 * 10, 20, 1e-5)

# O4.7 (mm)
f1, f2, De, dm = 2.0, 30.0, 180.0, 250.0
verifie('O4.7 cercle oculaire', f2 ** 2 / De, 5)
verifie('O4.7 diamètre', 11 * f2 / De, 1.8333, 1e-3)
verifie('O4.7 grandissement', De * dm / (f1 * f2), 750)
eps = math.radians(1.5 / 60)
verifie('O4.7 plus petit objet (µm)', eps * f1 * f2 / De * 1000, .1454, 1e-3)

print(ok, 'vérifications réussies,', ko, 'en échec')
