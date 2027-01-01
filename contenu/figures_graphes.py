"""Graphes ajoutés aux corrigés qui commentent les variations d'une fonction (29 décembre 2026).

    py -X utf8 contenu/figures_graphes.py [lot ...]
"""
import io, os, sys

RACINE = os.path.dirname(os.path.abspath(__file__))
# Le code repris se repère d'après son propre chemin : on le lui donne le temps de l'exécuter.
_moi, __file__ = __file__, os.path.join(RACINE, 'mecanique', 'm9', 'figures_M9.py')
ICI = os.path.dirname(__file__)
# Les outils de tracé sont ceux des schémas du chapitre M9.
_source = io.open(os.path.join(ICI, 'figures_M9.py'), encoding='utf-8').read()
exec(_source.split('# M9.1 : ascenseur')[0])
__file__ = _moi
colorer(globals(), vecteurs=(), vitesses=(), materiels=())

ROUGE, OCRE, ORANGE, VIOLET, OLIVE = 0, 1, 2, 3, 4
LOTS = {}


def lot(f):
    LOTS[f.__name__] = f
    return f


def sortie(d, chapitre, nom):
    d.save(nom, os.path.join(RACINE, *chapitre.split('/'), 'figures'))


def fr(v):
    return ('%g' % v).replace('.', ',').replace('-', '−')


def graphe(x1, y1, nom_x, nom_y, y0=0.0, x0=0.0, larg=72.0, haut=44.0):
    """Graphe de larg × haut millimètres ; x0 = 0 : l'axe des ordonnées est en x = 0."""
    d = Dessin()
    g = d.graphe(0, 0, larg / (x1 - x0), haut / (y1 - y0))
    d.axes(g, x1, y0, y1, nom_x, nom_y, x0)
    return d, g


def grad(d, g, xs=(), ys=()):
    for v in xs:
        d.repere(g, x=v[0], nom=v[1]) if isinstance(v, tuple) else d.repere(g, x=v, nom=fr(v))
    for v in ys:
        d.repere(g, y=v[0], nom=v[1]) if isinstance(v, tuple) else d.repere(g, y=v, nom=fr(v))


def etiquette(d, g, x, y, s, couleur, dx=0.0, dy=0.0, ancre='start'):
    d.texte(g.X(x) + dx, g.Y(y) + dy, s, ancre, COURBES[couleur])


def point(d, g, x, y):
    d.brut(kc.point(g.P(x, y), 1.1), g.P(x, y), g.P(x, y))


