"""Schémas des exercices MF2.1 à MF2.4 (cinématique des fluides, conservation de la masse).
Toutes les courbes sont calculées à partir des expressions des corrigés."""
import math, os, sys
ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(ICI, '..', '..', '..', 'scripts'))
import schemas             # noqa: E402,F401  (chemin de kholor_svg)
from couleurs import colorer  # noqa: E402

F = os.path.join(ICI, 'figures')
os.makedirs(F, exist_ok=True)
colorer(globals())
NOIR = '#000'


def pt(x, y):
    return (x, -y)


def courbe(d, pts, couleur=NOIR, largeur=.26, points_ronds=False):
    c = [pt(*q) for q in pts]
    d.brut(kc.poly(c, color=couleur, width=largeur, dots=points_ronds), *c)


def pointe(d, p, u, couleur, largeur=.26):
    """Pointe de flèche posée en p sur une courbe, dans la direction u."""
    n = math.hypot(*u)
    u = (u[0] / n, u[1] / n)
    d.brut(kc.arrow(pt(p[0] - 1.1 * u[0], p[1] - 1.1 * u[1]), pt(p[0] + .9 * u[0], p[1] + .9 * u[1]),
                    color=couleur, width=largeur), pt(*p))


def fleche(d, a, b, nom_=None, dx=0.0, dy=0.0, couleur=NOIR):
    if couleur == NOIR:
        d.fleche(pt(*a), pt(*b))
    else:
        vect(d, a, b, couleur)
    if nom_:
        nom(d, b, nom_, dx, dy, couleur=couleur)


def rappel(d, a, b):
    d.fil(pt(*a), pt(*b), pointille=True)


def unitaire(d, x, y, indice):
    """Nom d'un vecteur de base, indice de coordonnée en italique."""
    q = pt(x, y)
    d.brut(kc.vlabel(q[0] - 1.6, q[1] + 1.1, 'u', indice, sub_it=True),
           (q[0] - 2.2, q[1] - 3.4), (q[0] + 2.2, q[1] + 2.8))


def racine(f, a, b):
    """Racine de f, croissante, sur [a, b] (dichotomie)."""
    for _ in range(80):
        m = (a + b) / 2
        a, b = (m, b) if f(m) < 0 else (a, m)
    return (a + b) / 2


# ══ MF2.1 : sphère dans un écoulement ═══════════════════════════════════
d = Dessin()
RS = 11.0
cercle(d, (0, 0), RS, plein=True)
fleche(d, (-34, 0), (36, 0))
nom(d, (36, 0), 'z', 0, -3.4)
for y in (-13, -6.5, 6.5, 13):
    vect(d, (-32, y), (-22, y), kc.PRUNE)
nom_vecteur(d, (-27, 13), 'v_0', dy=3.0, couleur=kc.PRUNE)
th = math.radians(40)
M = (25 * math.cos(th), 25 * math.sin(th))
d.fil(pt(0, 0), pt(*M))
disque(d, M, .6); nom(d, M, 'M', 2.4, 1.2)
arc(d, (0, 0), 7.0, 0, th, '')
nom(d, (8.9 * math.cos(th / 2), 8.9 * math.sin(th / 2)), 'θ', .4, 0, couleur=kc.ORANGE)
nom(d, (13 * math.cos(th), 13 * math.sin(th)), 'r', -1.2, 2.2)
disque(d, (0, 0), .5); nom(d, (0, 0), 'O', -.6, -3.4)
bas = (RS * math.cos(math.radians(-50)), RS * math.sin(math.radians(-50)))
rappel(d, (0, 0), bas)
nom(d, (bas[0] / 2, bas[1] / 2), 'R', 2.0, .4)
fleche(d, (24, -6), (31, -6))
unitaire(d, 28, -9.6, 'z')
d.save('MF2_1_enon_img1', F)

