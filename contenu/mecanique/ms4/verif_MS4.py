"""Contrôle numérique des résultats de MS4.1 à MS4.4 (simulations avec frottement)."""
import math, random, sys

nb = ko = 0


def ctrl(cond, texte):
    global nb, ko
    nb += 1
    if not cond:
        ko += 1
        if ko < 20:
            print('ECHEC', texte)


def proche(a, b, tol=1e-9):
    return abs(a - b) <= tol * max(1.0, abs(a), abs(b))


random.seed(4)
g = 9.8

# ── MS4.1 : règle sur deux doigts ───────────────────────────────────────
for _ in range(200):
    x1, x2 = random.uniform(.01, 1), random.uniform(.01, 1)
    N1, N2 = g * x2 / (x1 + x2), g * x1 / (x1 + x2)
    ctrl(proche(N1 + N2, g) and proche(N1 * x1, N2 * x2), 'réactions')
    fs = random.uniform(.1, 1.0); fd = fs * random.uniform(.05, .99); a = random.uniform(.05, .6)
    a2 = fd * a / fs
    acc = fd * g * (a2 - a) / (a + a2)
    ctrl(proche(acc, -fd * g * (fs - fd) / (fs + fd)), 'accélération')
acc = -.3 * g * .2 / .8
ctrl(proche(acc, -.735), 'valeur -0,735')
tau = .01 / abs(acc)
ctrl(round(tau * 1000) == 14, 'tau = 14 ms : %r' % tau)
ctrl(.01 * tau < .00015, 'déplacement du doigt')


def regle(fs, fd, a, b, v, dt=2e-5, fin=None):
    """Intègre le mouvement de la règle, avec adhérence et glissement sur chaque doigt."""
    d1, d2 = 0.0, a + b      # abscisses des doigts (x1 = a, x2 = b)
    X, V = a, 0.0            # abscisse de G, vitesse de la règle
    t = 0.0
    prises = []
    colle = 1
    while d2 - d1 > fin:
        x1, x2 = X - d1, d2 - X
        N1, N2 = g * x2 / (x1 + x2), g * x1 / (x1 + x2)
        if colle == 1:       # fixe sur (1), glisse sur (2)
            V = 0.0
            if fd * N2 > fs * N1:
                prises.append((x1, x2)); colle = 0
        elif colle == 2:     # entraînée par (2), glisse sur (1)
            V = -v
            if fd * N1 > fs * N2:
                prises.append((x1, x2)); colle = 0
        if colle == 0:
            F = (fd * N1 if V < 0 else 0) - (fd * N2 if V > -v else 0)
            V2 = V + F * dt
            if prises and len(prises) % 2 == 1 and V2 <= -v:
                V, colle = -v, 2
            elif prises and len(prises) % 2 == 0 and V2 >= 0:
                V, colle = 0.0, 1
            else:
                V = V2
        X += V * dt; d2 -= v * dt; t += dt
        if t > 1000:
            break
    return prises, X - d1, d2 - d1


prises, x1f, ecart = regle(.5, .3, .30, .40, .01, fin=.004)
r = .3 / .5
ctrl(len(prises) >= 5, 'nombre de phases : %d' % len(prises))
for i, (x1, x2) in enumerate(prises[:5]):
    attendu = .30 * r ** (i + 1)
    obtenu = x2 if i % 2 == 0 else x1
    ctrl(abs(obtenu - attendu) < 4e-4, 'phase %d : %.5f au lieu de %.5f' % (i, obtenu, attendu))
ctrl(x1f < .004 and ecart <= .0041, 'les doigts se rejoignent sous G : %r %r' % (x1f, ecart))

