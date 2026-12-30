"""Schémas des exercices EM8.2, EM8.3 et EM8.4 (dipôle magnétique, électroaimant)."""
import math, os, sys
ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(ICI, '..', '..', '..', 'scripts'))
import schemas             # noqa: E402,F401  (chemin de kholor_svg)
from couleurs import colorer  # noqa: E402

F = os.path.join(ICI, 'figures')
os.makedirs(F, exist_ok=True)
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


def rappel(d, a, b):
    d.fil(pt(*a), pt(*b), pointille=True)


def axe(d, a, b):
    d.fleche(pt(*a), pt(*b))


def cote(d, a, b, couleur=ORANGE):
    m = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
    vect(d, m, b, couleur)
    vect(d, m, a, couleur)


def arc(d, o, r, a0, a1, couleur=ORANGE, ry=None):
    ry = r if ry is None else ry
    pts = [(o[0] + r * math.cos(a), o[1] + ry * math.sin(a)) for a in [a0 + (a1 - a0) * i / 60 for i in range(61)]]
    courbe(d, pts[:-2], couleur, .25)
    vect(d, pts[-6], pts[-1], couleur)


# ══ EM8.2 : électroaimant de levage ═════════════════════════════════════
d = Dessin()
solide(d, (-22, 0), (-22, 32), (22, 32), (22, 0), (12, 0), (12, 22), (-12, 22), (-12, 0))
solide(d, (-22, -15), (22, -15), (22, -5), (-22, -5))
courbe(d, [(-17, -10), (-17, 27), (17, 27), (17, -10), (-17, -10)], '#000', .18, True)
for k in range(7):                                            # bobinage
    x = -9 + 3 * k
    trait(d, (x, 20.5), (x + 1.6, 33.5), '#000', .35)
d.fil(pt(-9, 20.5), pt(-9, 18), pt(-30, 18))
d.fil(pt(10.6, 33.5), pt(10.6, 39), pt(-30, 39))
vect(d, (-28, 39), (-20, 39), '#000')
nom(d, (-24, 39), 'I', 0, 2.8)
nom(d, (16, 37), 'N `spires`', 0, 0, 'start')
rappel(d, (22, 0), (29, 0))
rappel(d, (22, -5), (29, -5))
cote(d, (27, -5), (27, 0))
nom(d, (27, -2.5), 'x', 2.2, 0, 'start', ORANGE)
nom(d, (9, 10), 'ℓ_1', 0, 0)
nom(d, (0, -10), 'ℓ_2', 0, 2.4)
nom(d, (-17, 12), 'μ_{r1}', 8.0, 0)
nom(d, (0, -15), 'μ_{r2}', -12, 2.4)
d.save('EM8_2_enon_img1', F)

# ══ EM8.3 : base tournante, vue de dessus ═══════════════════════════════
d = Dessin()
O = (0, 0)
axe(d, (-6, 0), (32, 0))
nom(d, (32, 0), 'x', 1.4, -.1, 'start')
axe(d, (0, -6), (0, 30))
nom(d, (0, 30), 'y', 2.0, 0, 'start')
ang = math.radians(35)
pol = lambda r, a: (r * math.cos(a), r * math.sin(a))
vect(d, O, pol(26, ang), ACIER)
nom_vecteur(d, pol(26, ang), 'B_1', 1.4, 1.2, 'start', ACIER)
vect(d, O, pol(11, ang), '#000')
nom_vecteur(d, pol(11, ang), 'u_X', 1.6, -2.2, 'start')
vect(d, O, pol(11, ang + pi / 2), '#000')
nom_vecteur(d, pol(11, ang + pi / 2), 'u_Y', -1.4, 1.0, 'end')
arc(d, O, 19, 0, ang)
nom(d, pol(19, ang / 2), 'ωt', 2.0, 0, 'start', ORANGE)
d.brut(kc.ellipse(pt(-13, -10), 2.2, 2.2, color='#000', width=.25), pt(-15.2, -12.2), pt(-10.8, -7.8))
disque(d, (-13, -10), .45)
nom_vecteur(d, (-13, -10), 'B_0', -4.0, 0, 'end', ACIER)
disque(d, O, .5)
nom(d, O, 'O', -2.2, -3.0)
d.save('EM8_3_enon_img1', F)

