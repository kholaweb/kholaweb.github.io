"""Figures des sept exercices réécrits le 29 décembre 2026 (E3.14, E3.16, E3.17,
EM10.10, EM10.11, EM10.12, EM10.13).

    py -X utf8 contenu/figures_7.py [lot ...]
"""
import io, os, sys

RACINE = os.path.dirname(os.path.abspath(__file__))
_moi, __file__ = __file__, os.path.join(RACINE, 'mecanique', 'm9', 'figures_M9.py')
ICI = os.path.dirname(__file__)
_source = io.open(os.path.join(ICI, 'figures_M9.py'), encoding='utf-8').read()
exec(_source.split('# M9.1 : ascenseur')[0])
__file__ = _moi
colorer(globals(), vecteurs=('F', 'p', 'M'), vitesses=('v', 'V', 'V_0', 'v_1', 'v_2'), materiels=(), unitaires=())

ROUGE, OCRE, ORANGE_C, VIOLET, OLIVE = 0, 1, 2, 3, 4
LOTS = {}


def lot(f):
    LOTS[f.__name__] = f
    return f


def sortie(d, chapitre, nom_):
    d.save(nom_, os.path.join(RACINE, *chapitre.split('/'), 'figures'))


def graphe(x1, y1, nom_x, nom_y, y0=0.0, x0=0.0, larg=72.0, haut=44.0):
    d = Dessin()
    g = d.graphe(0, 0, larg / (x1 - x0), haut / (y1 - y0))
    d.axes(g, x1, y0, y1, nom_x, nom_y, x0)
    return d, g


def nommer(d, g, x, y, s, couleur, ancre='start', dx=0.0, dy=0.0):
    d.texte(g.X(x) + dx, g.Y(y) + dy, s, ancre, couleur)


def pointe(d, p, q, couleur):
    """Pointe posée en q, dirigée de p vers q (repère SVG)."""
    n = math.hypot(q[0] - p[0], q[1] - p[1])
    d.brut(kc.head(q, ((q[0] - p[0]) / n, (q[1] - p[1]) / n), couleur), q, q)


def sortant(d, x, y, r=1.6):
    """Champ sortant : cercle et point, bleu acier (repère à ordonnées vers le haut)."""
    q = pt(x, y)
    d.brut(kc.circle(q, r, color=kc.ACIER, width=.25), (q[0] - r, q[1] - r), (q[0] + r, q[1] + r))
    d.brut(kc.circle(q, .35, color=kc.ACIER, width=.2, fill=kc.ACIER), q, q)


def petit_cercle(d, x, y, r=1.0, couleur=None):
    q = pt(x, y)
    d.brut(kc.circle(q, r, color=couleur or kc.PRUNE, width=.3), (q[0] - r, q[1] - r), (q[0] + r, q[1] + r))


