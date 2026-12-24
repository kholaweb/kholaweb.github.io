"""Contrôle des résultats des exercices O5.1 à O5.7."""
import cmath, math

ok = ko = 0


def verifie(nom, a, b, tol=1e-9):
    global ok, ko
    if abs(a - b) <= tol * max(1.0, abs(b)):
        ok += 1
    else:
        ko += 1
        print('ÉCHEC', nom, a, b)


def quad(f, a, b, n=20000):
    h = (b - a) / n
    return sum(f(a + (k + .5) * h) for k in range(n)) * h


sinc = lambda u: math.sin(u) / u
dist = math.dist

# O5.1 : chemins exacts (mm)
a, d, D = 1.0, 500.0, 1000.0
S1, S2 = (a / 2, 0, 0), (-a / 2, 0, 0)
for xs, ys, x in ((0, 0, 2.0), (3, 0, 1.0), (0, 4, 2.0)):
    S, M = (xs, ys, -d), (x, 0, D)
    delta = dist(S, S2) + dist(S2, M) - dist(S, S1) - dist(S1, M)
    verifie('O5.1 différence de marche', delta, a * (x / D + xs / d), 1e-6)
# O5.2 : trois fentes
for phi in (0, .7, 2 * math.pi / 3, math.pi):
    s = sum(cmath.exp(1j * k * phi) for k in (-1, 0, 1))
    verifie('O5.2 éclairement', abs(s) ** 2, (1 + 2 * math.cos(phi)) ** 2)
# O5.3
verifie('O5.3 interfrange (mm)', .55e-6 * 1 / 3e-3 * 1000, .18333, 1e-4)
for z, Z in ((1.0, .3), (.2, 1.7)):
    u, v = 2 * math.pi * z, 2 * math.pi * Z
    verifie('O5.3 somme', 2 * (1 + math.cos(u)) + 2 * (1 + math.cos(u + v)), 4 * (1 + math.cos(v / 2) * math.cos(u + v / 2)))
alpha = .55e-6 / (2 * .098)
verifie('O5.3 angle', alpha, 2.806e-6, 1e-3)
verifie('O5.3 secondes', math.degrees(alpha) * 3600, .579, 1e-2)
# O5.4 : intégration sur la fente source (unités λ = a = D = d = 1)
for b, x in ((.4, .13), (1.3, .6)):
    E = quad(lambda s: (1 + math.cos(2 * math.pi * (x + s))) / b, -b / 2, b / 2)
    verifie('O5.4 éclairement', E, 1 + sinc(math.pi * b) * math.cos(2 * math.pi * x), 1e-7)
verifie('O5.4 second lobe', max(abs(sinc(math.pi * (1 + k / 1000))) for k in range(1, 1000)), .2172, 1e-3)
# O5.5
nu0, dnu, t = 50.0, 3.0, .17
I = quad(lambda n: (1 + math.cos(2 * math.pi * n * t)) / dnu, nu0 - dnu / 2, nu0 + dnu / 2)
verifie('O5.5 raie', I, 1 + sinc(math.pi * t * dnu) * math.cos(2 * math.pi * nu0 * t), 1e-7)
l1, l2 = .999, 1.001
for L in (37.2, 210.6):
    exact = 2 + math.cos(2 * math.pi * L / l1) + math.cos(2 * math.pi * L / l2)
    verifie('O5.5 doublet', exact, 2 * (1 + math.cos(math.pi * L * .002) * math.cos(2 * math.pi * L)), 2e-3)
# O5.6
lam, dd, f = 508.6e-9, 7629e-6, 1.0
verifie('O5.6 ordre', 2 * dd / lam, 30000, 1e-6)
for m, r in ((1, 8.2), (2, 11.5), (3, 14.1)):
    x = f * math.sqrt(2 * m / 30000)
    verifie('O5.6 rayon', round(x * 1000, 1), r)
    verifie('O5.6 anneau noir', math.cos(math.pi * (2 * dd / lam * math.cos(math.atan(x / f)) + .5)) ** 2, 0, 1e-3)
verifie('O5.6 mica (µm)', 9 * lam / .52 * 1e6, 8.80, 1e-3)
# O5.7 : deux réflexions exactes
th, d, D, lam, f = 15e-4, .125, 1.0, 546.7e-9, .14


def reflete(P, ang):
    c, s = math.cos(2 * ang), math.sin(2 * ang)
    return (c * P[0] + s * P[1], s * P[0] - c * P[1])


demi = (math.pi / 2 - th) / 2
S = (d, 0.0)
S1 = reflete(reflete(S, demi), -demi)
S2 = reflete(reflete(S, -demi), demi)
verifie('O5.7 écart des sources', abs(S1[1] - S2[1]), 4 * th * d, 1e-5)
verifie('O5.7 distance', S1[0], -d, 1e-5)
verifie('O5.7 champ', 2 * D * abs(S1[1] / S1[0]), 4 * th * D, 1e-4)
a = 4 * th * d
i = lam * (D + d) / a
verifie('O5.7 interfrange (mm)', i * 1000, .820, 1e-3)
verifie('O5.7 N', 2 * math.floor(2 * th * D / i) + 1, 7)


def ip(X):
    u = D + d - X
    v = u * f / (u - f)
    return lam * (X - v) / (a * f / (u - f))


X0 = (D + d) / 2
verifie('O5.7 i prime', ip(.4), i * (.4 * (D + d - .4) / (f * (D + d)) - 1))
verifie('O5.7 maximum', max(range(3000, 8000), key=lambda k: ip(k / 10000)) / 10000, X0, 1e-3)
verifie('O5.7 i prime max (mm)', ip(X0) * 1000, .827, 1e-3)
h = 2 * th * (D - X0)
pente = 2 * th - h / f
lp = 2 * abs(h + pente * X0)
verifie('O5.7 champ avec lentille', lp, 4 * th * abs(X0 * (D - X0) / f - D))
verifie('O5.7 champ (mm)', lp * 1000, 4.55, 1e-2)
verifie('O5.7 N prime', 2 * math.floor(lp / 2 / ip(X0)) + 1, 5)

print(ok, 'vérifications réussies,', ko, 'en échec')