# ------------------------------------------------------------------ électricité et électronique
@lot
def electricite():
    # E1.11 : erreurs des deux montages (abscisse X = log10(R / 100 ohms))
    RV, RA = 1.0e6, 10.0
    d, g = graphe(3.55, 11.0, 'R `(log.)`', '`erreur (%)`', larg=86.0)
    d.courbe(g, lambda X: 100 * (100 * 10 ** X) / RV, 0, 3, ROUGE)
    d.courbe(g, lambda X: 100 * RA / (100 * 10 ** X), 0, 3, VIOLET)
    Xc = math.log10(math.sqrt(RA * RV) / 100)
    d.rappel(g, (Xc, 0), (Xc, 100 * math.sqrt(RA / RV)))
    point(d, g, Xc, 100 * math.sqrt(RA / RV))
    d.rappel(g, (0, 100 * math.sqrt(RA / RV)), (Xc, 100 * math.sqrt(RA / RV)))
    d.repere(g, y=100 * math.sqrt(RA / RV), nom='0,32')
    grad(d, g, ((0, '`100 Ω`'), (1, '`1 kΩ`'), (Xc, '`3,2 kΩ`'), (2, '`10 kΩ`'), (3, '`100 kΩ`')), (5, 10))
    etiquette(d, g, 2.55, 6.0, 'R / R_V', ROUGE, -2.0, 0, 'end')
    etiquette(d, g, .35, 5.6, 'R_A / R', VIOLET, 1.0)
    sortie(d, 'electricite/e1', 'E1_11_cor_gr1')

    # E2.15 : intensité selon le nombre de piles par branche (n = 30, e = 2 V, r = 1 ohm, R = 10 ohms)
    I = lambda y: 30 * 2.0 * y / (30 * 10.0 + y * y)
    d, g = graphe(32.0, 2.1, 'y', 'I `(A)`')
    d.courbe(g, I, 1, 30, ROUGE)
    for y in (1, 2, 3, 5, 6, 10, 15, 30):
        point(d, g, y, I(y))
    d.rappel(g, (15, 0), (15, I(15)))
    grad(d, g, (5, 10, 15, 30), ((I(15), '1,71'), (1, '1')))
    sortie(d, 'electricite/e2', 'E2_15_cor_gr1')

    # E4.1 : déphasage selon x = RCω
    d, g = graphe(10.8, .35, 'RCω', None, y0=-3.6)
    d.texte(g.X(0) - 1.8, g.Y(.35) + 2.2, 'φ', 'end')
    d.courbe(g, lambda x: -2 * math.atan(x), 0, 10, ROUGE)
    d.rappel(g, (0, -math.pi), (10, -math.pi))
    d.rappel(g, (1, 0), (1, -math.pi / 2))
    d.rappel(g, (0, -math.pi / 2), (1, -math.pi / 2))
    for v in (1, 5, 10):
        d.repere(g, x=v, nom=str(v), cote='h')
    grad(d, g, (), ((-math.pi / 2, '−π/2'), (-math.pi, '−π')))
    sortie(d, 'electricite/e4', 'E4_1_cor_gr1')

    # E4.7 : résistance itérative (kilohms) selon la pulsation (10^6 rad/s)
    d, g = graphe(1.25, 2.4, 'ω `(10`^{6}` rad·s`^{−1}`)`', 'R_c `(kΩ)`')
    d.courbe(g, lambda x: 2.0 * math.sqrt(max(0.0, 1 - x * x)), 0, 1, ROUGE, n=600)
    grad(d, g, ((.5, '0,5'), (1, 'ω_c')), ((1, '1'), (2, 'R_{co}')))
    sortie(d, 'electricite/e4', 'E4_7_cor_gr1')

    # E7.5 : puissance dans la résistance selon R / R0
    d, g = graphe(5.4, 2.4, 'R / R_o', 'P `(kW)`')
    PM = 220.0 ** 2 / (2 * 12) / 1000
    d.courbe(g, lambda x: PM * 2 * x / (1 + x * x), 0, 5, ROUGE)
    d.rappel(g, (1, 0), (1, PM))
    d.rappel(g, (0, PM), (1, PM))
    d.rappel(g, (0, 1.936), (2.1, 1.936))
    for r, nom, cote, dx in ((.75, '9 `Ω`', 'end', -1.0), (4 / 3, '16 `Ω`', 'start', 1.0)):
        d.rappel(g, (r, 0), (r, 1.936))
        point(d, g, r, 1.936)
        etiquette(d, g, r, .35, nom, ROUGE, dx, 0, cote)
    d.texte(g.X(2.1) + 1.0, g.Y(1.936) + 1.0, 'P_1', 'start')
    grad(d, g, (1, 2, 3, 4, 5), (1, (PM, '2,0')))
    sortie(d, 'electricite/e7', 'E7_5_cor_gr1')

    # E7.1 : module de l'admittance (S) selon X = log10(f / 1 kHz)
    def Ym(X):
        w = 2 * math.pi * 1000 * 10 ** X
        D = 1 - 1e-6 * 40e-6 * w * w
        Y = .25 + 1 / (.1 + 1 / (1j * w * 4e-6)) + 1j * w * 1e-6 / (D if abs(D) > 1e-9 else 1e-9)
        return abs(Y)
    d, g = graphe(3.9, 14.0, 'f `(log.)`', '|Y| `(S)`', larg=88.0, haut=52.0)
    X0 = math.log10(1 / (2 * math.pi * math.sqrt(40e-12)) / 1000)
    for signe, bout in ((-1, 0.0), (1, 3.6)):
        # points réguliers, resserrés en progression géométrique au voisinage de la résonance
        xs = {bout + (X0 - bout) * k / 220 for k in range(220)}
        xs |= {X0 + signe * .06 * .93 ** k for k in range(130)}
        xs = sorted(x for x in xs if signe * (x - X0) > 0 and Ym(x) <= 13.6)
        d.brut(g.points(xs, [Ym(x) for x in xs], COURBES[ROUGE]), *[g.P(x, Ym(x)) for x in xs])
    d.rappel(g, (X0, 0), (X0, 13.6))
    d.rappel(g, (0, 10.25), (3.6, 10.25))
    X1 = math.log10(120)
    d.rappel(g, (X1, 0), (X1, Ym(X1)))
    d.rappel(g, (0, Ym(X1)), (X1, Ym(X1)))
    point(d, g, X1, Ym(X1))
    grad(d, g, ((0, '`1 kHz`'), (X0, '`25 kHz`'), (X1, '`120 kHz`'), (3, '`1 MHz`')), ((10.25, '10,25'), (Ym(X1), '2,94'), (.25, '0,25')))
    sortie(d, 'electricite/e7', 'E7_1_cor_gr1')

    # E7.6 : intensité de ligne (A) selon la capacité C (microfarads)
    Q6 = 2000 * math.tan(math.acos(.6)) + 3000 * math.tan(math.acos(.7))
    I6 = lambda c: math.hypot(7000, Q6 - c * 1e-6 * 100 * math.pi * 230 ** 2) / 230
    C1 = Q6 / (100 * math.pi * 230 ** 2) * 1e6
    d, g = graphe(820.0, 46.0, 'C `(µF)`', 'I `(A)`', larg=84.0, haut=56.0)
    d.courbe(g, I6, 0, 750, ROUGE)
    d.rappel(g, (0, I6(0)), (2 * C1, I6(0)))
    d.rappel(g, (0, I6(C1)), (C1, I6(C1)))
    for c in (C1, 2 * C1):
        d.rappel(g, (c, 0), (c, I6(c)))
        point(d, g, c, I6(c))
    grad(d, g, ((C1, '345'), (2 * C1, '689')), ((I6(0), '39,3'), (I6(C1), '30,4')))
    sortie(d, 'electricite/e7', 'E7_6_cor_gr2')

    # E7.3 : intensité de ligne (A) selon la capacité C (microfarads)
    I3 = lambda c: math.hypot(150 / 11, 100 * math.sqrt(3) / 11 - c * 1e-6 * 100 * math.pi * 220)
    d, g = graphe(540.0, 25.0, 'C `(µF)`', 'I `(A)`', larg=84.0, haut=56.0)
    d.courbe(g, I3, 0, 490, ROUGE)
    d.rappel(g, (0, I3(0)), (456, I3(0)))
    d.rappel(g, (0, 150 / 11), (228, 150 / 11))
    for c in (228, 456):
        d.rappel(g, (c, 0), (c, I3(c)))
        point(d, g, c, I3(c))
    grad(d, g, (228, 456), ((I3(0), '20,8'), (150 / 11, '13,6')))
    sortie(d, 'electricite/e7', 'E7_3_cor_gr1')

    # E7.2 : intensité de ligne (A) selon la capacité C (microfarads)
    Il = lambda c: math.hypot(20.0, 80 / 3 - c * 1e-6 * 100 * math.pi * 220)
    d, g = graphe(850.0, 38.0, 'C `(µF)`', 'I′ `(A)`', larg=84.0, haut=58.0)
    d.courbe(g, Il, 0, 780, ROUGE)
    I9 = 4400 / (220 * .9)
    d.rappel(g, (0, I9), (526, I9))
    d.rappel(g, (0, 20), (386, 20))
    for c in (246, 386, 526):
        d.rappel(g, (c, 0), (c, Il(c)))
        point(d, g, c, Il(c))
    grad(d, g, (246, 386, 526), ((I9, '22,2'), (20, '20'), (Il(0), '33,3')))
    sortie(d, 'electricite/e7', 'E7_2_cor_gr1')

    # AO1.1 : résistance d'entrée selon alpha (X = 4 kΩ, R = 2 kΩ)
    Re = lambda a: 24.0 / (6 * (1 - a) + 4)
    d, g = graphe(1.05, 6.4, 'α', 'R_e `(kΩ)`')
    a0, a1 = 1 / 3, 11 / 12
    d.courbe(g, Re, a0, a1, ROUGE)
    for a in (a0, a1):
        d.rappel(g, (a, 0), (a, Re(a)))
        d.rappel(g, (0, Re(a)), (a, Re(a)))
        point(d, g, a, Re(a))
    grad(d, g, ((a0, '1/3'), (a1, '11/12')), ((Re(a0), '3,0'), (Re(a1), '5,3')))
    sortie(d, 'electronique/ao1', 'AO1_1_cor_gr1')


