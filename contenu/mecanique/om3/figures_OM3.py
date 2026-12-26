"""Schémas des exercices OM3.1 à OM3.3 (ondes acoustiques)."""
import math, os, sys
ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(ICI, '..', '..', '..', 'scripts'))
import schemas             # noqa: E402,F401  (chemin de kholor_svg)
from couleurs import colorer  # noqa: E402

F = os.path.join(ICI, 'figures')
os.makedirs(F, exist_ok=True)
colorer(globals())
NOIR = '#000'
ACIER, PRUNE, ROSE, ORANGE = kc.ACIER, kc.PRUNE, kc.VIEUX_ROSE, kc.ORANGE
pi = math.pi


def pt(x, y):
    return (x, -y)


def courbe(d, pts, couleur=NOIR, largeur=.26, tirets=False):
    c = [pt(*q) for q in pts]
    d.brut(kc.poly(c, color=couleur, width=largeur, dots=tirets), *c)


def trait(d, a, b, couleur=NOIR, largeur=.2):
    d.brut(kc.line(pt(*a), pt(*b), color=couleur, width=largeur), pt(*a), pt(*b))


def rappel(d, a, b):
    d.fil(pt(*a), pt(*b), pointille=True)


def axe(d, a, b):
    d.fleche(pt(*a), pt(*b))


def cote(d, a, b, couleur=ORANGE):
    m = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
    vect(d, m, b, couleur)
    vect(d, m, a, couleur)


def suite(a, b, n=200):
    return [a + (b - a) * i / n for i in range(n + 1)]


def mot(d, x, y, texte, couleur=NOIR, ancre='middle'):
    nom(d, (x, y), '`' + texte + '`', ancre=ancre, couleur=couleur)


def onde(d, x0, x1, y):
    """Onde progressive de x0 vers x1 : sinusoïde terminée par une flèche."""
    s = 1 if x1 > x0 else -1
    fin = x1 - 4 * s
    courbe(d, [(x0 + (fin - x0) * t, y + 1.2 * math.sin(6 * pi * t)) for t in suite(0, 1)], ACIER, .3)
    vect(d, (fin, y), (x1, y), ACIER)


# ══ OM3.1 : membrane ════════════════════════════════════════════════════
d = Dessin()
rappel(d, (-44, 0), (36, 0))
axe(d, (36, 0), (48, 0))
nom(d, (48, 0), 'x', 1.4, -.1, 'start')
point_o = (0, 0)
disque(d, point_o, .5)
nom(d, point_o, 'O', 0, -3.2)
solide(d, (9, -5), (10.6, -5), (10.6, 22), (9, 22))
nom(d, (10.6, 21), 'σ', 2.4, 0)
rappel(d, (0, 0), (0, 6))
vect(d, (0, 5), (9, 5), ORANGE)        # abscisse algébrique, de O vers la membrane
nom(d, (4.5, 5), 'ξ(t)', 0, 3.0, couleur=ORANGE)
onde(d, -30, -8, 9)
mot(d, -31, 9, 'onde incidente', ancre='end')
onde(d, -8, -30, 17)
mot(d, -31, 17, 'onde réfléchie', ancre='end')
onde(d, 17, 39, 13)
mot(d, 40, 13, 'onde transmise', ancre='start')
d.save('OM3_1_enon_img1', F)

# gain en décibels, pulsation en échelle logarithmique
d = Dessin()
X = lambda lw: 14.0 * (lw + 2)          # lw = log10(ω), de -2 à 4
Y = lambda g: .65 * (g + 60)            # g en dB, de -60 à 20
GRIS = '#999'
for dec in range(-2, 4):
    for m in range(2, 10):
        x = X(dec + math.log10(m))
        trait(d, (x, Y(-60)), (x, Y(20)), GRIS, .07)
for dec in range(-2, 5):
    trait(d, (X(dec), Y(-60)), (X(dec), Y(20)), GRIS, .18)
for g in range(-60, 21, 20):
    trait(d, (X(-2), Y(g)), (X(4), Y(g)), GRIS, .18)
    nom(d, (X(-2), Y(g)), '%s%d' % ('−' if g < 0 else '', abs(g)), -1.4, 0, 'end')
for dec, t in zip(range(-2, 5), ('10^{-2}', '10^{-1}', '1', '10', '10^{2}', '10^{3}', '10^{4}')):
    nom(d, (X(dec), Y(-60)), t, 0, -3.6)
courbe(d, [(X(x), Y(-10 * math.log10(1 + (10 ** x / 2) ** 2))) for x in suite(-2, math.log10(2000), 300)], ACIER, .45)
axe(d, (X(4), Y(-60)), (X(4) + 7, Y(-60)))
nom(d, (X(4) + 7, Y(-60)), 'ω `(rad·s`^{-1}`)`', 1.4, 0, 'start')
axe(d, (X(-2), Y(20)), (X(-2), Y(20) + 6))
nom(d, (X(-2), Y(20) + 6), '20 `log` |t| `(dB)`', 1.6, 0, 'start')
d.save('OM3_1_enon_img2', F)

