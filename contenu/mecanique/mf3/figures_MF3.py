"""Schémas et graphes des exercices MF3.1 à MF3.4 (dynamique des fluides parfaits).
Toutes les courbes sont calculées à partir des expressions des corrigés."""
import math, os, sys
ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(ICI, '..', '..', '..', 'scripts'))
import schemas             # noqa: E402,F401  (chemin de kholor_svg)
from couleurs import colorer  # noqa: E402
from kholor_svg import Graphe, I, R  # noqa: E402

F = os.path.join(ICI, 'figures')
os.makedirs(F, exist_ok=True)
colorer(globals())
NOIR = '#000'
ACIER, PRUNE, ROSE, ORANGE = kc.ACIER, kc.PRUNE, kc.VIEUX_ROSE, kc.ORANGE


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


def axe(d, a, b):
    d.fleche(pt(*a), pt(*b))


def rappel(d, a, b):
    d.fil(pt(*a), pt(*b), pointille=True)


def trait(d, a, b, couleur=NOIR, largeur=.2):
    d.brut(kc.line(pt(*a), pt(*b), color=couleur, width=largeur), pt(*a), pt(*b))


def unitaire(d, x, y, indice):
    """Nom d'un vecteur de base, indice en italique."""
    q = pt(x, y)
    d.brut(kc.vlabel(q[0] - 1.6, q[1] + 1.1, 'u', indice, sub_it=True),
           (q[0] - 2.2, q[1] - 3.4), (q[0] + 2.2, q[1] + 2.8))


def sortant(d, o, r=1.7):
    """Vecteur perpendiculaire à la figure, vers le lecteur : ⊙."""
    d.brut(kc.circle(pt(*o), r, color=NOIR, width=.25), pt(o[0] - r, o[1] - r), pt(o[0] + r, o[1] + r))
    d.brut(kc.point(pt(*o), .8), pt(*o))


def entrant(d, o, r=1.7):
    d.brut(kc.circle(pt(*o), r, color=NOIR, width=.25), pt(o[0] - r, o[1] - r), pt(o[0] + r, o[1] + r))
    c = r * .707
    for s in (1, -1):
        trait(d, (o[0] - c, o[1] - s * c), (o[0] + c, o[1] + s * c))


def cote(d, a, b, couleur=ORANGE):
    """Longueur mise en évidence : double flèche."""
    m = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
    vect(d, m, b, couleur)
    vect(d, m, a, couleur)


def graphe(d, g, x1, y0, y1, nom_x, nom_y, xt=(), yt=(), xn=None, yn=None, x0=0):
    """Axes et graduations d'un graphe (repère SVG de la figure)."""
    s = g.axes(x0, x1, y0, y1)
    if xt:
        s += g.graduations_x(list(xt), xn, dy=3.8 if y0 >= 0 else -1.8)
    if yt:
        s += g.graduations_y(list(yt), yn)
    d.brut(s, (g.X(x0) - 6, g.Y(y1) - 1), (g.X(x1) + 1, g.Y(y0) + 4.5))
    if nom_x:
        d.texte(g.X(x1) + 1.0, g.Y(0) + 1.1, nom_x, 'start')
    if nom_y:
        d.texte(g.X(0) + 1.6, g.Y(y1) + 1.6, nom_y, 'start')


def tracer(d, g, xs, ys, couleur, largeur=.34, points_ronds=False):
    d.brut(g.points(xs, ys, color=couleur, width=largeur, dots=points_ronds),
           *[g.P(x, y) for x, y in zip(xs, ys)])


def suite(a, b, n=300):
    return [a + (b - a) * i / n for i in range(n + 1)]


# ══ MF3.1 : œil du cyclone ══════════════════════════════════════════════
d = Dessin()
RO = 13.0
fond(d, kc.circle(pt(0, 0), RO, color='none', fill=kc.FOND_SOLIDE))
courbe(d, [(RO * math.cos(a), RO * math.sin(a)) for a in suite(0, 2 * math.pi)], PRUNE, .35, True)
for rr, angles in ((6.5, (2.5, 5.0)), (19.0, (2.2, 4.1, 5.4)), (25.0, (2.8, 4.6))):
    courbe(d, [(rr * math.cos(a), rr * math.sin(a)) for a in suite(0, 2 * math.pi)], ACIER, .3)
    for a in angles:
        pointe(d, (rr * math.cos(a), rr * math.sin(a)), (-math.sin(a), math.cos(a)), ACIER, .3)