# ------------------------------------------------------------------ électromagnétisme
@lot
def electromagnetisme():
    # EM10.6 : oscillations amorties autour de la position d'équilibre (allure, frottement faible)
    Ze = 1000 * 3.0e-3 * 9.81 * 2.0e-7 / (0.03 * 0.1) ** 2   # Z_eq en mm
    Z0, w0, a = 1.15, math.sqrt(9810.0 / Ze), 10.0
    w = math.sqrt(w0 * w0 - a * a)
    Z = lambda t: Ze + (Z0 - Ze) * math.exp(-a * t / 1000) * (math.cos(w * t / 1000) + a / w * math.sin(w * t / 1000))
    d, g = graphe(330, 1.45, 't `(ms)`', 'Z')
    d.courbe(g, Z, 0, 310, ROUGE, 600)
    d.rappel(g, (0, Ze), (310, Ze))
    grad(d, g, (100, 200, 300), ((Ze, 'Z_{eq}'), (Z0, 'Z_0')))
    sortie(d, 'electromagnetisme/em10', 'EM10_6_cor_gr1')

    # EM11.12 : décroissance de l'énergie, tau = 0,63 ns
    tau = 0.63
    d, g = graphe(3.4, 1.18, 't `(ns)`', 'ℰ / ℰ(0)')
    d.courbe(g, lambda t: math.exp(-t / tau), 0, 3.2, ROUGE)
    d.rappel(g, (tau, 0), (tau, math.exp(-1)))
    d.rappel(g, (0, math.exp(-1)), (tau, math.exp(-1)))
    d.asymptote(g, (0, 1), (tau, 0))
    grad(d, g, ((tau, 'τ'), 1, 2, 3), ((math.exp(-1), '0,37'), (1, '1')))
    sortie(d, 'electromagnetisme/em11', 'EM11_12_cor_gr1')

    # EM3.4 : champ sur l'axe du plan percé, en unité de sigma / 2 eps0
    d, g = graphe(5.6, 1.35, 'z / R', '2ε_0 E_z / σ', y0=-1.2, x0=-5.2, larg=80.0, haut=50.0)
    d.courbe(g, lambda u: u / math.sqrt(1 + u * u), -5, 5, ROUGE)
    d.rappel(g, (0, 1), (5, 1))
    d.rappel(g, (-5, -1), (0, -1))
    for v in (-4, -2, 2, 4):
        d.repere(g, x=v, nom=fr(v), cote='b' if v > 0 else 'h')
    d.repere(g, y=1, nom='1')
    d.repere(g, y=-1, nom='−1', cote='d')
    sortie(d, 'electromagnetisme/em3', 'EM3_4_cor_gr1')


