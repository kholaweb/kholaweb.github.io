"""Schéma et courbes de l'exercice E6.9 (filtre de Hartley). Les courbes sont calculées à
partir des expressions du corrigé.

    py -X utf8 contenu/electricite/e6/figures_E6_9.py
"""
import math, os, sys
ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(ICI, '..', '..', '..', 'scripts'))
from schemas import Dessin   # noqa: E402

F = os.path.join(ICI, 'figures')
R, L, C, E = 1e4, 1e-3, 1e-7, 1.0
W0 = 1 / math.sqrt(2 * L * C)
M = math.sqrt(L / (2 * C)) / R


def H(w):
    return 1j * (L / R) * w / (1 + 2j * (L / R) * w - 2 * L * C * w * w)


def asymptote_rouge(d, g, *pts):
    p = [g.P(*q) for q in pts]
    d.brut('<polyline points="%s" fill="none" stroke="#FF0000" stroke-width="0.25" stroke-dasharray="2,1.4"/>'
           % ' '.join('%.3f,%.3f' % q for q in p), *p)


# ------------------------------------------------------------------ schéma
d = Dessin()
d.res((0, 0), (22, 0), 'R', 'h')
d.fil((22, 0), (28, 0))
d.cond((28, 0), (28, 26), 'C', 'g')
d.bob((28, 0), (54, 0), 'L', 'h')
d.bob((54, 0), (54, 26), 'L', 'g')
d.fil((54, 0), (66, 0))
d.fil((0, 26), (66, 26))
d.masse((28, 26))
for p in ((0, 0), (66, 0), (0, 26), (66, 26)):
    d.borne(p)
d.fleche((1.5, 23.5), (1.5, 2.5), 'e', 'd')
d.fleche((64.5, 23.5), (64.5, 2.5), 's', 'g')
for p in ((28, 0), (28, 26), (54, 0), (54, 26)):
    d.noeud(p)
d.save('E6_9_enon_img1', F)

# ------------------------------------------------------------------ gain
# L'axe des ordonnées est placé à gauche (X = -2,75) pour ne pas être recouvert par le pic.
alpha, beta = 20 * math.log10(.5), 20 * math.log10(M)
Z = 2.75
d = Dessin()
g = d.graphe(0, 0, 20, .55)
d.axes(g, 4.95, -90, 8, 'X', 'G_{dB}', 0)
for v, n_ in ((-2, '−`2`'), (-1, '−`1`'), (0, '`0`'), (1, '`1`'), (2, '`2`')):
    d.repere(g, x=v + Z, nom=n_, cote='h')
asymptote_rouge(d, g, (Z - 2, beta - 40), (Z, beta), (Z + 2, beta - 40))
d.courbe(g, lambda u: 20 * math.log10(abs(H(W0 * 10 ** (u - Z)))), Z - 2, Z + 2, n=12000)
for y, n_ in ((alpha, '−`6`'), (beta, '−`43`')):
    d.rappel(g, (0, y), (Z, y))
    d.repere(g, y=y, nom=n_)
d.save('E6_9_cor_gr1', F)

# ------------------------------------------------------------------ phase
d = Dessin()
g = d.graphe(0, 0, 20, .2)
d.axes(g, 4.95, -100, 115, 'X', 'φ `(°)`', 0)
asymptote_rouge(d, g, (Z - 2, 90), (Z, 90)); asymptote_rouge(d, g, (Z, -90), (Z + 2, -90))
d.courbe(g, lambda u: math.degrees(math.atan2(H(W0 * 10 ** (u - Z)).imag, H(W0 * 10 ** (u - Z)).real)),
         Z - 2, Z + 2, n=12000)
for v, n_ in ((-1, '−`1`'), (1, '`1`')):
    d.repere(g, x=v + Z, nom=n_, cote='b' if v < 0 else 'h')
for y, n_ in ((90, '`90`'), (-90, '−`90`')):
    d.repere(g, y=y, nom=n_)
d.save('E6_9_cor_gr2', F)

# ------------------------------------------------------------------ spectres
from schemas import COURBES   # noqa: E402


def spectre(nom, sortie):
    d = Dessin()
    g = d.graphe(0, 0, .42, 30.0)
    d.axes(g, 195, 0, 1.45, 'ω `(krad·s`^{−1}`)`', '`amplitude (V)`', 0)

    def raie(x, y, couleur):
        d.brut(g.points([x, x], [0, y], couleur), g.P(x, 0), g.P(x, y))

    for k in (1, 3, 5, 7):
        w = k * W0 / 3
        a = 4 * E / (math.pi * k)
        raie(w / 1000, a, COURBES[0])
        if sortie:
            raie(w / 1000 + 3.0, a * abs(H(w)), COURBES[3])
    for k, n_ in ((1, '23,6'), (3, '70,7'), (5, '118'), (7, '165')):
        d.repere(g, x=k * W0 / 3000, nom=n_)
    for v, n_ in ((.5, '0,5'), (1.0, '1')):
        d.repere(g, y=v, nom=n_)
    d.texte(g.X(34), g.Y(1.2), '`entrée`', 'start', COURBES[0])
    if sortie:
        d.texte(g.X(80), g.Y(.34), '`sortie`', 'start', COURBES[3])
    d.save(nom, F)


spectre('E6_9_cor_gr3', False)
spectre('E6_9_cor_gr4', True)

# ------------------------------------------------------------------ réponse indicielle
tau = 2 * R * C
W = math.sqrt(1 / (2 * L * C) - 1 / tau ** 2)
d = Dessin()
g = d.graphe(0, 0, 36.0, 2.6)
d.axes(g, 2.25, -8.5, 9.5, 't `(ms)`', 's_3 `(mV)`', 0)
amp = E / (2 * R * C * W) * 1000
d.courbe(g, lambda t: amp * math.exp(-t * 1e-3 / tau) * math.sin(W * t * 1e-3), 0, 2.0, n=6000)
for s in (1, -1):
    d.asymptote(g, *[(t / 10, s * amp * math.exp(-t / 10 * 1e-3 / tau)) for t in range(0, 21)])
for v, bas in ((1, -6.6), (2, -5.0)):
    d.rappel(g, (v, 0), (v, bas))
    d.texte(g.X(v), g.Y(bas) + 3.0, '`%d`' % v)
d.repere(g, y=amp, nom='7,1')
d.repere(g, y=-amp, nom='−7,1')
d.save('E6_9_cor_gr5', F)

print('ω0', W0, 'm', M, 'α', alpha, 'β', beta, 'Ω', W, 'A', amp)
for k in (1, 3, 5, 7):
    w = k * W0 / 3
    print(k, w / 1000, 4 * E / (math.pi * k), abs(H(w)), 4 * E / (math.pi * k) * abs(H(w)))