# ── MS4.2 : assiette et nappe ───────────────────────────────────────────
M, m, R, r, f, g2 = .4, .05, .25, .05, .2, 10.0
al = 6 * (r + R) / .1 ** 3 + 3 * f * M * g2 / (m * .1)
ctrl(proche(al, 2280), 'alpha modèle 1 : %r' % al)
ctrl(proche(-M * f * g2 * .01 / (2 * m) + al * .001 / 6, R + r), 'x_n(tau) = R + r')
ctrl(proche(f * g2 * .01 / 2, .01), 'assiette 1 cm')
ctrl(11.3 < m * al * .1 < 11.5, 'force 11 N')
ctrl(9.7 < -f * g2 * M * .1 / m + al * .01 / 2 < 9.9, 'vitesse de la nappe')
ctrl(13.5e-3 < 2 * f * g2 * M / (m * al) < 14.5e-3, 'recul pendant 14 ms')
al = 6 * (R + r) / .1 ** 3
t1 = f * g2 * (M + m) / (al * m)
ctrl(proche(al, 1800) and proche(t1, .01), 'alpha 1800, t1 10 ms')
x1 = m * al * t1 ** 3 / (6 * (M + m)); v1 = m * al * t1 ** 2 / (2 * (M + m))
ctrl(proche(x1, f ** 3 * g2 ** 3 * (M + m) ** 2 / (6 * al ** 2 * m ** 2)), 'x(t1)')
ctrl(proche(v1, f ** 2 * g2 ** 2 * (M + m) / (2 * al * m)), 'v(t1)')
ctrl(32e-6 < x1 < 34e-6 and proche(v1, .01), '33 µm et 1 cm/s')
ctrl(round((x1 + v1 * .1 + f * g2 * .01 / 2) * 1000) == 11, 'assiette 1,1 cm')
ctrl(9.8 < m * al * (t1 + .1) < 10.0, 'force finale 9,9 N')
dt = 1e-6
t = xa = va = xn = vn = 0.0
while xn - xa < R + r:
    F = m * al * t
    colle = (va == vn and M * F / (M + m) <= f * M * g2)
    if colle:
        aa = an = F / (M + m)
    else:
        aa, an = f * g2, (F - f * M * g2) / m
    va += aa * dt; vn += an * dt; xa += va * dt; xn += vn * dt; t += dt
    if colle:
        vn = va; xn = xa
ctrl(abs(t - .11) < 1e-4 and abs(xa - .011033) < 5e-5, 'simulation nappe : %r %r' % (t, xa))

# ── MS4.3 : fixe-glisse ─────────────────────────────────────────────────
for essai in range(40):
    M = random.uniform(.1, 2); k = random.uniform(5, 200); fs = random.uniform(.2, .9)
    fd = fs * (1.0 if essai == 0 else random.uniform(.1, .95)); u = random.uniform(.005, .3)
    w = math.sqrt(k / M); X0 = fd * M * g / k; X1 = fs * M * g / k
    t1 = X1 / u
    A = math.hypot(X1 - X0, u / w)
    phi = math.atan2(u / w, X1 - X0)
    T = (math.pi + 2 * phi) / w
    X = lambda s: X0 + (X1 - X0) * math.cos(w * s) + u / w * math.sin(w * s)
    Xp = lambda s: -(X1 - X0) * w * math.sin(w * s) + u * math.cos(w * s)
    ctrl(proche(X(0), X1) and proche(Xp(0), u), 'conditions initiales')
    ctrl(proche(X(.3 * T), X0 + A * math.cos(w * .3 * T - phi)), 'forme en phase')
    ctrl(proche(Xp(T), u, 1e-7), 'vitesse nulle à t2')
    ctrl(proche(X(T), (2 * fd - fs) * M * g / k, 1e-7), 'X(t2)')
    ctrl(all(u - Xp(T * i / 400) >= -1e-9 for i in range(401)), 'le bloc ne recule pas')
    ctrl(abs(k * X(T)) <= fs * M * g * (1 + 1e-9), 'le bloc reste immobile')
    tau = (X1 - X(T)) / u
    ctrl(proche(tau, 2 * (fs - fd) * M * g / (k * u), 1e-7), 'durée d’immobilité')
    # intégration directe avec adhérence sur deux cycles
    dt = min(2e-4, .002 / w)
    t = x = v = 0.0
    arrets, departs = [], []
    colle = True
    while t < t1 + 2 * (T + tau) + .01 and len(arrets) < 2:
        Xc = u * t - x
        if colle:
            if k * Xc > fs * M * g * (1 + 1e-12):
                colle = False; departs.append((t, Xc))
        if not colle:
            v2 = v + (k * Xc - fd * M * g) / M * dt
            if v2 <= 0 and len(departs) > len(arrets):
                v, colle = 0.0, True; arrets.append((t, Xc))
            else:
                v = v2
        x += v * dt; t += dt
    if fs > fd * 1.3 and arrets:
        ctrl(abs(arrets[0][0] - t1 - T) < 20 * dt, 't2 simulé')
        ctrl(abs(arrets[0][1] - X(T)) < .02 * A, 'X(t2) simulé')
        if len(departs) > 1:
            ctrl(abs(departs[1][0] - arrets[0][0] - tau) < 20 * dt + .02 * tau, 'durée simulée')