sortant(d, (0, 0))
nom(d, (0, 0), 'O', -.4, -3.8)
nom(d, (0, 0), 'z', -.2, 3.4)
nom_vecteur(d, (-4.6, 0), 'Ω', dy=.4)
axe(d, (2.0, 0), (31, 0))
nom(d, (31, 0), 'x', 1.4, -.1, 'start')
th = math.radians(42)
M = (19 * math.cos(th), 19 * math.sin(th))
trait(d, (1.3 * math.cos(th), 1.3 * math.sin(th)), M)
disque(d, M, .6)
nom(d, M, 'M', 1.0, -2.9)
nom(d, (10 * math.cos(th), 10 * math.sin(th)), 'r', -1.3, 1.8)
arc(d, (0, 0), 5.6, 0, th, '')
nom(d, (7.9 * math.cos(th / 2), 7.9 * math.sin(th / 2)), 'θ', .4, -.2, couleur=ORANGE)
ur, ut = (math.cos(th), math.sin(th)), (-math.sin(th), math.cos(th))
for u, ind, dx, dy in ((ur, 'r', 2.0, .6), (ut, 'θ', -2.2, 1.0)):
    b = (M[0] + 7.5 * u[0], M[1] + 7.5 * u[1])
    d.fleche(pt(*M), pt(*b))
    if ind == 'r':
        unitaire(d, b[0] + dx, b[1] + dy, ind)
    else:
        nom_vecteur(d, b, 'u_θ', dx=dx, dy=dy, couleur=NOIR)
bas = (RO * math.cos(math.radians(-115)), RO * math.sin(math.radians(-115)))
rappel(d, (-.7, -1.6), bas)
nom(d, (bas[0] * .62, bas[1] * .62), 'R', -2.4, 0)
d.save('MF3_1_enon_img1', F)

# vitesse et pression
d = Dessin()
g = Graphe(8, 34, 12.5, 24)
graphe(d, g, 4.3, 0, 1.3, 'r/R', ('v', 'ΩR'), xt=(1, 2, 3, 4), yt=(.5, 1))
d.brut(g.rappel(1, 1), g.P(0, 1), g.P(1, 0))
tracer(d, g, [0, 1], [0, 1], kc.COURBES[0])
tracer(d, g, suite(1, 4), [1 / x for x in suite(1, 4)], kc.COURBES[0])
g2 = Graphe(82, 10, 12.5, 24)
graphe(d, g2, 4.3, -1.15, .2, 'r/R', None, xt=(), yt=(-1, -.5), yn=[[R('−1')], [R('−0,5')]])
for x in (1, 2, 3, 4):
    d.brut(kc.line((g2.X(x), g2.Y(0) - .7), (g2.X(x), g2.Y(0) + .7), color=kc.NOIR_G, width=.21))
    d.texte(g2.X(x), g2.Y(0) - 1.7, str(x))
d.texte(g2.X(0) - 9.5, g2.Y(.2) - 3.0, '(p − p_0) / μΩ^{2}R^{2}', 'start')
d.brut(g2.rappel(1, -.5), g2.P(0, -.5), g2.P(1, 0))
tracer(d, g2, suite(0, 1), [-1 + x * x / 2 for x in suite(0, 1)], kc.COURBES[3])
tracer(d, g2, suite(1, 4), [-1 / (2 * x * x) for x in suite(1, 4)], kc.COURBES[3])
d.save('MF3_1_cor_graphe1', F)

# ══ MF3.2 : tourbillon de Rankine ═══════════════════════════════════════
def surf(r, a, h):
    """Cote de la surface libre."""
    return h * (r * r / (2 * a * a) - 1) if r <= a else -h * a * a / (2 * r * r)


