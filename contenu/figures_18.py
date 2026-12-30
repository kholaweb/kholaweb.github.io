"""Figures du lot 30-2 (29 décembre 2026) : EM8.5, EM8.6, EM8.7.

    py -X utf8 contenu/figures_18.py [lot ...]
"""
import io, os, sys

RACINE = os.path.dirname(os.path.abspath(__file__))
_src = io.open(os.path.join(RACINE, 'figures_17.py'), encoding='utf-8').read()
exec(_src[:_src.index('# =============================================================== T9.2')])


def secteur(o, r, a0, a1, n=40):
    return [o] + [(o[0] + r * math.cos(math.radians(a0 + (a1 - a0) * i / n)),
                   o[1] + r * math.sin(math.radians(a0 + (a1 - a0) * i / n))) for i in range(n + 1)]


@lot
def em8_5():
    d = Dessin()
    O, R, t = (0.0, 0.0), 22.0, 32.0
    for a0 in (0, 180):                                   # armature fixe : [0 ; 90] et [180 ; 270]
        plein(d, secteur(O, R, a0, a0 + 90), '#D9D9D9')
        c = [pt(*q) for q in secteur(O, R, a0, a0 + 90)]     # contour, qui fixe aussi le cadre
        d.brut(kc.poly(c, color='#9A9A9A', width=.2, closed=True), *c)
    for a0 in (t - 90, t + 90):                           # armature mobile, tournée de t
        c = [pt(*q) for q in secteur(O, R, a0, a0 + 90)]
        d.brut(kc.poly(c, color=kc.PRUNE, width=.45, closed=True), *c)
    fleche_noire(d, O, (R + 12, 0))
    nom(d, (R + 12, 0), 'x', dx=1.8, ancre='start')
    fleche_noire(d, O, (0, R + 10))
    nom(d, (0, R + 10), 'y', dx=-2.4)
    a = math.radians(t)
    segment(d, (R * math.cos(a), R * math.sin(a)), ((R + 7) * math.cos(a), (R + 7) * math.sin(a)), tirets=True)
    arc(d, O, R + 3.5, 0, a, 'θ', ecart=2.4)
    disque(d, O, .5)
    nom(d, O, 'O', dx=-2.4, dy=2.2)
    cercle_noir(d, -30, 22, 2.0)
    disque(d, (-30, 22), .35)
    nom(d, (-30, 22), 'z', dx=3.4)
    sortie(d, 'electromagnetisme/em8', 'EM8_5_enon_img1')

    d, g = graphe(2.45, 0.9, 'θ/θ_{.eq}', 'E_{.p}/kθ_{.eq}²', y0=-0.65, x0=-2.45, larg=80.0, haut=46.0)
    d.courbe(g, lambda x: x * x / 2 - abs(x), -2.4, 2.4, ROUGE, 600)
    d.rappel(g, (1, 0), (1, -.5))
    d.rappel(g, (-1, 0), (-1, -.5))
    d.rappel(g, (-1, -.5), (1, -.5))
    for x, n_ in ((-1, '−1'), (1, '1')):
        d.repere(g, x=x, nom=n_, cote='h')
    d.repere(g, y=-.5, nom='−0,5')
    sortie(d, 'electromagnetisme/em8', 'EM8_5_cor_gr1')