# ------------------------------------------------------------------ mécanique
def param(d, g, points, couleur):
    """Courbe paramétrée donnée par la liste de ses points."""
    d.brut(g.points([p[0] for p in points], [p[1] for p in points], COURBES[couleur]),
           *[g.P(*p) for p in points])


@lot
def mecanique1():
    # M11.5 : r / r_o selon t / t_o (paramètre θ, de π/2 à 0)
    pts = []
    for k in range(401):
        th = math.pi / 2 * (1 - k / 400)
        pts.append(((math.pi / 2 - th + math.sin(th) * math.cos(th)) / (math.pi / 2), math.sin(th) ** 2))
    d, g = graphe(1.14, 1.2, 't / t_o', 'r / r_o')
    param(d, g, pts, ROUGE)
    d.rappel(g, (1, 0), (1, 1))
    grad(d, g, ((.5, '0,5'), (1, '1')), ((.5, '0,5'), (1, '1')))
    sortie(d, 'mecanique/m11', 'M11_5_cor_gr1')

    # M3.14 : v / v_l selon X = 3 beta x, avec et sans résistance de l'air
    d, g = graphe(2.75, 1.45, '3βx', 'v / v_l')
    d.courbe(g, lambda X: (1 - math.exp(-X)) ** (1 / 3), 0, 2.5, ROUGE)
    d.courbe(g, lambda X: X ** (1 / 3), 0, 2.5, OCRE, 600)
    d.asymptote(g, (0, 1), (2.5, 1))
    X1 = -math.log(7 / 8)
    d.rappel(g, (X1, 0), (X1, .5))
    d.rappel(g, (0, .5), (X1, .5))
    point(d, g, X1, .5)
    grad(d, g, ((X1, '0,13'), 1, 2), ((.5, '0,5'), (1, '1')))
    etiquette(d, g, 1.3, 1.25, '`sans résistance`', OCRE, -1.0, 0, 'end')
    etiquette(d, g, 1.4, .76, '`avec résistance`', ROUGE)
    sortie(d, 'mecanique/m3', 'M3_14_cor_gr1')

    # M5.3 : sol et masse, v = 60 km/h (t en ms, altitudes en cm)
    z0, w, gr = 0.025, 2 * math.pi * (60 / 3.6) / 2, 9.81
    tD = math.acos(-gr / (z0 * w * w)) / w
    zD, vD = z0 + gr / w ** 2, z0 * w * math.sin(w * tD)
    sol = lambda t: 100 * z0 * (1 - math.cos(w * t / 1000))
    vol = lambda t: 100 * (zD + vD * (t / 1000 - tD) - gr * (t / 1000 - tD) ** 2 / 2)
    t1 = 1000 * tD
    tc = t1 + 2
    while vol(tc) >= sol(tc):
        tc += .01
    d, g = graphe(335, 13.6, 't `(ms)`', 'z `(cm)`', larg=84.0, haut=50.0)
    d.courbe(g, sol, 0, 315, OCRE, 800)
    d.courbe(g, sol, 0, t1, ROUGE)
    d.courbe(g, vol, t1, tc, ROUGE, 600)
    d.rappel(g, (t1, 0), (t1, vol(t1)))
    d.rappel(g, (tc, 0), (tc, vol(tc)))
    point(d, g, t1, vol(t1))
    point(d, g, tc, vol(tc))
    grad(d, g, ((t1, 't_D'), 100, 200, (tc, '285')), (5, (11.4, '11,4')))
    etiquette(d, g, 165, 11.6, '`masse`', ROUGE, 1.0)
    etiquette(d, g, 118, 5.0, '`sol`', OCRE, 1.2, -.8)
    sortie(d, 'mecanique/m5', 'M5_3_cor_gr1')

    # M6.1 : vitesse en unité de racine de gl selon l'angle
    d, g = graphe(100, 3.5, 'α', 'v / √(gl)')
    f = lambda a: math.sin(math.radians(a)) * math.sqrt(1 / math.cos(math.radians(a)))
    d.courbe(g, f, 0, 85, ROUGE, 600)
    d.asymptote(g, (90, 0), (90, 3.3))
    grad(d, g, ((30, '30°'), (60, '60°'), (90, '90°')), (1, 2, 3))
    sortie(d, 'mecanique/m6', 'M6_1_cor_gr1')