d = Dessin()
A, H, X = 13.0, 13.0, 36.0
pts = [(x, surf(abs(x), A, H)) for x in suite(-X, X, 400)]
liquide(d, *(pts + [(X, -28), (-X, -28)]))
fond(d, '')
rappel(d, (-X, 0), (X, 0))
axe(d, (0, -28), (0, 14))
nom(d, (0, 14), 'z', 2.0, -1.0, 'start')
cote(d, (0, -H), (0, 0))
nom(d, (0, -H / 2), 'h', -2.0, 0, couleur=ORANGE)
M = (23.0, -20.0)
fleche_r = (0, M[1])
d.fleche(pt(*fleche_r), pt(M[0] - .9, M[1]))
disque(d, M, .6)
nom(d, M, 'M', 3.0, 0)
nom(d, (M[0] / 2, M[1]), 'r', 0, 2.2)
nom(d, (-X + 14, 7), '`air, pression `P_0')
nom(d, (-X + 9, -23), '`liquide`')
for s in (1, -1):
    rappel(d, (s * A, surf(A, A, H)), (s * A, -28))
nom(d, (A, -28), 'a', 0, -3.0)
nom(d, (-A, -28), '−a', 0, -3.0)
d.save('MF3_2_enon_img1', F)

d = Dessin()
g = Graphe(12, 8, 13, 26)
s = g.axes(0, 4.3, -1.2, .35) + g.graduations_y([-1, -.5], [[R('−1')], [R('−0,5')]])
d.brut(s, (g.X(0) - 7, g.Y(.35) - 1), (g.X(4.3) + 1, g.Y(-1.2) + 2))
for x in (1, 2, 3, 4):
    d.brut(kc.line((g.X(x), g.Y(0) - .7), (g.X(x), g.Y(0) + .7), color=kc.NOIR_G, width=.21))
    d.texte(g.X(x), g.Y(0) - 1.7, str(x))
d.texte(g.X(4.3) + 1.0, g.Y(0) + 1.1, 'r/a', 'start')
d.texte(g.X(0) + 1.6, g.Y(.35) + .6, 'z/h', 'start')
d.brut(g.rappel(1, -.5), g.P(0, -.5), g.P(1, 0))
tracer(d, g, suite(0, 1), [x * x / 2 - 1 for x in suite(0, 1)], ACIER)
tracer(d, g, suite(1, 4), [-1 / (2 * x * x) for x in suite(1, 4)], ACIER)
d.save('MF3_2_cor_graphe1', F)

# pressions sur le toit
d = Dessin()
B, Y0 = 24.0, 0.0
solide(d, (-B, -1.0), (B, -1.0), (B, 0), (-B, 0))
for x in (-B, B):
    trait(d, (x, -1), (x, -13), PRUNE, kc.TS)
trait(d, (-B - 6, -13), (B + 6, -13), NOIR, .3)
for i in range(-4, 5):
    x = i * B / 4.6
    if i == 0:                               # l’axe Oz passe au centre
        continue
    L = 11.0 * (1 - (x / B) ** 2 / 18)      # proportionnelle à P0 − P(r), avec a = 3b
    vect(d, (x, 0), (x, L), ROSE)
axe(d, (0, -13), (0, 19))
nom(d, (0, 19), 'z', 2.0, -1.0, 'start')
nom(d, (-12, -7.0), '`intérieur : `P_0')
nom(d, (-2.0, 16.0), '`extérieur : `P(r) < P_0', 0, 0, 'end')
cote(d, (0, -16), (B, -16))
nom(d, (B / 2, -16), 'b', 0, -2.8, couleur=ORANGE)
d.save('MF3_2_cor_img1', F)


# ══ MF3.3 : vidange ═════════════════════════════════════════════════════
def reservoir(d, ligne=False):
    XG, XD, XS, HT, Y1 = 0.0, 26.0, 62.0, 30.0, 3.0
    liquide(d, (XG, 0), (XS, 0), (XS, Y1), (XD, Y1), (XD, 24), (XG, 24))
    for a, b in (((XG, HT), (XG, 0)), ((XG, 0), (XS, 0)), ((XD, HT), (XD, Y1)), ((XD, Y1), (XS, Y1))):
        trait(d, a, b, PRUNE, kc.TS)
    nom(d, (XG + 9, 24), 'S', 0, 3.0)
    cote(d, (5, 0), (5, 24))
    nom(d, (5, 12), 'h_0', 1.2, 0, 'start', ORANGE)
    cote(d, (XD, -3.2), (XS, -3.2))
    nom(d, ((XD + XS) / 2, -3.2), 'L', 0, -3.0, couleur=ORANGE)
    rappel(d, (XD, 0), (XD, -3.2))
    rappel(d, (XS, 0), (XS, -3.2))
    nom(d, (44, Y1), 's', 0, 2.6)
    return XG, XD, XS, HT, Y1


