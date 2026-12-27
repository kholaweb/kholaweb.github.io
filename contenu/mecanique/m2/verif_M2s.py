"""Contrôle des résultats de M2.13 et M2.16 (intégrations numériques)."""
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


def rk4(f, t, y, h):
    k1 = f(t, y)
    k2 = f(t + h / 2, [a + h / 2 * b for a, b in zip(y, k1)])
    k3 = f(t + h / 2, [a + h / 2 * b for a, b in zip(y, k2)])
    k4 = f(t + h, [a + h * b for a, b in zip(y, k3)])
    return [a + h / 6 * (p + 2 * q + 2 * r + s) for a, p, q, r, s in zip(y, k1, k2, k3, k4)]


# ── M2.13
H, r0, g, M, ma, Vm, C = 8000.0, 1.2, 9.81, 3.0, 3.6, 24.0, .45
V0 = ma / r0
S0 = math.pi * (3 * V0 / (4 * math.pi)) ** (2 / 3)
v0 = math.sqrt(2 * (ma - M) * g / (C * r0 * S0))
z1 = H * math.log(Vm / V0)
t1 = 6 * H / v0 * (1 - math.exp(-z1 / (6 * H)))
ze = H * math.log(r0 * Vm / M)
T = 2 * math.pi * math.sqrt(H / g)
v('13 v0', v0, 2.9, 2e-2); v('13 z1', z1, 17e3, 3e-2); v('13 t1', t1, 4.8e3); v('13 ze', ze, 18e3, 2e-2); v('13 T', T, 1.8e2, 2e-2)
v('13 ze bis', z1 + H * math.log(ma / M), ze, 1e-9)


def f13(t, y):
    z, w = y
    rho = r0 * math.exp(-z / H)
    V = min(V0 * math.exp(z / H), Vm)
    S = math.pi * (3 * V / (4 * math.pi)) ** (2 / 3)
    return [w, (rho * V - M) * g / M - .5 * C * rho * S * w * abs(w) / M]


y, t, h = [0.0, 0.0], 0.0, .05
while y[0] < z1:
    y = rk4(f13, t, y, h); t += h
v('13 durée simulée', t, t1, 3e-3)
v('13 vitesse en z1', y[1], v0 * math.exp(z1 / (6 * H)), 3e-3)
v('13 acc', y[1] ** 2 / (6 * H), 4e-4, 4e-4, True)
# petites oscillations sans traînée
C_ = C; C = 0.0
y, t, h = [ze + 50, 0.0], 0.0, .02
prec, passages = y[0] - ze, []
while len(passages) < 3:
    y = rk4(f13, t, y, h); t += h
    if prec * (y[0] - ze) < 0:
        passages.append(t)
    prec = y[0] - ze
v('13 période simulée', passages[2] - passages[0], T, 2e-3)
C = C_

# ── M2.16
m, k, f, g = .20, 20.0, .30, 9.81
w, a = math.sqrt(k / m), f * m * g / k
v('16 a', a, .029, 2e-2); v('16 aw', a * w, .29, 2e-2)
v('16 P rapide', f * m * g * .50, .29, 2e-2); v('16 P lent', f * m * g * .10, .059, 2e-2); v('16 amp lent', .10 / w, .010)


def simule(vt, duree, h=2e-5):
    """Frottement de Coulomb sur le tapis, f statique = f de glissement."""
    x, u, t, hist = 0.0, 0.0, 0.0, []
    while t < duree:
        if abs(u - vt) < 1e-12 and abs(k * x) <= f * m * g:
            x += vt * h; F = k * x
        else:
            s = 1.0 if u <= vt else -1.0
            F = s * f * m * g
            u2 = u + (F - k * x) / m * h
            if (u - vt) * (u2 - vt) < 0:
                u2 = vt
            x += (u + u2) / 2 * h; u = u2
        t += h
        hist.append((t, x, u, F))
    return hist


for vt in (.50, .10):
    hist = simule(vt, 3.0)
    fin = [q for q in hist if q[0] > 1.5]
    xs = [q[1] for q in fin]
    amp = (max(xs) - min(xs)) / 2
    v('16 amplitude %g' % vt, amp, a if vt > a * w else vt / w, 1e-2)
    v('16 centre %g' % vt, (max(xs) + min(xs)) / 2, a, 1e-2)
    n = int(round(2 * math.pi / w / 2e-5))
    P = sum(q[3] * vt for q in hist[-n:]) / n
    v('16 puissance %g' % vt, P, f * m * g * vt, 1e-2)
vt = .10
t1 = math.asin(vt / (a * w)) / w
x1 = a - math.sqrt(a * a - (vt / w) ** 2)
hist = simule(vt, t1 + .001)
i = next(i for i, q in enumerate(hist) if abs(q[2] - vt) < 1e-12)
v('16 t1', hist[i][0], t1, 3e-3); v('16 x1', hist[i][1], x1, 1e-2)
print(OK, 'contrôles réussis,', KO, 'échec(s)')