# =============================================================== E3.14 découplage
@lot
def e3_14():
    d = Dessin()
    d.tension((0, 30), (0, 0), 'E', 'g')
    d.res((0, 0), (27, 0), 'R', 'h')
    d.courant((28, 0), (38, 0), 'i', 'h')
    d.fil((27, 0), (62, 0))
    d.res((40, 0), (40, 14), 'r', 'g')
    d.cond((40, 14), (40, 30), 'C', 'g')
    d.courant_source((62, 0), (62, 30), 'i_c', 'd')
    d.fil((0, 30), (62, 30))
    d.noeud((40, 0))
    d.noeud((40, 30))
    d.fleche((76, 28), (76, 2))
    d.texte(78.0, 16.0, 'u', 'start')
    sortie(d, 'electricite/e3', 'E3_14_enon_img1')

    R, I0, C, tau, T = .5, .2, 200e-9, 10e-9, 40e-9
    al, be = math.exp(-tau / (R * C)), math.exp(-(T - tau) / (R * C))
    w2 = R * I0 * (1 - al) / (1 - al * be)
    w1 = be * w2

    def w(t):                                             # t en ns, w en mV
        s = (t % 40.0) * 1e-9
        if s < tau:
            return 1e3 * (R * I0 + (w1 - R * I0) * math.exp(-s / (R * C)))
        return 1e3 * w2 * math.exp(-(s - tau) / (R * C))

    d, g = graphe(132, 38, 't (`ns`)', 'E − u (`mV`)', larg=82.0, haut=40.0)
    d.courbe(g, w, 0, 123, ROUGE, 1200)
    d.asymptote(g, (0, 25), (123, 25))
    d.repere(g, y=25, nom='25')
    for x in (10, 40, 80, 120):
        d.repere(g, x=x, nom=str(x))
    sortie(d, 'electricite/e3', 'E3_14_cor_gr1')

    def chute(r):
        def f(t):                                         # t en ns, chute en mV
            if t <= 0:
                return 0.0
            s = t * 1e-9
            tc = (R + r) * C
            av = R * I0 * (1 - R / (R + r) * math.exp(-min(s, tau) / tc))
            if s <= tau:
                return 1e3 * av
            return 1e3 * (av - R * r * I0 / (R + r)) * math.exp(-(s - tau) / tc)
        return f

    d, g = graphe(37, 80, 't (`ns`)', 'E − u (`mV`)', larg=82.0, haut=48.0)
    for r, coul, lab in ((1.0, VIOLET, 'r = `1,0 Ω`'), (.03, OCRE, 'r = `30 mΩ`'), (0.0, ROUGE, 'r = 0')):
        f = chute(r)
        h = lambda x, f=f: f(x - 3.0)
        d.courbe(g, h, 3.0001, 13, coul, 300)
        d.courbe(g, h, 13.0001, 34, coul, 300)
        if r:
            d.asymptote(g, (3, 0), (3, h(3.0001)))
        d.asymptote(g, (13, h(13)), (13, h(13.0001)))
        nommer(d, g, 14.2, {1.0: 66, .03: 15, 0.0: 3.2}[r], lab, COURBES[coul])
    d.repere(g, x=3, nom='0')
    d.repere(g, x=13, nom='10')
    d.repere(g, x=33, nom='30')
    d.repere(g, y=20, nom='20')
    d.repere(g, y=68, nom='68')
    sortie(d, 'electricite/e3', 'E3_14_cor_gr2')


# =============================================================== E3.16 tube au néon
@lot
def e3_16():
    d = Dessin()
    d.tension((0, 30), (0, 0), 'E', 'g')
    d.res((0, 0), (28, 0), 'R', 'h')
    d.fil((28, 0), (52, 0))
    d.cond((34, 0), (34, 30), 'C', 'g')
    d.fil((52, 0), (52, 13.5))
    d.fil((52, 16.5), (52, 30))
    d.fil((49.8, 13.5), (54.2, 13.5))
    d.fil((49.8, 16.5), (54.2, 16.5))
    d.brut(kc.circle((52, 15), 5.0, color='#000', width=.25), (47, 10), (57, 20))
    d.brut(kc.circle((55.2, 15), .45, color='#000', width=.2, fill='#000'), (55, 15), (55.5, 15))
    d.texte(58.2, 16.2, 'T_u', 'start')
    d.fil((0, 30), (52, 30))
    d.noeud((34, 0))
    d.noeud((34, 30))
    d.fleche((68, 28), (68, 2))
    d.texte(70.0, 16.0, 'u', 'start')
    sortie(d, 'electricite/e3', 'E3_16_enon_img1')

    d, g = graphe(108, 78, 'u (`V`)', 'du/dt', y0=-58, larg=78.0, haut=62.0)
    eteint = lambda u: 120 - u                            # V/s
    allume = lambda u: -(u - .24) / 2.0                   # kV/s
    d.courbe(g, eteint, 60, 90, ROUGE, 2)
    d.courbe(g, allume, 60, 90, VIOLET, 2)
    pointe(d, g.P(70, eteint(70)), g.P(77, eteint(77)), COURBES[ROUGE])
    pointe(d, g.P(80, allume(80)), g.P(73, allume(73)), COURBES[VIOLET])
    d.asymptote(g, (90, 30), (90, allume(90)))
    d.asymptote(g, (60, allume(60)), (60, 60))
    pointe(d, g.P(90, 20), g.P(90, 10), '#000')
    pointe(d, g.P(60, 10), g.P(60, 20), '#000')
    d.texte(g.X(92), g.Y(11), '`allumage`', 'start')
    d.texte(g.X(57.5), g.Y(11), '`extinction`', 'end')
    nommer(d, g, 74, 58, '`tube éteint (V/s)`', COURBES[ROUGE])
    nommer(d, g, 62, -55, '`tube allumé (kV/s)`', COURBES[VIOLET])
    for y in (30, 60, -30, -45):
        d.repere(g, y=y, nom=('−' if y < 0 else '') + str(abs(y)))
    d.rappel(g, (0, 60), (60, 60))
    d.rappel(g, (0, 30), (90, 30))
    d.rappel(g, (0, -30), (60, -30))
    d.rappel(g, (0, -45), (90, -45))
    for x, dy in ((60, 4.4), (90, 4.4)):
        d.fil(pt(g.X(x), -g.Y(0) - .7), pt(g.X(x), -g.Y(0) + .7))
        d.texte(g.X(x) + 2.6, g.Y(0) + dy, str(x))
    sortie(d, 'electricite/e3', 'E3_16_cor_gr1')


