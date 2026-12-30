"""Figures du premier lot des trente (29 décembre 2026) : T9.2, E7.6, EM4.5, EM2.5, EM1.8, EM6.10.

    py -X utf8 contenu/figures_17.py [lot ...]
"""
import io, os, sys

RACINE = os.path.dirname(os.path.abspath(__file__))
_moi, __file__ = __file__, os.path.join(RACINE, 'mecanique', 'm9', 'figures_M9.py')
ICI = os.path.dirname(__file__)
_source = io.open(os.path.join(ICI, 'figures_M9.py'), encoding='utf-8').read()
exec(_source.split('# M9.1 : ascenseur')[0])
__file__ = _moi
colorer(globals(), vecteurs=('F',), vitesses=(), materiels=(), unitaires=())

_f7 = io.open(os.path.join(RACINE, 'figures_7.py'), encoding='utf-8').read()
_aide = _f7[_f7.index('ROUGE, OCRE, ORANGE_C'):_f7.index('# =============================================================== E3.14')]
exec(_aide)


def cercle_noir(d, x, y, r, largeur=.25):
    q = pt(x, y)
    d.brut(kc.circle(q, r, color='#000', width=largeur), (q[0] - r, q[1] - r), (q[0] + r, q[1] + r))


def plein(d, coins, teinte):
    """Région colorée sans contour."""
    c = [pt(*q) for q in coins]
    fond(d, kc.poly(c, color='none', closed=True, fill=teinte))


def segment(d, a, b, couleur='#000', largeur=.25, tirets=False):
    d.brut(kc.line(pt(*a), pt(*b), dashed=tirets, color=couleur, width=largeur), pt(*a), pt(*b))


def fleche_noire(d, a, b, largeur=.2):
    d.brut(kc.arrow(pt(*a), pt(*b), color='#000', width=largeur), pt(*a), pt(*b))


# =============================================================== T9.2
@lot
def t9_2():
    d, g = graphe(4.3, 1.9, 'E/k_{.B}T', 'k_{.B}T dp/dE', larg=80.0, haut=44.0)
    d.courbe(g, lambda x: math.exp(-x) / math.sqrt(math.pi * x), 0.09, 4.0, ROUGE, 600)
    d.rappel(g, (0.5, 0), (0.5, math.exp(-.5) / math.sqrt(math.pi * .5)))
    for x in (1, 2, 3, 4):
        d.repere(g, x=x, nom=str(x))
    for y, nom_ in ((0.5, '0,5'), (1.0, '1'), (1.5, '1,5')):
        d.repere(g, y=y, nom=nom_)
    d.texte(g.X(.5), g.Y(0) + 4.0, '⟨E⟩', 'middle')
    sortie(d, 'thermodynamique/t9', 'T9_2_cor_gr1')


