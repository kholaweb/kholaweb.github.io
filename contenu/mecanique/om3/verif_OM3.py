"""Contrôles numériques et formels des corrigés OM3.1 à OM3.3."""
import cmath, math
ok = []


def v(nom, cond):
    ok.append(cond)
    if not cond:
        print('ÉCHEC', nom)


# OM3.1 : système des deux conditions résolu pour plusieurs pulsations
Z, s = 408.0, 408.0
for w in (0.1, 2.0, 37.0, 1e3):
    t = 2 * Z / (2 * Z + 1j * w * s)
    r = -1j * w * s / (2 * Z + 1j * w * s)
    v('continuité %g' % w, abs(1 + r - t) < 1e-12)
    v('rfd %g' % w, abs(1j * w * s * t - Z * (1 - r - t)) < 1e-9)
db = lambda w: 20 * math.log10(abs(2 * Z / (2 * Z + 1j * w * s)))
v('wc', abs(2 * Z / s - 2) < 1e-9)
v('-40 dB à 200', abs(db(200) + 40) < .01)
v('-60 dB à 2000', abs(db(2000) + 60) < .01)
fc = 2 / (2 * math.pi)
v('fc = 0,3 Hz', abs(fc - .318) < .001)
a50, a1k = -db(2 * math.pi * 50), -db(2 * math.pi * 1000)
v('44 dB à 50 Hz', round(a50) == 44)
v('70 dB à 1 kHz', round(a1k) == 70)
d = s / 1200
v('d', round(d, 2) == .34)
v('f max', 1.45e3 < 5.0e3 / (10 * d) < 1.55e3)
# OM3.2 : la solution vérifie l'équation en section variable
c, L = 340.0, 0.8
for n in (1, 2, 3):
    k = n * math.pi / L
    w = k * c
    p = lambda x: math.sin(k * x) / x
    h = 1e-4
    for x in (.1, .37, .71):
        p1 = (p(x + h) - p(x - h)) / (2 * h)
        p2 = (p(x + h) - 2 * p(x) + p(x - h)) / h ** 2
        v('équation n=%d' % n, abs(c * c * (p2 + 2 / x * p1) + w * w * p(x)) < 1e-4 * w * w * abs(p(x)) + 50)
    v('p(L)=0', abs(p(L)) < 1e-9)
    v('p fini au sommet', abs(p(1e-7) - k) < 1e-6)
# OM3.3
R, dd, a, cs = 7.0e-2, 1.0e-2, 1.0e-2, 346.0
V0 = 4 * math.pi * R ** 3 / 3
w0 = cs * math.sqrt(math.pi * a * a / (dd * V0))
f0 = w0 / (2 * math.pi)
v('f0', abs(f0 - 257.5) < .5)
v('formule (5)', abs(f0 - cs / (2 * math.pi) * math.sqrt(3 * a * a / (4 * dd * R ** 3))) < 1e-9)
v('longueur d’onde', abs(cs / f0 - 1.34) < .01)
v('V0 grand devant le col', math.pi * a * a * dd / V0 < .01)
print('f0 = %.1f Hz, d = %.3f m, att. 50 Hz %.1f dB, 1 kHz %.1f dB' % (f0, d, a50, a1k))
print('%d contrôles, %d échec(s)' % (len(ok), ok.count(False)))