# base locale
d = Dessin()
th = math.radians(35)
O = (0, 0)
fleche(d, O, (20, 0))
unitaire(d, 22.4, -.6, 'z')
ur = (math.cos(th), math.sin(th))
ut = (-math.sin(th), math.cos(th))
fleche(d, O, (15 * ur[0], 15 * ur[1]))
unitaire(d, 15 * ur[0] + 2.6, 15 * ur[1] + .8, 'r')
fleche(d, O, (15 * ut[0], 15 * ut[1]))
nom_vecteur(d, (15 * ut[0], 15 * ut[1]), 'u_θ', dx=-2.4, dy=1.0, couleur=NOIR)
arc(d, O, 7.0, 0, th, '')
nom(d, (9.2 * math.cos(th / 2), 9.2 * math.sin(th / 2)), 'θ', .4, 0, couleur=kc.ORANGE)
disque(d, O, .6); nom(d, O, 'M', -2.4, -2.6)
d.save('MF2_1_cor_img1', F)

# lignes de courant et équipotentielles
d = Dessin()
RS = 12.0
XM, YM = 34.0, 26.0
cercle(d, (0, 0), RS, plein=True)
# lignes de courant : sin²θ (r² − R³/r) = b²
for b in (3.0, 7.5, 12.5, 18.0, 23.5):
    pts = []
    n = 600
    for i in range(1, n):
        t = math.pi - math.pi * i / n
        g = (b / math.sin(t)) ** 2
        r = racine(lambda r: r * r - RS ** 3 / r - g, RS, 4000.0)
        x, y = r * math.cos(t), r * math.sin(t)
        if abs(x) <= XM and y <= YM:
            pts.append((x, y))
    for s in (1, -1):
        q = [(x, s * y) for x, y in pts]
        courbe(d, q, kc.ACIER, .3)
        i = min(range(len(q)), key=lambda i: abs(q[i][0] + 25))
        pointe(d, q[i], (q[i + 1][0] - q[i][0], q[i + 1][1] - q[i][1]), kc.ACIER)
for x0, x1 in ((-XM, -RS), (RS, XM)):
    courbe(d, [(x0, 0), (x1, 0)], kc.ACIER, .3)
    pointe(d, ((x0 + x1) / 2, 0), (1, 0), kc.ACIER)
# équipotentielles : (r + R³/2r²) cos θ = c
f = lambda r: r + RS ** 3 / (2 * r * r)
for c in (6.0, 12.0, 18.0, 24.0, 30.0):
    t0 = math.acos(c / (1.5 * RS)) if c < 1.5 * RS else 0.0
    pts = []
    n = 500
    for i in range(n + 1):
        u = (i / n) ** 2                       # plus de points près de la sphère
        t = t0 + u * (math.pi / 2 - 1e-3 - t0)
        cible = max(c / math.cos(t), 1.5 * RS)
        r = racine(lambda r: f(r) - cible, RS, 1e5)
        x, y = r * math.cos(t), r * math.sin(t)
        if y > YM:
            break
        pts.append((x, y))
    for sx in (1, -1):
        for sy in (1, -1):
            courbe(d, [(sx * x, sy * y) for x, y in pts], kc.VIEUX_ROSE, .35, True)
for s in (1, -1):
    courbe(d, [(0, s * RS), (0, s * YM)], kc.VIEUX_ROSE, .35, True)
disque(d, (-RS, 0), .55); nom(d, (-RS, 0), 'A', 2.6, -1.0)
disque(d, (RS, 0), .55); nom(d, (RS, 0), 'B', -2.6, -1.0)
fleche(d, (XM, 0), (XM + 7, 0))
nom(d, (XM + 7, 0), 'z', 0, -3.4)
d.save('MF2_1_cor_img2', F)

# ══ MF2.2 : écoulement (−kx, ky) ═══════════════════════════════════════
U, L = 8.5, 3.0                                # échelle (mm) et demi-côté du domaine


def p2(x, y, ox=0.0):
    return (ox + U * x, U * y)


def courant(c, sx, sy, n=200):
    """Branche |x y| = c du quadrant (sx, sy), parcourue dans le sens de l'écoulement."""
    a = c / L
    return [(sx * L * (a / L) ** (i / n), sy * c / (L * (a / L) ** (i / n))) for i in range(n + 1)]


def equipotentielles(n=200):
    out = []
    for c in (.8, 2.5, 5.0):                   # |y² − x²| = c
        for s in (1, -1):
            for axe_y in (False, True):
                v = L * L - c
                if v <= 0:
                    continue
                m = math.sqrt(v)
                q = []
                for i in range(-n, n + 1):
                    a = m * i / n
                    b = s * math.sqrt(a * a + c)
                    q.append((a, b) if axe_y else (b, a))
                out.append(q)
    for s in (1, -1):
        out.append([(-L, -s * L), (L, s * L)])
    return out


