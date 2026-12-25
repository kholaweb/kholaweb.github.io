# -*- coding: utf-8 -*-
"""Contrôles des corrigés M12.1 et M12.2 : calcul numérique indépendant des formules."""
import random
from math import sqrt

ok = ko = 0


def v(nom, a, b, tol=1e-6):
    global ok, ko
    if abs(a - b) <= tol * (1 + abs(b)):
        ok += 1
    else:
        ko += 1
        print('ÉCHEC', nom, a, b)


def vect(a, b):
    return (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])


def moment(forces, o):
    """Moment en o d'une liste (point, force)."""
    m = [0, 0, 0]
    for p, f in forces:
        c = vect([p[i] - o[i] for i in range(3)], f)
        m = [m[i] + c[i] for i in range(3)]
    return m


def point_appui(F, T, N, m, g, a, c):
    """Abscisse (comptée depuis G) du point d'appui annulant le moment en G,
    obtenue en résolvant numériquement l'équation affine en x_I."""
    def M(x):
        return moment([((0, 0, 0), (0, 0, -m * g)), ((a / 2, 0, c / 2), (F, 0, 0)),
                       ((x, 0, -c / 2), (-T, 0, N))], (0, 0, 0))[1]
    return -M(0) / (M(1) - M(0))


def repos(F, m, g, a, c, f):
    """Vrai si une réaction compatible avec le repos existe."""
    T, N = F, m * g
    return abs(T) <= f * N + 1e-12 and abs(point_appui(F, T, N, m, g, a, c)) <= a / 2 + 1e-12


def rk4(f, y, t, h):
    k1 = f(t, y)
    k2 = f(t + h / 2, [a + h / 2 * b for a, b in zip(y, k1)])
    k3 = f(t + h / 2, [a + h / 2 * b for a, b in zip(y, k2)])
    k4 = f(t + h, [a + h * b for a, b in zip(y, k3)])
    return [a + h / 6 * (b + 2 * c + 2 * d + e) for a, b, c, d, e in zip(y, k1, k2, k3, k4)]


random.seed(12)
cas = {'glisse': 0, 'bascule': 0}
for essai in range(200):
    m, a, c = random.uniform(.2, 8), random.uniform(.1, 2), random.uniform(.1, 2)
    f, g, v0 = random.uniform(.05, 1.4), 9.81, random.uniform(.3, 5)
    # question 1 : dichotomie sur la plus grande force compatible avec le repos
    lo, hi = 0.0, 100 * m * g
    for _ in range(80):
        mil = (lo + hi) / 2
        lo, hi = (mil, hi) if repos(mil, m, g, a, c, f) else (lo, mil)
    v('F_max', lo, m * g * min(f, a / (2 * c)))
    cas['glisse' if f < a / (2 * c) else 'bascule'] += 1
    # question 2 : vitesse constante
    F, N = f * m * g, m * g
    v('x_I à vitesse constante', point_appui(F, F, N, m, g, a, c), f * c)
    assert (f * c <= a / 2) == (f <= a / (2 * c))
    # le moment total est alors nul en tout point (résultante nulle)
    xi = f * c
    fo = [((0, 0, 0), (0, 0, -m * g)), ((a / 2, 0, c / 2), (F, 0, 0)), ((xi, 0, -c / 2), (-F, 0, N))]
    for comp in moment(fo, (random.random(), random.random(), random.random())):
        v('moment nul en un point quelconque', comp, 0, 1e-9)
    # question 3 : freinage intégré numériquement
    v('x_I au freinage', point_appui(0, f * m * g, N, m, g, a, c), f * c / 2)
    t, y, h = 0.0, [0.0, v0], v0 / (f * g) / 400
    while y[1] - f * g * h > 0:
        y = rk4(lambda t, y: [y[1], -f * g], y, t, h)
        t += h
    reste = y[1] / (f * g)
    v('distance de freinage', y[0] + y[1] * reste - f * g * reste ** 2 / 2, v0 ** 2 / (2 * f * g))
    v('énergie', -.5 * m * v0 ** 2, -f * m * g * v0 ** 2 / (2 * f * g))


# M12.2 : les deux phases intégrées numériquement, tension obtenue en résolvant le système
for essai in range(200):
    m, h, g = random.uniform(.1, 5), random.uniform(.1, 2), 9.81
    f = random.uniform(.05, .9)
    # inconnues (a, F) : m a = F - f m g ; m a = m g - F
    F = (m * g + f * m * g) / 2
    acc = (F - f * m * g) / m
    v('accélération', acc, g * (1 - f) / 2)
    v('équation de B', m * acc, m * g - F)
    t1 = sqrt(2 * h / acc)
    y = [0.0, 0.0]
    for k in range(200):
        y = rk4(lambda t, y: [y[1], acc], y, k * t1 / 200, t1 / 200)
    v('chute de h', y[0], h)
    v('v1²', y[1] ** 2, g * h * (1 - f))
    dt = y[1] / (f * g) / 200
    z = list(y)
    for k in range(199):
        z = rk4(lambda t, y: [y[1], -f * g], z, 0, dt)
    d = z[0] + z[1] ** 2 / (2 * f * g)
    v('coefficient retrouvé', h / (2 * d - h), f)

print('cas traités :', cas)
print('%d contrôles réussis, %d échecs' % (ok, ko))
