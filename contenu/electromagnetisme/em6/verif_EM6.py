"""Contrôle des résultats des exercices EM6.1 à EM6.8 : Biot et Savart numérique (µ0 = 4π)."""
from math import pi, sin, cos, sqrt, atan
ok = ko = 0


def v(nom, calcule, annonce, tol=1e-4):
    global ok, ko
    if abs(calcule - annonce) <= tol * max(abs(annonce), 1e-6):
        ok += 1
    else:
        ko += 1
        print('ÉCHEC', nom, calcule, annonce)


def champ(chemin, P, I=1.0, n=4000):
    """Champ en P d'une ligne brisée (liste de points 3D) parcourue par I."""
    B = [0.0, 0.0, 0.0]
    for a, b in zip(chemin, chemin[1:]):
        dl = [(b[i] - a[i]) / n for i in range(3)]
        for k in range(n):
            r = [P[i] - a[i] - (k + .5) * dl[i] for i in range(3)]
            d3 = sum(x * x for x in r) ** 1.5
            B[0] += I * (dl[1] * r[2] - dl[2] * r[1]) / d3
            B[1] += I * (dl[2] * r[0] - dl[0] * r[2]) / d3
            B[2] += I * (dl[0] * r[1] - dl[1] * r[0]) / d3
    return B


mu = 4 * pi


def arc(r, a0, a1, m=720, z=0.0):
    return [(r * cos(a0 + (a1 - a0) * k / m), r * sin(a0 + (a1 - a0) * k / m), z) for k in range(m + 1)]


# 6.1
for N in (4, 7):
    R, z = 1.3, .8
    pts = [(R * cos(2 * pi * (k + .5) / N), R * sin(2 * pi * (k + .5) / N), 0) for k in range(N + 1)]
    s, h = R * sin(pi / N), R * cos(pi / N)
    v('1 polygone %d' % N, champ(pts, (0, 0, z))[2], mu * N / (2 * pi) * s * h / ((z * z + h * h) * sqrt(z * z + R * R)))
a, z = R * sqrt(2), z
v('1 carré', mu / (2 * pi) * a * a / ((z * z + a * a / 4) * sqrt(z * z + a * a / 2)), champ([(R * cos(2 * pi * (k + .5) / 4), R * sin(2 * pi * (k + .5) / 4), 0) for k in range(5)], (0, 0, z))[2])
# 6.2
a, x = .1, 8.0
v('2', champ(arc(a, 0, 2 * pi), (x, 0, 0), n=20)[2], -mu * a * a / (4 * x ** 3), 2e-3)
# 6.3
a, n, m = 1.0, 1.0, 400
B = 0.0
for k in range(m):
    z = -a + (k + .5) * 2 * a / m
    r = sqrt(a * a - z * z)
    B += mu / 2 * r * r / (r * r + z * z) ** 1.5 * n * 2 * a / m
v('3', B, 2 / 3 * mu * n)
v('3 spire', champ(arc(1.5, 0, 2 * pi), (0, 0, .7), n=20)[2], mu * 1.5 ** 2 / (2 * (1.5 ** 2 + .7 ** 2) ** 1.5))
# 6.4 : branches de longueur finie mais grande
a = 1.0
B = champ([(0, -2000, 0), (0, 0, 0), (-2000, 0, 0)], (a, 0, 0), n=2000000 // 4)
v('4', B[2], -mu / (4 * pi * a), 2e-3)
# 6.5
R = 1.4
haut = champ(arc(R, pi, 0), (0, 0, 0), .5, n=20); bas = champ(arc(R, pi, 2 * pi), (0, 0, 0), .5, n=20)
v('5 nul', haut[2] + bas[2] + 1, 1.0); v('5 demi', haut[2], -mu * .5 / (4 * R))
# 6.6
tot = champ(arc(R, pi, 0), (0, 0, 0), n=20)[2] + champ(arc(2 * R, 0, -pi), (0, 0, 0), n=20)[2]
v('6', tot, -3 * mu / (8 * R))
# 6.7
l = 1.7
B1 = champ([(-2 * l, 0, 0), (-l, 0, 0), (-l, l, 0), (l, l, 0), (l, 0, 0), (2 * l, 0, 0)], (0, 0, 0))[2]
v('7 premier', B1, -mu * sqrt(2) / (2 * pi * l))
R = 4 * l / pi
B2 = champ(arc(R, pi, 0), (0, 0, 0), n=20)[2]
v('7 second', B2, -mu * pi / (16 * l))
v('7 rapport', B2 / B1, pi ** 2 * sqrt(2) / 16)
# 6.8
a = .8
carre = [(a, -a, 0), (a, a, 0), (-a, a, 0), (-a, -a, 0), (a, -a, 0)]
for z in (.3, 1.5, -.9):
    th = __import__('math').atan2(a * sqrt(2), -z)        # angle (u_z, MP), M en z, spire en 0
    v('8 spire', champ(carre, (0, 0, z))[2], mu * sqrt(2) * sin(th) ** 3 / (pi * a * (1 + cos(th) ** 2)))
z1, z2, zm, n = -2.0, 3.0, .7, 5.0
spire = lambda u: mu * 4 * a * a / (2 * pi * (u * u + a * a) * sqrt(u * u + 2 * a * a))
m = 20000
B = sum(spire(z1 + (k + .5) * (z2 - z1) / m - zm) for k in range(m)) * n * (z2 - z1) / m
c = lambda zf: (zf - zm) / sqrt((zf - zm) ** 2 + 2 * a * a)
v('8 solénoïde', B, 2 * mu * n / pi * (atan(c(z2)) - atan(c(z1))))
# EM6.4 (fil replié en V)
def _v(al, x, d=1.0):
    ray = [0, .25, .5, 1, 2, 4, 8, 16, 32, 64, 128, 256, 512, 1024]
    bas = [(s * cos(al), -s * sin(al), 0.0) for s in reversed(ray)]
    haut = [(s * cos(al), s * sin(al), 0.0) for s in ray[1:]]
    return champ(bas + haut, (x * d, 0.0, 0.0))[2]


for al in (0.3, pi / 4, pi / 2):
    v('4 extérieur %g' % al, _v(al, -1), 2 * __import__('math').tan(al / 2), 2e-3)
    v('4 intérieur %g' % al, _v(al, 1), -2 / __import__('math').tan(al / 2), 2e-3)
v('4 AN', 2e-7 * 10 / .05 * __import__('math').tan(pi / 8), 1.66e-5, 5e-3)
v('4 périodes', 1 / sqrt(__import__('math').tan(pi / 8)), 1.554, 1e-3)

print('%d vérifications réussies, %d en échec' % (ok, ko))