d = Dessin()
XG, XD, XS, HT, Y1 = reservoir(d)
trait(d, (XS - 2, -.8), (XS - 2, 6.0), NOIR, .5)
trait(d, (XS - 4.2, 6.0), (XS + .2, 6.0), NOIR, .5)
nom(d, (XS - 2, 6.0), 'V', 0, 2.8)
d.save('MF3_3_enon_img1', F)

d = Dessin()
XG, XD, XS, HT, Y1 = reservoir(d)
ligne = [(16, 24), (17.5, 11.0), (20.0, 1.5), (XD, 1.5)]      # arrive en C tangente à l’axe du conduit


def bezier(p, n=60):
    out = []
    for i in range(n + 1):
        t = i / n
        q = p[:]
        while len(q) > 1:
            q = [((1 - t) * a[0] + t * b[0], (1 - t) * a[1] + t * b[1]) for a, b in zip(q, q[1:])]
        out.append(q[0])
    return out


c = bezier(ligne)
courbe(d, c + [(XS, 1.5)], NOIR, .3)
pointe(d, c[24], (c[25][0] - c[24][0], c[25][1] - c[24][1]), NOIR)
pointe(d, (48, 1.5), (1, 0), NOIR)
disque(d, (16, 24), .6); nom(d, (16, 24), 'A', -2.6, -2.2)
disque(d, (XD, 1.5), .6); nom(d, (XD, 1.5), 'C', 1.6, 4.2)
disque(d, (XS, 1.5), .6); nom(d, (XS, 1.5), 'B', 2.8, -.2)
d.save('MF3_3_cor_img1', F)


def simuler(tfin, dt=1e-4):
    f = lambda h, v: (-v / 400, (9.81 * h - v * v / 2) / .2)
    T, H, V = [0.0], [20.0], [0.0]           # h en cm, v en cm/s
    h, v, t = .2, 0.0, 0.0
    for _ in range(int(round(tfin / dt))):
        k1 = f(h, v)
        k2 = f(h + dt / 2 * k1[0], v + dt / 2 * k1[1])
        k3 = f(h + dt / 2 * k2[0], v + dt / 2 * k2[1])
        k4 = f(h + dt * k3[0], v + dt * k3[1])
        h += dt / 6 * (k1[0] + 2 * k2[0] + 2 * k3[0] + k4[0])
        v += dt / 6 * (k1[1] + 2 * k2[1] + 2 * k3[1] + k4[1])
        t += dt
        T.append(t), H.append(100 * h), V.append(100 * v)
    return T, H, V


T, Hn, Vn = simuler(70)
pas = 500                                                     # une valeur toutes les 0,05 s
Tc = T[:10000:50] + T[10000::pas]
Hc = Hn[:10000:50] + Hn[10000::pas]
Vc = Vn[:10000:50] + Vn[10000::pas]