@lot
def mecanique2():
    # M6.4 : vitesse sur le cercle
    d, g = graphe(2.3, 9.0, 'r / R', 'v / v_m')
    d.courbe(g, lambda x: (2 / x) ** 2, 0.7, 2, ROUGE)
    d.rappel(g, (2, 0), (2, 1))
    d.rappel(g, (0, 1), (2, 1))
    d.rappel(g, (1, 0), (1, 4))
    d.rappel(g, (0, 4), (1, 4))
    point(d, g, 2, 1)
    point(d, g, 1, 4)
    grad(d, g, ((1, '1'), (2, '2')), (1, 4, 8))
    sortie(d, 'mecanique/m6', 'M6_4_cor_gr1')

    # M7.3 : distance minimale d selon b, en unité a = GM / v_o²
    d, g = graphe(4.5, 4.5, 'b / a', 'd / a', haut=48.0)
    d.courbe(g, lambda x: math.sqrt(1 + x * x) - 1, 0, 4, ROUGE)
    d.courbe(g, lambda x: x, 0, 4, OCRE)
    d.asymptote(g, (1, 0), (4, 3))
    grad(d, g, (1, 2, 3, 4), (1, 2, 3, 4))
    etiquette(d, g, 2.9, 3.5, 'd = b', OCRE, -1.0, -1.0, 'end')
    etiquette(d, g, 2.9, 2.45, 'd', ROUGE, -1.0, 0, 'end')
    d.texte(g.X(2.6) + 1.5, g.Y(1.6) + 2.8, 'b − a', 'start')
    sortie(d, 'mecanique/m7', 'M7_3_cor_gr1')

    # MF7.1 : les deux termes de la force sur l'entonnoir, en unité ρ S v²
    d, g = graphe(3.75, 6.0, 'S / s', 'F / (ρ_0 S v_0^2)', haut=56.0)
    d.courbe(g, lambda X: (X * X - 1) / 2, 1, 3.4, OCRE)
    d.courbe(g, lambda X: X - 1, 1, 3.4, VIOLET)
    d.courbe(g, lambda X: (X - 1) ** 2 / 2, 1, 3.4, ROUGE)
    grad(d, g, (1, 2, 3), (1, 2, 3, 4, 5))
    etiquette(d, g, 3.05, 5.0, '(P − P_0) S', OCRE, -1.0, -.5, 'end')
    etiquette(d, g, 3.4, 2.88, 'F', ROUGE, 1.2)
    etiquette(d, g, 3.4, 2.4, 'D_m (v_s − v_0)', VIOLET, 1.2, 1.8)
    sortie(d, 'mecanique/mf7', 'MF7_1_cor_gr1')

    # MS2.3 : vitesses du centre et v_o + rθ', cas tan α < μ (μ = 0,5 et α = 15°)
    mu, al = .5, math.radians(15)
    den = 3 * mu * math.cos(al) - math.sin(al)
    v1 = (mu * math.cos(al) - math.sin(al)) / den
    pente = -2 / 3 * math.sin(al) / den
    d, g = graphe(3.0, 1.15, 't / t_1', '`vitesse` / v_0', y0=-.3)
    d.courbe(g, lambda x: v1 * x, 0, 1, ROUGE)
    d.courbe(g, lambda x: 1 - (1 - v1) * x, 0, 1, VIOLET)
    d.courbe(g, lambda x: v1 + pente * (x - 1), 1, 2.75, ROUGE)
    d.rappel(g, (1, 0), (1, v1))
    point(d, g, 1, v1)
    grad(d, g, (1, 2), ((1, '1'),))
    etiquette(d, g, .22, .84, '`tapis et rotation`', VIOLET, 1.0, -.5)
    etiquette(d, g, 1.6, .12, '`centre`', ROUGE, 1.0, -1.6)
    sortie(d, 'mecanique/ms2', 'MS2_3_cor_gr1')


