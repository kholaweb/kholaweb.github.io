"""Schémas des exercices EM11.13, 19, 22, 23, 24 et 25."""
import math, os, sys
ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(ICI, '..', '..', '..', 'scripts'))
import schemas             # noqa: E402,F401  (chemin de kholor_svg)
from couleurs import colorer  # noqa: E402

F = os.path.join(ICI, 'figures')
colorer(globals())
ACIER, PRUNE, ROSE, ORANGE = kc.ACIER, kc.PRUNE, kc.VIEUX_ROSE, kc.ORANGE
pi = math.pi


def pt(x, y):
    return (x, -y)


def courbe(d, pts, couleur='#000', largeur=.26, tirets=False):
    c = [pt(*q) for q in pts]
    d.brut(kc.poly(c, color=couleur, width=largeur, dots=tirets), *c)


def trait(d, a, b, couleur='#000', largeur=.2):
    d.brut(kc.line(pt(*a), pt(*b), color=couleur, width=largeur), pt(*a), pt(*b))


def fond(d, couleur, *pts):
    c = [pt(*q) for q in pts]
    d.brut(kc.poly(c + [c[0]], color=couleur, width=.01, fill=couleur), *c)


def rappel(d, a, b):
    d.fil(pt(*a), pt(*b), pointille=True)


def axe(d, a, b):
    d.fleche(pt(*a), pt(*b))


def cote(d, a, b, couleur=ORANGE):
    m = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
    vect(d, m, b, couleur)
    vect(d, m, a, couleur)


def arc(d, o, r, a0, a1, couleur=ORANGE):
    pts = [(o[0] + r * math.cos(a), o[1] + r * math.sin(a)) for a in [a0 + (a1 - a0) * i / 60 for i in range(61)]]
    courbe(d, pts[:-3], couleur, .25)
    vect(d, pts[-8], pts[-1], couleur)


def rond(d, p, r=2.0):
    d.brut(kc.ellipse(pt(*p), r, r, color='#000', width=.25, fill='#fff'), pt(p[0] - r, p[1] - r), pt(p[0] + r, p[1] + r))


def rentrant(d, p, r=2.0):
    rond(d, p, r)
    k = r * .7
    trait(d, (p[0] - k, p[1] - k), (p[0] + k, p[1] + k))
    trait(d, (p[0] - k, p[1] + k), (p[0] + k, p[1] - k))


def sortant(d, p, r=2.0):
    rond(d, p, r)
    disque(d, p, .45)


def metal(d, x0, y0, x1, y1):
    fond(d, kc.FOND_SOLIDE, (x0, y0), (x1, y0), (x1, y1), (x0, y1))
    k = y0 - (x1 - x0)
    while k < y1:
        a, b = max(k, y0), min(k + (x1 - x0), y1)
        if b > a:
            trait(d, (x0 + a - k, a), (x0 + b - k, b), '#000', .12)
        k += 3.2


# ══ EM11.13 : effet de peau ═════════════════════════════════════════════
d = Dessin()
metal(d, 0, -20, 40, 24)
trait(d, (0, -20), (0, 24), '#000', .5)
axe(d, (-24, 0), (52, 0))
nom(d, (52, 0), 'z', 1.4, -.2, 'start')
axe(d, (0, -22), (0, 34))
nom(d, (0, 34), 'x', 2.0, 0, 'start')
sortant(d, (0, 0))
nom(d, (0, 0), 'O', 3.6, -3.8)
nom(d, (0, 0), 'y', -3.6, -3.8)
vect(d, (0, 2.0), (0, 18), ACIER)
nom_vecteur(d, (0, 14), 'E', -2.2, 0, 'end', ACIER)
fond(d, '#FFFFFF', (14, 14.5), (34, 14.5), (34, 22.5), (14, 22.5))
nom(d, (24, 18), '`métal` : γ', 0, 0)
nom(d, (-14, 18), '`vide`', 0, 0)
d.save('EM11_13_enon_img1', F)