# =============================================================== E7.6
@lot
def e7_6():
    d = Dessin()
    d.tension((0, 30), (0, 0), 'u', 'g')
    d.fil((0, 0), (68, 0))
    d.fil((0, 30), (68, 30))
    for x, lettre, courant in ((26, 'L', 'i_{.L}'), (47, 'M_1', 'i_1'), (68, 'M_2', 'i_2')):
        d.fil((x, 0), (x, 12))
        d.fil((x, 20), (x, 30))
        d.brut('<circle class="s" cx="%.3f" cy="16" r="4"/>' % x, (x - 4, 12), (x + 4, 20))
        d.texte(x, 17.2, lettre)
        d.courant((x, 1), (x, 9), courant, 'd')
    for x in (26, 47):
        d.noeud((x, 0))
        d.noeud((x, 30))
    d.courant((4, 0), (16, 0), 'i', 'h')
    sortie(d, 'electricite/e7', 'E7_6_enon_img1')

    d = Dessin()
    s = 1.6
    U = 230.0
    I = [2000 / U, 2000 / (U * .6), 3000 / (U * .7)]
    phi1, phi2 = math.acos(.6), math.acos(.7)
    O = (0.0, 0.0)
    A = (I[0] * s, 0.0)
    B = (A[0] + I[1] * s * math.cos(phi1), -I[1] * s * math.sin(phi1))
    C = (B[0] + I[2] * s * math.cos(phi2), B[1] - I[2] * s * math.sin(phi2))
    fleche_noire(d, O, (C[0] + 14, 0))
    nom(d, (C[0] + 14, 0), 'U', dx=1.6, ancre='start')
    vect(d, O, A)
    nom(d, (A[0] / 2, 0), 'I_{.L}', dy=2.6, couleur=kc.VIEUX_ROSE)
    vect(d, A, B)
    nom(d, ((A[0] + B[0]) / 2, (A[1] + B[1]) / 2), 'I_1', dx=2.4, dy=.6, ancre='start', couleur=kc.VIEUX_ROSE)
    vect(d, B, C)
    nom(d, ((B[0] + C[0]) / 2, (B[1] + C[1]) / 2), 'I_2', dx=2.4, dy=.6, ancre='start', couleur=kc.VIEUX_ROSE)
    vect(d, O, C, kc.KHOLOR)
    nom(d, (C[0] * .56, C[1] * .56), 'I', dx=-2.6, dy=-2.2, couleur=kc.KHOLOR)
    vect(d, C, (C[0], 0), kc.PRUNE)
    nom(d, (C[0], C[1] * .38), 'I_{.C}', dx=1.8, ancre='start', couleur=kc.PRUNE)
    vect(d, (0, 7), (C[0], 7), kc.ACIER)
    segment(d, (C[0], 0), (C[0], 7), tirets=True)
    nom(d, (C[0] / 2, 7), "I'", dy=2.8, couleur=kc.ACIER)
    arc(d, O, 9.0, 0, math.atan2(C[1], C[0]))
    nom(d, (10.6, -3.6), 'φ', ancre='start', couleur=kc.ORANGE)
    arc(d, A, 7.0, 0, -phi1)
    nom(d, (A[0] + 8.4, -3.0), 'φ_1', ancre='start', couleur=kc.ORANGE)
    segment(d, B, (B[0] + 13, B[1]), tirets=True)
    arc(d, B, 8.0, 0, -phi2)
    nom(d, (B[0] + 9.2, B[1] - 3.4), 'φ_2', ancre='start', couleur=kc.ORANGE)
    sortie(d, 'electricite/e7', 'E7_6_cor_gr1')


# =============================================================== EM4.5
@lot
def em4_5():
    d = Dessin()
    R, e = 18.0, 2.4
    th = math.acos(-e / R)              # intersection des deux cercles en x = 0
    ph = math.acos(e / R)
    arcs = lambda cx, a0, a1: [(cx + R * math.cos(a0 + (a1 - a0) * i / 60), R * math.sin(a0 + (a1 - a0) * i / 60))
                               for i in range(61)]
    plein(d, arcs(e, -th, th) + arcs(-e, ph, -ph), '#EBCFCF')
    plein(d, arcs(-e, math.pi - th, math.pi + th) + arcs(e, math.pi + ph, math.pi - ph), '#D8D4F5')
    for cx in (-e, e):
        q = pt(cx, 0)
        d.brut(kc.circle(q, R, color=kc.PRUNE, width=.35), (q[0] - R, q[1] - R), (q[0] + R, q[1] + R))
    fleche_noire(d, (-27, 0), (37, 0))
    nom(d, (37, 0), 'z', dx=1.6, ancre='start')
    disque(d, (-e, 0), .5)
    disque(d, (e, 0), .5)
    disque(d, (0, 0), .35)
    nom(d, (-e, 0), 'O_1', dx=-1.6, dy=-3.2)
    nom(d, (e, 0), 'O_2', dx=2.2, dy=-3.2)
    nom(d, (0, 0), 'O', dy=2.6)
    t = math.radians(52)
    M = (30 * math.cos(t), 30 * math.sin(t))
    segment(d, (0, 0), M)
    disque(d, M, .5)
    nom(d, M, 'M', dx=-2.6, dy=1.2)
    arc(d, (0, 0), 9.0, 0, t, 'θ')
    ur, ut = (math.cos(t), math.sin(t)), (-math.sin(t), math.cos(t))
    fleche_noire(d, M, (M[0] + 8 * ur[0], M[1] + 8 * ur[1]), .3)
    fleche_noire(d, M, (M[0] + 8 * ut[0], M[1] + 8 * ut[1]), .3)
    nom_vecteur(d, (M[0] + 8 * ur[0], M[1] + 8 * ur[1]), 'u_r', dx=2.6, couleur='#000')
    nom_vecteur(d, (M[0] + 8 * ut[0], M[1] + 8 * ut[1]), 'u_θ', dx=-2.8, couleur='#000')
    nom(d, (R + e, 9), '+ρ', dx=2.8, ancre='start')
    nom(d, (-R - e, 9), '−ρ', dx=-2.8, ancre='end')
    sortie(d, 'electromagnetisme/em4', 'EM4_5_enon_img1')

    d, g = graphe(3.3, 0.82, 'z/R', 'E_z/(ρa/ε_0)', y0=-0.45, larg=76.0, haut=50.0)
    d.courbe(g, lambda x: -1 / 3, 0.0, 1.0, ROUGE, 2)
    d.courbe(g, lambda x: 2 / (3 * x ** 3), 1.0, 3.1, ROUGE, 600)
    d.rappel(g, (1, -1 / 3), (1, 2 / 3))
    d.rappel(g, (0, 2 / 3), (1, 2 / 3))
    for x in (1, 2, 3):
        d.repere(g, x=x, nom=str(x))
    for y, nom_ in ((2 / 3, '2/3'), (-1 / 3, '−1/3')):
        d.repere(g, y=y, nom=nom_)
    sortie(d, 'electromagnetisme/em4', 'EM4_5_cor_gr1')