def plan(d, couleur_c, couleur_e, fleches):
    for c in (.5, 1.6, 3.6):
        for sx in (1, -1):
            for sy in (1, -1):
                q = courant(c, sx, sy)
                courbe(d, [p2(*v) for v in q], couleur_c, .3)
                if fleches:
                    x = math.sqrt(c) * 1.45
                    pointe(d, p2(sx * x, sy * c / x), (-sx * x, sy * c / x), couleur_c)
    for q in equipotentielles():
        courbe(d, [p2(*v) for v in q], couleur_e, .35, True)
    if fleches:                                # les axes portent aussi des lignes de courant
        for s in (1, -1):
            pointe(d, p2(2.5 * s, 0), (-s, 0), couleur_c)
            pointe(d, p2(0, 2.5 * s), (0, s), couleur_c)
    fleche(d, p2(-L - .3, 0), p2(L + .5, 0))
    fleche(d, p2(0, -L - .3), p2(0, L + .5))
    nom(d, p2(L + .5, 0), 'x', 0, -3.4)
    nom(d, p2(0, L + .5), 'y', 2.6, -.8)
    nom(d, p2(0, 0), 'O', -2.4, -3.2)


d = Dessin()
plan(d, NOIR, NOIR, False)
d.save('MF2_2_enon_img1', F)

d = Dessin()
plan(d, kc.ACIER, kc.VIEUX_ROSE, True)
d.save('MF2_2_cor_img1', F)


def hachures(d, a, b, n):
    """Paroi de a à b, hachurée du côté n (vecteur unitaire hors du fluide)."""
    guide(d, a, b)
    long = math.hypot(b[0] - a[0], b[1] - a[1])
    u = ((b[0] - a[0]) / long, (b[1] - a[1]) / long)
    s = 1.5
    while s <= long:
        p = (a[0] + u[0] * s, a[1] + u[1] * s)
        d.fil(pt(*p), pt(p[0] + 1.7 * n[0] - 1.2 * u[0], p[1] + 1.7 * n[1] - 1.2 * u[1]))
        s += 2.6


d = Dessin()
V = 7.5
for ox, coin in ((0.0, False), (36.0, True)):
    q_ = (lambda x, y, ox=ox: (ox + V * x, V * y))
    for c in (.5, 1.6, 3.6):
        for sy in ((1,) if coin else (1, -1)):
            q = courant(c, 1, sy)
            courbe(d, [q_(*v) for v in q], kc.ACIER, .3)
            x = math.sqrt(c) * 1.45
            pointe(d, q_(x, sy * c / x), (-x, sy * c / x), kc.ACIER)
    if coin:
        hachures(d, q_(0, 0), q_(0, L), (-1, 0))
        hachures(d, q_(0, 0), q_(L, 0), (0, -1))
    else:
        courbe(d, [q_(L, 0), q_(0, 0)], kc.ACIER, .3)
        pointe(d, q_(1.6, 0), (-1, 0), kc.ACIER)
        hachures(d, q_(0, -L), q_(0, L), (-1, 0))
    nom(d, q_(L / 2, -L), '`(b)`' if coin else '`(a)`', 0, -6.0)
d.save('MF2_2_cor_img2', F)

# ══ MF2.3 : trajectoire hélicoïdale ════════════════════════════════════
d = Dessin()
B, P, K = 13.0, 18.0, .32                      # rayon, pas, aplatissement des cercles


def helice(t):
    return (B * math.cos(t), P * t / (2 * math.pi) + K * B * math.sin(t))


for z in (0, 2 * P):
    for t0, t1, cache in ((0, math.pi, True), (math.pi, 2 * math.pi, False)):
        q = [(B * math.cos(t0 + (t1 - t0) * i / 60), z + K * B * math.sin(t0 + (t1 - t0) * i / 60))
             for i in range(61)]
        courbe(d, q, NOIR, .2, cache)
for s in (-1, 1):
    rappel(d, (s * B, 0), (s * B, 2 * P))