d = Dessin()
X, Y = 14.0, 26.0
U = [5.2 * i / 260 for i in range(261)]
axe(d, (0, 0), (X * 5.7, 0))
nom(d, (X * 5.7, 0), 'z', 1.4, -.2, 'start')
axe(d, (0, -Y * .75), (0, Y * 1.3))
nom(d, (0, Y * 1.3), 'E/E_0', 2.0, 0, 'start')
courbe(d, [(X * u, Y * math.exp(-u)) for u in U], PRUNE, .25, True)
courbe(d, [(X * u, -Y * math.exp(-u)) for u in U], PRUNE, .25, True)
courbe(d, [(X * u, Y * math.exp(-u) * math.cos(u)) for u in U], ACIER, .45)
for k, s in ((1, 'δ'), (2, '`2`δ'), (3, '`3`δ'), (4, '`4`δ'), (5, '`5`δ')):
    trait(d, (X * k, -.9), (X * k, .9))
    nom(d, (X * k, -Y * .62), s, 0, 0)
    rappel(d, (X * k, -Y * .55), (X * k, -1.4))
for v, s in ((1, '`1`'), (-.37, ''), (.37, '`0,37`')):
    if s:
        trait(d, (-.9, Y * v), (0, Y * v))
        nom(d, (0, Y * v), s, -2.4, 0, 'end')
rappel(d, (0, Y * math.exp(-1)), (X, Y * math.exp(-1)))
nom(d, (X * 1.5, Y * .5), '`e`^{−z/δ}', 0, 0, 'start', PRUNE)
d.save('EM11_13_cor_img1', F)

# ══ EM11.19 : dipôle oscillant ══════════════════════════════════════════
d = Dessin()
O = (0, 0)
axe(d, (0, -16), (0, 44))
nom(d, (0, 44), 'z', -2.0, 0, 'end')
th = math.radians(50)
u = (math.sin(th), math.cos(th))
t = (math.cos(th), -math.sin(th))
M = (34 * u[0], 34 * u[1])
trait(d, O, M, '#000', .3)
vect(d, M, (M[0] + 13 * u[0], M[1] + 13 * u[1]), '#000')
nom_vecteur(d, (M[0] + 13 * u[0], M[1] + 13 * u[1]), 'e_r', 2.0, 0, 'start')
vect(d, M, (M[0] + 13 * t[0], M[1] + 13 * t[1]), '#000')
nom_vecteur(d, (M[0] + 13 * t[0], M[1] + 13 * t[1]), 'e_θ', 1.6, -1.6, 'start')
rentrant(d, (M[0] + 19, M[1] + 9))
nom_vecteur(d, (M[0] + 19, M[1] + 9), 'e_φ', 4.0, 0, 'start')
disque(d, M, .6)
nom(d, M, 'M', -3.2, 1.4, 'end')
nom(d, (M[0] / 2, M[1] / 2), 'r', 2.0, -1.4, 'start')
arc(d, O, 16, pi / 2, pi / 2 - th)
nom(d, (16 * math.sin(th / 2), 16 * math.cos(th / 2)), 'θ', .8, 3.0, 'middle', ORANGE)
for y, s, q in ((8, 'S_2', 'q(t)'), (-8, 'S_1', '−q(t)')):
    disque(d, (0, y), 1.4)
    nom(d, (0, y), s, 3.0, -.6, 'start')
    nom(d, (0, y), q, -3.2, -.6, 'end')
disque(d, O, .5)
nom(d, O, 'O', -2.6, -.6, 'end')
d.save('EM11_19_enon_img1', F)

# ══ EM11.22 : incidence sur un métal parfait ════════════════════════════
d = Dessin()
metal(d, 34, -18, 46, 28)
trait(d, (34, -18), (34, 28), '#000', .5)
axe(d, (-26, 0), (56, 0))
nom(d, (56, 0), 'x', 1.4, -.2, 'start')
axe(d, (0, -16), (0, 34))
nom(d, (0, 34), 'y', 2.0, 0, 'start')
sortant(d, (0, 0))
nom(d, (0, 0), 'z', -3.6, -3.8)
nom(d, (0, 0), 'O', 3.6, -3.8)
nom(d, (34, 0), 'a', -2.6, -3.8)
vect(d, (6, 16), (24, 16), ROSE)
nom_vecteur(d, (16, 16), 'k_i', 0, 3.4, 'middle', ROSE)
nom(d, (-16, 24), '`vide`', 0, 0)
nom(d, (50, 14), '`métal`', 0, 0, 'start')
nom(d, (50, 9), '`parfait`', 0, 0, 'start')
d.save('EM11_22_enon_img1', F)


