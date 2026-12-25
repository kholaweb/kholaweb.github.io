"""Contrôle des résultats des exercices O2.1 à O2.5."""
import math
from math import sin, cos, tan, asin, sqrt, atan, radians, degrees

ok = ko = 0


def verifie(nom, a, b, tol=1e-9):
    global ok, ko
    if abs(a - b) <= tol * max(1.0, abs(b)):
        ok += 1
    else:
        ko += 1
        print('ÉCHEC', nom, a, b)


# ---------------------------------------------------------------- O2.1 : miroirs à 90°
def m1(p):          # miroir M1 : droite y = x
    return (p[1], p[0])


def m2(p):          # miroir M2 : droite y = -x
    return (-p[1], -p[0])


A = (7.0, 2.5)
verifie('A1x', m1(A)[0], A[1]); verifie('A1y', m1(A)[1], A[0])
verifie('A2x', m2(A)[0], -A[1]); verifie('A2y', m2(A)[1], -A[0])
for k in (0, 1):
    verifie('A\'=-A', m2(m1(A))[k], -A[k]); verifie('A\'\'=-A', m1(m2(A))[k], -A[k])


def reflexions(p, v):
    """Nombre de réflexions et direction finale d'un rayon dans le coin |y| < x."""
    x, y, a, b = p[0], p[1], v[0], v[1]
    n = 0
    while n < 10:
        t = []
        # M1 : y = x ; M2 : y = -x (demi-droites x >= 0)
        for nom, num, den in (('M1', x - y, b - a), ('M2', -x - y, a + b)):
            if abs(den) > 1e-12 and num / den > 1e-9 and x + a * num / den >= -1e-9:
                t.append((num / den, nom))
        if not t:
            return n, (a, b)
        s, nom = min(t)
        x, y = x + a * s, y + b * s
        a, b = (b, a) if nom == 'M1' else (-b, -a)
        n += 1
    return n, (a, b)


for deg in range(0, 360, 1):
    v = (cos(radians(deg + .37)), sin(radians(deg + .37)))
    n, w = reflexions(A, v)
    # coordonnées p, q du rayon : p vers les distances croissantes à M1, q à M2
    p, q = (v[0] - v[1]) / sqrt(2), (v[0] + v[1]) / sqrt(2)
    verifie('nombre %d' % deg, n, (p < 0) + (q < 0))
    if n == 2:
        verifie('retour x', w[0], -v[0]); verifie('retour y', w[1], -v[1])

# ---------------------------------------------------------------- O2.2 : lame
e, n, d = 1.0, 1.5, 10.0


def rayon(i):
    r = asin(sin(i) / n)
    return tan(i), -e * (tan(i) - tan(r)), r


for i in (0.0, radians(45)):
    a, b, r = rayon(i)
    print('i = %2.0f° : r = %.3f°, a = %.4f, b = %.4f cm' % (degrees(i), degrees(r), a, b))
    # le rayon sortant part bien de B
    x = d + e
    verifie('B', a * x + b, d * tan(i) + e * tan(r))
    di = radians(2)
    da = di / cos(i) ** 2
    db = e * (cos(i) / (n * cos(r) ** 3) - 1 / cos(i) ** 2) * di
    h = 1e-6
    verifie('da/di', (rayon(i + h)[0] - rayon(i - h)[0]) / (2 * h), da / di, 1e-6)
    verifie('db/di', (rayon(i + h)[1] - rayon(i - h)[1]) / (2 * h), db / di, 1e-6)
    print('   da = %.5f, db = %.5f cm' % (da, db))
    xo = e * (1 - cos(i) ** 3 / (n * cos(r) ** 3))
    yo = e * (n * n - 1) * tan(r) ** 3
    print('   O\' = (%.4f ; %.4f) cm ; astigmatisme : autre foyer (%.4f ; 0)'
          % (xo, yo, e * (1 - (tan(r) / tan(i) if i else 1 / n))))
    verifie('x_O\'', xo, -db / da)
    verifie('y_O\'', yo, a * xo + b)
    a2, b2, _ = rayon(i + 1e-5)
    verifie('limite x', (b - b2) / (a2 - a), xo, 1e-4)
    a2, b2, _ = rayon(i + di)
    print('   intersection exacte pour di = 2° : (%.4f ; %.4f)' % ((b - b2) / (a2 - a), a2 * (b - b2) / (a2 - a) + b2))

