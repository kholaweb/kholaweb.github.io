"""Schémas et courbes des exercices E6.1 à E6.8. Les courbes sont calculées à partir des
expressions du corrigé."""
import cmath, math, os, sys
ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(ICI, '..', '..', '..', 'scripts'))
from schemas import Dessin, planche   # noqa: E402

F = os.path.join(ICI, 'figures')
PI = math.pi
L10 = math.log10


def dB(h):
    return 20 * L10(max(abs(h), 1e-12))


def quadripole(d, xe, xs, ye, ys, ym, e='e', s='s', nom_e=None, nom_s=None):
    """Bornes d'entrée et de sortie, fil de masse à l'ordonnée ym et flèches des tensions."""
    d.fil((xe, ym), (xs, ym)); d.masse((xs - 12, ym))
    d.borne((xe, ye), nom_e, 'h'); d.borne((xs, ys), nom_s, 'h'); d.borne((xe, ym)); d.borne((xs, ym))
    d.fleche((xe + 1.5, ym - 2.5), (xe + 1.5, ye + 2.5), e, 'd')
    d.fleche((xs - 1.5, ym - 2.5), (xs - 1.5, ys + 2.5), s, 'g')


def noeuds(d, *pts):
    for p in pts:
        d.noeud(p)


def aop_gauche(d, x, y):
    """Amplificateur tourné vers la gauche : entrées à droite en x, sortie à gauche."""
    d.fil((x, y - 8), (x, y + 8), (x - 14, y), (x, y - 8))
    d.texte(x - 2.4, y - 2.8, '-'); d.texte(x - 2.4, y + 5.2, '+')
    return {'m': (x, y - 4), 'p': (x, y + 4), 's': (x - 14, y)}


def asymptote_rouge(d, g, *pts):
    """Asymptote en tirets dans la couleur de la courbe (charte des livres)."""
    q = [g.P(*p) for p in pts]
    for a, b in zip(q, q[1:]):
        d.brut('<line x1="%.3f" y1="%.3f" x2="%.3f" y2="%.3f" stroke="#FF0000" stroke-width=".22" '
               'stroke-dasharray="1.2 .8"/>' % (a[0], a[1], b[0], b[1]), a, b)


def phase(h, depart):
    """Argument de h ramené au plus près de la valeur « depart »."""
    f = cmath.phase(h)
    while f - depart > PI:
        f -= 2 * PI
    while depart - f > PI:
        f += 2 * PI
    return f


# ------------------------------------------------------------------ E6.1  réseau en T
d = Dessin()
a = d.aop(58, 48)
d.fil((.6, 44), (1, 44)); d.cond((1, 44), (20, 44), 'C', 'h'); d.res((20, 44), (40, 44), 'R')
d.fil((40, 44), a['m']); d.fil((46, 44), (46, 8)); d.res((46, 8), (82, 8), 'R')
d.fil((82, 8), (82, 48)); d.fil(a['s'], (90, 48))
d.cond((46, 22), (64, 22), 'C', 'h'); d.cond((64, 22), (82, 22), 'C', 'h')
d.res((64, 22), (64, 34), 'R', 'd'); d.masse((64, 34))
d.fil(a['p'], (52, 52)); d.res((52, 52), (52, 70), 'R', 'g'); d.fil((52, 70), (52, 72))
quadripole(d, 0, 90.6, 44, 48, 72, nom_e='E', nom_s='S')
noeuds(d, (46, 44), (46, 22), (82, 22), (82, 48), (52, 72))
d.noeud((64, 22), 'A', 'h')
d.save('E6_1_enon_img1', F)


def H1(x):
    return -1j * x * (1 + 2j * x) / (1 + 1j * x) ** 3