def amplitudes(d, x0, x1, fe, fb, H):
    xs = [x0 + (x1 - x0) * i / 300 for i in range(301)]
    courbe(d, [(x, H * fe(x)) for x in xs], ACIER, .45)
    courbe(d, [(x, H * fb(x)) for x in xs], ROSE, .45, True)


d = Dessin()
lam, H = 32.0, 20.0
k = 2 * pi / lam
metal(d, 0, 0, 9, 28)
trait(d, (0, 0), (0, 28), '#000', .5)
axe(d, (-58, 0), (20, 0))
nom(d, (20, 0), 'x', 1.4, -.2, 'start')
amplitudes(d, -52, 0, lambda x: abs(math.sin(k * x)), lambda x: abs(math.cos(k * x)), H)
for p, s in ((0, 'a'), (-lam / 2, 'a − λ/2'), (-lam, 'a − λ'), (-3 * lam / 2, 'a − `3`λ/2')):
    trait(d, (p, -.9), (p, .9))
    nom(d, (p, 0), s, 0, -4.4)
trait(d, (-50, 30), (-44, 30), ACIER, .45)
nom(d, (-42, 30), '`champ` E', 0, -.4, 'start', ACIER)
courbe(d, [(-22, 30), (-16, 30)], ROSE, .45, True)
nom(d, (-14, 30), '`champ` B', 0, -.4, 'start', ROSE)
d.save('EM11_22_cor_img1', F)

# ══ EM11.23 : cavité ════════════════════════════════════════════════════
d = Dessin()
metal(d, -8, -14, 0, 26)
metal(d, 48, -14, 56, 26)
for x in (0, 48):
    trait(d, (x, -14), (x, 26), '#000', .5)
axe(d, (-14, 0), (66, 0))
nom(d, (66, 0), 'x', 1.4, -.2, 'start')
axe(d, (0, -16), (0, 34))
nom(d, (0, 34), 'z', 2.0, 0, 'start')
rentrant(d, (0, 0))
fond(d, '#FFFFFF', (-6, -6.5), (-1.4, -6.5), (-1.4, -1.4), (-6, -1.4))
nom(d, (0, 0), 'O', 3.6, -3.8)
nom(d, (0, 0), 'y', -3.6, -3.8)
nom(d, (48, 0), 'L', -2.6, -3.8)
vect(d, (24, 0), (24, 14), ACIER)
nom_vecteur(d, (24, 11), 'E', 2.0, 0, 'start', ACIER)
nom(d, (24, -9), '`vide`', 0, 0)
d.save('EM11_23_enon_img1', F)

d = Dessin()
Lc, H = 66.0, 20.0
metal(d, -7, 0, 0, 28)
metal(d, Lc, 0, Lc + 7, 28)
for x in (0, Lc):
    trait(d, (x, 0), (x, 28), '#000', .5)
axe(d, (-10, 0), (Lc + 16, 0))
nom(d, (Lc + 16, 0), 'x', 1.4, -.2, 'start')
amplitudes(d, 0, Lc, lambda x: abs(math.sin(3 * pi * x / Lc)), lambda x: abs(math.cos(3 * pi * x / Lc)), H)
for p, s in ((0, '`0`'), (Lc / 3, 'L/`3`'), (2 * Lc / 3, '`2`L/`3`'), (Lc, 'L')):
    trait(d, (p, -.9), (p, .9))
    nom(d, (p, 0), s, 0, -4.4)
trait(d, (2, 32), (8, 32), ACIER, .45)
nom(d, (10, 32), '`champ` E', 0, -.4, 'start', ACIER)
courbe(d, [(38, 32), (44, 32)], ROSE, .45, True)
nom(d, (46, 32), '`champ` B', 0, -.4, 'start', ROSE)
d.save('EM11_23_cor_img1', F)

