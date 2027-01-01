"""Schémas et courbes des exercices E5.1 à E5.14. Les courbes sont calculées à partir des
expressions du corrigé."""
import cmath, math, os, sys
import numpy as np
ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(ICI, '..', '..', '..', 'scripts'))
from schemas import Dessin, planche, line, COURBES   # noqa: E402

F = os.path.join(ICI, 'figures')
PI = math.pi
L10 = math.log10


def dB(h):
    return 20 * L10(max(abs(h), 1e-12))


def bornes(d, x0, x1, y1=30, e='e', s='s', ya=0, yb=0):
    """Fil de masse, tensions d'entrée (à gauche) et de sortie (à droite) d'un quadripôle."""
    d.fil((x0, y1), (x1, y1))
    for x, y in ((x0, ya), (x1, yb), (x0, y1), (x1, y1)):
        d.borne((x, y))
    if e:
        d.fleche((x0 + 1.5, y1 - 2.5), (x0 + 1.5, ya + 2.5), e, 'd')
    if s:
        d.fleche((x1 - 1.5, y1 - 2.5), (x1 - 1.5, yb + 2.5), s, 'g')


def legende(d, x, y, entrees, pas=4.6):
    """Légende posée en (x, y) mm : un trait de la couleur de chaque courbe, puis son nom."""
    for k, (couleur, nom) in enumerate(entrees):
        yk = y + k * pas
        d.brut(line((x, yk), (x + 5.5, yk), color=COURBES[couleur]), (x, yk - 1), (x + 5.5, yk + 1))
        d.texte(x + 7, yk + 1.1, nom, 'start')


def graduation_y(d, g, v, nom, cote, dy=0.0, ecart=1.8):
    """Graduation de l'axe des ordonnées dont le nom est décalé de dy mm pour éviter un trait."""
    p = g.P(0, v)
    d.fil((p[0] - .7, p[1]), (p[0] + .7, p[1]))
    d.etiquette((p[0], p[1] + dy), nom, cote, ecart)


def seuil(f, a, b, niveau):
    """Abscisse de [a, b] où f passe par le niveau (dichotomie)."""
    fa = f(a) - niveau
    for _ in range(80):
        m = (a + b) / 2
        if (f(m) - niveau) * fa > 0:
            a = m
        else:
            b = m
    return (a + b) / 2


def branche(d, g, f, loin, pres, couleur=0, n=500):
    """Courbe de « loin » à « pres », les points resserrés près de « pres » (creux étroit)."""
    xs = [pres + (loin - pres) * (1 - k / n) ** 3 for k in range(n + 1)]
    ys = [f(x) for x in xs]
    d.brut(g.points(xs, ys, COURBES[couleur]), *[g.P(x, y) for x, y in zip(xs, ys)])


# ------------------------------------------------------------------ E5.1  pont de Wien
d = Dessin()
d.cond((0, 0), (20, 0), 'C', 'h'); d.res((20, 0), (44, 0), 'R'); d.fil((44, 0), (78, 0))
d.cond((48, 0), (48, 30), 'C', 'g'); d.res((60, 0), (60, 30), 'R', 'g')
d.noeud((48, 0)); d.noeud((60, 0)); d.noeud((48, 30)); d.noeud((60, 30))
bornes(d, 0, 78)
d.save('E5_1_enon_img1', F)


def H1(x):
    return 1 / (3 + 1j * (x - 1 / x))


d = Dessin()
g = d.bode(0, 0, 24, .9, -2, 2.25, -46, 5, 'G_{dB}', xt=(-2, -1, 1, 2), yt=((-20, '-`20`'), (-40, '-`40`')))
d.asymptote(g, (-2, -40), (0, 0), (2, -40))
d.courbe(g, lambda X: dB(H1(10**X)), -2, 2)
x1 = L10((math.sqrt(13) - 3) / 2)
coupure = dB(1 / 3 / math.sqrt(2))   # H_max / racine de 2 : -12,55 dB
for X in (x1, -x1):
    d.rappel(g, (X, 0), (X, coupure))
d.rappel(g, (x1, coupure), (-x1, coupure))
d.nommer(g, x1, 0, '-`0,52`', 0, -1.6, 'middle'); d.nommer(g, -x1, 0, '`0,52`', 0, -1.6, 'middle')
d.nommer(g, .65, -9.5, '-`9,5`', 1.0, 0); d.rappel(g, (0, dB(1 / 3)), (.65, -9.5))
d.texte(g.X(0) - 1.5, g.Y(coupure) + 3.4, '-`12,6`', 'end')
d.save('E5_1_cor_img1', F)