d = Dessin()
g = d.bode(0, 0, 24, .9, -2, 2.25, -46, 13, 'G_{dB}', xt=(-2, -1, 1, 2), yt=((-20, '-`20`'), (-40, '-`40`')))
d.asymptote(g, (-2, -40), (L10(.5), 20 * L10(.5)), (0, 20 * L10(2)), (2, 20 * L10(2) - 40))
d.courbe(g, lambda X: dB(H1(10**X)), -2, 2)
d.nommer(g, L10(.5), 0, '-`0,30`', -.5, -1.6, 'end')
d.rappel(g, (L10(.5), 0), (L10(.5), 20 * L10(.5)))
d.save('E6_1_cor_img1', F)

d = Dessin()
g = d.bode(0, 0, 24, 9, -2, 2.25, -1.5 * PI - .3, .45, 'φ', xt=(-2, -1, 1, 2),
           yt=((-PI / 2, ('-π', '2'), 'd'), (-PI, '-π'), (-1.5 * PI, ('-`3`π', '2'))))
d.asymptote(g, (-2, -PI / 2), (0, -PI / 2)); d.asymptote(g, (0, -1.5 * PI), (2, -1.5 * PI))
d.courbe(g, lambda X: -PI / 2 + math.atan(2 * 10**X) - 3 * math.atan(10**X), -2, 2)
d.save('E6_1_cor_img2', F)

# ------------------------------------------------------------------ E6.2  passe-bande
d = Dessin()
a = d.aop(58, 40)
d.res((.6, 36), (24, 36), 'R_1'); d.fil((24, 36), (30, 36)); d.cond((30, 36), (48, 36), 'C', 'h')
d.fil((48, 36), a['m']); d.fil((52, 36), (52, 20)); d.res((52, 20), (80, 20), 'R_2'); d.fil((80, 20), (80, 40))
d.fil((28, 36), (28, 6)); d.cond((28, 6), (80, 6), 'C', 'h'); d.fil((80, 6), (80, 20))
d.res((28, 36), (28, 62), 'R', 'g'); d.fil(a['p'], (52, 44), (52, 62)); d.fil(a['s'], (88, 40))
quadripole(d, 0, 88.6, 36, 40, 62)
noeuds(d, (52, 36), (80, 20), (80, 40), (28, 62), (52, 62))
d.noeud((28, 36), 'A', 'hg')
d.save('E6_2_enon_img1', F)

H0, Q2 = -5.0, 0.5 * math.sqrt(220 / (0.56 * 22 / 22.56))


def H2(x):
    return H0 / (1 + 1j * Q2 * (x - 1 / x))


d = Dessin()
g = d.bode(0, 0, 34, 1.1, -1.2, 1.25, -36, 20, 'G_{dB}', xt=(-1, 1))
sommet = 20 * L10(abs(H0))
coude = 20 * L10(abs(H0) / Q2)
for v, nom in ((sommet, '`14`'), (coude, '-`6`'), (coude - 20, '-`26`')):
    d.repere(g, y=v, nom=nom)
d.asymptote(g, (-1.2, coude - 24), (0, coude), (1.2, coude - 24))
d.courbe(g, lambda X: dB(H2(10**X)), -1.2, 1.2, n=2400)
d.rappel(g, (1, 0), (1, coude - 20)); d.rappel(g, (0, coude - 20), (1, coude - 20))
d.save('E6_2_cor_img1', F)


# ------------------------------------------------------------------ E6.3 et E6.4  Rauch
def rauch(entree):
    d = Dessin()
    a = d.aop(58, 40)
    if entree == 'R':
        d.res((.6, 36), (20, 36), 'R')
    else:
        d.cond((.6, 36), (20, 36), 'C', 'h')
    d.fil((20, 36), (26, 36)); d.res((26, 36), (26, 62), 'R', 'g'); d.cond((26, 36), (46, 36), 'C', 'h')
    d.fil((46, 36), a['m']); d.fil((26, 36), (26, 8)); d.cond((26, 8), (80, 8), 'C', 'h'); d.fil((80, 8), (80, 40))
    d.fil((50, 36), (50, 22)); d.res((50, 22), (80, 22), 'R'); d.fil(a['p'], (52, 44), (52, 62)); d.fil(a['s'], (88, 40))
    quadripole(d, 0, 88.6, 36, 40, 62, e='v_e', s='v_s', nom_e='E', nom_s='S')
    noeuds(d, (80, 22), (80, 40), (26, 62), (52, 62))
    d.noeud((26, 36), 'A', 'hg'); d.noeud((50, 36), 'B', 'bg')
    return d


