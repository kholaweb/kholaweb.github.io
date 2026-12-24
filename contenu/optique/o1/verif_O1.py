"""Contrôle des résultats des exercices O1.1 à O1.5 par tracé vectoriel des rayons."""
import math
from math import pi, sin, cos, sqrt, asin, acos, atan2, tan

ok = ko = 0
deg = math.degrees
rad = math.radians


def verifie(nom, a, b, tol=1e-6):
    global ok, ko
    if abs(a - b) <= tol * max(1.0, abs(b)):
        ok += 1
    else:
        ko += 1
        print('ÉCHEC', nom, a, b)


def u(a):
    return (cos(rad(a)), sin(rad(a)))


def pol(v):
    return deg(atan2(v[1], v[0]))


def scal(a, b):
    return a[0] * b[0] + a[1] * b[1]


def reflexion(v, N):
    k = scal(v, N)
    return (v[0] - 2 * k * N[0], v[1] - 2 * k * N[1])


def refraction(v, N, n1, n2):
    """Rayon réfracté (None si réflexion totale) ; N normale unitaire quelconque."""
    if scal(v, N) > 0:
        N = (-N[0], -N[1])
    c = -scal(v, N)
    e = n1 / n2
    k = 1 - e * e * (1 - c * c)
    if k < 0:
        return None
    return (e * v[0] + (e * c - sqrt(k)) * N[0], e * v[1] + (e * c - sqrt(k)) * N[1])


def coupe(p, v, a, b):
    """Point où le rayon (p, v) rencontre le segment [a, b], ou None."""
    ex, ey = b[0] - a[0], b[1] - a[1]
    det = -v[0] * ey + v[1] * ex
    if abs(det) < 1e-12:
        return None
    t = (-(a[0] - p[0]) * ey + (a[1] - p[1]) * ex) / det
    s = (v[0] * (a[1] - p[1]) - v[1] * (a[0] - p[0])) / det
    return (p[0] + t * v[0], p[1] + t * v[1]) if t > 1e-9 and -1e-9 <= s <= 1 + 1e-9 else None


# ---------------------------------------------------------------- O1.1
def o11(n):
    A, B, C = (0, 1), (0, 0), (tan(rad(60)), 0)
    i = deg(asin(1.6 * sin(rad(15))))
    I, v = (0, .4), u(i)
    w = refraction(v, (-1, 0), 1, n)
    J = coupe(I, w, A, C)
    w2 = reflexion(w, u(60))
    K = coupe(J, w2, B, C)
    s = refraction(w2, (0, 1), n, 1)
    return i, w, w2, s


i, w, w2, s = o11(1.6)
verifie('O1.1 i', i, 24.4616, 1e-4)
verifie('O1.1 r', pol(w), 15)
verifie('O1.1 incidence sur AC', deg(acos(scal(w, u(60)))), 45)
verifie('O1.1 r prime', deg(acos(-w2[1])), 15)
verifie('O1.1 rayon émergent perpendiculaire', scal(u(i), s), 0)
verifie('O1.1 réflexion totale', float(deg(asin(1 / 1.6)) < 45), 1)
dn = 1e-6
di = rad(pol(o11(1.6 + dn)[3]) - pol(o11(1.6 - dn)[3])) / (2 * dn)
formule = 2 * sin(rad(15)) / cos(rad(i))
verifie('O1.1 pouvoir dispersif (sens trigonométrique)', di, formule, 1e-4)
verifie('O1.1 valeur', formule, .5687, 1e-3)
verifie('O1.1 rotation en minutes', deg(formule * 1.5e-3) * 60, 2.93, 2e-3)

# ---------------------------------------------------------------- O1.2
n = sin(rad(53)) / sin(rad(30))
verifie('O1.2 indice', n, 1.597, 1e-3)


def D(i, n=n, A=60):
    r = deg(asin(sin(rad(i)) / n))
    return i + deg(asin(n * sin(rad(A - r)))) - A


im = min((36 + k * .001 for k in range(53000)), key=D)
verifie('O1.2 minimum', D(im), 46, 1e-4)
verifie('O1.2 i = i prime', deg(asin(n * sin(rad(30)))), im, 1e-3)