d = Dessin()
g = d.bode(0, 0, 24, 14, -2, 2.25, -PI / 2 - .25, PI / 2 + .35, 'φ', xt=(-2, -1, 1, 2),
           yt=((-PI / 2, ('-π', '2')),), cote_x='b')
graduation_y(d, g, PI / 2, ('π', '2'), 'g', dy=-4.6)
d.courbe(g, lambda X: cmath.phase(H1(10**X)), -2, 2)
d.asymptote(g, (-2, PI / 2), (0, PI / 2)); d.asymptote(g, (0, -PI / 2), (2, -PI / 2))
d.save('E5_1_cor_img2', F)

# ------------------------------------------------------------------ E5.2  coupe-bande
d = Dessin()
d.res((0, 0), (34, 0), 'R'); d.cond((34, 0), (34, 16), 'C', 'g'); d.bob((34, 16), (34, 38), 'L', 'g')
d.fil((34, 0), (50, 0)); d.noeud((34, 0)); d.noeud((34, 38))
bornes(d, 0, 50, 38)
d.save('E5_2_enon_img1', F)


def H2(x, q):
    return (1 - x * x) / (1 - x * x + 1j * x / q)


d = Dessin()
g = d.bode(0, 0, 48, 1.3, -1.05, 1.05, -38, 6, 'G_{dB}')
for v, nom in ((-1, '-`1`'), (-.5, '-`0,5`'), (.5, '`0,5`'), (1, '`1`')):
    d.repere(g, x=v, nom=nom, cote='h')
graduation_y(d, g, -20, '-`20`', 'd', ecart=4.0)
QS = ((0, 'Q = `0,5`'), (1, 'Q = `2`'), (2, 'Q = `8`'))
for k, q in enumerate((.5, 2, 8)):
    f2 = lambda X: dB(H2(10**X, q))
    branche(d, g, f2, -1.05, seuil(f2, -.5, -1e-9, -36), k)
    branche(d, g, f2, 1.05, seuil(f2, 1e-9, .5, -36), k)
legende(d, g.X(.3), g.Y(-23), QS)
d.save('E5_2_cor_img1', F)

d = Dessin()
g = d.bode(0, 0, 32, 14, -1.4, 1.4, -PI / 2 - .2, PI / 2 + .35, 'φ')
d.repere(g, x=-1, nom='-`1`', cote='h'); d.repere(g, x=1, nom='`1`', cote='b')
d.repere(g, y=PI / 2, nom=('π', '2'), cote='g'); d.repere(g, y=-PI / 2, nom=('-π', '2'), cote='d')
for k, q in enumerate((.5, 2, 8)):
    for a, b in ((-1.4, -1e-5), (1e-5, 1.4)):
        d.courbe(g, lambda X: cmath.phase(H2(10**X, q)), a, b, couleur=k, n=900)
legende(d, g.X(-1.35), g.Y(1.45), QS)
d.save('E5_2_cor_img2', F)

# ------------------------------------------------------------------ E5.3  passe-bas
d = Dessin()
d.bob((0, 0), (32, 0), 'L'); d.fil((32, 0), (68, 0)); d.cond((40, 0), (40, 30), 'C', 'g')
d.res((52, 0), (52, 30), 'R', 'g'); d.noeud((40, 0)); d.noeud((52, 0)); d.noeud((40, 30)); d.noeud((52, 30))
bornes(d, 0, 68)
d.save('E5_3_enon_img1', F)


def H3(x, q):
    return 1 / (1 - x * x + 1j * x / q)


d = Dessin()
g = d.bode(0, 0, 36, 1.5, -1.4, 1.2, -44, 17, 'G_{dB}', xt=(-1, 1), yt=((-20, '-`20`'), (-40, '-`40`')))
d.asymptote(g, (-1.4, 0), (0, 0), (1.1, -44))
for k, q in enumerate((4, 2, 1 / math.sqrt(2), .4)):
    d.courbe(g, lambda X: dB(H3(10**X, q)), -1.4, 1.1, couleur=k, n=1200)
QS = ((0, 'Q = `4`'), (1, 'Q = `2`'), (2, 'Q = `1/√2`'), (3, 'Q = `0,4`'))
legende(d, g.X(-1.35), g.Y(-16), QS)
d.save('E5_3_cor_img1', F)

# ------------------------------------------------------------------ E5.4  double RC
d = Dessin()
d.res((0, 0), (30, 0), 'R_1'); d.res((30, 0), (60, 0), 'R_2'); d.fil((60, 0), (78, 0))
d.cond((30, 0), (30, 30), 'C_1', 'g'); d.cond((64, 0), (64, 30), 'C_2', 'g')
d.noeud((30, 0), 'A', 'h'); d.noeud((64, 0)); d.noeud((30, 30)); d.noeud((64, 30))
bornes(d, 0, 78)
d.save('E5_4_enon_img1', F)