rauch('R').save('E6_3_enon_img1', F)
rauch('C').save('E6_4_enon_img1', F)

# E6.4 : schéma équivalent aux basses fréquences (condensateurs ouverts)
d = Dessin()
a = d.aop(30, 30)
d.fil((18, 26), a['m']); d.fil((18, 26), (18, 10)); d.res((18, 10), (52, 10), 'R'); d.fil((52, 10), (52, 30))
d.fil(a['p'], (22, 34), (22, 48)); d.fil(a['s'], (60, 30))
d.fil((0, 48), (60, 48)); d.borne((60.6, 30), 'S', 'h'); d.borne((60.6, 48)); d.borne((0, 48)); d.borne((0, 26), 'E', 'h')
d.fleche((1.5, 45.5), (1.5, 28.5), 'v_e', 'd'); d.fleche((58.5, 45.5), (58.5, 32.5), 'v_s', 'g')
noeuds(d, (52, 30), (22, 48))
d.res((12, 26), (12, 48), 'R', 'd'); d.point((12, 26), 'A', 'h'); d.noeud((12, 48)); d.masse((44, 48))
d.save('E6_4_cor_img1', F)


def H3(x):
    return -1 / (2 + 1j * (x - 2 / x))


d = Dessin()
g = d.bode(0, 0, 28, 1.1, -1.5, 1.75, -40, 7, 'G_{dB}', xt=(-1, 1), yt=((-20, '-`20`'),))
XI = L10(math.sqrt(2))
d.asymptote(g, (-1.5, -36.02), (XI, -3.01), (1.75, -35))
d.courbe(g, lambda X: dB(H3(10**X)), -1.5, 1.75)
d.rappel(g, (XI, 0), (XI, -6.02)); d.rappel(g, (0, -6.02), (XI, -6.02))
d.nommer(g, XI, 0, '`0,15`', 1.2, -1.6, 'start'); d.nommer(g, 0, -6.02, '-`6`', -1.5, 1.2, 'end')
d.save('E6_3_cor_img1', F)

d = Dessin()
g = d.bode(0, 0, 28, 9, -1.5, 1.75, -1.5 * PI - .3, .45, 'φ', xt=(-1, 1),
           yt=((-PI / 2, ('-π', '2'), 'hg'), (-PI, '-π'), (-1.5 * PI, ('-`3`π', '2'))))
d.asymptote(g, (-1.5, -PI / 2), (XI, -PI / 2)); d.asymptote(g, (XI, -1.5 * PI), (1.75, -1.5 * PI))
d.courbe(g, lambda X: -PI - math.atan(10**X / 2 - 10**-X), -1.5, 1.75)
d.rappel(g, (XI, 0), (XI, -PI)); d.rappel(g, (0, -PI), (XI, -PI))
d.save('E6_3_cor_img2', F)


def H4(x):
    return x * x / (1 - x * x + 3j * x)


d = Dessin()
g = d.bode(0, 0, 28, 1.0, -1.25, 1.75, -52, 8, 'G_{dB}', xt=(-1, 1), yt=((-20, '-`20`'), (-40, '-`40`')))
d.asymptote(g, (-1.25, -50), (0, 0), (1.75, 0))
d.courbe(g, lambda X: dB(H4(10**X)), -1.25, 1.75)
d.rappel(g, (0, dB(1 / 3)), (.55, dB(1 / 3) - 4)); d.nommer(g, .55, dB(1 / 3) - 4, '-`9,5`', 1.0, 1.0)
d.save('E6_4_cor_img2', F)