# =============================================================== E3.17 capacités commutées
@lot
def e3_17():
    d = Dessin()
    d.tension((0, 30), (0, 0), 'e', 'g')
    d.fil((0, 0), (14, 0))
    d.borne((15, 0), '1', 'h', 2.0)
    d.borne((31, 0), '2', 'h', 2.0)
    d.fil((15.3, .6), (23, 11))
    d.point((23, 11))
    d.texte(21.6, 4.2, '`K`', 'start')
    d.cond((23, 11), (23, 30), 'C_1', 'g')
    d.fil((31.7, 0), (60, 0))
    d.cond((45, 0), (45, 30), 'C_2', 'g')
    d.fil((0, 30), (60, 30))
    d.borne((60.7, 0))
    d.borne((60.7, 30))
    d.noeud((23, 30))
    d.noeud((45, 0))
    d.noeud((45, 30))
    d.fleche((66, 28), (66, 2))
    d.texte(68.0, 16.0, 'u', 'start')
    sortie(d, 'electricite/e3', 'E3_17_enon_img1')

    q = 10 / 11
    d, g = graphe(57, 1.18, 't/T', 'u/E', larg=88.0, haut=46.0)
    for n in range(1, 55):
        y = 1 - q**n
        d.brut(g.points([n, n + 1], [y, y], COURBES[ROUGE]), g.P(n, y), g.P(n + 1, y))
        d.fil(g.P(n, 1 - q**(n - 1)), g.P(n, y), pointille=True)
    d.courbe(g, lambda x: 1 - math.exp(-x / 11), 0, 55, VIOLET, 500)
    d.asymptote(g, (0, 1), (55, 1))
    d.fil(g.P(49, 0), g.P(49, 1 - q**49), pointille=True)
    nommer(d, g, 14, .46, '`paliers` u_n / E', COURBES[ROUGE])
    nommer(d, g, 12, .80, '1 − `e`^{−t/τ}', COURBES[VIOLET], 'end')
    d.repere(g, y=1, nom='1')
    for x in (10, 20, 30, 49):
        d.repere(g, x=x, nom=str(x))
    sortie(d, 'electricite/e3', 'E3_17_cor_gr1')

    import cmath
    T = 10e-6
    H = lambda f: abs((1 - q) / (cmath.exp(2j * math.pi * f * 1e3 * T) - q))
    Hrc = lambda f: 1 / math.hypot(1, 2 * math.pi * f * 1e3 * 11 * T)
    d, g = graphe(118, 1.18, 'f (`kHz`)', '`gain`', larg=84.0, haut=46.0)
    d.courbe(g, H, 0, 110, ROUGE, 1500)
    d.courbe(g, Hrc, 0, 110, VIOLET, 800)
    d.fil(g.P(50, 0), g.P(50, .5), pointille=True)
    nommer(d, g, 52, .42, '1/(2T)', '#000')
    nommer(d, g, 88, .66, '`montage`', COURBES[ROUGE], 'end')
    nommer(d, g, 56, .11, '`filtre` RC', COURBES[VIOLET])
    d.repere(g, y=1, nom='1')
    for x in (50, 100):
        d.repere(g, x=x, nom=str(x))
    sortie(d, 'electricite/e3', 'E3_17_cor_gr2')