def H4(x):
    return 1 / (1 - x * x + 3j * x)


d = Dessin()
g = d.bode(0, 0, 26, .9, -2, 1.4, -54, 6, 'G_{dB}', xt=(-2, 1), yt=((-20, '-`20`'), (-40, '-`40`')))
d.asymptote(g, (-2, 0), (0, 0), (1.3, -52))
d.courbe(g, lambda X: dB(H4(10**X)), -2, 1.25)
xc = L10(math.sqrt((math.sqrt(53) - 7) / 2))
d.rappel(g, (xc, 0), (xc, -3.01)); d.rappel(g, (xc, -3.01), (0, -3.01))
d.nommer(g, xc, 0, '-`0,43`', 0, -1.6, 'middle'); d.nommer(g, xc, -3.01, '-`3`', -1.0, 3.0, 'end')
d.point(g.P(0, dB(1 / 3))); d.nommer(g, 0, dB(1 / 3), '-`9,5`', -1.6, 3.6, 'end')
d.save('E5_4_cor_img1', F)

# ------------------------------------------------------------------ E5.5  déphaseur
d = Dessin()
a = d.aop(52, 22)
d.borne((0, 22), 'E', 'h'); d.fil((.6, 22), (8, 22)); d.fil((8, 18), (8, 26))
d.res((8, 18), (38, 18), '`2`R'); d.res((8, 26), (38, 26), 'R'); d.fil((38, 18), a['m']); d.fil((38, 26), a['p'])
d.fil((44, 18), (44, 2)); d.res((44, 2), (72, 2), '`2`R'); d.fil((72, 2), (72, 22)); d.fil(a['s'], (84, 22))
d.cond((44, 26), (44, 48), 'C', 'g'); d.fil((0, 48), (84, 48)); d.masse((22, 48))
for p in ((8, 22), (44, 18), (44, 26), (44, 48), (72, 22), (22, 48)):
    d.noeud(p)
d.borne((84.6, 22), 'S', 'h'); d.borne((0, 48)); d.borne((84.6, 48)); d.fil((84, 48), (84.6, 48))
d.fleche((1.5, 45.5), (1.5, 24.5), 'e', 'd'); d.fleche((83, 45.5), (83, 24.5), 's', 'g')
d.save('E5_5_enon_img1', F)

d = Dessin()
g = d.bode(0, 0, 24, 11, -2, 2.1, -PI - .35, .5, 'φ', xt=(-2, -1, 1, 2),
           yt=((-PI, '-π'),), cote_x='h')
graduation_y(d, g, -PI / 2, ('-π', '2'), 'g', dy=2.4)
d.courbe(g, lambda X: -2 * math.atan(10**X), -2, 2)
d.asymptote(g, (0, -PI), (2, -PI))
d.save('E5_5_cor_img1', F)

# ------------------------------------------------------------------ E5.6  passe-haut
d = Dessin()
d.res((0, 0), (34, 0), 'R'); d.cond((34, 0), (34, 16), 'C', 'g'); d.bob((34, 16), (34, 38), 'L', 'g')
d.fil((34, 16), (50, 16)); d.noeud((34, 16)); d.noeud((34, 38))
bornes(d, 0, 50, 38, yb=16)
d.save('E5_6_enon_img1', F)


def H6(x, q):
    return -x * x / (1 - x * x + 1j * x / q)


d = Dessin()
g = d.bode(0, 0, 36, 1.5, -1.2, 1.4, -44, 17, 'G_{dB}', xt=(-1, 1), yt=((-20, '-`20`'), (-40, '-`40`')))
d.asymptote(g, (-1.1, -44), (0, 0), (1.4, 0))
for k, q in enumerate((4, 2, 1 / math.sqrt(2), .4)):
    d.courbe(g, lambda X: dB(H6(10**X, q)), -1.09, 1.4, couleur=k, n=1200)
legende(d, g.X(.45), g.Y(-16), QS)
d.save('E5_6_cor_img1', F)

d = Dessin()
g = d.bode(0, 0, 28, 13, -1.4, 1.5, -.4, PI + .45, 'φ', xt=(-1, 1), cote_x='b')
d.repere(g, y=PI, nom='π', cote='d')
graduation_y(d, g, PI / 2, ('π', '2'), 'd', dy=-2.2)
for k, q in enumerate((4, 2, 1 / math.sqrt(2), .4)):
    d.courbe(g, lambda X: cmath.phase(1 / (1 - 10**(-2 * X) - 1j * 10**(-X) / q)), -1.4, 1.4, couleur=k, n=1400)
