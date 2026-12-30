"""Figures du lot 40-2 (30 décembre 2026) : électrocinétique, E3.18, E5.15 à E5.17.

    py -X utf8 contenu/figures_24.py [lot ...]
"""
import io, math, os, sys

RACINE = os.path.dirname(os.path.abspath(__file__))
_src = io.open(os.path.join(RACINE, 'figures_19.py'), encoding='utf-8').read()
exec(_src[:_src.index('# =============================================================== EM7.6')])
import schemas
Circuit = schemas.Dessin

LOTS = {}


def fr(v):
    return ('%g' % v).replace('.', ',').replace('-', '−')


@lot
def e3_18():
    d = Circuit()
    for x0, lettre, bobine in ((0, '`Circuit (a)`', False), (76, '`Circuit (b)`', True)):
        d.tension((x0, 30), (x0, 0), 'E', 'g')
        d.courant((x0, 9), (x0, 3), 'i', 'd')
        d.res((x0, 0), (x0 + 20, 0), 'R_0', 'h')
        d.interrupteur((x0 + 22, 0), (x0 + 30, 0), True, 'K', 'h')
        d.fil((x0 + 20, 0), (x0 + 22, 0))
        d.fil((x0 + 30, 0), (x0 + 52, 0), (x0 + 52, 0))
        if bobine:
            d.bob((x0 + 36, 0), (x0 + 36, 30), 'L', 'g')
        else:
            d.res((x0 + 36, 0), (x0 + 36, 30), 'R', 'g')
        d.cond((x0 + 52, 0), (x0 + 52, 30), 'C', 'd')
        d.fil((x0, 30), (x0 + 52, 30))
        d.noeud((x0 + 36, 0))
        d.noeud((x0 + 36, 30))
        d.courant((x0 + 36, 23), (x0 + 36, 29), "i''", 'd')
        d.courant((x0 + 52, 21), (x0 + 52, 28), "i'", 'd')
        d.fleche((x0 + 44.5, 22), (x0 + 44.5, 8), 'u', 'g')
        d.texte(x0 + 26, 39, lettre)
    sortie(d, 'electricite/e3', 'E3_18_enon_img1')

    d = Circuit()
    for x0, lettre, bobine in ((0, '`Circuit (a)`', False), (76, '`Circuit (b)`', True)):
        d.tension((x0, 30), (x0, 0), 'E', 'g')
        d.res((x0, 0), (x0 + 24, 0), 'R_0', 'h')
        d.fil((x0 + 24, 0), (x0 + 52, 0))
        if bobine:
            d.fil((x0 + 36, 0), (x0 + 36, 30))
        else:
            d.res((x0 + 36, 0), (x0 + 36, 30), 'R', 'g')
        d.fil((x0 + 52, 0), (x0 + 52, 10))
        d.fil((x0 + 52, 20), (x0 + 52, 30))
        d.borne((x0 + 52, 10))
        d.borne((x0 + 52, 20))
        d.fil((x0, 30), (x0 + 52, 30))
        d.noeud((x0 + 36, 0))
        d.noeud((x0 + 36, 30))
        d.courant((x0 + 36, 23), (x0 + 36, 29), "i''", 'd')
        d.courant((x0 + 14, 30), (x0 + 8, 30), 'i', 'b')
        d.fleche((x0 + 57, 22), (x0 + 57, 8), 'u', 'd')
        d.texte(x0 + 26, 41, lettre)
    sortie(d, 'electricite/e3', 'E3_18_cor_fig1')

    w = 1e4
    d, g = graphe(1.45, 75.0, 't − t_1 (`ms`)', 'u (`V`)', y0=-75.0, larg=90.0, haut=56.0)
    d.courbe(g, lambda t: -60 * math.sin(w * t * 1e-3), 0, 1.35, 0, 500)
    for y, n in ((60, '60'), (-60, '−60'), (6, 'E')):
        d.rappel(g, (0, y), (1.35, y))
        d.repere(g, y=y, nom=n)
    for t in (0.63, 1.26):
        d.repere(g, x=t, nom=fr(t), cote='bg')
    sortie(d, 'electricite/e3', 'E3_18_cor_gr1')