def paire(nom_, xs, hs, vs, x1, xt, xn, h0, h1, ht, hn, lettres):
    d = Dessin()
    # hauteur
    g = Graphe(10, 40, 46 / x1, 32 / (h1 - h0))
    g.oy = 40 + h0 * g.sy                                     # axe des abscisses en bas
    s = kc.arrow((g.X(0), 40), (g.X(x1 * 1.1), 40), color=kc.NOIR_G, width=.21) + \
        kc.arrow((g.X(0), 40), (g.X(0), 4), color=kc.NOIR_G, width=.21)
    for x, n in zip(xt, xn):
        s += kc.line((g.X(x), 39.3), (g.X(x), 40.7), color=kc.NOIR_G, width=.21)
    for y in ht:
        s += kc.line((g.X(0) - .7, g.Y(y)), (g.X(0) + .7, g.Y(y)), color=kc.NOIR_G, width=.21)
    d.brut(s, (0, 3), (64, 46))
    for x, n in zip(xt, xn):
        d.texte(g.X(x), 44, n)
    for y, n in zip(ht, hn):
        d.texte(g.X(0) - 1.4, g.Y(y) + 1.2, n, 'end')
    d.texte(g.X(x1 * 1.1) + .8, 41, 't` (s)`', 'start')
    d.texte(g.X(0) + 1.6, 5, 'h` (cm)`', 'start')
    tracer(d, g, xs, hs, ACIER)
    d.texte(g.X(x1 / 2), 50, lettres[0])
    # vitesse
    g = Graphe(86, 40, 46 / x1, 32 / 220)
    s = kc.arrow((g.X(0), 40), (g.X(x1 * 1.1), 40), color=kc.NOIR_G, width=.21) + \
        kc.arrow((g.X(0), 40), (g.X(0), 4), color=kc.NOIR_G, width=.21)
    for x in xt:
        s += kc.line((g.X(x), 39.3), (g.X(x), 40.7), color=kc.NOIR_G, width=.21)
    for y in (50, 100, 150, 200):
        s += kc.line((g.X(0) - .7, g.Y(y)), (g.X(0) + .7, g.Y(y)), color=kc.NOIR_G, width=.21)
    d.brut(s, (76, 3), (140, 46))
    for x, n in zip(xt, xn):
        d.texte(g.X(x), 44, n)
    for y in (50, 100, 150, 200):
        d.texte(g.X(0) - 1.4, g.Y(y) + 1.2, str(y), 'end')
    d.texte(g.X(x1 * 1.1) + .8, 41, 't` (s)`', 'start')
    d.texte(g.X(0) + 1.6, 5, 'v` (cm/s)`', 'start')
    tracer(d, g, xs, vs, ROSE)
    d.texte(g.X(x1 / 2), 50, lettres[1])
    d.save(nom_, F)


paire('MF3_3_enon_img2', Tc, Hc, Vc, 70, (0, 20, 40, 60), ('0', '20', '40', '60'),
      0, 20, (5, 10, 15, 20), ('5', '10', '15', '20'), ('`(a)`', '`(b)`'))
Tz, Hz, Vz = T[:10001:40], Hn[:10001:40], Vn[:10001:40]
paire('MF3_3_enon_img3', Tz, Hz, Vz, 1, (0, .5, 1), ('0', '0,5', '1'),
      19.5, 20, (19.6, 19.8, 20), ('19,6', '19,8', '20'), ('`(c)`', '`(d)`'))

d = Dessin()
g = Graphe(9, 34, 15, 24)
graphe(d, g, 4.3, 0, 1.3, 't/τ', ('v', 'v_∞'), xt=(1, 2, 3, 4), yt=(.5, 1))
d.brut(kc.line(g.P(0, 1), g.P(4.1, 1), color=ROSE, width=.2, dots=True), g.P(4.1, 1))
d.brut(kc.line(g.P(0, 0), g.P(1, 1), color='#000', dots=True), g.P(1, 1))
d.brut(kc.line(g.P(1, 1), g.P(1, 0), color='#000', dots=True), g.P(1, 0))
tracer(d, g, suite(0, 4.1), [math.tanh(x) for x in suite(0, 4.1)], ROSE)
d.save('MF3_3_cor_graphe1', F)


# ══ MF3.4 : effet Magnus ════════════════════════════════════════════════
GAM, RC, XM, ZM, DPSI = .8, 9.0, 4.0, 2.9, 1.158 / 3.5


def vitesse(x, z):
    r2 = x * x + z * z
    vx = 1 - (x * x - z * z) / r2 ** 2 + GAM * z / r2
    vz = -2 * x * z / r2 ** 2 - GAM * x / r2
    return vx, vz


def psi(x, z):
    r2 = x * x + z * z
    return z * (1 - 1 / r2) + GAM * math.log(math.sqrt(r2))


def depart(niveau):
    a, b = -7.0, 7.0
    for _ in range(80):
        m = (a + b) / 2
        a, b = (m, b) if psi(-XM, m) < niveau else (a, m)
    return (a + b) / 2


def ligne_courant(niveau, ds=.004):
    """Moitié gauche (x <= 0) de la ligne de courant, en unités du rayon."""
    x, z = -XM, depart(niveau)
    out = [(x, z)]
    for _ in range(6000):
        def u(px, pz):
            vx, vz = vitesse(px, pz)
            n = math.hypot(vx, vz)
            return vx / n, vz / n
        vx, vz = vitesse(x, z)
        if x >= 0 or math.hypot(vx, vz) < .02:
            break
        k1 = u(x, z)
        k2 = u(x + ds / 2 * k1[0], z + ds / 2 * k1[1])
        x, z = x + ds * k2[0], z + ds * k2[1]
        if x * x + z * z < 1.0:
            n = math.hypot(x, z)
            out.append((x / n, z / n))
            break
        out.append((x, z))
    return out