d.asymptote(g, (-1.4, PI), (0, PI))
legende(d, g.X(.45), g.Y(2.65), QS)
d.save('E5_6_cor_img2', F)

# ------------------------------------------------------------------ E5.7  double T
d = Dessin()
d.borne((0, 22), 'E', 'h'); d.fil((.6, 22), (10, 22)); d.fil((10, 10), (10, 34)); d.fil((70, 10), (70, 34))
d.res((10, 10), (40, 10), 'R', 'b'); d.res((40, 10), (70, 10), 'R', 'b')
d.cond((10, 34), (40, 34), 'C', 'h'); d.cond((40, 34), (70, 34), 'C', 'h')
d.cond((40, 10), (40, -8), '`2`C', 'd'); d.masse((40, -8), haut=True)
d.res((40, 34), (40, 56), 'R/`2`', 'd'); d.fil((0, 56), (80, 56)); d.masse((20, 56))
d.fil((70, 22), (80, 22)); d.borne((80.6, 22), 'S', 'h'); d.borne((0, 56)); d.borne((80.6, 56)); d.fil((80, 56), (80.6, 56))
for p in ((10, 22), (70, 22), (20, 56), (40, 56)):
    d.noeud(p)
d.noeud((40, 10), 'A', 'hg'); d.noeud((40, 34), 'B', 'hg')
d.fleche((1.5, 53.5), (1.5, 24.5), 'e', 'd'); d.fleche((79, 53.5), (79, 24.5), 's', 'g')
d.save('E5_7_enon_img1', F)


def H7(x):
    return (1 - x * x) / (1 - x * x + 4j * x)


d = Dessin()
g = d.bode(0, 0, 26, 1.1, -2, 2.25, -38, 6, 'G_{dB}', xt=(-2, 2))
p = g.P(0, -20)
d.fil((p[0] - .7, p[1]), (p[0] + .7, p[1])); d.etiquette(p, '-`20`', 'd', 3.6)
f7 = lambda X: dB(H7(10**X))
branche(d, g, f7, -2, seuil(f7, -.5, -1e-9, -36))
branche(d, g, f7, 2, seuil(f7, 1e-9, .5, -36))
x1 = L10(math.sqrt(5) - 2)
d.rappel(g, (x1, 0), (x1, -3.01)); d.rappel(g, (-x1, 0), (-x1, -3.01)); d.rappel(g, (x1, -3.01), (-x1, -3.01))
d.nommer(g, x1, 0, '-`0,63`', 0, -1.6, 'middle'); d.nommer(g, -x1, 0, '`0,63`', 0, -1.6, 'middle')
d.nommer(g, -x1, -3.01, '-`3`', 1.5, 3.2)
d.save('E5_7_cor_img1', F)

d = Dessin()
g = d.bode(0, 0, 26, 14, -2, 2.25, -PI / 2 - .2, PI / 2 + .35, 'φ')
for v, nom, c in ((-2, '-`2`', 'h'), (-1, '-`1`', 'h'), (1, '`1`', 'b'), (2, '`2`', 'b')):
    d.repere(g, x=v, nom=nom, cote=c)
d.repere(g, y=PI / 2, nom=('π', '2'), cote='g'); d.repere(g, y=-PI / 2, nom=('-π', '2'), cote='d')
for a_, b_ in ((-2, -1e-5), (1e-5, 2)):
    d.courbe(g, lambda X: cmath.phase(H7(10**X)), a_, b_, n=900)
x1 = L10(math.sqrt(5) - 2)
for xv, yv, nom, c in ((x1, -PI / 4, '-`0,63`', 'h'), (-x1, PI / 4, '`0,63`', 'b')):
    d.rappel(g, (xv, 0), (xv, yv)); d.rappel(g, (0, yv), (xv, yv)); d.repere(g, x=xv, nom=nom, cote=c)
d.repere(g, y=PI / 4, nom=('π', '4'), cote='g'); d.repere(g, y=-PI / 4, nom=('-π', '4'), cote='d')
d.save('E5_7_cor_img2', F)