@lot
def e5_15():
    d = Circuit()
    d.borne((0, 0))
    d.borne((0, 34))
    d.res((0, 0), (26, 0), 'R', 'h')
    d.bob((26, 0), (26, 34), 'L', 'g')
    d.cond((26, 0), (52, 0), 'C', 'h')
    d.cond((52, 0), (52, 34), '3C', 'g')
    d.fil((0, 34), (52, 34))
    d.fil((52, 0), (66, 0))
    d.fil((52, 34), (66, 34))
    d.borne((66, 0))
    d.borne((66, 34))
    d.noeud((26, 0))
    d.noeud((26, 34))
    d.noeud((52, 0))
    d.noeud((52, 34))
    d.masse((26, 34))
    d.fleche((2, 30), (2, 4), 'u_e', 'd')
    d.fleche((63, 30), (63, 4), 'u_s', 'd')
    sortie(d, 'electricite/e5', 'E5_15_enon_img1')

    d = Circuit()
    for x0, haute, lettre in ((0, False, '`basse fréquence`'), (78, True, '`haute fréquence`')):
        d.borne((x0, 0))
        d.borne((x0, 30))
        d.res((x0, 0), (x0 + 22, 0), 'R', 'h')
        if haute:
            d.borne((x0 + 22, 10))
            d.borne((x0 + 22, 20))
            d.fil((x0 + 22, 0), (x0 + 22, 10))
            d.fil((x0 + 22, 20), (x0 + 22, 30))
            d.fil((x0 + 22, 0), (x0 + 42, 0))
            d.fil((x0 + 42, 0), (x0 + 42, 30))
        else:
            d.fil((x0 + 22, 0), (x0 + 22, 30))
            d.borne((x0 + 30, 0))
            d.fil((x0 + 22, 0), (x0 + 30, 0))
            d.borne((x0 + 42, 0))
            d.borne((x0 + 42, 10))
            d.borne((x0 + 42, 20))
            d.fil((x0 + 42, 0), (x0 + 42, 10))
            d.fil((x0 + 42, 20), (x0 + 42, 30))
        d.fil((x0, 30), (x0 + 54, 30))
        d.fil((x0 + 42, 0), (x0 + 54, 0))
        d.borne((x0 + 54, 0))
        d.borne((x0 + 54, 30))
        d.noeud((x0 + 22, 0))
        d.noeud((x0 + 22, 30))
        if haute:
            d.noeud((x0 + 42, 0))
        d.noeud((x0 + 42, 30))
        d.fleche((x0 + 2, 26), (x0 + 2, 4), 'u_e', 'd')
        d.fleche((x0 + 51, 26), (x0 + 51, 4), 'u_s', 'd')
        d.texte(x0 + 27, 39, lettre)
    sortie(d, 'electricite/e5', 'E5_15_cor_fig1')

    def G(X):
        x = 10 ** X
        return 20 * math.log10(.25) - 10 * math.log10(1 + 100 * (x - 1 / x) ** 2)

    d, g = graphe(1.15, 4.0, 'X', 'G_{.dB}', y0=-58.0, x0=-1.1, larg=100.0, haut=62.0)
    d.courbe(g, G, -1.05, 1.05, 0, 900)
    d.asymptote(g, (-1.0, -52), (0, -32), (1.0, -52))
    d.repere(g, y=-52, nom='−52', cote='g')
    for y in (-12, -32):
        d.rappel(g, (0, y), (.45, y))
    for X in (-1, 1):
        d.repere(g, x=X, nom=str(X).replace('-', '−'), cote='h')
    d.nommer(g, -.07, -48, '+20 `dB/décade`', anchor='end')
    d.nommer(g, .07, -48, '−20 `dB/décade`')
    d.nommer(g, .45, -12, '20`log` A = −12 `dB`', dx=1.0, dy=1.0)
    d.nommer(g, .45, -32, '20`log`(A/Q) = −32 `dB`', dx=1.0, dy=1.0)
    sortie(d, 'electricite/e5', 'E5_15_cor_gr1')