# =============================================================== EM2.5
def iso(xs, V, niveau):
    """Segments de la ligne de niveau d’un tableau V[j, i] (carrés marchants)."""
    n = len(xs)
    sup = V > niveau
    mixte = (sup[:-1, :-1] != sup[:-1, 1:]) | (sup[:-1, :-1] != sup[1:, :-1]) | (sup[:-1, :-1] != sup[1:, 1:])
    for j, i in zip(*mixte.nonzero()):
        coins = [(i, j), (i + 1, j), (i + 1, j + 1), (i, j + 1)]
        pts = []
        for (a, b), (c, e) in zip(coins, coins[1:] + coins[:1]):
            u, v = V[b, a], V[e, c]
            if (u > niveau) != (v > niveau):
                t = (niveau - u) / (v - u)
                pts.append((xs[a] + t * (xs[c] - xs[a]), xs[b] + t * (xs[e] - xs[b])))
        for k_ in range(0, len(pts) - 1, 2):
            yield pts[k_], pts[k_ + 1]


@lot
def em2_5():
    import numpy as np
    S3 = [np.array([math.cos(t), math.sin(t)]) / math.sqrt(3) for t in np.radians([90, 210, 330])]
    E = lambda M: sum((M - s) / np.linalg.norm(M - s) ** 3 for s in S3)
    u = lambda M: E(M) / np.linalg.norm(E(M))
    ech, rmax = 40.0, 1.02
    mm = lambda p: (ech * p[0], ech * p[1])
    d = Dessin()

    xs = np.linspace(-1.05, 1.05, 701)
    X, Y = np.meshgrid(xs, xs)
    V = sum(1 / np.maximum(np.hypot(X - s[0], Y - s[1]), 1e-3) for s in S3)
    V_K = 2 / math.hypot(.5, 1 / (2 * math.sqrt(3)) - .16444) + 1 / (1 / math.sqrt(3) + .16444)
    traits = []
    for niveau in (3.3, 4.0, 4.7, V_K, 6.2, 8.0):
        for a_, b_ in iso(xs, V, niveau):
            if math.hypot(*a_) <= rmax and math.hypot(*b_) <= rmax:
                q0, q1 = pt(*mm(a_)), pt(*mm(b_))
                traits.append('M %.3f %.3f L %.3f %.3f' % (q0 + q1))
        if traits:
            d.brut('<path d="%s" fill="none" stroke="%s" stroke-width="0.2" stroke-linecap="round"/>'
                   % (' '.join(traits), COURBES[OCRE]), pt(*mm((-rmax, -rmax))), pt(*mm((rmax, rmax))))
            traits = []

    for s in S3:
        vers_H = math.atan2(-s[1], -s[0])       # la symétrie ternaire est respectée
        for k_ in range(10):
            t = vers_H + 2 * math.pi * k_ / 10
            M = s + .035 * np.array([math.cos(t), math.sin(t)])
            trace_ = [M.copy()]
            for _ in range(900):
                h = .004
                k1 = u(M); k2 = u(M + h / 2 * k1); k3 = u(M + h / 2 * k2); k4 = u(M + h * k3)
                M = M + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
                if math.hypot(*M) > rmax or min(np.linalg.norm(M - q) for q in S3) < .03 or np.linalg.norm(E(M)) < .08:
                    break
                trace_.append(M.copy())
            pts = [pt(*mm(p)) for p in trace_]
            if len(pts) > 4:
                d.brut(kc.poly(pts, color=kc.ACIER, width=.22), *pts)
                i = int(len(pts) * .55)
                vect_ = (pts[i], pts[i + 1])
                n = math.hypot(vect_[1][0] - vect_[0][0], vect_[1][1] - vect_[0][1])
                if n > 0 and len(pts) > 40:
                    d.brut(kc.head(pts[i], ((vect_[1][0] - vect_[0][0]) / n, (vect_[1][1] - vect_[0][1]) / n), kc.ACIER),
                           pts[i], pts[i])
    for s, nom_ in zip(S3, ('C', 'A', 'B')):
        p = mm(s)
        disque(d, p, 1.3)
        # entre deux lignes : vers l'extérieur pour C, de part et d'autre de CH pour A et B
        ecart, r = {'C': (162, 4.4), 'A': (-18, 5.2), 'B': (18, 5.2)}[nom_]
        t = math.atan2(-s[1], -s[0]) + math.radians(ecart)
        nom(d, (p[0] + r * math.cos(t), p[1] + r * math.sin(t)), nom_)
    disque(d, (0, 0), .5)
    nom(d, (3.0, -.2), 'H')
    sortie(d, 'electromagnetisme/em2', 'EM2_5_enon_img1')

    def V_med(x):                       # le long de la médiane, x = distance au centre vers AB, en a
        b = 1 / (2 * math.sqrt(3)) - x
        return 2 / math.hypot(.5, b) + 1 / (1 / math.sqrt(3) + x)

    V0 = V_med(0)
    d, g = graphe(0.38, 0.06, 'HK/a', 'V − V(H)', y0=-0.14, x0=-0.07, larg=78.0, haut=50.0)
    d.courbe(g, lambda x: V_med(x) - V0, -0.055, 0.34, ROUGE, 600)
    for x in (0.164, 0.2887):
        d.rappel(g, (x, 0), (x, V_med(x) - V0))
    d.rappel(g, (0, V_med(.164) - V0), (0.164, V_med(.164) - V0))
    d.repere(g, x=0.164, nom='0,164')
    d.repere(g, x=0.289, nom='0,289', cote='h')
    for y, nom_ in ((V_med(.164) - V0, '0,034'), (-0.1, '−0,1')):
        d.repere(g, y=y, nom=nom_)
    sortie(d, 'electromagnetisme/em2', 'EM2_5_cor_gr1')


