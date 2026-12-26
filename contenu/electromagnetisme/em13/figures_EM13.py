"""Schémas des exercices EM13 (transformateur)."""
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
cos, sin = math.cos, math.sin


def pt(x, y):
    return (x, -y)


def courbe(d, pts, couleur=NOIR, largeur=.26, tirets=False):
    c = [pt(*q) for q in pts]
    d.brut(kc.poly(c, color=couleur, width=largeur, dots=tirets), *c)


def trait(d, a, b, couleur=NOIR, largeur=.2):
    d.brut(kc.line(pt(*a), pt(*b), color=couleur, width=largeur), pt(*a), pt(*b))


def suite(a, b, n=200):
    return [a + (b - a) * i / n for i in range(n + 1)]


def pol(r, a, o=(0, 0)):
    return (o[0] + r * cos(a), o[1] + r * sin(a))


def rond(d, o, r, tirets=False, couleur=NOIR, largeur=.2):
    courbe(d, [pol(r, a, o) for a in suite(0, 2 * pi, 200)], couleur, largeur, tirets)


# ══ EM13.1 : tore à deux enroulements ═══════════════════════════════════
def tore(nom_fichier):
    d = Dessin()
    r1, r2 = 12.0, 20.0
    ext = [pol(r2, t) for t in suite(0, 2 * pi, 200)]
    inte = [pol(r1, t) for t in suite(2 * pi, 0, 200)]
    fond(d, kc.poly([pt(*q) for q in ext + inte], color='none', closed=True, fill=kc.FOND_SOLIDE))
    courbe(d, ext, PRUNE, .45)
    courbe(d, inte, PRUNE, .45)
    for centre in (pi, 0.0):                                    # les deux enroulements
        for k in range(7):
            t = centre - .54 + .18 * k
            trait(d, pol(r1 - 1.2, t), pol(r2 + 1.2, t + .08), NOIR, .35)
    hg, bg = pol(r2 + 1.2, pi - .46), pol(r2, pi + .80)     # les sorties basses passent derrière le tore
    hd, bd = pol(r2 + 1.2, .62), pol(r2, -.68)
    d.fil(pt(*hg), pt(-28, 24), pt(-32, 24))
    d.fil(pt(*bg), pt(-28, -24), pt(-58, -24))
    d.res(pt(-32, 24), pt(-52, 24), 'R_1', 'h')
    d.fil(pt(-52, 24), pt(-58, 24))
    d.tension(pt(-58, -24), pt(-58, 24), 'e', 'g')
    d.fil(pt(*hd), pt(28, 24), pt(54, 24))
    d.fil(pt(*bd), pt(28, -24), pt(54, -24))
    d.res(pt(54, 24), pt(54, -24), 'R_2', 'd')
    d.courant(pt(-58, 24), pt(-54, 24), 'i_1', 'h')
    d.courant(pt(48, 24), pt(32, 24), 'i_2', 'h')
    disque(d, (-20.5, 17.5), .9)
    disque(d, (19.0, 17.8), .9)
    rond(d, (0, 0), 16, tirets=True, largeur=.25)
    vect(d, pol(16, pi / 2), (pol(16, pi / 2)[0] + 8, pol(16, pi / 2)[1]), NOIR)
    ux, uy = 4.0, 25.0
    d.brut(kc.vlabel(ux, -uy, 'u', 'θ', sub_it=True, anchor='middle'), (ux - 4, -uy - 4), (ux + 4, -uy + 2))
    disque(d, (0, 0), .5)
    nom(d, (0, 0), 'O', -2.0, -2.2)
    vect(d, (0, 0), pol(16, -1.15), ORANGE)
    nom(d, pol(9, -1.15), 'a', 2.2, 0, couleur=ORANGE)
    d.save(nom_fichier, F)


tore('EM13_1_enon_img1')

