"""Contrôle des résultats de M7.14 et M7.15 (intégrations numériques)."""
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


def orbite(mu, x, y, u, w, dt, fin, pousse=0.0):
    """RK4 à pas proportionnel à r^1.5 ; rend l'état final et les cumuls."""
    def f(s):
        x, y, u, w = s
        r = math.hypot(x, y); vit = math.hypot(u, w)
        k = -mu / r ** 3
        return (u, w, k * x + pousse * u / vit, k * y + pousse * w / vit)
    s, t, angle = (x, y, u, w), 0.0, 0.0
    while True:
        r = math.hypot(s[0], s[1])
        h = dt * math.sqrt(r ** 3 / mu)
        a = f(s); b = f([p + h / 2 * q for p, q in zip(s, a)])
        c = f([p + h / 2 * q for p, q in zip(s, b)]); d = f([p + h * q for p, q in zip(s, c)])
        n = tuple(p + h / 6 * (i + 2 * j + 2 * k + l) for p, i, j, k, l in zip(s, a, b, c, d))
        angle += math.atan2(s[0] * n[1] - s[1] * n[0], s[0] * n[0] + s[1] * n[1])
        s, t = n, t + h
        if fin(s):
            return s, t, angle


# ── M7.14
mu, m, F, r1, r2 = 3.99e14, 1500.0, .30, 6.770e6, 4.216e7
v1, v2 = math.sqrt(mu / r1), math.sqrt(mu / r2)
tau = m * (v1 - v2) / F
n = m * (v1 ** 4 - v2 ** 4) / (8 * math.pi * mu * F)
a = (r1 + r2) / 2
vP = math.sqrt(mu * (2 / r1 - 1 / a)); vA = vP * r1 / r2
dvc = vP - v1 + v2 - vA
tc = math.pi * math.sqrt(a ** 3 / mu)
mi = m * (1 - math.exp(-(v1 - v2) / 30e3)); mc = m * (1 - math.exp(-dvc / 3e3))
v('14 v1', v1, 7680, 2e-3); v('14 v2', v2, 3080, 3e-3); v('14 τ', tau, 2.3e7); v('14 jours', tau / 86400, 266, 3e-3)
v('14 tours', n, 1.7e3, 1e-2); v('14 vP', vP, 10080, 2e-3); v('14 vA', vA, 1620, 3e-3); v('14 Δvc', dvc, 3860, 3e-3)
v('14 τc', tc / 3600, 5.3); v('14 ionique', mi, 210, 2e-2); v('14 chimique', mc, 1100, 2e-2)
v('14 Δv ionique', v1 - v2, 4600, 3e-3); v('14 économie', mc - mi, 900, 5e-2)
s, t, ang = orbite(mu, r1, 0.0, 0.0, v1, 2 * math.pi / 60, lambda s: math.hypot(s[0], s[1]) >= r2, F / m)
v('14 durée simulée', t, tau, 5e-3); v('14 tours simulés', ang / (2 * math.pi), n, 5e-3)
v('14 vitesse simulée', math.hypot(s[2], s[3]), v2, 3e-3)

# ── M7.15
muS, muT, muM = 1.327e20, 3.986e14, 4.283e13
RT, RM, ro, rp = 1.496e11, 2.279e11, 6.670e6, 3.690e6
VT, VM = math.sqrt(muS / RT), math.sqrt(muS / RM)
a = (RT + RM) / 2
VP = math.sqrt(muS * (2 / RT - 1 / a)); VA = VP * RT / RM
vi, vi2 = VP - VT, VM - VA
vc = math.sqrt(muT / ro); vo = math.sqrt(vi ** 2 + 2 * muT / ro); vlib = math.sqrt(2 * muT / ro)
vp = math.sqrt(vi2 ** 2 + 2 * muM / rp); vl2 = math.sqrt(2 * muM / rp); vc2 = math.sqrt(muM / rp)
b = rp * vp / vi2
v('15 VT', VT, 29780, 3e-4); v('15 VP', VP, 32730, 3e-4); v('15 v∞', vi, 2940, 3e-3)
v('15 vc', vc, 7730, 2e-3); v('15 vo', vo, 11320, 1e-3); v('15 Δv', vo - vc, 3600, 1e-2); v('15 vlib', vlib, 10930, 1e-3)
v('15 lib - vc', vlib - vc, 3200, 3e-3); v('15 total', vlib - vc + vi, 6100, 1e-2); v('15 surplus', vo - vlib, 390, 1e-2)
v('15 VM', VM, 24130, 3e-4); v('15 VA', VA, 21480, 3e-4); v('15 v∞ Mars', vi2, 2650, 2e-3)
v('15 vp', vp, 5500, 2e-3); v('15 libération', vl2, 4820, 2e-3); v('15 capture', vp - vl2, 680, 1e-2)
v('15 vc Mars', vc2, 3410, 3e-3); v('15 circulaire', vp - vc2, 2100, 1e-2); v('15 b', b, 7.7e6)
v('15 b > 2 rp', float(b > 2 * rp), 1, 0, True)
# hyperbole intégrée depuis le péricentre : vitesse et distance de l'asymptote loin de Mars
s, t, ang = orbite(muM, rp, 0.0, 0.0, vp, 2e-2, lambda s: math.hypot(s[0], s[1]) > 2000 * rp)
r = math.hypot(s[0], s[1])
v('15 vitesse lointaine', math.sqrt(s[2] ** 2 + s[3] ** 2 - 2 * muM / r), vi2, 1e-4)
v('15 b simulé', abs(s[0] * s[3] - s[1] * s[2]) / vi2, b, 1e-4)
print(OK, 'contrôles réussis,', KO, 'échec(s)')