# =============================================================== EM1.8
@lot
def em1_8():
    d = Dessin()
    ux = (-0.80, -0.60)                       # direction Ox en perspective
    P = lambda o, t: (o[0] + t * ux[0], o[1] + t * ux[1])
    O, H = (0.0, 0.0), (30.0, 0.0)
    fleche_noire(d, O, (52, 0))
    nom(d, (52, 0), 'y', dx=1.6, ancre='start')
    fleche_noire(d, O, P(O, 34))
    nom(d, P(O, 34), 'x', dx=-2.0, dy=-.6)
    segment(d, O, P(O, -33), tirets=True)
    segment(d, (0, -18), (0, 30), kc.PRUNE, .6)
    fleche_noire(d, (0, 30), (0, 34), .2)
    nom(d, (0, 34), 'z', dx=-2.4)
    segment(d, P(H, 34), P(H, -34), kc.PRUNE, .6)
    nom(d, (0, 26), '(1)   λ_1', dx=2.0, ancre='start')
    nom(d, P(H, -34), '(2)   λ_2', dx=2.0, ancre='start')
    A, B, M = P(H, 22), P(H, -22), P(H, 14)
    for q, n_, dx, dy in ((A, 'A', 2.8, -1.4), (B, 'B', 2.8, -1.4), (M, 'M', 1.6, -3.4), (H, 'H', -1.0, 2.6),
                          (O, 'O', -2.6, 1.6)):
        disque(d, q, .5)
        nom(d, q, n_, dx=dx, dy=dy)
    segment(d, O, M)
    a_M = math.atan2(M[1], M[0])
    arc(d, O, 10.0, 0, a_M, 'θ', ecart=2.2)
    nM = math.hypot(*M)
    F = (M[0] + 11 * M[0] / nM, M[1] + 11 * M[1] / nM)
    vect(d, M, F)
    nom_vecteur(d, F, 'F', dx=3.0, dy=-.4, couleur=kc.VIEUX_ROSE)
    nom(d, F, '`d`', dx=1.2, dy=-.4, couleur=kc.VIEUX_ROSE)
    q0, q1 = P(O, -28), P(H, -28)
    vect(d, q0, q1, kc.ORANGE)
    vect(d, q1, q0, kc.ORANGE)
    nom(d, ((q0[0] + q1[0]) / 2, q0[1]), 'd', dy=2.4, couleur=kc.ORANGE)
    sortie(d, 'electromagnetisme/em1', 'EM1_8_enon_img1')

    d, g = graphe(13.0, 1.12, 'h/d', 'F/F_∞', larg=80.0, haut=44.0)
    d.courbe(g, lambda x: 2 / math.pi * math.atan(x / 2), 0.0, 12.0, ROUGE, 600)
    d.asymptote(g, (0, 1), (12, 1))
    for x, y in ((2, .5), (10, 2 / math.pi * math.atan(5))):
        d.rappel(g, (x, 0), (x, y))
        d.rappel(g, (0, y), (x, y))
    for x in (2, 4, 6, 8, 10, 12):
        d.repere(g, x=x, nom=str(x))
    for y, nom_ in ((.5, '0,5'), (.87, '0,87'), (1.0, '1')):
        d.repere(g, y=y, nom=nom_)
    sortie(d, 'electromagnetisme/em1', 'EM1_8_cor_gr1')