# =============================================================== EM10.10 microphone
@lot
def em10_10():
    d = Dessin()
    barre(d, (8, -13), (8, 13))
    rect(d, 8, -5.5, 24, 5.5)
    nom(d, (16, 0), 'm')
    nom(d, (8, 16.5), 'S')
    for y in (-9, 0, 9):
        vect(d, (-5, y), (6.6, y))
    nom(d, (-11, 0), 'p(t)')
    for x in (12, 15.5, 19, 22.5):
        petit_cercle(d, x, 7.2)
        petit_cercle(d, x, -7.2)
    for x in (13.7, 20.8):
        d.brut(kc.arrow(pt(x, 9.4), pt(x, 16), color=kc.ACIER, width=.25), pt(x, 9.4), pt(x, 16))
        d.brut(kc.arrow(pt(x, -9.4), pt(x, -16), color=kc.ACIER, width=.25), pt(x, -9.4), pt(x, -16))
    nom_vecteur(d, (17.2, 14.5), 'B')
    ressort(d, (24, 3.2), (42, 3.2), n=6, l=1.4)
    d.fil(pt(24, -3.2), pt(30.5, -3.2))
    d.fil(pt(30.5, -5), pt(30.5, -1.4))
    d.fil(pt(29, -.8), pt(34, -.8))
    d.fil(pt(29, -5.6), pt(34, -5.6))
    d.fil(pt(34, -.8), pt(34, -5.6))
    d.fil(pt(34, -3.2), pt(42, -3.2))
    d.fil(pt(42, -9), pt(42, 9))
    for y in range(-9, 9, 3):
        d.fil(pt(42, y), pt(44, y + 2))
    nom(d, (36, 6.4), 'k')
    nom(d, (26, 11), '`bobine`', ancre='start')
    nom(d, (36.5, -8.4), 'h')
    d.fleche(pt(12, -20), pt(28, -20))
    nom(d, (29.5, -20), 'x', ancre='start')
    # circuit équivalent
    d.tension(pt(60, -11), pt(60, 11), 'e', 'g')
    d.fil(pt(60, 11), pt(76, 11))
    d.courant(pt(60, 11), pt(76, 11), 'i', 'h')
    d.res(pt(76, 11), pt(76, -11), 'R', 'd')
    d.fil(pt(76, -11), pt(60, -11))
    sortie(d, 'electromagnetisme/em10', 'EM10_10_enon_img1')

    m, S, F = .20e-3, 5.0e-4, 10
    k_ = 4 * math.pi**2 * m * 150 * 7000
    ht = 2 * math.pi * m * 6850

    def G(h):
        def f(X):
            w = 2 * math.pi * 50 * 10**X
            return 20 * math.log10(1e3 * F * S / abs(complex(h, m * w - k_ / w))) + 20
        return f

    d, g = graphe(2.75, 42, 'f (`Hz`)', '`gain (dB)`', larg=88.0, haut=52.0)
    d.courbe(g, G(ht), 0, 2.6, ROUGE, 600)
    d.courbe(g, G(ht / 10), 0, 2.6, VIOLET, 900)
    for f, lab in ((150, '150'), (1000, '1000'), (7000, '7000')):
        d.repere(g, x=math.log10(f / 50), nom=lab)
    for v in (-20, -10, 0, 10):
        d.repere(g, y=v + 20, nom=('−' if v < 0 else '') + str(abs(v)))
    h0 = 20 * math.log10(1e3 * F * S / ht) + 20
    d.asymptote(g, (math.log10(3), h0 - 3.0), (math.log10(140), h0 - 3.0))
    nommer(d, g, 1.75, 34, '`peu amorti`', COURBES[VIOLET])
    nommer(d, g, 1.3, h0 + 2.2, '`fortement amorti`', COURBES[ROUGE], 'middle')
    nommer(d, g, 1.3, h0 - 6.6, '−`3 dB`', '#000', 'middle')
    sortie(d, 'electromagnetisme/em10', 'EM10_10_cor_gr1')