# ══ EM11.24 : atome de Thomson ══════════════════════════════════════════
d = Dessin()
R = 24.0
d.brut(kc.ellipse(pt(0, 0), R, R, color='#000', width=.35, fill='#F3E7C9'), pt(-R, -R), pt(R, R))
axe(d, (0, -30), (0, 36))
nom(d, (0, 36), 'z', 2.0, 0, 'start')
a = math.radians(48)
M = (11 * math.cos(a), 11 * math.sin(a))
trait(d, (0, 0), M, '#000', .3)
vect(d, M, (M[0] + 6 * math.cos(a), M[1] + 6 * math.sin(a)), '#000')
nom_vecteur(d, (M[0] + 6 * math.cos(a), M[1] + 6 * math.sin(a)), 'u_r', 2.0, 0, 'start')
disque(d, M, 1.3)
nom(d, M, 'M `(`−e`)`', 2.6, -2.2, 'start')
b = math.radians(-35)
rappel(d, (0, 0), (R * math.cos(b), R * math.sin(b)))
nom(d, (R / 2 * math.cos(b), R / 2 * math.sin(b)), 'R', 0, -3.6)
disque(d, (0, 0), .55)
nom(d, (0, 0), 'O', -2.6, -.6, 'end')
nom(d, (-12, 12), '+e', 0, 0)
d.save('EM11_24_enon_img1', F)

# ══ EM11.25 : antenne demi-onde ═════════════════════════════════════════
d = Dessin()
H = 18.0
axe(d, (0, -30), (0, 42))
nom(d, (0, 42), 'z', 2.0, 0, 'start')
trait(d, (0, -H), (0, H), '#000', 1.1)
courbe(d, [(-11 * math.cos(pi * y / (2 * H)), y) for y in [-H + 2 * H * i / 80 for i in range(81)]], ROSE, .35)
for y in (-H, H):
    rappel(d, (-18, y), (0, y))
cote(d, (-16, -H), (-16, H))
nom(d, (-16, 9), 'λ/2', -1.6, 0, 'end', ORANGE)
vect(d, (0, 0), (-11, 0), ROSE)
nom(d, (-7, -4), 'I(z)', 0, 0, 'middle', ROSE)
th = math.radians(52)
M = (40 * math.sin(th), 40 * math.cos(th))
trait(d, (0, 0), M, '#000', .3)
arc(d, (0, 0), 13, pi / 2, pi / 2 - th)
nom(d, (13 * math.sin(th / 2), 13 * math.cos(th / 2)), 'θ', 1.2, 2.8, 'middle', ORANGE)
disque(d, M, .6)
nom(d, M, 'M', 2.8, 0, 'start')
nom(d, (M[0] * .6, M[1] * .6), 'r', 1.6, -2.4, 'start')
disque(d, (0, 0), .55)
nom(d, (0, 0), 'O', 2.8, -2.8, 'start')
d.save('EM11_25_enon_img1', F)

d = Dessin()
S = 34.0
axe(d, (-42, 0), (46, 0))
axe(d, (0, -20), (0, 26))
nom(d, (0, 26), 'z', 2.0, 0, 'start')
ths = [pi * (i + .0001) / 241 for i in range(241)]
Fa = lambda q: (math.cos(pi / 2 * math.cos(q)) / math.sin(q)) ** 2
for sens in (1, -1):
    courbe(d, [(sens * S * Fa(q) * math.sin(q), S * Fa(q) * math.cos(q)) for q in ths], ACIER, .45)
    courbe(d, [(sens * S * math.sin(q) ** 3, S * math.sin(q) ** 2 * math.cos(q)) for q in ths], ROSE, .35, True)
trait(d, (8, 22), (14, 22), ACIER, .45)
nom(d, (16, 22), '`antenne`', 0, -.4, 'start', ACIER)
courbe(d, [(8, 17), (14, 17)], ROSE, .35, True)
nom(d, (16, 17), '`dipôle`', 0, -.4, 'start', ROSE)
disque(d, (0, 0), .55)
nom(d, (0, 0), 'O', -2.4, -3.4, 'end')
d.save('EM11_25_cor_img1', F)
print('figures EM11 écrites')