fleche(d, (0, 0), (0, 2 * P + 9))
nom(d, (0, 2 * P + 9), 'z', 2.4, -1.0)
for tour in (0, 1):
    for demi, cache in ((0, True), (1, False)):
        a = 2 * math.pi * tour + math.pi * demi
        courbe(d, [helice(a + math.pi * i / 90) for i in range(91)], kc.ACIER, .35, cache)
t = 2 * math.pi * 0.865                        # point M, sur une partie visible
M = helice(t)
H = (0, P * t / (2 * math.pi))
rappel(d, H, M)
vx, vy = -B * math.sin(t), P / (2 * math.pi) + K * B * math.cos(t)
k_ = 11.0 / math.hypot(vx, vy)
vect(d, M, (M[0] + k_ * vx, M[1] + k_ * vy), kc.PRUNE)
nom_vecteur(d, (M[0] + k_ * vx, M[1] + k_ * vy), 'v', dx=.6, dy=3.4, couleur=kc.PRUNE)
fin = (M[0] + .72 * (H[0] - M[0]), M[1] + .72 * (H[1] - M[1]))
vect(d, M, fin)
nom_vecteur(d, fin, 'a', dx=1.6, dy=2.4)
disque(d, M, .8); nom(d, M, 'M', 1.4, -3.8)
disque(d, H, .5); nom(d, H, 'H', -2.6, .4)
disque(d, helice(0), .6)
disque(d, (0, 0), .5); nom(d, (0, 0), 'O', -2.4, -2.4)
rappel(d, (0, 0), (B, 0)); nom(d, (B / 2, 0), 'b', 0, 2.2)
for z in (0, P):
    rappel(d, (B, z), (B + 11, z))
fleche(d, (B + 9.5, P / 2), (B + 9.5, 0), None, couleur=kc.ORANGE)
fleche(d, (B + 9.5, P / 2), (B + 9.5, P), None, couleur=kc.ORANGE)
nom(d, (B + 9.5, P / 2), 'p', 2.8, 0, couleur=kc.ORANGE)
d.save('MF2_3_cor_img1', F)


# ══ MF2.4 : conduite qui s'élargit ═════════════════════════════════════
def conduite(d):
    h, H_ = 4.0, 10.0
    for s in (1, -1):
        guide(d, (-30, s * h), (-5, s * h))
        guide(d, (-5, s * h), (7, s * H_))
        guide(d, (7, s * H_), (32, s * H_))
    rappel(d, (-33, 0), (35, 0))


def cote(d, x, h, nom_, dx):
    fleche(d, (x, 0), (x, h))
    fleche(d, (x, 0), (x, -h))
    nom(d, (x, h / 2), nom_, dx, 0)


d = Dessin()
conduite(d)
cote(d, -27, 4.0, 'd', -2.2)
cote(d, 29, 10.0, "d'", 2.6)
vect(d, (-21, 1.6), (-9, 1.6), kc.PRUNE); nom_vecteur(d, (-15, 1.6), 'v', dy=5.4, couleur=kc.PRUNE)
vect(d, (13, 2.0), (18, 2.0), kc.PRUNE); nom_vecteur(d, (15.5, 2.0), "v'", dy=3.0, couleur=kc.PRUNE)
nom(d, (-15, -1.5), 'ρ', 0, 0)
d.save('MF2_4_enon_img1', F)

d = Dessin()
h, H_ = 4.0, 10.0
fond(d, kc.poly([pt(*q) for q in ((-18, h), (-5, h), (7, H_), (20, H_), (20, -H_), (7, -H_), (-5, -h), (-18, -h))],
                color='none', closed=True, fill=kc.FOND_REGION))
conduite(d)
courbe(d, [(-18, -h - 2), (-18, h + 2)], kc.ORANGE, .4)
courbe(d, [(20, -H_ - 2), (20, H_ + 2)], kc.ORANGE, .4)
nom(d, (-18, h + 2), 'S', 0, 2.6, couleur=kc.ORANGE)
nom(d, (20, H_ + 2), "S'", 0, 2.6, couleur=kc.ORANGE)
vect(d, (-29, 1.6), (-20, 1.6), kc.PRUNE); nom(d, (-24.5, 1.6), 'D_m', 0, 5.6)
vect(d, (22, 2.0), (31, 2.0), kc.PRUNE); nom(d, (26.5, 2.0), 'D_m', 0, 3.0)
d.save('MF2_4_cor_img1', F)