# limite k infinie : la vitesse du bloc oscille toujours entre 0 et 2u
for k in (1e6, 1e8):
    M, fs, fd, u = 1.0, .5, .3, .01
    w = math.sqrt(k / M); d = (fs - fd) * M * g / k
    A = math.hypot(d, u / w); phi = math.atan2(u / w, d); T = (math.pi + 2 * phi) / w
    V = [u + A * w * math.sin(w * T * i / 2000 - phi) for i in range(2001)]
    ctrl(abs(min(V)) < .03 * u and abs(max(V) - 2 * u) < .03 * u, 'vitesse, k = %g : %r %r' % (k, min(V), max(V)))

# ── MS4.4 : entraînement par frottement ─────────────────────────────────
f, w, X1, g3, m = .1, 4 * math.pi, .02, 9.81, 1.0
rho = X1 * w * w / (f * g3)
ctrl(rho > math.sqrt(1 + math.pi ** 2 / 4), 'valeurs de la figure')
ctrl(abs(f * g3 * math.pi / (2 * w) - .1226) < 2e-3, 'amplitude de v2')
ctrl(abs(math.sqrt(1 + math.pi ** 2 / 4) - 1.862) < 1e-3, '1,86')


def bande(X1, duree=12.0, dt=2e-5):
    """Vitesse de S2 sur un support oscillant ; renvoie les mesures de la dernière période."""
    T = 2 * math.pi / w
    t, v2 = 0.0, 0.0
    W = colle_t = tot = 0.0
    vmax = 0.0
    while t < duree:
        v1 = -X1 * w * math.sin(w * t)
        a1 = -X1 * w * w * math.cos(w * t)
        rel = v2 - v1
        if rel == 0.0 and abs(a1) <= f * g3:
            v2n = -X1 * w * math.sin(w * (t + dt))
            T2 = m * a1
        else:
            s = math.copysign(1.0, rel) if rel else -math.copysign(1.0, a1)
            v2n = v2 - s * f * g3 * dt
            v1n = -X1 * w * math.sin(w * (t + dt))
            if rel and (v2n - v1n) * rel < 0:
                v2n = v1n
            T2 = -s * f * m * g3
        if t >= duree - T:
            tot += dt
            W += T2 * (v2 - v1) * dt
            vmax = max(vmax, abs(v2))
            if rel == 0.0 and abs(a1) <= f * g3:
                colle_t += dt
        v2 = v2n; t += dt
    return -W / tot, vmax, colle_t / tot


for X1 in (.0125, .02, .04, .1):
    P, vmax, colle = bande(X1)
    s = math.pi * f * g3 / (2 * w * w * X1)
    attendu = 2 / math.pi * f * m * g3 * X1 * w * math.sqrt(1 - s * s)
    ctrl(colle < .005, 'pas d’adhérence pour X1 = %g : %r' % (X1, colle))
    ctrl(abs(P - attendu) < .01 * attendu, 'puissance X1 = %g : %r %r' % (X1, P, attendu))
    ctrl(abs(vmax - math.pi * f * g3 / (2 * w)) < .01 * vmax, 'amplitude X1 = %g' % X1)
# entre pi/2 et 1,86 : adhérence (le corrigé d'origine annonçait le contraire)
X1 = 1.70 * f * g3 / w ** 2
ctrl(bande(X1)[2] > .03, 'adhérence à 1,70 fg/w² : %r' % bande(X1)[2])
X1 = 1.95 * f * g3 / w ** 2
ctrl(bande(X1)[2] < .005, 'glissement permanent à 1,95 fg/w²')

print('%d contrôles, %d échecs' % (nb, ko))
sys.exit(1 if ko else 0)