d = Dessin()
g = d.bode(0, 0, 28, 11, -1.5, 1.75, -PI - .25, .45, 'φ', xt=(-1, 1),
           yt=((-PI / 2, ('-π', '2'), 'hd'), (-PI, '-π')))
d.asymptote(g, (0, -PI), (1.75, -PI))
d.courbe(g, lambda X: phase(H4(10**X), -PI / 2), -1.5, 1.75, n=800)
d.save('E6_4_cor_img3', F)

# ------------------------------------------------------------------ E6.5  passe-bas
d = Dessin()
a = d.aop(58, 40)
d.res((.6, 36), (24, 36), 'R'); d.res((24, 36), (48, 36), 'R'); d.fil((48, 36), a['m'])
d.cond((28, 36), (28, 62), 'C', 'g'); d.fil((28, 36), (28, 8)); d.res((28, 8), (80, 8), 'R'); d.fil((80, 8), (80, 40))
d.fil((50, 36), (50, 22)); d.cond((50, 22), (80, 22), 'C', 'h'); d.fil(a['p'], (52, 44), (52, 62)); d.fil(a['s'], (88, 40))
quadripole(d, 0, 88.6, 36, 40, 62, nom_e='A', nom_s='S')
noeuds(d, (50, 36), (80, 22), (80, 40), (28, 62), (52, 62))
d.noeud((28, 36), 'B', 'hg')
d.save('E6_5_enon_img1', F)


# schémas équivalents : (a) basses fréquences, condensateurs ouverts ; (b) hautes fréquences, condensateurs en fils
d = Dessin()
for dx, rep in ((0, 'a'), (112, 'b')):
    a = d.aop(dx + 58, 40)
    d.res((dx + .6, 36), (dx + 24, 36), 'R'); d.res((dx + 24, 36), (dx + 48, 36), 'R'); d.fil((dx + 48, 36), a['m'])
    d.fil((dx + 28, 36), (dx + 28, 8)); d.res((dx + 28, 8), (dx + 80, 8), 'R'); d.fil((dx + 80, 8), (dx + 80, 40))
    d.fil(a['p'], (dx + 52, 44), (dx + 52, 62)); d.fil(a['s'], (dx + 88, 40))
    if rep == 'b':
        d.fil((dx + 28, 36), (dx + 28, 62)); d.fil((dx + 50, 36), (dx + 50, 22), (dx + 80, 22))
    quadripole(d, dx + 0, dx + 88.6, 36, 40, 62, nom_e='A', nom_s='S')
    if rep == 'b':
        noeuds(d, (dx + 50, 36), (dx + 80, 22), (dx + 80, 40), (dx + 28, 62), (dx + 52, 62))
        d.noeud((dx + 28, 36), 'B', 'hg')
    else:
        noeuds(d, (dx + 80, 40), (dx + 52, 62))
        d.noeud((dx + 28, 36), 'B', 'hg')
    d.texte(dx + 44, 74, '(%s)' % rep)
d.save('E6_5_cor_img3', F)


def H5(x):
    return -1 / (1 - x * x + 3j * x)


d = Dessin()
g = d.bode(0, 0, 28, 1.0, -1.75, 1.25, -52, 8, 'G_{dB}', xt=(-1, 1), yt=((-20, '-`20`'), (-40, '-`40`')))
asymptote_rouge(d, g, (-1.75, 0), (0, 0), (1.25, -50))
d.courbe(g, lambda X: dB(H5(10**X)), -1.75, 1.25)
XC = L10(math.sqrt((-7 + math.sqrt(53)) / 2))
d.rappel(g, (XC, 0), (XC, -3.01)); d.nommer(g, XC, 0, '-`0,43`', 0, -1.6, 'middle')
d.rappel(g, (XC, -3.01), (XC - .32, -10)); d.nommer(g, XC - .32, -10, '-`3`', -.5, 2.5, 'end')
d.rappel(g, (0, dB(1 / 3)), (-.4, dB(1 / 3) - 6)); d.nommer(g, -.4, dB(1 / 3) - 6, '-`9,5`', -.5, 2.5, 'end')
d.save('E6_5_cor_img1', F)