@lot
def e5_16():
    d = Circuit()
    for x0, charge, nom in ((0, False, '`(a)`'), (62, True, '`(b)`')):
        d.tension((x0, 26), (x0, 0), 'e', 'g')
        d.cond((x0, 0), (x0 + 20, 0), 'C', 'h')
        d.res((x0 + 20, 0), (x0 + 20, 26), 'R', 'g')
        droite = x0 + (34 if charge else 20)
        d.fil((x0, 26), (droite, 26))
        if charge:
            d.fil((x0 + 20, 0), (droite, 0))
            d.res((droite, 0), (droite, 26), 'R_c', 'g')
            d.noeud((x0 + 20, 0))
            d.noeud((x0 + 20, 26))
        d.noeud((droite, 0))
        d.noeud((droite, 26))
        d.fil((droite, 0), (droite + 5, 0))
        d.fil((droite, 26), (droite + 5, 26))
        d.borne((droite + 5, 0))
        d.borne((droite + 5, 26))
        d.fleche((droite + 6.5, 23), (droite + 6.5, 3), 'u', 'd')
        d.texte(x0 + 14, 34, nom)
    sortie(d, 'electricite/e5', 'E5_16_enon_img1')

    fc = 865.0

    def gain(u):
        x = 10 ** (u + 1) / fc
        return 20 * math.log10(x / math.sqrt(1 + x * x))

    def phase(u):
        return 90 - math.degrees(math.atan(10 ** (u + 1) / fc))

    uc = math.log10(fc) - 1
    d = Circuit()
    g = d.graphe(0, 0, 30.0, 1.1)
    d.axes(g, 3.2, -38.0, 6.0, 'f (`Hz`)', 'G_{.dB}', 0)
    h = d.graphe(0, 92.0, 30.0, .38)
    d.axes(h, 3.2, 0.0, 105.0, 'f (`Hz`)', 'φ (°)', 0)
    d.courbe(g, gain, uc - 1.6, 3.0, 0, 600)
    d.asymptote(g, (uc - 1.75, -35), (uc, 0), (3.0, 0))
    d.courbe(h, phase, 0.0, 3.0, 0, 600)
    for u, n in ((1, '10^2'), (2, '10^3'), (3, '10^4')):
        d.repere(g, x=u, nom=n, cote='h')
        d.repere(h, x=u, nom=n)
    for y in (-10, -20, -30):
        d.repere(g, y=y, nom=str(y).replace('-', '−'))
    for y in (45, 90):
        d.repere(h, y=y, nom=str(y))
    d.rappel(g, (uc, 0), (uc, -26))
    d.nommer(g, uc, -30, '865 `Hz`', anchor='middle')
    d.rappel(h, (uc, 0), (uc, 45))
    d.rappel(h, (0, 45), (uc, 45))
    sortie(d, 'electricite/e5', 'E5_16_enon_img2')

    fa = 723.0

    def gain_de(f0):
        def f(u):
            x = 10 ** (u + 1) / f0
            return 20 * math.log10(x / math.sqrt(1 + x * x))
        return f

    def phase_de(f0):
        return lambda u: 90 - math.degrees(math.atan(10 ** (u + 1) / f0))

    d = Circuit()
    g = d.graphe(0, 0, 30.0, 1.1)
    d.axes(g, 3.2, -38.0, 6.0, 'f (`Hz`)', 'G_{.dB}', 0)
    h = d.graphe(0, 92.0, 30.0, .38)
    d.axes(h, 3.2, 0.0, 105.0, 'f (`Hz`)', 'φ (°)', 0)
    for f0, c in ((fa, 1), (fc, 0)):
        d.courbe(g, gain_de(f0), math.log10(f0) - 2.6, 3.0, c, 600)
        d.courbe(h, phase_de(f0), 0.0, 3.0, c, 600)
    for u, n in ((1, '10^2'), (2, '10^3'), (3, '10^4')):
        d.repere(g, x=u, nom=n, cote='h')
        d.repere(h, x=u, nom=n)
    for y in (-10, -20, -30):
        d.repere(g, y=y, nom=str(y).replace('-', '−'))
    for y in (45, 90):
        d.repere(h, y=y, nom=str(y))
    d.nommer(g, .7, -6, '`à vide (courbe orangée)`', anchor='middle')
    d.nommer(g, 1.75, -17, '`chargé (courbe rouge)`')
    d.nommer(h, 1.7, 40, '`à vide`', anchor='end')
    d.nommer(h, 2.2, 56, '`chargé`')
    sortie(d, 'electricite/e5', 'E5_16_cor_gr1')


@lot
def e5_17():
    d, g = graphe(13.5, 0.86, 'n', '|φ| (`rad`)', larg=88.0, haut=50.0)
    d.courbe(g, lambda n: math.atan(.0628 * n), 0, 12, 0, 300)
    d.courbe(g, lambda n: .0628 * n, 0, 12, 1, 100)
    for n in (5, 10):
        d.repere(g, x=n, nom=str(n))
        d.rappel(g, (n, 0), (n, .0628 * n))
    for y in (0.3, 0.6):
        d.repere(g, y=y, nom=fr(y))
    nommer(d, g, 8.2, .66, '`linéaire`', schemas.COURBES[1], ancre='end')
    nommer(d, g, 9.0, .42, '`exacte`', schemas.COURBES[0])
    sortie(d, 'electricite/e5', 'E5_17_cor_gr1')


for nom_lot in (sys.argv[1:] or LOTS):
    LOTS[nom_lot]()
    print('lot', nom_lot, 'fait')