d = Dessin()
X = lambda u: 14.0 * u
Y = lambda y: 24.0 * y
d.fleche(pt(0, 0), pt(X(4.6), 0))
nom(d, (X(4.6), 0), 't/τ', 1.4, -.1, 'start')
d.fleche(pt(0, Y(-.75)), pt(0, Y(1.35)))
for y, texte in ((1, 'E/R_1'), (.5, 'i_1(0^+)'), (-.5, 'i_2(0^+)')):
    trait(d, (-.8, Y(y)), (.8, Y(y)))
    nom(d, (0, Y(y)), texte, -1.8, 0, 'end')
nom(d, (0, 0), '`0`', -2.0, -2.4)
for k in range(1, 5):
    trait(d, (X(k), -.8), (X(k), .8))
    nom(d, (X(k), 0), '`%d`' % k, 0, 3.0)
d.fil(pt(0, Y(1)), pt(X(4.3), Y(1)), pointille=True)
courbe(d, [(X(u), Y(1 - .5 * math.exp(-u))) for u in suite(0, 4.3, 300)], ACIER, .45)
courbe(d, [(X(u), Y(-.5 * math.exp(-u))) for u in suite(0, 4.3, 300)], PRUNE, .45)
nom(d, (X(2.2), Y(1 - .5 * math.exp(-2.2))), 'i_1', 0, -3.6, couleur=ACIER)
nom(d, (X(1.5), Y(-.5 * math.exp(-1.5))), 'i_2', 1.2, -3.6, couleur=PRUNE)
d.save('EM13_1_cor_graphe1', F)


# ══ EM13.2 : transformateur alimentant une lampe ════════════════════════
def montage(nom_fichier, reel=False):
    d = Dessin()
    cx1, cx2, cy = 43.0 if reel else 30.0, 55.0 if reel else 42.0, 17.0
    gauche, droite = cx1 - 7.1, cx2 + 7.1
    fin = 108.0 if reel else 72.0
    d.tension(pt(0, 0), pt(0, 34), 'e', 'g')
    if reel:
        d.fil(pt(0, 34), pt(4, 34))
        d.res(pt(4, 34), pt(22, 34), 'R_1', 'h')
        d.fil(pt(22, 34), pt(gauche - 6, 34), pt(gauche, cy + 7.1))
    else:
        d.fil(pt(0, 34), pt(gauche - 6, 34), pt(gauche, cy + 7.1))
    d.fil(pt(gauche, cy - 7.1), pt(gauche - 6, 0), pt(0, 0))
    rond(d, (cx1, cy), 10)
    rond(d, (cx2, cy), 10)
    disque(d, (cx1 - 8, cy + 10.4), .9)
    disque(d, (cx2 + 8, cy + 10.4), .9)
    if reel:
        d.fil(pt(droite, cy + 7.1), pt(droite + 6, 34), pt(droite + 14, 34))
        d.res(pt(droite + 14, 34), pt(droite + 32, 34), 'R_2', 'h')
        d.fil(pt(droite + 32, 34), pt(fin, 34))
    else:
        d.fil(pt(droite, cy + 7.1), pt(droite + 6, 34), pt(fin, 34))
    d.res(pt(fin, 34), pt(fin, 0), 'R', 'g')
    d.fil(pt(fin, 0), pt(droite + 6, 0), pt(droite, cy - 7.1))
    d.courant(pt(0, 34), pt(4, 34), 'i_1', 'h')
    d.courant(pt(droite + 6, 34), pt(droite + 13, 34), 'i_2', 'h')
    vect(d, (fin + 6, 8), (fin + 6, 26), NOIR)
    nom(d, (fin + 6, 17), 'u_2', 1.6, 0, 'start')
    if reel:
        for x, texte, dx, ancre in ((gauche - 5, "u_1'", -1.6, 'end'), (droite + 5, "u_2'", 1.6, 'start')):
            vect(d, (x, 8), (x, 26), NOIR)
            nom(d, (x, 17), texte, dx, 0, ancre)
    d.save(nom_fichier, F)


montage('EM13_2_enon_img1')
montage('EM13_2_cor_img1', reel=True)

print('figures EM13 écrites')