@lot
def mecanique3():
    # OM1.2 : module du coefficient de réflexion selon x = fc / T0
    d, g = graphe(5.6, 1.3, 'fc / T_0', 'r')
    d.courbe(g, lambda x: abs(1 - x) / (1 + x), 0, 5, ROUGE, 600)
    d.asymptote(g, (0, 1), (5.2, 1))
    point(d, g, 1, 0)
    grad(d, g, (1, 2, 3, 4, 5), ((.5, '0,5'), (1, '1')))
    d.rappel(g, (1, 0), (1, 1))
    etiquette(d, g, .17, .8, 'φ = 0', VIOLET)
    etiquette(d, g, 2.4, .2, 'φ = π', VIOLET)
    sortie(d, 'mecanique/om1', 'OM1_2_cor_gr1')

    # OM3.1 : modules des coefficients selon x = ω / ω_c
    d, g = graphe(6.6, 1.3, 'ω / ω_c', '`module`')
    d.courbe(g, lambda x: 1 / math.sqrt(1 + x * x), 0, 6, ROUGE)
    d.courbe(g, lambda x: x / math.sqrt(1 + x * x), 0, 6, VIOLET)
    d.asymptote(g, (0, 1), (6, 1))
    d.rappel(g, (1, 0), (1, math.sqrt(.5)))
    point(d, g, 1, math.sqrt(.5))
    grad(d, g, (1, 2, 3, 4, 5, 6), ((math.sqrt(.5), '0,71'), (1, '1')))
    etiquette(d, g, 5.0, .9, '`réflexion`', VIOLET, 0, 3.2, 'end')
    etiquette(d, g, 3.4, .36, '`transmission`', ROUGE)
    sortie(d, 'mecanique/om3', 'OM3_1_cor_gr1')