# ------------------------------------------------------------------ E5.8  filtre à AO
d = Dessin()
a = d.aop(52, 32)
d.res((12, 28), (40, 28), 'R', 'h'); d.fil((40, 28), a['m']); d.fil((12, 28), (0, 28), (0, 56))
d.borne((12, 36)); d.res((12.6, 36), (40, 36), 'R_e'); d.fil((40, 36), a['p'])
d.res((40, 36), (40, 56), 'R_e', 'd')
d.fil((44, 28), (44, 4)); d.res((44, 4), (72, 4), 'R'); d.cond((44, 16), (72, 16), 'C', 'h')
d.fil((72, 4), (72, 32)); d.fil(a['s'], (84, 32)); d.fil((0, 56), (84, 56)); d.masse((24, 56))
for p in ((44, 28), (44, 16), (72, 16), (72, 32), (40, 36), (40, 56), (24, 56)):
    d.noeud(p)
d.borne((84.6, 32)); d.borne((12, 56)); d.borne((84.6, 56)); d.fil((84, 56), (84.6, 56))
d.fleche((12, 53.5), (12, 38.5), 'v_e', 'g'); d.fleche((83, 53.5), (83, 34.5), 'v_s', 'g')
d.save('E5_8_enon_img1', F)


def H8(x):
    return .5 * (2 + 1j * x) / (1 + 1j * x)


d = Dessin()
g = d.bode(0, 0, 24, 4.6, -2, 2.25, -8, 1.6, 'G_{dB}', xt=(-2, -1, 1, 2), yt=((-3, '-`3`'), (-6, '-`6`')))
d.asymptote(g, (-2, 0), (0, 0), (L10(2), -6.02), (2, -6.02))
d.courbe(g, lambda X: dB(H8(10**X)), -2, 2)
X = .5 * L10(2)
d.rappel(g, (0, -3.01), (X, -3.01)); d.rappel(g, (X, -3.01), (X, 0))
d.nommer(g, X, 0, '`0,15`', 0, -1.6, 'middle')
d.save('E5_8_cor_img1', F)

d = Dessin()
g = d.bode(0, 0, 24, 70, -2, 2.25, -.42, .07, 'φ', xt=(-2, -1, 1, 2), yt=((-.34, '-`0,34`'),))
d.courbe(g, lambda X: cmath.phase(H8(10**X)), -2, 2)
d.rappel(g, (0, -.34), (X, -.34)); d.rappel(g, (X, -.34), (X, 0))
d.save('E5_8_cor_img2', F)


# ------------------------------------------------------------------ E5.9  double (R, C)
def blocs(d, x):
    """Bloc (R parallèle C) en série puis bloc (R parallèle C) en dérivation, à partir de x."""
    d.fil((x, 0), (x + 4, 0)); d.fil((x + 4, -8), (x + 4, 8)); d.fil((x + 32, -8), (x + 32, 8))
    d.res((x + 4, -8), (x + 32, -8), 'R'); d.cond((x + 4, 8), (x + 32, 8), 'C', 'b')
    d.fil((x + 32, 0), (x + 60, 0)); d.cond((x + 44, 0), (x + 44, 36), 'C', 'g')
    d.res((x + 56, 0), (x + 56, 36), 'R', 'g')
    for p in ((x + 4, 0), (x + 32, 0), (x + 44, 0), (x + 56, 0), (x + 44, 36), (x + 56, 36)):
        d.noeud(p)


d = Dessin()
blocs(d, 0); d.fil((60, 0), (72, 0))
bornes(d, 0, 72, 36, 'u_1', 'u_2')
d.masse((34, 36)); d.noeud((34, 36))
d.save('E5_9_enon_img1', F)

d = Dessin()
d.tension((-34, 36), (-34, 0), 'E', 'g'); d.res((-34, 0), (-6, 0), 'R'); d.fil((-6, 0), (0, 0))
blocs(d, 0); d.fil((60, 0), (84, 0)); d.fil((68, 0), (68, 13)); d.interrupteur((68, 13), (68, 23), True, 'I', 'd'); d.fil((68, 23), (68, 36))
d.fil((-34, 36), (84, 36)); d.borne((84.6, 0)); d.borne((84.6, 36))
d.noeud((68, 0)); d.noeud((68, 36))
d.fleche((-4, 33), (-4, 3), 'u_1', 'g'); d.fleche((82, 33), (82, 3), 'u_2', 'g')
d.masse((34, 36)); d.noeud((34, 36))
d.save('E5_9_enon_img2', F)

