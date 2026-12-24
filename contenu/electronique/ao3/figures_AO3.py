"""Schémas et courbes de l'exercice AO3.2.  py contenu/electronique/ao3/figures_AO3.py"""
import math, os, sys
ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(ICI, '..'))
from outils_ao import Dessin, planche, line, COURBES   # noqa: E402

F = os.path.join(ICI, 'figures')

d = Dessin()
a = d.aop(32, 18)
d.borne((0, 14), '`E`', 'h'); d.cond((0.7, 14), (20, 14), 'C', 'h'); d.noeud((24, 14)); d.fil((20, 14), a['m'])
d.fil((24, 14), (24, 0)); d.res((24, 0), (52, 0), 'R'); d.fil((52, 0), (52, 18)); d.noeud((52, 18))
d.fil(a['s'], (59.4, 18)); d.borne((60, 18), '`S`', 'h')
d.fil(a['p'], (28, 22), (28, 36)); d.fil((0, 36), (60, 36)); d.masse((46, 36))
d.fleche((0, 35), (0, 15.4), 'e', 'g'); d.fleche((60, 35), (60, 19.4), 's', 'd')
d.fleche((29, 15), (29, 21), 'ε', 'g')
d.save('AO3_2_enon_img1', F)

# réponse au signal triangulaire : intégration de a s'' + b s' + s = -RC e'
RC, f0 = 1e-3, 1e6
al, be = RC / (2 * math.pi * f0), 1 / (2 * math.pi * f0)


def pente(t):
    """e'(t) : triangle d'amplitude 1 V, 100 Hz, maximum à t = 2,5 ms."""
    return -400.0 if (t - 2.5e-3) % 10e-3 < 5e-3 else 400.0


def deriv(t, s, v):
    return v, (-RC * pente(t) - s - be * v) / al


s = v = 0.0
dt, pas = 1e-6, 4
t = -40e-3
xs, ys, k = [], [], 0
while t < 20e-3:
    tm = t + dt / 2
    k1 = deriv(tm, s, v)
    k2 = deriv(tm, s + dt / 2 * k1[0], v + dt / 2 * k1[1])
    k3 = deriv(tm, s + dt / 2 * k2[0], v + dt / 2 * k2[1])
    k4 = deriv(tm, s + dt * k3[0], v + dt * k3[1])
    s += dt / 6 * (k1[0] + 2 * k2[0] + 2 * k3[0] + k4[0])
    v += dt / 6 * (k1[1] + 2 * k2[1] + 2 * k3[1] + k4[1])
    t += dt
    if t >= 0 and k % pas == 0:
        xs.append(t * 1000); ys.append(s)
    k += 1

d = Dessin()
g = d.graphe(0, 0, 4.6, 20)
d.axes(g, 21.5, -1.3, 1.45, 't `(ms)`', 's `(V)`')
d.brut(g.points(xs, ys, COURBES[0], width=.09), g.P(0, -1.25), g.P(20, 1.25))
for x in (5, 10, 15, 20):
    d.repere(g, x=x)
    d.texte(g.P(x, -1.3)[0], g.P(x, -1.3)[1] + 3.4, str(x))
for y, n in ((1, '1'), (.4, '0,4'), (-.4, '-0,4'), (-1, '-1')):
    d.repere(g, y=y, nom=n)
d.save('AO3_2_enon_img2', F)


def gain(X):
    f = 10 ** X
    fr = math.sqrt(f0 / (2 * math.pi * RC))
    Q = math.sqrt(2 * math.pi * f0 * RC)
    u = f / fr
    return 20 * math.log10(2 * math.pi * f * RC / math.sqrt((1 - u * u) ** 2 + (u / Q) ** 2))


d = Dessin()
g = d.graphe(0, 0, 15, .62)
d.axes(g, 6.4, -12, 86, 'X', 'G `(dB)`', x0=1)
d.courbe(g, gain, 1, 6.2, n=6000)
XR = math.log10(math.sqrt(f0 / (2 * math.pi * RC)))
d.asymptote(g, (1, 20 * math.log10(2 * math.pi * RC * 10)), (XR, 20 * math.log10(2 * math.pi * RC * 10 ** XR)), (6, 0))
for x in (2, 3, 4, 5, 6):
    d.repere(g, x=x, nom=str(x))
for y in (20, 40, 60, 76):
    d.repere(g, y=y, nom=str(y))
d.rappel(g, (1, 76), (XR, 76))
d.save('AO3_2_cor_img1', F)
if __name__ == '__main__':
    planche(F, os.path.join(os.environ['TEMP'], 'planche_AO.png'))