# ---------------------------------------------------------------- O2.3 : demi-boule
R, n = 5.0, 1.5
CF = n * R / (n - 1)


def CA(h):
    i = asin(h / R); r = asin(min(1.0, n * sin(i)))
    return R * sin(r) / sin(r - i), i, r


verifie('CF\'', CF, 15.0)
d0 = R / n
print('d0 = %.4f cm' % d0)
for h in (0.5, 1.0, 1.5, 2.0):
    ca, i, r = CA(h)
    I = (R * cos(i), R * sin(i))
    verifie('CA\' géométrie', I[0] + I[1] / tan(r - i), ca)
    print('d = %.1f : i = %.3f°, r = %.3f°, CA\' = %.3f cm (développement : %.3f)'
          % (h, degrees(i), degrees(r), ca, CF * (1 - n * i * i / 2)))
for i in (1e-2, 5e-3):
    ca = R * sin(asin(n * sin(i))) / sin(asin(n * sin(i)) - i)
    verifie('ordre 2', (CF - ca) / i ** 2, n * n * R / (2 * (n - 1)), 2e-3)
im = asin(1 / n)
CAm = R / cos(im)
verifie('CA\' limite', CAm, n * R / sqrt(n * n - 1))
AFm = CF - CAm
print('CA\'min = %.4f, A\'F\'max = %.4f cm' % (CAm, AFm))


def y_ecran(h, x):
    """Ordonnée, sur l'écran d'abscisse x, du rayon de hauteur h (au-delà de la lentille)."""
    ca, i, r = CA(h)
    return (ca - x) * tan(r - i)


N = 20000
for nom, x in (('F\'', CF), ('A\' marginal', CAm), ('milieu', CF - AFm / 2)):
    ys = [y_ecran(d0 * k / N * .999999, x) for k in range(1, N + 1)]
    print('écran en %s (x = %.3f) : rayon de la tache %.3f cm ; anneau caustique %.3f cm'
          % (nom, x, max(map(abs, ys)), max(0.0, max(ys))))

# ---------------------------------------------------------------- O2.4 : plans principaux, gamma = 2
def image_systeme(P, xH, xHp, f):
    """Image d'un point par un système centré dans l'air : plans principaux xH, xHp, focale f."""
    x, y = P
    p = x - xH                      # position algébrique de l'objet à partir de H
    pp = 1 / (1 / f + 1 / p)
    return (xHp + pp, y * pp / p)


for xH, xHp, f in ((6.0, -6.0, 40.0), (-3.0, 5.0, 12.0), (0.0, 0.0, 7.0)):
    xF, xFp = xH - f, xHp + f
    xP = (xF + xH) / 2
    Qp = image_systeme((xP, 1.0), xH, xHp, f)
    verifie('gamma', Qp[1], 2.0)
    verifie("H'P'", Qp[0] - xHp, -(xFp - xHp))
    verifie('plan principal', image_systeme((xH + 1e-9, 3.0), xH, xHp, f)[1], 3.0, 1e-6)

# ---------------------------------------------------------------- O2.5 : périscope
h = 34.0


def p1(P):          # miroir M1 : droite y = x + h
    return (P[1] - h, P[0] + h)


def p2(P):          # miroir M2 : droite y = x
    return (P[1], P[0])


for P in ((34.0, 22.0), (42.0, 34.0), (5.0, -3.0)):
    Q = p2(p1(P))
    verifie('périscope x', Q[0], P[0] + h)
    verifie('périscope y', Q[1], P[1] - h)

print('%d contrôles réussis, %d échecs' % (ok, ko))