# ---------------------------------------------------------------- O1.3
lam = deg(asin(1 / 1.5))
i0 = deg(asin(1.5 * sin(rad(60 - lam))))
verifie('O1.3 lambda', lam, 41.81, 1e-3)
verifie('O1.3 i0', i0, 27.92, 1e-3)
verifie('O1.3 A max', 2 * lam, 83.62, 1e-3)

# ---------------------------------------------------------------- O1.4
a = 1.0
B, C, A = (0, 0), (a * sqrt(2), 0), (a / sqrt(2), a / sqrt(2))
NBC, NAC, NAB = (0, 1), u(45), u(135)
n = sqrt(2)


def o14(BI, miroir=False):
    I = (BI / sqrt(2), BI / sqrt(2))
    v = refraction((1, 0), NAB, 1, n)
    p, faces = I, []
    for _ in range(6):
        for nom, P, Q, N in (('BC', B, C, NBC), ('AC', A, C, NAC), ('AB', A, B, NAB)):
            J = coupe(p, v, P, Q)
            if J and math.dist(J, p) > 1e-6:
                break
        faces.append(nom)
        t = None if (nom == 'BC' and miroir) else refraction(v, N, n, 1)
        if t:
            return faces, pol(t)
        v, p = reflexion(v, N), J


lim = a * (1 - 1 / sqrt(3))
verifie('O1.4 r1', pol(refraction((1, 0), NAB, 1, n)), -15)
verifie('O1.4 point limite', coupe((lim / sqrt(2), lim / sqrt(2)), u(-15), B, (2, 0))[0], C[0])
for BI in (.1, .25, lim - .01):
    f, s = o14(BI)
    verifie('O1.4 cas 1 faces %s' % BI, float(f == ['BC', 'AC']), 1)
    verifie('O1.4 cas 1 déviation', s, 0)
    verifie('O1.4 cas 1 avec miroir', o14(BI, True)[1], 0)
for BI in (lim + .01, .7, .95):
    f, s = o14(BI)
    verifie('O1.4 cas 2 faces %s' % BI, float(f == ['AC', 'BC']), 1)
    verifie('O1.4 cas 2 déviation', -s, 90 - deg(asin(sqrt(2) * sin(rad(15)))))
    f, s = o14(BI, True)
    verifie('O1.4 cas 2 miroir faces', float(f == ['AC', 'BC', 'AC']), 1)
    verifie('O1.4 cas 2 miroir déviation', s, 90)
verifie('O1.4 valeur cas 2', 90 - deg(asin(sqrt(2) * sin(rad(15)))), 68.53, 1e-3)

# ---------------------------------------------------------------- O1.5
n = 1.333


def alpha(i):
    """Angle (OX', Cy) par le tracé dans la sphère de rayon 1, i en degrés."""
    P = u(180 - i)
    v = refraction((1, 0), P, 1, n)
    k = -2 * scal(P, v)
    Q = (P[0] + k * v[0], P[1] + k * v[1])
    v = reflexion(v, Q)
    k = -2 * scal(Q, v)
    S = (Q[0] + k * v[0], Q[1] + k * v[1])
    s = refraction(v, S, n, 1)
    return (pol(s) - 180) % 360 if i else 0.0


for i in (15, 30, 45, 60, 75, 89.999):
    r = deg(asin(sin(rad(i)) / n))
    verifie('O1.5 alpha %s' % i, alpha(i), 4 * r - 2 * i, 1e-5)
im = deg(acos(sqrt((n * n - 1) / 3)))
verifie('O1.5 i extremum', im, 59.41, 1e-3)
verifie('O1.5 alpha extremum', alpha(im), 42.08, 1e-3)
verifie('O1.5 extremum', float(alpha(im) > alpha(im - .5) and alpha(im) > alpha(im + .5)), 1)
print('tableau :', [(k * 15, round(rad(alpha(k * 15)) if k < 6 else 4 * asin(1 / n) - pi, 2),
                     round(alpha(k * 15) if k < 6 else 4 * deg(asin(1 / n)) - 180, 1)) for k in range(7)])
print('extremum rad :', round(rad(im), 2), round(rad(alpha(im)), 2))

print(ok, 'vérifications réussies,', ko, 'en échec')
