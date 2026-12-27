"""Contrôle des résultats de M6.10."""
import math

OK = KO = 0


def v(nom, calc, attendu, tol=1e-2, absolu=False):
    global OK, KO
    ecart = abs(calc - attendu) if absolu or attendu == 0 else abs(calc / attendu - 1)
    if ecart <= tol:
        OK += 1
    else:
        KO += 1
        print('ÉCHEC', nom, calc, attendu)


m, M, l, T0, r, D, G, g, RT = .72, 160.0, 1.80, 420.0, .20, 5.0, 6.67e-11, 9.81, 6.37e6
pi = math.pi
C = 2 * pi * pi * m * l * l / T0 ** 2
th = G * M * T0 ** 2 / (2 * pi * pi * r * r * l)
F = G * M * m / r ** 2
v('C', C, 2.6e-4); v('θ', th, 1.3e-3, 2e-2); v('θ bis', F * l / C, th, 1e-9)
v('période', 2 * pi * math.sqrt(m * l * l / 2 / C), T0, 1e-9)
v('F', F, 1.9e-7, 2e-2); v('masse équivalente', F / g, 2.0e-8, 3e-2)
v('spot', 4 * th * D, .026, 3e-2); v('déplacement boule', th * l, .0024, 2e-2)
eps = r ** 3 / (r * r + l * l) ** 1.5
v('ε', eps, 1.3e-3, 5e-2)


def moment(x, y):
    """Moment en O de l'attraction de la grosse boule (l/2, r) sur une petite boule en (x, y)."""
    dx, dy = l / 2 - x, r - y
    d3 = math.hypot(dx, dy) ** 3
    return x * G * M * m * dy / d3 - y * G * M * m * dx / d3


v('ε vectoriel', (moment(l / 2, 0) + moment(-l / 2, 0)) / moment(l / 2, 0), 1 - eps, 1e-9)
v('ρ', 3 * g / (4 * pi * G * RT), 5.5e3)
print(OK, 'contrôles réussis,', KO, 'échec(s)')