d = Dessin()
E = 36.0
g = d.graphe(0, 0, 18, 2.1)
d.axes(g, 4.3, -3, E * .82, 't/τ', 'u', -1.3)
u1 = lambda t: E * (2 / 3 - math.exp(-3 * t) / 6)
u2 = lambda t: E * (1 / 3 - math.exp(-t) / 4 - math.exp(-3 * t) / 12)
d.courbe(g, lambda t: E / 2, -1.3, 0); d.courbe(g, u1, 0, 4)
d.courbe(g, lambda t: 0, -1.3, 0, couleur=2); d.courbe(g, u2, 0, 4, couleur=2)
d.courbe(g, lambda t: u1(t) / 2, 0, 4, couleur=3)
for v, nom in ((E / 3, ('E', '3')), (2 * E / 3, ('`2`E', '3'))):
    d.repere(g, y=v, nom=nom)
    d.rappel(g, (0, v), (4, v))
graduation_y(d, g, E / 2, ('E', '2'), 'd', dy=1.8)
d.rappel(g, (.45, E / 2), (4, E / 2))
d.nommer(g, 4, u1(4), 'u_1', 1.2, .8); d.nommer(g, 4, u2(4), 'u_2', 1.2, 2.6)
d.nommer(g, 1.1, u1(1.1) / 2, 'u_1/`2`', 0, 3.6, 'middle')
d.repere(g, x=1, nom='`1`'); d.repere(g, x=3, nom='`3`')
d.save('E5_9_cor_img1', F)

# ------------------------------------------------------------------ E5.10  passe-bas à AO
d = Dessin()
a = d.aop(46, 28)
d.borne((0, 24)); d.res((.6, 24), (30, 24), 'R_1'); d.fil((30, 24), a['m'])
d.fil(a['p'], (40, 32), (40, 56))
d.fil((36, 24), (36, 0)); d.cond((36, 12), (68, 12), 'C', 'h'); d.res((36, 0), (68, 0), 'R_2')
d.fil((68, 0), (68, 28)); d.fil(a['s'], (88, 28)); d.courant(a['s'], (68, 28), 'i_s', 'b')
d.res((76, 28), (76, 56), 'R_3', 'g'); d.fil((0, 56), (88, 56)); d.masse((20, 56))
for p in ((36, 24), (36, 12), (68, 12), (68, 28), (76, 28), (76, 56), (40, 56), (20, 56)):
    d.noeud(p)
d.borne((88.6, 28)); d.borne((0, 56)); d.borne((88.6, 56)); d.fil((88, 56), (88.6, 56))
d.fleche((1.5, 53.5), (1.5, 26.5), 'u_e', 'd'); d.fleche((87, 53.5), (87, 30.5), 'u_s', 'g')
d.save('E5_10_enon_img1', F)

# ------------------------------------------------------------------ E5.11
d = Dessin()
d.bob((0, 0), (32, 0), 'L'); d.bob((32, 0), (64, 0), 'L'); d.cond((32, 0), (32, 30), 'C', 'g')
d.res((64, 0), (64, 30), 'R', 'g'); d.fil((64, 0), (78, 0))
bornes(d, 0, 78)
d.noeud((32, 0), 'B', 'h'); d.noeud((32, 30), 'M', 'b'); d.noeud((64, 0)); d.noeud((64, 30))
d.texte(-1.6, -1.6, 'A', 'end')
d.save('E5_11_enon_img1', F)


def H11(x):
    return 1 / (1 - x * x / 2 + 1j * x * (1 - x * x / 4))


d = Dessin()
g = d.bode(0, 0, 40, .9, -1, 1.12, -52, 16, 'G_{dB}', xt=(-1, 1), yt=((-20, '-`20`'), (-40, '-`40`')))
d.asymptote(g, (-.02, 13.2), (1.05, -51))
d.courbe(g, lambda X: dB(H11(10**X)), -1, 1.0)
xm = .5 * L10(8 / 3)
d.rappel(g, (xm, 0), (xm, 3.9)); d.rappel(g, (0, 3.9), (xm, 3.9))
d.nommer(g, 0, 3.9, '`3,9`', -1.2, 1.0, 'end')
d.nommer(g, L10(2), 0, '`0,30`', 1.0, -1.8)
d.point(g.P(L10(2), 0))
d.save('E5_11_cor_img1', F)


def phase11(x):
    a = cmath.phase(1 - x * x / 2 + 1j * x * (1 - x * x / 4))
    return -(a if a >= 0 else a + 2 * PI)


d = Dessin()
g = d.bode(0, 0, 40, 8, -1, 1.12, -3 * PI / 2 - .4, .7, 'φ', xt=(-1, 1),
           yt=((-PI / 2, ('-π', '2')), (-PI, '-π'), (-3 * PI / 2, ('-`3`π', '2'))), cote_x='h')
d.courbe(g, lambda X: phase11(10**X), -1, 1.05, n=900)
d.asymptote(g, (0, -3 * PI / 2), (1.05, -3 * PI / 2))
d.save('E5_11_cor_img2', F)