# ══ OM3.2 : saxophone ═══════════════════════════════════════════════════
d = Dessin()
Lc, h = 80.0, 7.0
trait(d, (0, 0), (Lc, h), PRUNE, .5)
trait(d, (0, 0), (Lc, -h), PRUNE, .5)
rappel(d, (-8, 0), (Lc + 2, 0))
axe(d, (Lc + 2, 0), (Lc + 14, 0))
nom(d, (Lc + 14, 0), 'x', 1.4, -.1, 'start')
th = math.atan(h / Lc)
arc(d, (0, 0), 44.0, -th, th, None, pointe=False)
nom(d, (44, h * 44 / Lc), 'α', 0, 2.8, couleur=ORANGE)
disque(d, (0, 0), .5)
nom(d, (0, 0), '`0`', 0, 3.0)
disque(d, (Lc, 0), .5)
nom(d, (Lc, 0), 'L', 0, 3.0)
nom(d, (Lc, h), 'P_0', 6.0, -1.5)
d.save('OM3_2_enon_img1', F)

d = Dessin()
pente = .3
r = lambda x: pente * x
for s in (1, -1):
    trait(d, (12, s * r(12)), (68, s * r(68)), PRUNE, .5)
    rappel(d, (0, 0), (12, s * r(12)))
for x in (28.0, 46.0):
    courbe(d, [(x + r(x) * .28 * math.cos(a), r(x) * math.sin(a)) for a in suite(0, 2 * pi, 120)], PRUNE, .3)
    disque(d, (x, 0), .5)
rappel(d, (0, 0), (68, 0))
axe(d, (68, 0), (80, 0))
nom(d, (80, 0), 'x', 1.4, -.1, 'start')
nom(d, (28, -r(28)), 'x', 0, -4.0)
nom(d, (46, -r(46)), 'x+`d`x', -2.0, -5.5)
nom(d, (28, r(28)), 'S(x)', -1.0, 3.6)
nom(d, (46, r(46)), 'S(x+`d`x)', -3.0, 5.2)
d.save('OM3_2_enon_img2', F)

d = Dessin()
W, H = 70.0, 36.0
axe(d, (0, 0), (W + 10, 0))
nom(d, (W + 10, 0), 'x/L', 1.4, -.1, 'start')
axe(d, (0, -10), (0, H + 8))
nom(d, (0, H + 8), '|p_n(x)/p_n(0)|', 2.0, 0, 'start')
for val, t in ((.5, '0,5'), (1.0, '1')):
    trait(d, (-.8, H * val), (.8, H * val))
    nom(d, (0, H * val), '`' + t + '`', -1.6, 0, 'end')
nom(d, (0, 0), '`0`', -2.0, -2.4)
trait(d, (W, -.8), (W, .8))
nom(d, (W, 0), '`1`', 0, -3.2)
COUL = kc.COURBES
for n, coul in ((1, COUL[0]), (2, COUL[1]), (3, COUL[3])):
    a = lambda u, n=n: abs(math.sin(n * pi * u) / (n * pi * u)) if u else 1.0
    courbe(d, [(W * u, H * a(u)) for u in suite(0, 1, 400)], coul, .4)
# chaque nom près de sa courbe, à un endroit libre
for n, coul, x, y in ((1, COUL[0], 48.0, 20.0), (2, COUL[1], 30.2, 14.0), (3, COUL[3], 9.0, 11.0)):
    nom(d, (x, y), 'n = %d' % n, 0, 0, 'middle', coul)
d.save('OM3_2_cor_graphe1', F)


# ══ OM3.3 : résonateur ═══════════════════════════════════════════════════
def resonateur(nom_fichier, bloc=False):
    d = Dessin()
    R, e, lon = 20.0, 5.0, 15.0
    a0 = math.asin(e / R)
    xc = R * math.cos(a0)
    paroi = [(R * math.cos(a), R * math.sin(a)) for a in suite(a0, 2 * pi - a0, 200)]
    air = paroi + [(xc + lon, -e), (xc + lon, e)]          # cavité et col
    fond(d, kc.poly([pt(*q) for q in air], color='none', closed=True, fill=kc.FOND_SOLIDE))
    courbe(d, paroi, PRUNE, .5)
    for s in (1, -1):
        trait(d, (xc, s * e), (xc + lon, s * e), PRUNE, .5)
    nom(d, (-8, 6), 'V_0')
    nom(d, (-4, -6), 'P_0 + y(t)')
    nom(d, (xc + lon + 16, 8), 'P_e(t)')
    if bloc:
        coins = [(xc + 3, -e + .6), (xc + lon - 1, -e + .6), (xc + lon - 1, e - .6), (xc + 3, e - .6)]
        d.brut(kc.poly([pt(*q) for q in coins], color='none', closed=True, fill=kc.FOND_ASTRE), *[pt(*q) for q in coins])
        courbe(d, coins + coins[:1], ACIER, .3, tirets=True)
        vect(d, (xc + 9, 0), (xc - 5, 0), ROSE)
        nom(d, (xc - 5, 0), 'z', -2.2, 0, couleur=ROSE)
    else:
        for x in (xc, xc + lon):
            rappel(d, (x, e), (x, e + 7))
        cote(d, (xc, e + 6), (xc + lon, e + 6))
        nom(d, (xc + lon / 2, e + 6), 'd', 0, 2.8, couleur=ORANGE)
        cote(d, (xc + lon + 3, -e), (xc + lon + 3, e))
        mot(d, xc + lon + 5, 0, 'section', ORANGE, 'start')
        nom(d, (xc + lon + 17, 0), 's', 0, 0, 'start', ORANGE)
    d.save(nom_fichier, F)


resonateur('OM3_3_enon_img1')
resonateur('OM3_3_cor_img1', bloc=True)

print('figures OM3 écrites')