# ══ EM8.3 : cône de précession ══════════════════════════════════════════
d = Dessin()
H, rx, ry = 30.0, 17.0, 5.0
axe(d, (0, -4), (0, H + 16))
nom(d, (0, H + 16), 'z', 2.0, 0, 'start')
vect(d, (-24, 8), (-24, 26), ACIER)
nom_vecteur(d, (-24, 26), 'B_0', 0, 3.0, 'middle', ACIER)
courbe(d, [(rx * math.cos(a), H + ry * math.sin(a)) for a in [2 * pi * i / 200 for i in range(201)]], '#000', .2, True)
a = math.radians(-35)
P = (rx * math.cos(a), H + ry * math.sin(a))
rappel(d, (0, 0), (-rx, H))
vect(d, (0, 0), P, ROSE)
nom_vecteur(d, P, 'μ', 2.4, -.5, 'start', ROSE)
arc(d, (0, H), rx + 2.4, math.radians(-72), math.radians(-128), ORANGE, ry + 2.4)
arc(d, (0, 0), 13, pi / 2, math.atan2(P[1], P[0]))
nom(d, (4.0, 14.5), 'θ', 0, 0, 'middle', ORANGE)
disque(d, (0, 0), .5)
nom(d, (0, 0), 'O', -2.6, -.6)
d.save('EM8_3_cor_img1', F)

# ══ EM8.4 : les deux dipôles ════════════════════════════════════════════
d = Dessin()
O, M = (0, 0), (46, 0)
rappel(d, O, M)
vect(d, O, (7, 9), ROSE)
nom_vecteur(d, (7, 9), 'm_1', 1.4, 1.0, 'start', ROSE)
vect(d, M, (M[0] - 4, 11), ROSE)
nom_vecteur(d, (M[0] - 4, 11), 'm_2', -1.4, 1.0, 'end', ROSE)
vect(d, O, (10, 0), '#000')
nom_vecteur(d, (6, 0), 'u_r', 0, -3.6)
for p, t, dx in ((O, 'O', -2.6), (M, 'M', 2.8)):
    disque(d, p, .6)
    nom(d, p, t, dx, -.4)
rappel(d, (0, 0), (0, -11))
rappel(d, (46, 0), (46, -11))
cote(d, (0, -9), (46, -9))
nom(d, (23, -9), 'r', 0, -2.8, 'middle', ORANGE)
d.save('EM8_4_enon_img1', F)

d = Dessin()
for y, sens in ((0, 'axe'), (-30, 'perp')):
    O, M = (0, y), (46, y)
    rappel(d, O, M)
    for p, n, dx in ((O, '1', -3.0), (M, '2', 3.0)):
        if sens == 'axe':
            vect(d, (p[0] - 5, y + 5), (p[0] + 5, y + 5), ROSE)
            nom_vecteur(d, (p[0], y + 5), 'm_' + n, 0, 3.2, 'middle', ROSE)
        else:
            vect(d, p, (p[0], y + 10), ROSE)
            nom_vecteur(d, (p[0], y + 10), 'm_' + n, 0, 3.2, 'middle', ROSE)
        disque(d, p, 1.3)
    s = 1 if sens == 'axe' else -1          # attraction puis répulsion
    vect(d, (0, y), (s * 11, y), PRUNE)
    nom_vecteur(d, (s * 8, y), 'F_1', 0, -4.0, 'middle', PRUNE)
    vect(d, (46, y), (46 - s * 11, y), PRUNE)
    nom_vecteur(d, (46 - s * 8, y), 'F_2', 0, -4.0, 'middle', PRUNE)
    nom(d, (23, y), '`attraction`' if sens == 'axe' else '`répulsion`', 0, 4.0)