# =============================================================== EM10.11 aimant et tube
@lot
def em10_11():
    d = Dessin()
    for x in (-10, 8.4):
        rect(d, x, -30, x + 1.6, 30)
    d.fil(pt(0, 33), pt(0, -32), pointille=True)
    d.fleche(pt(0, -32), pt(0, -38))
    nom(d, (0, -38), 'z', 2.6, .6)
    for x in (-12.4, 12.4):
        for y in (-3, -1, 1, 3):
            petit_cercle(d, x, y, .9)
    d.fil(pt(-12.4, 0), pt(-7, 0), pointille=True)
    d.fil(pt(7, 0), pt(12.4, 0), pointille=True)
    d.point(pt(0, 0), 'O', 'bg', 1.4)
    nom(d, (15, 0), 'N `spires, rayon` a\'', ancre='start')
    rect(d, -6.0, 12, 6.0, 19)
    vect(d, (0.6, 18.2), (0.6, 12.6))
    nom_vecteur(d, (-3.0, 15.4), 'M')
    d.brut(kc.arrow(pt(4.5, 11), pt(4.5, 4), color=kc.PRUNE, width=.25), pt(4.5, 11), pt(4.5, 4))
    nom_vecteur(d, (6.4, 8), 'v')
    d.fleche(pt(4.6, 26), pt(0, 26))
    d.fleche(pt(4.6, 26), pt(9.2, 26))
    nom(d, (4.6, 28.4), 'a')
    d.fleche(pt(-14.5, -20), pt(-10, -20))
    d.fleche(pt(-3.9, -20), pt(-8.4, -20))
    nom(d, (-14.8, -17.6), 'b')
    nom(d, (13, -24), '`cuivre,` σ', ancre='start')
    sortie(d, 'electromagnetisme/em10', 'EM10_11_enon_img1')

    f = lambda s: s / (1 + s * s)**2.5
    fm = f(.5)
    d, g = graphe(3.6, 1.45, 't', 'u', y0=-1.3, x0=-3.6, larg=86.0, haut=52.0)
    d.courbe(g, lambda s: f(s) / fm, -3.3, 3.3, ROUGE, 900)
    for s, y in ((.5, 1), (-.5, -1)):
        d.rappel(g, (s, 0), (s, y))
        d.rappel(g, (0, y), (s, y))
    nommer(d, g, .72, -.02, 'a\'/2v', '#000', 'start', 0, 4.2)
    nommer(d, g, -.72, -.02, '−a\'/2v', '#000', 'end', 0, -1.4)
    nommer(d, g, -.12, 1, 'u_{.max}', '#000', 'end', 0, 1.0)
    nommer(d, g, .12, -1, '−u_{.max}', '#000', 'start', 0, 1.0)
    sortie(d, 'electromagnetisme/em10', 'EM10_11_cor_gr1')

    # tube fendu, paroi développée à plat
    d = Dessin()
    d.fil((0, 0), (0, 46))
    d.fil((48, 0), (48, 46))
    d.fil((-5, 23), (53, 23), pointille=True)
    d.texte(55.0, 24.2, '`aimant`', 'start')
    d.fil((8, 9), (40, 9))
    d.fil((40, 9), (40, 37))
    d.fil((40, 37), (8, 37))
    d.fil((8, 37), (8, 9))
    d.courant((18, 9), (30, 9), 'i', 'h')
    d.courant((30, 37), (18, 37), 'i', 'h')
    pointe(d, (40, 13), (40, 19), '#000')
    pointe(d, (8, 33), (8, 27), '#000')
    d.texte(-2.0, 4.0, '`fente`', 'end')
    d.texte(50.0, 4.0, '`fente`', 'start')
    d.fleche((20, 51), (0, 51))
    d.fleche((28, 51), (48, 51))
    d.texte(24.0, 52.2, '2πa', 'middle')
    sortie(d, 'electromagnetisme/em10', 'EM10_11_cor_gr2')