d = Dessin()
g = d.bode(0, 0, 28, 11, -1.75, 1.5, -.25, PI + .5, 'φ', xt=(-1, 1), yt=((PI, 'π', 'd'),), cote_x='b')
p = g.P(0, PI / 2)
d.fil((p[0] - .7, p[1]), (p[0] + .7, p[1])); d.etiquette((p[0], p[1] + .9), 'π/2', 'g', 1.8)
asymptote_rouge(d, g, (-1.75, PI), (0, PI))
asymptote_rouge(d, g, (0, 0), (1.45, 0))
d.courbe(g, lambda X: phase(H5(10**X), PI / 2), -1.75, 1.5, n=800)
d.save('E6_5_cor_img2', F)

# ------------------------------------------------------------------ E6.6  double T en contre-réaction
d = Dessin()
a = d.aop(58, 70)
d.res((.6, 66), (20, 66), '`2`R'); d.cond((20, 66), (38, 66), 'C/`2`', 'h'); d.fil((38, 66), a['m'])
d.fil(a['p'], (52, 74), (52, 92)); d.fil(a['s'], (108, 70))
d.fil((46, 66), (46, 22)); d.fil((100, 22), (100, 70))
d.res((46, 22), (73, 22), 'R', 'b'); d.res((73, 22), (100, 22), 'R', 'b')
d.cond((46, 40), (73, 40), 'C', 'h'); d.cond((73, 40), (100, 40), 'C', 'h')
d.cond((73, 22), (73, 8), '`2`C', 'd'); d.masse((73, 8), haut=True)
d.res((73, 40), (73, 54), 'R/`2`', 'd'); d.masse((73, 54))
quadripole(d, 0, 108.6, 66, 70, 92, nom_s='S')
noeuds(d, (46, 40), (100, 40), (46, 66), (100, 70), (52, 92))
d.noeud((73, 22), 'A', 'hg'); d.noeud((73, 40), 'B', 'hg')
d.save('E6_6_enon_img1', F)

# ------------------------------------------------------------------ E6.7  trois amplificateurs
d = Dessin()
a = d.aop(34, 36)
d.borne((0, 32)); d.res((.6, 32), (20, 32), 'R'); d.fil((20, 32), a['m'])
d.fil((26, 32), (26, 4)); d.res((26, 4), (54, 4), 'R'); d.cond((26, 18), (54, 18), 'C', 'h'); d.fil((54, 4), (54, 36))
d.fil(a['p'], (31, 40), (31, 46)); d.masse((31, 46))
d.fil(a['s'], (60, 36), (60, 32)); d.res((60, 32), (76, 32), 'R_1')
b = d.aop(84, 36)
d.fil((76, 32), b['m']); d.fil((79, 32), (79, 18)); d.res((79, 18), (104, 18), 'R_1'); d.fil((104, 18), (104, 36))
d.fil(b['s'], (104, 36)); d.fil(b['p'], (80, 40), (80, 46)); d.masse((80, 46))
c = aop_gauche(d, 64, 70)
d.fil((104, 36), (104, 66), (100, 66)); d.res((100, 66), (76, 66), 'R_2', 'h'); d.fil((76, 66), c['m'])
d.fil((70, 66), (70, 60)); d.cond((70, 60), (42, 60), 'C', 'h'); d.fil((42, 60), (42, 70))
d.fil(c['p'], (67, 74), (67, 80)); d.masse((67, 80))
d.fil(c['s'], (26, 70), (26, 62)); d.res((26, 62), (26, 44), 'R_3', 'g'); d.fil((26, 44), (26, 32))
d.masse((1.5, 46)); d.fleche((1.5, 45.6), (1.5, 34.5), 'e', 'd')
d.masse((57, 46)); d.fleche((57, 45.6), (57, 37.5), 's', 'd')
d.masse((36, 86)); d.fleche((36, 85.6), (36, 72), 's_3', 'd')
noeuds(d, (26, 18), (54, 18), (54, 36), (79, 32), (104, 36), (70, 66), (42, 70))
d.noeud((26, 32), 'N', 'bg')
d.texte(40.5, 37, '`1`'); d.texte(90.5, 37, '`2`'); d.texte(57.5, 71, '`3`')
d.save('E6_7_enon_img1', F)

