"""Contrôle des résultats de M4.9 et M4.12 (intégrations numériques)."""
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


# ── M4.9 : le plateau ne fait que pousser l'objet
k, M, m, b, g = 200.0, .200, .050, .050, 9.81
d = (M + m) * g / k
vo = math.sqrt(k * (b * b - d * d) / (M + m))
h = vo * vo / (2 * g)
Zm = math.sqrt((M * g / k) ** 2 + M * vo * vo / k)
eta = m / (M + m) * (1 - d * d / b ** 2)
v('9 d', d, .012, 3e-2); v('9 vo', vo, 1.4, 3e-2); v('9 h', h, .096); v('9 Zm', Zm, .044, 2e-2); v('9 eta', eta, .19, 2e-2)
dt = 1e-6
z, u, t = -d - b, 0.0, 0.0
while True:                                   # ensemble
    acc = -k * (z + d) / (M + m)
    R = m * (g + acc)
    if R <= 0:
        break
    u += acc * dt; z += u * dt; t += dt
v('9 cote d’envol', z, 0, 1e-4, True); v('9 vitesse simulée', u, vo, 1e-3)
za, ua, zp, up = z, u, z, u
haut, zmin, zmax, tt = z, z, z, 0.0
while tt < 2 * math.pi * math.sqrt(M / k):
    ua -= g * dt; za += ua * dt
    up += (-k * zp / M - g) * dt; zp += up * dt
    haut = max(haut, za); zmin = min(zmin, zp); zmax = max(zmax, zp); tt += dt
    if ua > 0:
        assert za >= zp - 1e-9                 # le plateau ne rattrape pas l'objet à la montée
v('9 h simulé', haut, h, 1e-3); v('9 amplitude simulée', (zmax - zmin) / 2, Zm, 1e-3)
v('9 centre', (zmax + zmin) / 2, -M * g / k, 1e-3)
v('9 eta cinétique', (m * vo * vo / 2) / (k * b * b / 2), eta, 1e-9)

# ── M4.12
m, x0, a, T, g = .200, .100, .008, .50, 9.81
w = 2 * math.pi / T
k = m * w * w
f = a * w * w / g
v('12 wo', w, 12.6, 5e-3); v('12 k', k, 32, 2e-2); v('12 f', f, .13)
x, u, t, L, h = x0, 0.0, 0.0, 0.0, 1e-5
arrets = []
while True:
    if u == 0.0:
        if abs(k * x) <= f * m * g:
            break
        s = -1.0 if x > 0 else 1.0
    else:
        s = 1.0 if u > 0 else -1.0
    um = u + (-k * x - s * f * m * g) / m * h / 2
    x2 = x + um * h
    u2 = um + (-k * x2 - s * f * m * g) / m * h / 2
    if u != 0.0 and u2 * u <= 0:
        u2 = 0.0; arrets.append(x2)
    L += abs(x2 - x); x, u, t = x2, u2, t + h
v('12 nombre', len(arrets), 6, 0, True)
for n, q in enumerate(arrets, 1):
    v('12 x%d' % n, q, (-1) ** n * (x0 - 2 * n * a), 2e-4, True)
v('12 tf', t, 1.5, 1e-3); v('12 xf', x, .004, 2e-4, True)
v('12 Q', .5 * k * (x0 ** 2 - x ** 2), .16, 2e-2); v('12 parcours', L, .624, 1e-3)
v('12 Q=fmgL', f * m * g * L, .5 * k * (x0 ** 2 - x ** 2), 2e-3)
print(OK, 'contrôles réussis,', KO, 'échec(s)')