# ------------------------------------------------------------------ thermodynamique
@lot
def thermodynamique():
    # T2.9 : (N − mg) / (π ρ g R³) selon u = z1 / R, avec r = R / 2 (z2 = −0,866 R)
    u2 = -math.sqrt(3) / 2
    f = lambda u: (u - u2) ** 2 * (u + 2 * u2) / 3
    suite = lambda u: f(1) + (1 - u2 * u2) * (u - 1)
    d, g = graphe(1.85, .45, 'z_1 / R', '(N − mg) / (πρgR^3)', y0=-1.05, x0=-1.05, larg=82.0, haut=52.0)
    d.courbe(g, f, u2, 1, ROUGE)
    d.courbe(g, suite, 1, 1.6, ROUGE)
    um = -u2
    d.rappel(g, (um, f(um)), (um, 0))
    d.rappel(g, (0, f(um)), (um, f(um)))
    d.rappel(g, (1, f(1)), (1, 0))
    point(d, g, um, f(um))
    for v, nom in ((u2, '−0,87'), (um, '0,87')):
        d.repere(g, x=v, nom=nom, cote='h')
    d.repere(g, x=1.5, nom='1,5', cote='h')
    d.repere(g, x=1, nom='')
    d.texte(g.X(1) + 1.3, g.Y(0) + 3.8, '1', 'start')
    d.repere(g, y=f(um), nom='−0,87')
    sortie(d, 'thermodynamique/t2', 'T2_9_cor_gr1')

    # T4.2 : entropie du système selon le volume du premier gaz
    S = lambda x: 2 * math.log(x) + math.log(2 - x)
    d, g = graphe(1.85, .3, 'V_1 / V_0', 'T_0 ΔS / (P_0 V_0)', y0=-.45, larg=90.0, haut=52.0)
    d.courbe(g, S, .72, 1.75, ROUGE, 600)
    d.rappel(g, (4 / 3, 0), (4 / 3, S(4 / 3)))
    d.rappel(g, (0, S(4 / 3)), (4 / 3, S(4 / 3)))
    point(d, g, 4 / 3, S(4 / 3))
    point(d, g, 1, 0)
    d.repere(g, x=1, nom='1', cote='h')
    d.repere(g, x=4 / 3, nom='4/3')
    d.repere(g, y=S(4 / 3), nom='0,17')
    sortie(d, 'thermodynamique/t4', 'T4_2_cor_gr1')

    # T8.1 : concentration en amont, X = v x / D
    d, g = graphe(.9, 1.3, 'vx / D', 'c / c_0', x0=-5.2, larg=80.0)
    d.courbe(g, math.exp, -5, 0, ROUGE)
    d.rappel(g, (-1, 0), (-1, math.exp(-1)))
    d.rappel(g, (-1, math.exp(-1)), (0, math.exp(-1)))
    point(d, g, -1, math.exp(-1))
    for v in (-4, -2, -1):
        d.repere(g, x=v, nom=fr(v))
    d.repere(g, y=math.exp(-1), nom='0,37', cote='d')
    d.repere(g, y=1, nom='1', cote='d')
    sortie(d, 'thermodynamique/t8', 'T8_1_cor_gr1')

    # T8.5 : température de l'axe (r = 0) au bord (r = 1 cm), à la puissance maximale
    d, g = graphe(1.2, 680.0, 'r `(cm)`', 'T `(°C)`', larg=60.0, haut=48.0)
    d.courbe(g, lambda r: 600 - 200 * r * r, 0, 1, ROUGE)
    d.rappel(g, (1, 0), (1, 400))
    d.rappel(g, (0, 400), (1, 400))
    point(d, g, 0, 600)
    point(d, g, 1, 400)
    d.repere(g, x=.5, nom='0,5')
    d.repere(g, x=1, nom='1')
    d.repere(g, y=400, nom='400')
    d.repere(g, y=600, nom='600')
    sortie(d, 'thermodynamique/t8', 'T8_5_cor_gr1')


