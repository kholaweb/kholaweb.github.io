"""Contrôle des résultats des exercices O3.1, O3.3 et O3.4 (optique paraxiale)."""
import math

ok = ko = 0


def verifie(nom, a, b, tol=1e-9):
    global ok, ko
    if abs(a - b) <= tol * max(1.0, abs(b)):
        ok += 1
    else:
        ko += 1
        print('ÉCHEC', nom, a, b)


def droite(p, pente, x):
    return p[1] + pente * (x - p[0])


def reflechi(rayon, S, C, sens):
    """Rayon (point, pente) réfléchi par le miroir plan représentatif en S, de centre C (paraxial)."""
    p, m = rayon
    y = droite(p, m, S)
    return ((S, y), -m + 2 * y / (S - C))


def image(point, pentes, miroirs):
    """Intersection, après les miroirs successifs, de deux rayons issus du point."""
    r = [(point, m) for m in pentes]
    for S, C in miroirs:
        r = [reflechi(x, S, C, 1) for x in r]
    (p, a), (q, b) = r
    x = (q[1] - p[1] + a * p[0] - b * q[0]) / (a - b)
    return (x, droite(p, a, x))


# ---------------------------------------------------------------- O3.1
a = 4.0
R1, R2 = 12 * a / 5, a / 2
verifie('O3.1 R1', R1, 9.6)
S1, S2 = a, 0.0                      # axe orienté dans le sens de la lumière incidente
M1, M2 = (S1, S1 - R1), (S2, S2 - R2)
# étoile : faisceau parallèle de pente u
u = .001
r = [((0.0, h), u) for h in (.3, -.2)]
r1 = [reflechi(x, *M1, 1) for x in r]
def croise(r):
    (p, m), (q, n) = r
    x = (q[1] - p[1] + m * p[0] - n * q[0]) / (m - n)
    return (x, droite(p, m, x))
B1 = croise(r1)
B2 = croise([reflechi(x, *M2, 1) for x in r1])
verifie('O3.1 foyer de M1', S1 - B1[0], R1 / 2, 1e-6)
verifie('O3.1 image finale dans le plan de S1', B2[0], S1, 1e-6)
verifie('O3.1 grandissement +5', B2[1] / B1[1], 5, 1e-6)
F = R1 * (2 * a + R2) / (2 * (R1 - 2 * a - R2))
verifie('O3.1 foyer objet', F, -120)
P = (S1 + F, 0.0)
s = [reflechi(reflechi((P, m), *M1, 1), *M2, 1) for m in (.002, -.001)]
verifie('O3.1 faisceau émergent parallèle', s[0][1], s[1][1] * (s[0][1] / s[1][1]) if s[1][1] else 0)
verifie('O3.1 pentes égales à incidence nulle', (s[0][1] / .002) - (s[1][1] / -.001), 0, 1e-6)

# ---------------------------------------------------------------- O3.3
R1, a = 8.7, 4.0
R2 = R1 - a
M1, M2 = (R1, 0.0), (R2, 0.0)        # O à l'origine, axe orienté de O vers S1
p = R1 * R2 / (R2 - 2 * a)
verifie('O3.3 OA', p, -12.39, 1e-3)
B = image((p, .01), (.001, -.002), (M1, M2))
verifie('O3.3 image dans le plan de S1', B[0], R1)
verifie('O3.3 grandissement', B[1] / .01, -.702, 1e-3)
verifie('O3.3 grandissement formule', B[1] / .01, R1 / p)
verifie('O3.3 focale', R1 * R2 / (2 * a), 5.111, 1e-3)
for q in (-30.0, -7.0, 15.0):
    B = image((q, .01), (.001, -.002), (M1, M2))
    verifie('O3.3 conjugaison %s' % q, 1 / B[0] - 1 / q, 2 * (1 / R2 - 1 / R1), 1e-6)
    verifie('O3.3 grandissement %s' % q, B[1] / .01, B[0] / q, 1e-6)

# ---------------------------------------------------------------- O3.4
K, X2, R = .24, -58.0, 40.0
y = lambda x: K * (x - X2)
for C in (-R, R):
    S = 0.0
    refl = reflechi(((X2, 0.0), K), S, C, 1)
    v = lambda x: droite(refl[0], refl[1], x)
    verifie('O3.4 1 prime dans le plan focal %s' % C, v(C / 2), K * (C / 2 - C))
    B3 = image((C, y(C)), (.01, -.02), ((S, C),))
    verifie('O3.4 3 prime x %s' % C, B3[0], C)
    verifie('O3.4 3 prime symétrique %s' % C, B3[1], -y(C))
    verifie('O3.4 3 prime sur le rayon réfléchi %s' % C, v(C), B3[1])
    s = [reflechi(((C / 2, y(C / 2)), m), S, C, 1)[1] for m in (.01, -.02)]
    verifie('O3.4 4 prime à l’infini %s' % C, s[0], s[1])
    verifie('O3.4 direction de 4 prime %s' % C, s[0], refl[1])

print(ok, 'vérifications réussies,', ko, 'en échec')