# =============================================================== EM10.12 champ tournant
@lot
def em10_12():
  for complet in (False, True):
    d = Dessin()
    for k_, a in enumerate((0, 2 * math.pi / 3, 4 * math.pi / 3), 1):
        e, n = (math.cos(a), math.sin(a)), (-math.sin(a), math.cos(a))
        P = lambda r, s: (r * e[0] + s * n[0], r * e[1] + s * n[1])
        for r in (25, 27.2, 29.4):
            barre(d, P(r, -5), P(r, 5))
        d.fil(pt(0, 0), pt(*P(25, 0)), pointille=True)
        d.fleche(pt(*P(14, 0)), pt(*P(21, 0)))
        nom_vecteur(d, P(18, -3.6), 'n_%d' % k_, couleur='#000')
    d.fleche(pt(0, 0), pt(0, 30))
    nom(d, (0, 30), 'y', -2.4, .6)
    d.fleche(pt(29.4, 0), pt(38, 0))
    nom(d, (38, 0), 'x', 1.6, -.4)
    if not complet:
        d.point(pt(0, 0), 'O', 'bg', 1.6)
        sortie(d, 'electromagnetisme/em10', 'EM10_12_enon_img1')
        continue
    aB, aM = math.radians(66), math.radians(28)
    d.brut(kc.arrow(pt(0, 0), pt(21 * math.cos(aB), 21 * math.sin(aB)), color=kc.ACIER, width=.35),
           pt(0, 0), pt(21 * math.cos(aB), 21 * math.sin(aB)))
    nom_vecteur(d, (23.5 * math.cos(aB), 23.5 * math.sin(aB)), 'B')
    vect(d, (0, 0), (17 * math.cos(aM), 17 * math.sin(aM)))
    nom_vecteur(d, (19.8 * math.cos(aM), 19.8 * math.sin(aM)), 'M')
    arc(d, (0, 0), 8.0, 0, aM, 'ψ', 2.0)
    arc(d, (0, 0), 12.5, 0, aB)
    nom(d, (15.0 * math.cos(aB * .78), 15.0 * math.sin(aB * .78)), 'ωt', couleur=kc.ORANGE)
    d.point(pt(0, 0), 'O', 'bg', 1.6)
    sortie(d, 'electromagnetisme/em10', 'EM10_12_enon_img2')

  if True:
    d, g = graphe(3.55, .95, 'δ', 'F(δ) / MB', y0=-.45, larg=82.0, haut=54.0)
    for gam, coul, lab, x, y, anc in ((.60, ROUGE, '0,60', 2.5, -.40, 'middle'), (.7246, OCRE, '0,72', 3.24, .276, 'start'),
                                    (.85, VIOLET, '0,85', 3.24, .67, 'start')):
        d.courbe(g, lambda s, gam=gam: gam * s - (1 - math.cos(s)), 0, math.pi, coul, 600)
        nommer(d, g, x, y, 'Γ_1 = `%s` MB' % lab, COURBES[coul], anc)
    for x, lab in ((math.pi / 2, 'π/2'), (math.pi, 'π')):
        d.repere(g, x=x, nom=lab, cote='h')
    d.repere(g, y=.5, nom='0,5')
    sortie(d, 'electromagnetisme/em10', 'EM10_12_cor_gr1')