@lot
def em8_6():
    d = Dessin()
    O = (0.0, 0.0)
    for y in (23, -23):
        vect(d, (-30, y), (30, y), kc.ACIER)
    nom_vecteur(d, (30, 23), 'B', dx=3.0, couleur=kc.ACIER)
    segment(d, O, (30, 0), tirets=True)
    a = math.radians(38)
    u, v = (math.cos(a), math.sin(a)), (-math.sin(a), math.cos(a))
    L, w = 17.0, 2.4
    plein(d, [(L * u[0], L * u[1]), (w * v[0], w * v[1]), (-w * v[0], -w * v[1])], '#A10115')
    plein(d, [(-L * u[0], -L * u[1]), (w * v[0], w * v[1]), (-w * v[0], -w * v[1])], '#D9D9D9')
    contour = [pt(*q) for q in [(L * u[0], L * u[1]), (w * v[0], w * v[1]), (-L * u[0], -L * u[1]), (-w * v[0], -w * v[1])]]
    d.brut(kc.poly(contour, color=kc.PRUNE, width=.35, closed=True), *contour)
    vect(d, (19 * u[0], 19 * u[1]), (29 * u[0], 29 * u[1]))
    nom_vecteur(d, (29 * u[0], 29 * u[1]), 'ℳ', dx=3.2, couleur=kc.VIEUX_ROSE)
    segment(d, (L * u[0], L * u[1]), (19 * u[0], 19 * u[1]), tirets=True)
    arc(d, O, 22.0, 0, a, 'θ', ecart=2.6)
    disque(d, O, .5)
    nom(d, O, 'Δ', dx=-1.0, dy=5.0)
    sortie(d, 'electromagnetisme/em8', 'EM8_6_enon_img1')


@lot
def em8_7():
    d = Dessin()
    rx, ry = 6.0, 18.0
    O, M = (0.0, 0.0), (32.0, 0.0)
    ell = [(rx * math.cos(2 * math.pi * i / 90), ry * math.sin(2 * math.pi * i / 90)) for i in range(91)]
    droite = [pt(*q) for q in ell if q[0] >= -1e-9]                 # moitié arrière
    droite = [pt(rx * math.cos(math.pi * (i / 45 - .5)), ry * math.sin(math.pi * (i / 45 - .5))) for i in range(46)]
    gauche = [pt(-rx * math.cos(math.pi * (i / 45 - .5)), ry * math.sin(math.pi * (i / 45 - .5))) for i in range(46)]
    d.brut(kc.poly(droite, color=kc.PRUNE, width=.55), *droite)
    fleche_noire(d, (-16, 0), (48, 0))
    d.brut(kc.poly(gauche, color=kc.PRUNE, width=.55), *gauche)     # moitié avant, devant l'axe
    nom(d, (48, 0), 'z', dx=1.8, ancre='start')
    # sens du courant : direct autour de Oz, donc descendant sur la face avant (côté gauche)
    p1 = (-5.66, 5.0)
    d.brut(kc.head(pt(*p1), (-.1, 1), kc.PRUNE), pt(*p1), pt(*p1))
    nom(d, (-rx, 7.0), 'I', dx=-3.0)
    haut = (0.0, ry)
    segment(d, M, haut, tirets=True)
    a = math.atan2(ry, -32.0)
    arc(d, M, 9.0, math.pi, a, pointe=False)
    nom(d, (M[0] - 12.2, 3.0), 'α', couleur=kc.ORANGE)
    segment(d, O, haut)
    nom(d, (0, ry / 2), 'R', dx=2.4, ancre='start')
    disque(d, O, .5)
    disque(d, M, .5)
    nom(d, O, 'O', dx=2.0, dy=-3.0)
    nom(d, M, 'M', dy=-3.4)
    sortie(d, 'electromagnetisme/em8', 'EM8_7_enon_img1')

    d, g = graphe(6.4, 1.12, 'z/R', 'B/B_0', larg=80.0, haut=46.0)
    d.courbe(g, lambda x: (1 + x * x) ** -1.5, 0.0, 6.0, ROUGE, 600)
    d.courbe(g, lambda x: x ** -3, 1.0, 6.0, VIOLET, 500)
    nommer(d, g, .12, .30, '`exact`', COURBES[ROUGE])
    nommer(d, g, 1.35, .55, '`dipôle`', COURBES[VIOLET], dx=1.0)
    for x in (1, 2, 3, 4, 5, 6):
        d.repere(g, x=x, nom=str(x))
    for y, n_ in ((.5, '0,5'), (1.0, '1')):
        d.repere(g, y=y, nom=n_)
    sortie(d, 'electromagnetisme/em8', 'EM8_7_cor_gr1')


for nom_lot in (sys.argv[1:] or LOTS):
    LOTS[nom_lot]()
    print('lot', nom_lot, 'fait')