d.save('EM8_4_cor_img1', F)
# EM8.2, corrigé : allure des lignes de champ
def cadre(x, ybas, yhaut, r=4.0):
    """Boucle à coins arrondis de demi-largeur x, entre les ordonnées ybas et yhaut."""
    pts = []
    for cx, cy, a0 in ((x - r, yhaut - r, 0), (-x + r, yhaut - r, 90), (-x + r, ybas + r, 180), (x - r, ybas + r, 270)):
        pts += [(cx + r * math.cos(math.radians(a0 + 90 * i / 12)), cy + r * math.sin(math.radians(a0 + 90 * i / 12)))
                for i in range(13)]
    return pts + pts[:1]


d = Dessin()
solide(d, (-22, 0), (-22, 32), (22, 32), (22, 0), (12, 0), (12, 22), (-12, 22), (-12, 0))
solide(d, (-22, -15), (22, -15), (22, -5), (-22, -5))
for x, ybas, yhaut in ((14.5, -7.5, 24.5), (17, -10, 27), (19.5, -12.5, 29.5)):
    courbe(d, cadre(x, ybas, yhaut), ACIER, .25)
    vect(d, (-1.5, yhaut), (1.5, yhaut), ACIER)                     # sens horaire, celui du courant de l'énoncé
    vect(d, (1.5, ybas), (-1.5, ybas), ACIER)
for y, creux in ((15, -2.2), (5, -2.6)):                      # fuites dans la fenêtre
    courbe(d, [(-12 + 24 * i / 40, y + creux * math.sin(math.pi * i / 40)) for i in range(41)], ACIER, .25, True)
for s in (-1, 1):                                             # épanouissement aux entrefers
    courbe(d, [(s * (22 + 4.5 * math.sin(math.pi * i / 40)), 4 - 14 * i / 40) for i in range(41)], ACIER, .25, True)
nom(d, (0, 7.6), '`fuites`', 0, 0, 'middle')
nom(d, (9.5, -2.5), 'B', 0, 0, 'middle', couleur=ACIER)
d.save('EM8_2_cor_img1', F)

# EM8.2 : masse que la force magnétique peut porter, selon l'épaisseur x des entrefers
mu0, N, S, I, g_ = 4e-7 * math.pi, 100, 4e-4, 1.0, 10.0
le = .20 / 2000 + .10 / (2 * 500)
masse = lambda x: mu0 * N * N * S * I * I / (g_ * (le + 2e-3 * x) ** 2)      # x en mm
x1 = (math.sqrt(mu0 * N * N * S * I * I / (4.0 * g_)) - le) / 2 * 1e3
d = Dessin()
G = d.graphe(0, 0, 300, 3.6)
d.axes(G, .222, 0, 15.5, 'x (`mm`)', '|F|/g (`kg`)')
d.courbe(G, masse, 0, .2)
ocre = kc.COURBES[1]
d.brut(kc.line(G.P(0, 4), G.P(.2, 4), color=ocre, width=kc.TC), G.P(0, 4), G.P(.2, 4))
d.texte(G.X(.2), G.Y(4) - 1.6, 'm = `4,0 kg`', 'end', ocre)
d.rappel(G, (x1, 0), (x1, 4))
d.brut(kc.point(G.P(x1, 4), 1.3), G.P(x1, 4))
d.repere(G, x=x1, nom='x_1'); d.repere(G, x=.1, nom='`0,1`'); d.repere(G, x=.2, nom='`0,2`')
d.repere(G, y=4, nom='4'); d.repere(G, y=masse(0), nom='`13`')
for a, b, t in ((x1 - .008, x1 - .045, '`collage`'), (x1 + .008, x1 + .045, '`chute`')):
    d.brut(kc.arrow(G.P(a, 1.1), G.P(b, 1.1), width=.25), G.P(a, 1.1), G.P(b, 1.1))
    d.texte(G.X((a + b) / 2), G.Y(1.7), t)
d.save('EM8_2_cor_img2', F)

print('figures EM8 écrites')