# ------------------------------------------------------------------ E5.12
d = Dessin()
d.res((0, 0), (34, 0), 'R'); d.bob((34, 0), (34, 22), 'L', 'g'); d.cond((34, 22), (34, 38), 'C', 'g')
d.fil((34, 0), (50, 0)); d.noeud((34, 0)); d.noeud((34, 38))
bornes(d, 0, 50, 38)
d.save('E5_12_enon_img1', F)


def creneau(q, f0=1000.0, L=10e-3, E=.5, n=600):
    """Régime périodique exact du circuit R, L, C série sous un créneau de fréquence f0."""
    w0 = 2 * PI * f0
    C, R, T = 1 / (L * w0**2), L * w0 / q, 1 / f0
    A = np.array([[-R / L, -1 / L], [1 / C, 0]])
    val, vec = np.linalg.eig(A)
    expm = lambda t: (vec @ np.diag(np.exp(val * t)) @ np.linalg.inv(vec)).real
    Phi = expm(T / 2)
    part = np.array([0, E])                                   # régime forcé sous +E
    x0 = np.linalg.solve(np.eye(2) + Phi, -(np.eye(2) - Phi) @ part)
    demi = []
    for k in range(n + 1):
        t = T / 2 * k / n
        x = expm(t) @ (x0 - part) + part
        demi.append((t, E - R * x[0]))
    return demi


def courbe_t(d, g, q):
    demi = creneau(q)
    pts = []
    for k in range(4):
        sg = 1 if k % 2 == 0 else -1
        pts += [((t + k * .0005) * 1000, sg * s) for t, s in demi]
    ts, ss = zip(*pts)
    d.brut(g.points(list(ts), list(ss), '#FF0000'), *[g.P(x, y) for x, y in pts])


d = Dessin()
for oy, q, nom in ((0, 10, 'Q = `10`'), (48, .1, 'Q = `0,1`')):
    g = d.graphe(0, oy, 38, 17)
    d.axes(g, 2.25, -1.15, 1.3, 't `(ms)`', 's `(V)`')
    for v, n_ in ((1, '`1`'), (.5, '`0,5`'), (-.5, '-`0,5`'), (-1, '-`1`')):
        d.repere(g, y=v, nom=n_)
    for v, n_ in ((.5, '`0,5`'), (1, '`1`'), (1.5, '`1,5`'), (2, '`2`')):
        p = g.P(v, 0)
        d.fil((p[0], p[1] - .7), (p[0], p[1] + .7))
        d.rappel(g, (v, 0), (v, -.72))
        d.texte(p[0] + .9, g.Y(-.72) + 2.4, n_, 'start')
    courbe_t(d, g, q)
    d.nommer(g, 1.55, 1.1, nom)
d.save('E5_12_enon_img2', F)

# ------------------------------------------------------------------ E5.13  avance de phase
d = Dessin()
d.borne((0, 0)); d.fil((.6, 0), (6, 0)); d.fil((6, -8), (6, 8)); d.fil((34, -8), (34, 8))
d.res((6, -8), (34, -8), 'R_1'); d.cond((6, 8), (34, 8), 'C', 'b'); d.fil((34, 0), (58, 0))
d.res((46, 0), (46, 32), 'R_2', 'g'); d.borne((0, 32)); d.fil((.6, 32), (58, 32))
d.borne((58.6, 0)); d.borne((58.6, 32))
for p in ((6, 0), (34, 0), (46, 0), (46, 32)):
    d.noeud(p)
d.fleche((1.5, 29), (1.5, 3), 'e', 'd'); d.fleche((57, 29), (57, 3), 's', 'g')
d.save('E5_13_enon_img1', F)

K = 111.1 / 11.1


def H13(x):
    return (1 + 1j * x * math.sqrt(K)) / (K * (1 + 1j * x / math.sqrt(K)))


d = Dessin()
g = d.bode(0, 0, 26, 1.6, -2, 2.25, -24, 5, 'G_{dB}', xt=(-2, -1, 1, 2), yt=((-10, '-`10`'), (-20, '-`20`')))
d.asymptote(g, (-2, -20), (-.5, -20), (.5, 0), (2, 0))
d.courbe(g, lambda X: dB(H13(10**X)), -2, 2)
d.nommer(g, -.5, -20, 'X_{.1} = -`0,5`', 0, 4.4, 'middle')
d.nommer(g, .5, 0, 'X_{.2} = `0,5`', 0, -1.8, 'middle')
d.save('E5_13_cor_img1', F)