def ecoulement(d):
    cercle(d, (0, 0), RC, plein=True)
    for n in range(-12, 15):
        q = ligne_courant(n * DPSI)
        for signe in (1, -1):                                 # symétrie x -> -x
            morceau = []
            for x, z in q[::12] + [q[-1]]:
                if abs(z) <= ZM:
                    morceau.append((signe * x * RC, z * RC))
                else:
                    if len(morceau) > 1 and abs(morceau[-1][0] - morceau[0][0]) > 14:
                        courbe(d, morceau, ACIER, .2)
                    morceau = []
            if len(morceau) > 1 and (abs(morceau[-1][0] - morceau[0][0]) > 14 or n == 0):
                courbe(d, morceau, ACIER, .2)
        if n % 3 == 1:
            i = min(range(len(q)), key=lambda i: abs(q[i][0] + 3.0))
            x, z = q[i]
            if abs(z) < ZM:
                pointe(d, (x * RC, z * RC), vitesse(x, z), ACIER, .2)
    # rotation du cylindre, dans le sens des aiguilles d'une montre
    for a0 in (math.radians(125), math.radians(305)):
        rotation(d, (0, 0), .72 * RC, a0, a0 - math.radians(70))
    entrant(d, (0, 0))
    nom_vecteur(d, (3.6, 0), 'Ω', dy=.2)
    for p, s in (((0, 1.5 * RC), 'A'), ((0, -1.5 * RC), 'B')):
        disque(d, p, .55)
        nom(d, p, s, 2.6, -.1)
    vect(d, (-XM * RC - 16, 0), (-XM * RC - 7, 0), PRUNE)
    nom_vecteur(d, (-XM * RC - 11.5, 0), 'U', dy=3.2, couleur=PRUNE)
    ox, oz = XM * RC + 4, -ZM * RC + 3
    axe(d, (ox, oz), (ox + 8, oz))
    axe(d, (ox, oz), (ox, oz + 8))
    nom(d, (ox + 8, oz), 'x', 1.6, -.1, 'start')
    nom(d, (ox, oz + 8), 'z', 0, 2.2)


d = Dessin()
ecoulement(d)
d.save('MF3_4_enon_img1', F)

d = Dessin()
ecoulement(d)
for n_, s, p in ((None, "A'", (-XM, depart(psi(0, 1.5)))), (None, "B'", (-XM, depart(psi(0, -1.5))))):
    q = (p[0] * RC, p[1] * RC)
    disque(d, q, .55)
    nom(d, q, s, -2.8, -.2)
d.save('MF3_4_cor_img1', F)


def trajectoire_ballon(sp, smax, n=4000):
    x = y = 0.0
    out = [(x, y)]
    ds = smax / n
    for i in range(n):
        s = (i + .5) * ds
        phi = sp * (math.exp(s) - 1)
        x, y = x + ds * math.cos(phi), y + ds * math.sin(phi)
        out.append((x, y))
    return out


d = Dessin()
E = 15.0                                                      # mm pour une longueur 1/k
qa = trajectoire_ballon(.8, 3.2)
qb = trajectoire_ballon(.1, 3.0)
for q, ox, rep, val in ((qa, 0.0, '(a)', 'Sp = 0,8'), (qb, 50.0, '(b)', 'Sp = 0,1')):
    courbe(d, [(ox + E * x, E * y) for x, y in q[::8]], ACIER, .34)
    disque(d, (ox, 0), .6)
    vect(d, (ox, 0), (ox + 10, 0), PRUNE)
    nom_vecteur(d, (ox + 7, 0), 'v_0', dy=-3.0, couleur=PRUNE)
    nom(d, (ox + 12, -8), '`' + rep + '  ' + val + '`')
sortant(d, (-7, 18))
unitaire(d, -7, 22.6, 'z')
d.save('MF3_4_enon_img2', F)
print('figures MF3 écrites')