@lot
def e317():
    # E3.13 : lecture des constantes de temps sur les deux courbes
    d, g = graphe(4.5, 6.0, 't `(ms)`', 'u `(V)`')
    d.courbe(g, lambda t: 5 * math.exp(-t), 0, 4.2, ROUGE)
    d.rappel(g, (1, 0), (1, 5 / math.e))
    d.rappel(g, (0, 5 / math.e), (1, 5 / math.e))
    point(d, g, 1, 5 / math.e)
    grad(d, g, ((1, '1'), 2, 3, 4), ((5 / math.e, '1,8'), (5, '5')))
    sortie(d, 'electricite/e3', 'E3_13_cor_gr1')

    d, g = graphe(.45, 12.0, 't `(ms)`', 'u `(V)`')
    d.courbe(g, lambda t: 10 * (1 - math.exp(-t / .07)), 0, .42, VIOLET)
    d.asymptote(g, (0, 0), (.07, 10))
    d.rappel(g, (0, 10), (.42, 10))
    d.rappel(g, (.07, 0), (.07, 10))
    point(d, g, .07, 10 * (1 - math.exp(-1)))
    d.rappel(g, (0, 10 * (1 - math.exp(-1))), (.07, 10 * (1 - math.exp(-1))))
    grad(d, g, ((.07, '0,07'), (.2, '0,2'), (.4, '0,4')), ((10 * (1 - math.exp(-1)), '6,3'), (10, '10')))
    sortie(d, 'electricite/e3', 'E3_13_cor_gr2')


if __name__ == '__main__':
    for nom in (sys.argv[1:] or LOTS):
        LOTS[nom]()
        print('lot', nom)
