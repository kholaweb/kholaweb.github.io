"""Figures du lot 30-5 (30 décembre 2026) : MF7.8, MF7.9.

    py -X utf8 contenu/figures_21.py [lot ...]
"""
import io, os, sys

RACINE = os.path.dirname(os.path.abspath(__file__))
_src = io.open(os.path.join(RACINE, 'figures_19.py'), encoding='utf-8').read()
exec(_src[:_src.index('# =============================================================== EM7.6')])

EAU = '#DCE8F2'


def colebrook(re, kd):
    x = 6.0
    for _ in range(60):
        x = -2 * math.log10(kd / 3.7 + 2.51 * x / re)
    return 1 / x ** 2


@lot
def mf7_8():
    d = Dessin()
    plein(d, [(-2, -8), (20, -8), (20, 0), (-2, 0)], EAU)
    for a, b in (((-2, 5), (-2, -8)), ((-2, -8), (20, -8)), ((20, -8), (20, 5))):
        segment(d, a, b, couleur='#000', largeur=.4)
    segment(d, (-2, 0), (20, 0), couleur=kc.ACIER, largeur=.3)
    plein(d, [(70, 36), (92, 36), (92, 48), (70, 48)], EAU)
    for a, b in (((70, 52), (70, 36)), ((70, 36), (92, 36)), ((92, 36), (92, 52))):
        segment(d, a, b, couleur='#000', largeur=.4)
    segment(d, (70, 48), (92, 48), couleur=kc.ACIER, largeur=.3)
    for a, b in (((10, -5), (10, 9)), ((10, 9), (31.5, 9)), ((38.5, 9), (56, 9)), ((56, 9), (56, 40)), ((56, 40), (76, 40))):
        segment(d, a, b, couleur=kc.PRUNE, largeur=1.0)
    cercle(d, (35, 9), 3.5, largeur=.5)
    nom(d, (35, 9), '`pompe`', dy=6.0)
    pointe_sur(d, (22, 9), (1, 0))
    pointe_sur(d, (56, 26), (0, 1))
    fleche_noire(d, (-12, -10), (-12, 58))
    nom(d, (-12, 58), 'z', dy=2.6)
    for y, n_, x1 in ((0, '0', -2), (9, 'z_{.p}', 10), (40, 'z_{.r}', 56), (48, 'z_{.c}', 70)):
        segment(d, (-12, y), (x1, y), tirets=True)
        nom(d, (-12, y), n_, dx=-3.6)
    sortie(d, 'mecanique/mf7', 'MF7_8_enon_img1')

    X0 = 3.4                                    # origine de l'axe : log Re = 3,4
    d, g = graphe(3.7, .064, '`log` Re', 'λ', y0=0.0, x0=0.0, larg=82.0, haut=60.0)
    for y in (.01, .02, .03, .04, .05, .06):
        d.rappel(g, (0, y), (3.2, y))
    teintes = (ROUGE, VIOLET, ROUGE, VIOLET, ROUGE)
    for kd, n_, teinte in zip((0.02, 0.01, 0.005, 0.001, 0.0001), ('0,02', '0,01', '0,005', '0,001', '0,0001'), teintes):
        d.courbe(g, lambda x, kd=kd: colebrook(10 ** (x + X0), kd), 3.7 - X0, 6.6 - X0, teinte, 200)
        nommer(d, g, 6.62 - X0, colebrook(10 ** 6.6, kd), n_, COURBES[teinte], dx=1.0)
    for x in (4, 5, 6):
        d.repere(g, x=x - X0, nom=str(x))
    for y, n_ in ((.01, '0,01'), (.02, '0,02'), (.03, '0,03'), (.04, '0,04'), (.05, '0,05'), (.06, '0,06')):
        d.repere(g, y=y, nom=n_)
    sortie(d, 'mecanique/mf7', 'MF7_8_enon_img2')


def pompe(d, x0=0.0):
    c = [pt(x0 + 9 * math.cos(math.radians(a)), 9 * math.sin(math.radians(a))) for a in range(0, 361, 5)]
    d.brut(kc.poly(c, color=kc.PRUNE, width=.6), *c)


@lot
def mf7_9():
    d = Dessin()
    pompe(d, 0)
    for a, b in (((-30, -4), (-8, -4)), ((-30, -9), (0, -9)), ((0, 9), (30, 9)), ((8, 4), (30, 4))):
        segment(d, a, b, couleur=kc.PRUNE, largeur=.6)
    segment(d, (-22, -4), (-22, -9), tirets=True)
    segment(d, (22, 9), (22, 4), tirets=True)
    nom(d, (-22, -4), 'A', dy=2.8)
    nom(d, (-22, -9), 'B', dy=-3.0)
    nom(d, (22, 9), 'C', dy=2.8)
    nom(d, (22, 4), 'D', dy=-3.0)
    nom(d, (-30, -6.5), 'p_1, v_1', dx=-7.0)
    nom(d, (30, 6.5), 'p_2, v_2', dx=7.0)
    nom(d, (0, 0), '`pompe`')
    sortie(d, 'mecanique/mf7', 'MF7_9_enon_img1')

    d = Dessin()
    for x0, t in ((0.0, 't'), (78.0, 't + `d`t')):
        if x0 == 0.0:
            plein(d, [(-24, -9), (-19, -9), (-19, -4), (-24, -4)], '#C9DBEA')
            nom(d, (-21.5, -9), 'δm_1', dy=-3.6)
        else:
            plein(d, [(x0 + 19, 4), (x0 + 24, 4), (x0 + 24, 9), (x0 + 19, 9)], '#C9DBEA')
            nom(d, (x0 + 21.5, 9), 'δm_2', dy=3.6)
        pompe(d, x0)
        for a, b in (((-28, -4), (-8, -4)), ((-28, -9), (0, -9)), ((0, 9), (28, 9)), ((8, 4), (28, 4))):
            segment(d, (x0 + a[0], a[1]), (x0 + b[0], b[1]), couleur=kc.PRUNE, largeur=.6)
        for xs, y1, y2 in ((-19, -9, -4), (19, 4, 9)):
            segment(d, (x0 + xs, y1), (x0 + xs, y2), tirets=True)
        nom(d, (x0, -15), t)
    sortie(d, 'mecanique/mf7', 'MF7_9_cor_fig1')


for nom_lot in (sys.argv[1:] or LOTS):
    LOTS[nom_lot]()
    print('lot', nom_lot, 'fait')
