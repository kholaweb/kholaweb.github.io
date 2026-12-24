"""Contrôle des résultats des exercices O6.1 à O6.4."""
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


sinc = lambda u: 1.0 if abs(u) < 1e-12 else math.sin(u) / u

# O6.1 (mm)
lam, f = .55e-3, 2000.0
a = lam * f / 1.10
l = a / 4
verifie('O6.1 a', a, 1.0); verifie('O6.1 l', l, .25)
for x in (.3, 1.7, 5.2):
    th = x / f
    A = sum(quad(lambda X: cmath.exp(-2j * math.pi * X * th / lam), c - l / 2, c + l / 2, 2000) for c in (-a / 2, a / 2))
    verifie('O6.1 intensité', abs(A / (2 * l)) ** 2, (math.cos(math.pi * x / 1.1) * sinc(math.pi * x / 4.4)) ** 2, 1e-6)
u = .8
verifie('O6.1 fentes jointives', math.cos(u) * sinc(u), sinc(2 * u))
# O6.2
N, a, l, lam = 5, 3.0, 1.0, .6
for s in (.03, .11, .27):
    A = sum(quad(lambda x: cmath.exp(2j * math.pi * x * s / lam), k * a - l / 2, k * a + l / 2, 2000) for k in range(N))
    u, g = math.pi * l * s / lam, a / l
    f_ = l * sinc(u) * math.sin(N * g * u) / math.sin(g * u) * cmath.exp(1j * (N - 1) * g * u)
    verifie('O6.2 partie réelle', A.real, f_.real, 1e-6); verifie('O6.2 partie imaginaire', A.imag, f_.imag, 1e-6)
# O6.3
for u in (.7, 3.0, 8.0):
    A = quad(lambda s: s * math.cos(u * s), 0, 1)
    verifie('O6.3 amplitude', A, sinc(u) - .5 * sinc(u / 2) ** 2, 1e-7)
g = lambda u: sinc(u) - .5 * sinc(u / 2) ** 2
verifie('O6.3 premier zéro', g(2.3311), 0, 1e-4); verifie('O6.3 second zéro', g(2 * math.pi), 0)
verifie('O6.3 pas d’autre zéro avant', sum(1 for k in range(1, 6283) if g(k / 1000) * g((k + 1) / 1000) < 0), 1)
# O6.4
for u in (.4, 2.0, 7.0):
    A = quad(lambda x: math.cos(math.pi * x) * math.cos(2 * u * x), -.5, .5)
    verifie('O6.4 amplitude', A, 2 / math.pi * math.cos(u) / (1 - 4 * u * u / math.pi ** 2), 1e-7)
r = lambda n: 1 / (4 * (n + 1) ** 2 - 1) ** 2
verifie('O6.4 rang 4', min(range(1, 12), key=lambda n: abs(math.log(r(n) / 1e-4))), 4)
fu = lambda u: (math.cos(u) / (1 - 4 * u * u / math.pi ** 2)) ** 2
verifie('O6.4 premier secondaire (%)', 100 * max(fu(4.75 + k / 1000) for k in range(3000)), .50, 5e-2)
verifie('O6.4 secondaire sans filtre (%)', 100 * max(sinc(3.2 + k / 1000) ** 2 for k in range(3000)), 4.72, 1e-3)

print(ok, 'vérifications réussies,', ko, 'en échec')