# =============================================================== EM6.10
@lot
def em6_10():
    d = Dessin()
    al = math.radians(27)
    z1, z2 = 26.0, 50.0
    t = math.tan(al)
    r1, r2 = z1 * t, z2 * t
    S = (0.0, 0.0)
    for s in (-1, 1):
        segment(d, S, (s * r2, -z2), tirets=True)
    segment(d, (-r1, -z1), (r1, -z1))
    segment(d, (-r2, -z2), (r2, -z2))
    fleche_noire(d, S, (0, -z2 - 10))
    nom(d, (0, -z2 - 10), 'z', dx=2.0, ancre='start')
    fleche_noire(d, S, (0, -13), .35)
    nom_vecteur(d, (0, -10), 'u_z', dx=2.8, couleur='#000')
    disque(d, S, .5)
    nom(d, S, 'S', dy=2.6)
    n = 11
    normale = (math.cos(al), math.sin(al))            # vers l’extérieur du cône, côté droit
    ra = (z2 - z1) / math.cos(al) / n / 2
    for i in range(n):
        z = z1 + (i + .5) * (z2 - z1) / n
        for s in (-1, 1):
            c = (s * (z * t + ra * normale[0]), -z + ra * normale[1])
            cercle_noir(d, c[0], c[1], ra * .95, .22)
            if s > 0:
                disque(d, c, .3)
            else:
                k_ = ra * .6
                segment(d, (c[0] - k_, c[1] - k_), (c[0] + k_, c[1] + k_), largeur=.2)
                segment(d, (c[0] - k_, c[1] + k_), (c[0] + k_, c[1] - k_), largeur=.2)
    arc(d, S, 17.0, -math.pi / 2 - al, -math.pi / 2, pointe=False)
    d.brut(kc.arc(pt(*S), 17.0, -90, -90 - 27, color=kc.ORANGE, width=.25, fleche=True),
           pt(-8, -17), pt(0, -17))
    nom(d, (-4.6, -20.6), 'α', couleur=kc.ORANGE)
    for z, r, lab, dy in ((z1, r1, 'r_1', -3.0), (z2, r2, 'r_2', -3.4)):
        y = -z + (-.0 if z == z1 else 0) + (-1.6 if z == z2 else -1.6)
        vect(d, (0, y), (-r, y), kc.ORANGE)
        vect(d, (-r, y), (0, y), kc.ORANGE)
        nom(d, (-r / 2, y), lab, dy=-2.2, couleur=kc.ORANGE)
    z = z1 + 5 * (z2 - z1) / n
    base = lambda z_: (z_ * t + 4.4 * normale[0], -z_ + 4.4 * normale[1])
    p, q = base(z), base(z + (z2 - z1) / n)
    for c in (p, q):
        segment(d, (c[0] - 1.2 * normale[0], c[1] - 1.2 * normale[1]),
                (c[0] + 1.2 * normale[0], c[1] + 1.2 * normale[1]), kc.ORANGE, .2)
    segment(d, p, q, kc.ORANGE, .25)
    nom(d, ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2), 'a', dx=2.8, ancre='start', couleur=kc.ORANGE)
    nom(d, (r2 + 2, -z2 + 6), 'I `sortant`', dx=2.4, ancre='start')
    nom(d, (-r2 - 2, -z2 + 6), 'I `entrant`', dx=-2.4, ancre='end')
    sortie(d, 'electromagnetisme/em6', 'EM6_10_enon_img1')


for nom_lot in (sys.argv[1:] or LOTS):
    LOTS[nom_lot]()
    print('lot', nom_lot, 'fait')