# E6.7 : tension carrée d'entrée
d = Dessin()
g = d.graphe(0, 0, 24, 10)
d.axes(g, 1.75, -1.5, 1.55, 't', 'e')
d.courbe(g, lambda t: 1 if (t % 1) < .5 else -1, 0, 1.6, n=3200)
d.repere(g, y=1, nom='+E'); d.repere(g, y=-1, nom='-E')
d.nommer(g, .5, 0, ('T', '`2`'), -1.0, 5.0, 'end'); d.nommer(g, 1, 0, 'T', 1.2, 3.6)
d.save('E6_7_enon_img2', F)

C7, R7, R27 = 680e-9, 6800.0, 47.0
Q7 = R7 / R27


def H7(x):
    return -1 / (1 + 1j * Q7 * (x - 1 / x))


d = Dessin()
g = d.bode(0, 0, 34, .75, -1.2, 1.25, -68, 8, 'G_{dB}', xt=(-1, 1))
I = -20 * L10(Q7)
d.repere(g, y=I - 20, nom='-`63`')
d.rappel(g, (0, I), (.55, I + 6)); d.nommer(g, .55, I + 6, '-`43`', 1.0, 1.0)
d.asymptote(g, (-1.2, I - 24), (0, I), (1.2, I - 24))
d.courbe(g, lambda X: dB(H7(10**X)), -1.2, 1.2, n=12000)
d.save('E6_7_cor_img1', F)

# ------------------------------------------------------------------ E6.8  déphaseur
d = Dessin()
a = d.aop(70, 36)
d.fil((.6, 40), (8, 40), (8, 32)); d.res((8, 32), (56, 32), "R'"); d.fil((56, 32), a['m'])
d.bob((8, 40), (30, 40), 'L', 'b'); d.cond((30, 40), (50, 40), 'C', 'b'); d.fil((50, 40), a['p'])
d.res((56, 40), (56, 62), 'R', 'g'); d.fil((62, 32), (62, 14)); d.res((62, 14), (92, 14), "R'"); d.fil((92, 14), (92, 36))
d.fil(a['s'], (100, 36))
quadripole(d, 0, 100.6, 40, 36, 62, e='v_e', s='v_s')
noeuds(d, (8, 40), (62, 32), (56, 40), (92, 36), (56, 62))
d.save('E6_8_enon_img1', F)

d = Dessin()
g = d.graphe(0, 0, 22, 7)
d.axes(g, 3.2, -PI - .35, PI + .55, 'f/f_o', 'φ')
d.repere(g, y=PI, nom='π'); d.repere(g, y=-PI, nom='-π')
for v in (1, 2, 3):
    d.repere(g, x=v, nom='`%d`' % v, cote='bg' if v == 1 else 'h')
for k, q in enumerate((.1, 1, 10)):
    d.courbe(g, lambda x: -2 * math.atan(q * (x - 1 / max(x, 1e-9))), 0.0, 3.1, couleur=(3, 2, 0)[k], n=3100)
d.nommer(g, 2.4, -2 * math.atan(.1 * (2.4 - 1 / 2.4)), 'Q = `0,1`', 0, 3.6, 'middle')
d.nommer(g, 2.0, -2 * math.atan(1.5), 'Q = `1`', 0, -1.2)
d.nommer(g, 1.25, -2.2, 'Q = `10`')
d.save('E6_8_cor_img1', F)

planche(F, os.path.join(os.environ.get('TEMP', ICI), 'planche_E6.png'))
print('figures écrites')