# =============================================================== EM10.13 rails à deux largeurs
@lot
def em10_13():
    d = Dessin()
    for y in (-15, 15):
        composant(d, (-36, y), (0, y), .5)
    for y in (-7, 7):
        composant(d, (0, y), (34, y), .5)
    composant(d, (0, 7), (0, 15), .5)
    composant(d, (0, -15), (0, -7), .5)
    d.brut(kc.line(pt(-20, -18), pt(-20, 18), color=kc.PRUNE, width=1.1), pt(-20, -18), pt(-20, 18))
    d.brut(kc.line(pt(18, -10), pt(18, 10), color=kc.PRUNE, width=1.1), pt(18, -10), pt(18, 10))
    nom(d, (-20, 20.5), 'T_1')
    nom(d, (18, 12.5), 'T_2')
    d.brut(kc.arrow(pt(-20, 0), pt(-10.5, 0), color=kc.PRUNE, width=.3), pt(-20, 0), pt(-10.5, 0))
    nom_vecteur(d, (-10.5, 3.4), 'V_0')
    for x, y in ((-29, 7), (-29, -7), (-7, -9), (7, 0), (28, 0)):
        sortant(d, x, y)
    nom_vecteur(d, (7, 3.8), 'B')
    pointe(d, pt(-4, 15), pt(-10.5, 15), '#000')
    nom(d, (-8.5, 17.8), 'i')
    for x, a in ((-40, 15), (39, 7)):
        longueur(d, (x, 0), (x, a))
        longueur(d, (x, 0), (x, -a))
    d.fil(pt(-41.5, 15), pt(-36, 15), pointille=True)
    d.fil(pt(-41.5, -15), pt(-36, -15), pointille=True)
    d.fil(pt(34, 7), pt(40.5, 7), pointille=True)
    d.fil(pt(34, -7), pt(40.5, -7), pointille=True)
    nom(d, (-43.4, 3), 'a_1', couleur=kc.ORANGE)
    nom(d, (42.4, 3), 'a_2', couleur=kc.ORANGE)
    # repère
    d.fleche(pt(6, -22), pt(16, -22))
    d.fleche(pt(6, -22), pt(6, -12))
    nom_vecteur(d, (17.8, -22), 'u_x', couleur='#000')
    nom_vecteur(d, (3.2, -13), 'u_y', couleur='#000')
    q = pt(6, -22)
    d.brut(kc.circle(q, 1.5, color='#000', width=.25, fill='#fff'), (q[0] - 1.5, q[1] - 1.5), (q[0] + 1.5, q[1] + 1.5))
    d.brut(kc.circle(q, .35, color='#000', width=.2, fill='#000'), q, q)
    nom_vecteur(d, (3.0, -23.5), 'u_z', couleur='#000')
    sortie(d, 'electromagnetisme/em10', 'EM10_13_enon_img1')

    d, g = graphe(5.6, 1.18, 't/τ', 'v/V_0', larg=80.0, haut=48.0)
    d.courbe(g, lambda s: (1 + 2 * math.exp(-s)) / 3, 0, 5.2, ROUGE, 500)
    d.courbe(g, lambda s: 2 * (1 - math.exp(-s)) / 3, 0, 5.2, VIOLET, 500)
    nommer(d, g, 4.3, .24, 'v_1', COURBES[ROUGE])
    nommer(d, g, 4.3, .74, 'v_2', COURBES[VIOLET])
    d.asymptote(g, (0, 1 / 3), (5.2, 1 / 3))
    d.asymptote(g, (0, 2 / 3), (5.2, 2 / 3))
    d.repere(g, y=1, nom='1')
    d.repere(g, y=1 / 3, nom='1/3')
    d.repere(g, y=2 / 3, nom='2/3')
    for x in (1, 3, 5):
        d.repere(g, x=x, nom=str(x))
    sortie(d, 'electromagnetisme/em10', 'EM10_13_cor_gr1')


if __name__ == '__main__':
    for n in sys.argv[1:] or LOTS:
        LOTS[n]()
        print('lot', n, 'fait')