d = Dessin()
g = d.bode(0, 0, 26, 22, -2, 2.25, -.2, 1.25, 'φ', xt=(-2, -1, 1, 2), cote_x='b')
d.nommer(g, 0, .958, '`55°`', -1.2, -.8, 'end')
d.courbe(g, lambda X: cmath.phase(H13(10**X)), -2, 2)
d.save('E5_13_cor_img2', F)

d = Dessin()
g = d.graphe(0, 0, 70, 70)
d.axes(g, 1.15, -.13, .62, '`Re`', '`Im`', -.08)
c, r_ = (1 + 1 / K) / 2, (1 - 1 / K) / 2
d.courbe(g, lambda x: math.sqrt(max(r_**2 - (x - c)**2, 0)), 1 / K, 1, n=600)
t = H13(1.5)
M = (t.real, t.imag)
d.fil(g.P(1 / K, 0), g.P(*M)); d.fil(g.P(1, 0), g.P(*M))
d.point(g.P(1 / K, 0), 'A', 'b'); d.point(g.P(1, 0), 'B', 'b'); d.point(g.P(*M), 'M', 'hg')
d.point(g.P(c, 0), 'I', 'b')
d.texte(g.X(0) - 1.4, g.Y(0) + 3.6, 'O', 'end')
d.texte(g.X(1 / K), g.Y(0) + 8.4, '`1/`K', 'middle'); d.texte(g.X(1), g.Y(0) + 8.4, '`1`', 'middle')
d.save('E5_13_cor_img3', F)

# ------------------------------------------------------------------ E5.14
d = Dessin()
d.borne((0, 0), 'A′', 'g'); d.res((.6, 0), (30, 0), 'R′'); d.fil((30, 0), (86, 0))
d.bob((34, 0), (34, 32), 'L', 'g'); d.res((50, 0), (50, 32), 'R', 'g'); d.cond((66, 0), (66, 32), 'C', 'g')
d.borne((0, 32), 'A', 'g'); d.fil((.6, 32), (86, 32)); d.borne((86.6, 0), 'B′', 'd'); d.borne((86.6, 32), 'B', 'd')
d.courant((70, 0), (80, 0), 'i = `0`', 'h')
for p in ((34, 0), (50, 0), (66, 0), (34, 32), (50, 32), (66, 32)):
    d.noeud(p)
d.fleche((3, 29), (3, 3), 'u', 'd'); d.fleche((82, 29), (82, 3), 'v', 'g')
d.save('E5_14_enon_img1', F)

H0, Q = 100 / 110, 100 / 11


def H14(x):
    return H0 / (1 + 1j * Q * (x - 1 / x))


d = Dessin()
g = d.graphe(0, 0, 46, 34)
d.axes(g, 2.15, -.06, 1.15, 'ω', '|H|')
d.courbe(g, lambda x: abs(H14(x)) if x else 0, 0, 2.05, n=2000)
w1 = math.sqrt(1 + 1 / (4 * Q * Q)) - 1 / (2 * Q)
w2 = w1 + 1 / Q
d.rappel(g, (0, H0), (1, H0)); d.rappel(g, (0, H0 / math.sqrt(2)), (w2, H0 / math.sqrt(2)))
d.rappel(g, (w1, 0), (w1, H0 / math.sqrt(2))); d.rappel(g, (w2, 0), (w2, H0 / math.sqrt(2)))
d.repere(g, y=H0, nom='H_o'); d.repere(g, y=H0 / math.sqrt(2), nom=('H_o', '√`2`'))
d.repere(g, x=1, nom='ω_o'); d.repere(g, x=2, nom='`2`ω_o')
d.texte(g.X(w1) - .4, g.Y(0) + 4.3, 'ω_1', 'end'); d.texte(g.X(w2) + .4, g.Y(0) + 4.3, 'ω_2', 'start')
d.save('E5_14_cor_img1', F)

d = Dessin()
g = d.graphe(0, 0, 46, 15)
d.axes(g, 2.15, -PI / 2 - .2, PI / 2 + .35, 'ω', 'φ')
d.courbe(g, lambda x: cmath.phase(H14(x)) if x else PI / 2, 0, 2.05, n=2000)
for v, n_ in ((PI / 2, ('π', '2')), (PI / 4, ('π', '4')), (-PI / 4, ('-π', '4')), (-PI / 2, ('-π', '2'))):
    d.repere(g, y=v, nom=n_)
d.repere(g, x=1, nom='ω_o', cote='hd'); d.repere(g, x=2, nom='`2`ω_o')
d.save('E5_14_cor_img2', F)

if '--planche' in sys.argv:
    planche(F, sys.argv[sys.argv.index('--planche') + 1])
else:
    print('figures écrites')
