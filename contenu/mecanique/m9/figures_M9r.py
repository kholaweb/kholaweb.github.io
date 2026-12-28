"""Schémas et graphes des exercices M9.23, M9.25, M9.27, M9.28, M9.29 et M9.32."""
import io, os

ICI = os.path.dirname(os.path.abspath(__file__))
# Les outils de tracé sont ceux des schémas du chapitre M9.
_source = io.open(os.path.join(ICI, 'figures_M9.py'), encoding='utf-8').read()
exec(_source.split('# M9.1 : ascenseur')[0])
F = os.path.join(ICI, 'figures')
colorer(globals(), vecteurs=('P', 'N', 'T', 'g', 'F', 'R', 'F_{ie}', 'F_{ic}', 'F_f', 'R_z', 'R_θ', 'R_r',
                             'N_1', 'N_2', 'T_1', 'T_2', 'N_a', 'N_b', 'Γ'),
        vitesses=('v', 'v_o'), materiels=('M',))


def seg(p, q, k):
    return (p[0] + k * (q[0] - p[0]), p[1] + k * (q[1] - p[1]))


def zone(d, coins, couleur='#F0EFEA'):
    """Région grisée, sans contour, sous le dessin (coins en repère SVG)."""
    fond(d, kc.poly(coins, color='none', closed=True, fill=couleur))


def tube(d, th, L, h=2.6):
    """Tube de longueur 2L centré en O, faisant l'angle th avec Ox ; rend (u_r, u_θ)."""
    ur, ut = (cos(th), sin(th)), (-sin(th), cos(th))
    coins = [add(add((0, 0), ur, s * L), ut, t * h) for s, t in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
    solide(d, *coins)
    return ur, ut


def sortant(d, p, r=2.2):
    cercle(d, p, r)
    disque(d, p, .5)


# ---------------------------------------------------------------- M9.23 et M9.29
# M9.23, énoncé : tube en rotation, vu de dessus
d = Dessin()
th, L = .62, 38.0
ur, ut = tube(d, th, L)
ligne(d, (-30, 0), (-2.4, 0)); fx(d, (2.4, 0), (46, 0)); nom(d, (46, 0), 'x', 1.0, -3.4, 'start')
fx(d, (0, 2.4), (0, 34)); nom(d, (0, 34), 'y', -2.0, 0, 'end')
sortant(d, (0, 0)); nom(d, (0, 0), 'O', -2.0, -5.0, 'end'); nom(d, (0, 0), 'z', 4.2, -4.0, 'start')
M = add((0, 0), ur, 24.0)
disque(d, M, 1.7); nom(d, M, 'M', 1.6, -5.6, 'start')
arc(d, (0, 0), 13, 0, th, 'θ', 2.8)
rotation(d, (0, 0), 9.0, 1.8, 2.85); nom(d, (0, 0), 'ω', -9.0, 8.4, 'end', kc.ORIENT)
# cotes r et L
a0, a1 = add((0, 0), ut, 7.0), add(M, ut, 7.0)
ligne(d, add((0, 0), ut, 3.0), add((0, 0), ut, 8.4), True); ligne(d, add(M, ut, 2.8), add(M, ut, 8.4), True)
cote(d, a0, a1, '', 'h'); nom(d, seg(a0, a1, .5), 'r', -1.8, 2.6)
b0, b1 = add((0, 0), ut, -7.0), add(add((0, 0), ur, L), ut, -7.0)
ligne(d, add((0, 0), ut, -3.0), add((0, 0), ut, -8.4), True)
ligne(d, add(add((0, 0), ur, L), ut, -2.8), add(add((0, 0), ur, L), ut, -8.4), True)
cote(d, b0, b1, '', 'h'); nom(d, seg(b0, b1, .62), 'l', 2.2, -3.4)
E = add((0, 0), ur, L + 3)
vect(d, E, add(E, ur, 9), '#000'); nom_vecteur(d, add(E, ur, 9), 'u_r', 1.4, 1.4, 'start', couleur='#000')
vect(d, E, add(E, ut, 9), '#000'); nom_vecteur(d, add(E, ut, 9), 'u_θ', -1.4, 1.6, 'end', couleur='#000')
d.save('M9_23_enon_img1', F)

# M9.23, énoncé : le ressort dans le tube
d = Dessin()
solide(d, (-42, -3), (42, -3), (42, 3), (-42, 3))
ligne(d, (0, -14), (0, 17), True); fx(d, (0, 17), (0, 22)); nom(d, (0, 22), 'z', 2.0, -.6, 'start')
rotation(d, (0, 13), 6.0, -2.4, -.7); nom(d, (0, 13), 'ω', 8.6, -3.4, 'start', kc.ORIENT)
M = (25.0, 0)
ressort(d, (0, 0), (M[0] - 1.3, 0), 10, 2.0)
disque(d, (0, 0), .7); nom(d, (0, 0), 'O', -2.4, -6.4, 'end')
disque(d, M, 1.7); nom(d, M, 'M', 0, 6.2); nom(d, (12, 0), 'k', 0, 6.2)
ligne(d, (25, -3), (25, -12), True); ligne(d, (0, -3), (0, -12), True)
cote(d, (0, -10), (25, -10), 'r', 'b')
d.save('M9_23_enon_img2', F)


# M9.23, corrigé : forces dans le référentiel du tube
def coupe(d, x, forces):
    """Coupe du tube vue depuis son extrémité : u_θ vers la droite, u_z vers le haut."""
    cercle(d, (x, 0), 4.2)
    for vx, vy, s, dx, dy, ancre in forces:
        vect(d, (x, 0), (x + vx, vy)); nom_vecteur(d, (x + vx, vy), s, dx, dy, ancre)
    disque(d, (x, 0), 1.6)


d = Dessin()
solide(d, (-30, -3), (26, -3), (26, 3), (-30, 3))
ligne(d, (-30, -9), (-30, 9), True); nom(d, (-30, -9), 'O', -2.0, -2.0, 'end')
M = (-6.0, 0)
vect(d, M, (13, 0)); nom_vecteur(d, (12, 0), 'F_{ie}', 1.0, 6.2)
vect(d, M, (M[0], -16)); nom_vecteur(d, (M[0], -15), 'F_{ic}', 2.0, -1.0, 'start')
vect(d, M, (M[0], 16)); nom_vecteur(d, (M[0], 15), 'R_θ', 2.0, 1.0, 'start')
disque(d, M, 1.7); nom(d, M, 'M', -3.6, 6.0, 'end')
fx(d, (-23, -19), (-13, -19)); nom_vecteur(d, (-13, -19), 'u_r', 1.4, 0, 'start', couleur='#000')
fx(d, (-23, -19), (-23, -9.6)); nom_vecteur(d, (-23, -10), 'u_θ', -1.8, 0, 'end', couleur='#000')
nom(d, (-2, -25), '`vue de dessus`')
coupe(d, 58, [(0, -16, 'P', 2.0, -1.0, 'start'), (0, 16, 'R_z', 2.0, 1.0, 'start'),
              (15, 0, 'R_θ', 1.4, 2.6, 'start'), (-15, 0, 'F_{ic}', -1.4, 2.6, 'end')])
fx(d, (36, -14), (45, -14)); nom_vecteur(d, (45, -14), 'u_θ', 1.4, 0, 'start', couleur='#000')
fx(d, (36, -14), (36, -5)); nom_vecteur(d, (36, -5), 'u_z', -1.6, 0, 'end', couleur='#000')
nom(d, (58, -25), '`coupe du tube`')
d.save('M9_23_cor_img1', F)

# M9.23, corrigé : r(t) sans ressort
d = Dessin()
g = d.graphe(0, 0, 48.0, 4.6)                 # t en s, r en cm
d.axes(g, 1.75, 0, 12.0, 't `(s)`', 'r `(cm)`')
tau = math.acosh(10) / 2
d.courbe(g, lambda t: math.cosh(2 * t), 0, tau)
d.rappel(g, (0, 10), (tau, 10)); d.rappel(g, (tau, 0), (tau, 10))
d.repere(g, x=.5, nom='0,5'); d.repere(g, x=1.0, nom='1,0'); d.repere(g, x=tau, nom='1,50')
d.repere(g, y=1, nom='1'); d.repere(g, y=5, nom='5'); d.repere(g, y=10, nom='l = 10')
d.brut(kc.point_materiel(g.P(tau, 10), 2.0), g.P(tau - .02, 10.3), g.P(tau + .02, 9.7))
d.nommer(g, tau, 10, '`sortie`', 2.0, -.6)
d.save('M9_23_cor_img2', F)

# M9.23, corrigé : r(t) avec ressort, départ du repos en r_o
d = Dessin()
g = d.graphe(0, 0, 9.0, 4.2)                  # x = ω0 t, y = r / r_o
d.axes(g, 8.6, 0, 13.0, 'ω_o t', 'r / r_o')
Om = math.sqrt(.75)
d.courbe(g, lambda x: 8 / 3 - 5 / 3 * cos(Om * x), 0, 8.0, 0)
d.courbe(g, lambda x: 1 + x * x, 0, math.sqrt(11.6), 3)
Ga, rq = math.sqrt(.44), 2 / .44
d.courbe(g, lambda x: -rq + (1 + rq) * math.cosh(Ga * x), 0, math.acosh((12.6 + rq) / (1 + rq)) / Ga, 1)
d.rappel(g, (0, 8 / 3), (8.0, 8 / 3))
for x_ in (2, 4, 6, 8):
    d.repere(g, x=x_, nom=str(x_))
d.repere(g, y=1, nom='1'); d.repere(g, y=8 / 3, nom='2,7'); d.repere(g, y=10, nom='10')
d.texte(g.X(5.6), g.Y(4.6), 'ω = 0,5 ω_o', 'middle', COURBES[0])
d.texte(g.X(3.55), g.Y(11.4), 'ω = ω_o', 'start', COURBES[3])
d.texte(g.X(2.35), g.Y(11.4), 'ω = 1,2 ω_o', 'end', COURBES[1])
d.save('M9_23_cor_img3', F)

# M9.29, énoncé : bille lancée vers l'axe
d = Dessin()
solide(d, (-42, -3), (42, -3), (42, 3), (-42, 3))
sortant(d, (0, 0)); nom(d, (0, 0), 'z', 3.4, 3.4, 'start'); nom(d, (0, 0), 'O', -2.0, -6.6, 'end')
rotation(d, (0, 0), 10.0, 1.85, 2.6); nom(d, (0, 0), 'ω', -9.6, 7.4, 'end', kc.ORIENT)
M = (40.0, 0)
vect(d, M, (25, 0), kc.PRUNE); nom_vecteur(d, (25, 0), 'v_o', 2.0, 6.2)
disque(d, M, 1.7); nom(d, M, 'M', 0, 6.2)
ligne(d, (42, -3), (42, -12), True); ligne(d, (0, -3), (0, -12), True); ligne(d, (-42, -3), (-42, -12), True)
cote(d, (0, -10), (42, -10), 'l', 'b'); cote(d, (-42, -10), (0, -10), 'l', 'b')
fx(d, (46, 0), (56, 0)); nom(d, (56, 0), 'x', 1.6, 0, 'start')
d.save('M9_29_enon_img1', F)

# M9.29, corrigé : bille au repos dans le tube, puis lancée vers l'axe
for nom_fig, mouvement in (('M9_29_cor_img1', False), ('M9_29_cor_img2', True)):
    d = Dessin()
    solide(d, (-30, -3), (30, -3), (30, 3), (-30, 3))
    ligne(d, (-30, -9), (-30, 9), True); nom(d, (-30, -9), 'O', -2.0, -2.0, 'end')
    M = (-3.0, 0)
    if mouvement:
        vect(d, (M[0], -1.2), (18, -1.2)); nom_vecteur(d, (17, -1.2), 'F_{ie}', 1.0, -5.6)
        vect(d, (M[0], 1.2), (13, 1.2)); nom_vecteur(d, (13, 1.2), 'R_r', 0, 5.0)
        vect(d, M, (M[0], -16)); nom_vecteur(d, (M[0], -15), 'R_θ', 2.0, -1.0, 'start')
        vect(d, M, (M[0], 16)); nom_vecteur(d, (M[0], 15), 'F_{ic}', 2.0, 1.0, 'start')
        vect(d, (M[0], 8.6), (M[0] - 14, 8.6), kc.PRUNE); nom_vecteur(d, (M[0] - 10, 8.6), 'v', 0, 3.6)
    else:
        vect(d, M, (18, 0)); nom_vecteur(d, (17, 0), 'F_{ie}', 1.0, 6.2)
        vect(d, M, (-24, 0)); nom_vecteur(d, (-20, 0), 'R_r', 0, 6.2)
    disque(d, M, 1.7); nom(d, M, 'M', -2.6, -6.6, 'end')
    fx(d, (-23, -20), (-13, -20)); nom_vecteur(d, (-13, -20), 'u_r', 1.4, 0, 'start', couleur='#000')
    fx(d, (-23, -20), (-23, -10.6)); nom_vecteur(d, (-23, -11), 'u_θ', -1.8, 0, 'end', couleur='#000')
    nom(d, (2, -25), '`vue de dessus`')
    if not mouvement:
        coupe(d, 58, [(0, -16, 'P', 2.0, -1.0, 'start'), (0, 16, 'R_z', 2.0, 1.0, 'start')])
        fx(d, (40, -14), (40, -5)); nom_vecteur(d, (40, -5), 'u_z', -1.6, 0, 'end', couleur='#000')
        nom(d, (58, -25), '`coupe du tube`')
    d.save(nom_fig, F)

# M9.29, corrigé : portrait de phase (x en cm, vitesse en m/s)
d = Dessin()
W_, mu, gg, Lm = 2.0, .030, 9.81, .10
ra = mu * gg / W_ ** 2
v1 = math.sqrt(W_ ** 2 * Lm ** 2 + 2 * mu * gg * Lm)
v3 = math.sqrt(v1 ** 2 + W_ ** 2 * ra ** 2)
g = d.graphe(0, 0, 4.6, 110.0)
d.axes(g, 12.4, -.44, .24, 'x `(cm)`', 'v `(m/s)`', x0=-12.4)


def aller(v0):
    return lambda X: -math.sqrt(max(v0 ** 2 - v3 ** 2 + W_ ** 2 * (X / 100 + ra) ** 2, 0.0))


def zero(v0):
    return 100 * (-ra + math.sqrt(v3 ** 2 - v0 ** 2) / W_)


d.courbe(g, aller(.40), -10, 10, 0)
d.courbe(g, aller(v3), -100 * ra, 10, 3)
d.courbe(g, aller(.25), zero(.25), 10, 1)
d.courbe(g, aller(.15), zero(.15), 10, 4)
r1 = zero(.15) / 100
d.courbe(g, lambda X: math.sqrt(max(W_ ** 2 * ((X / 100) ** 2 - r1 ** 2) - 2 * mu * gg * (X / 100 - r1), 0.0)),
         zero(.15), 10, 4)
d.brut(kc.line(g.P(-100 * ra, 0), g.P(100 * ra, 0), color=kc.ORANGE, width=.8), g.P(-100 * ra, 0), g.P(100 * ra, 0))
for X_, s_, c_ in ((-10, '−10', 'b'), (10, '10', 'b'), (-100 * ra, '−r_a', 'h'), (100 * ra, 'r_a', 'h')):
    d.repere(g, x=X_, nom=s_, cote=c_)
for V_, s_ in ((.2, '0,2'), (-.2, '−0,2'), (-.4, '−0,4')):
    d.repere(g, y=V_, nom=s_)
for v0_, coul, s_ in ((.40, 0, '0,40'), (v3, 3, '0,347'), (.25, 1, '0,25'), (.15, 4, '0,15')):
    d.texte(g.X(10) + 1.6, g.Y(aller(v0_)(10)) + 1.0, 'v_o = ' + s_, 'start', COURBES[coul])
d.texte(g.X(-1.4), g.Y(.05), '`zone d’adhérence`', 'end', kc.ORANGE)
d.save('M9_29_cor_img3', F)

# ---------------------------------------------------------------- M9.25
# énoncé : le sismographe
d = Dessin()
solide(d, (0, 0), (34, 0), (34, -3), (0, -3))
solide(d, (-3, -3), (0, -3), (0, 62), (-3, 62))
solide(d, (0, 59), (34, 59), (34, 62), (0, 62))
X = 20.0
ressort(d, (X, 59), (X, 36.8), 9, 2.6)
disque(d, (X, 59), .7); nom(d, (X, 59), 'A', 3.0, -2.8, 'start')
amortisseur(d, X, 0, 34.2)
disque(d, (X, 35.5), 1.9); nom(d, (X, 35.5), 'M', -3.6, 0, 'end')
nom(d, (X, 48), 'k', 5.0, 0, 'start'); nom(d, (X, 16.5), 'λ', 5.6, 0, 'start')
ligne(d, (X + 3, 29), (46, 29), True); ligne(d, (X + 2.4, 35.5), (46, 35.5), True)
vect(d, (42, 29), (42, 35.5), kc.ORANGE); nom(d, (42, 32.2), 'H', 2.6, 0, 'start', kc.ORANGE)
nom(d, (47, 29), '`repos`', 0, -.4, 'start')
ligne(d, (-14, -13), (46, -13), True); disque(d, (-10, -13), .6); nom(d, (-10, -13), 'G', -1.0, -3.6, 'end')
vect(d, (28, -13), (28, -3), kc.ORANGE); nom(d, (28, -8), 'S', 2.4, 0, 'start', kc.ORANGE)
nom(d, (47, -13), '`repère fixe`', 0, -.4, 'start')
fx(d, (-10, -13), (-10, 10)); nom_vecteur(d, (-10, 10), 'u_y', -1.6, 0, 'end', couleur='#000')
pesanteur(d, 62, 58, 12)
d.save('M9_25_enon_img1', F)


def reponse(x_, q):
    return x_ * x_ / math.hypot(1 - x_ * x_, x_ / q)


# énoncé : courbes de réponse pour ω0 = 0,10 rad/s
d = Dessin()
g = d.graphe(0, 0, 70.0, 9.0)
d.axes(g, 1.1, 0, 5.6, 'ω `(rad/s)`', '|H/S|')
for q, coul in ((5, 0), (1 / math.sqrt(2), 3), (.2, 1)):
    d.courbe(g, lambda w_, q=q: reponse(w_ / .10, q), 0, 1.0, coul, n=1200)
for v_ in (.2, .4, .6, .8, 1.0):
    d.repere(g, x=v_, nom=('%.1f' % v_).replace('.', ','))
for v_ in (1, 2, 3, 4, 5):
    d.repere(g, y=v_, nom=str(v_))
d.texte(g.X(.13) + 1.0, g.Y(3.7), 'Q = 5', 'start', COURBES[0])
d.texte(g.X(.24), g.Y(1.55), 'Q = 0,71', 'start', COURBES[3])
d.texte(g.X(.42), g.Y(.34), 'Q = 0,2', 'start', COURBES[1])
d.save('M9_25_enon_img2', F)

# corrigé : forces sur la masse
d = Dessin()
M = (0, 0)
vect(d, M, (0, 20)); nom_vecteur(d, (0, 19), 'T', 2.0, 1.0, 'start')
vect(d, (1.6, 0), (1.6, -13)); nom_vecteur(d, (1.6, -12), 'P', 2.0, 0, 'start')
vect(d, (-1.6, 0), (-1.6, -13)); nom_vecteur(d, (-1.6, -12), 'F_f', -2.0, 0, 'end')
vect(d, (-6, 0), (-6, 12)); nom_vecteur(d, (-6, 11), 'F_{ie}', -1.8, 1.0, 'end')
ligne(d, (-6, 0), (0, 0), True)
disque(d, M, 1.9); nom(d, M, 'M', 4.0, 0, 'start')
fx(d, (16, -8), (16, 4)); nom_vecteur(d, (16, 4), 'u_y', 1.6, 0, 'start', couleur='#000')
d.save('M9_25_cor_img1', F)

# corrigé : la bande sismique sur la courbe de réponse (ω0 = 0,10 rad/s, abscisse logarithmique)
d = Dessin()
g = d.graphe(0, 0, 26.0, 34.0)                     # abscisse : log10(ω / 0,01)


def lw(w_):
    return math.log10(w_ / .01)


bas, haut = lw(2 * math.pi / 10), lw(2 * math.pi)
zone(d, [g.P(bas, 0), g.P(haut, 0), g.P(haut, 1.12), g.P(bas, 1.12)])
d.axes(g, 3.2, 0, 1.3, 'ω `(rad/s)`', '|H/S|')
d.courbe(g, lambda X_: reponse(.01 * 10 ** X_ / .10, 1 / math.sqrt(2)), 0, 3.08, 0, n=800)
d.rappel(g, (0, 1), (3.08, 1))
for v_, s_ in ((0, '0,01'), (1, '0,1'), (bas, '0,63'), (haut, '6,3')):
    d.repere(g, x=v_, nom=s_)
d.repere(g, y=1, nom='1'); d.repere(g, y=.5, nom='0,5')
d.nommer(g, (bas + haut) / 2, .55, '`périodes`', 0, -2.6, 'middle')
d.nommer(g, (bas + haut) / 2, .55, '`de 1 à 10 s`', 0, 1.6, 'middle')
d.save('M9_25_cor_img2', F)

# ---------------------------------------------------------------- M9.27
R_, A_, L_ = 9.0, 16.0, 28.0
G_ = (0.0, R_ + A_)
O1, O2 = (-L_, R_), (L_, R_)
I1, I2 = (-L_, 0.0), (L_, 0.0)


def voiture(d):
    solide(d, (-42, 20), (42, 20), (42, 36), (-42, 36))
    for o in (O1, O2):
        ligne(d, (o[0], 20), o)
        cercle(d, o, R_)
        disque(d, o, .7)
    hachures(d, -56, 58, 0)
    disque(d, G_, .8)


def base(d, x, y):
    fx(d, (x, y), (x + 10, y)); nom(d, (x + 10, y), 'x', 1.6, 0, 'start')
    fx(d, (x, y), (x, y - 10)); nom(d, (x, y - 10), 'y', -2.0, 0, 'end')
    cercle(d, (x - 3.6, y + 3.6), 1.8); ligne(d, (x - 4.9, y + 2.3), (x - 2.3, y + 4.9))
    ligne(d, (x - 4.9, y + 4.9), (x - 2.3, y + 2.3)); nom(d, (x - 3.6, y + 3.6), 'z', -3.2, 1.0, 'end')


d = Dessin()
voiture(d)
nom(d, G_, 'G', 0, 3.6)
nom(d, O1, 'O_1', -2.2, -3.6, 'end'); nom(d, O2, 'O_2', -2.2, -3.6, 'end')
disque(d, I1, .7); disque(d, I2, .7); nom(d, I1, 'I_1', 0, -5.8); nom(d, I2, 'I_2', 0, -5.8)
rotation(d, O2, R_ + 3.0, .92, -.75); nom(d, O2, 'Γ', 14.6, 2.0, 'start', kc.ORIENT)
ligne(d, O1, add(O1, u(-.79), R_)); nom(d, add(O1, u(-.79), R_ * .55), 'r', 1.8, .6, 'start')
vect(d, (42, 29), (56, 29), kc.PRUNE); nom_vecteur(d, (54, 29), 'v', 0, 3.6)
ligne(d, (0, 37), (0, 46), True); ligne(d, (L_, 37), (L_, 46), True); ligne(d, (-L_, 37), (-L_, 46), True)
cote(d, (0, 43), (L_, 43), 'l', 'h'); cote(d, (-L_, 43), (0, 43), 'l', 'h')
ligne(d, (-52, G_[1]), (-1.4, G_[1]), True); ligne(d, (-52, R_), (O1[0] - 1.4, R_), True)
cote(d, (-49, R_), (-49, G_[1]), 'a', 'g')
base(d, -52, 52)
pesanteur(d, 68, 34, 12)
d.save('M9_27_enon_img1', F)

# corrigé : actions extérieures sur la voiture
d = Dessin()
voiture(d)
nom(d, G_, 'G', 3.0, 2.0, 'start')
vect(d, G_, (0, 3)); nom_vecteur(d, (0, 7), 'P', 2.0, 0, 'start')
for I, n_, t_, s in ((I1, 'N_1', 'T_1', -1), (I2, 'N_2', 'T_2', 1)):
    vect(d, I, (I[0], 17) if s < 0 else (I[0], 15))
    nom_vecteur(d, (I[0], 15 if s < 0 else 13), n_, 2.0, 0, 'start')
    vect(d, I, (I[0] + (11 if s > 0 else -9), 0))
    nom_vecteur(d, (I[0] + (11 if s > 0 else -9), 0), t_, 0, -5.4)
    disque(d, I, .8)
base(d, -52, 52)
d.save('M9_27_cor_img1', F)

# corrigé : une roue avant isolée
d = Dessin()
o = (0, 14)
cercle(d, o, 14)
hachures(d, -26, 30, 0)
vect(d, o, (-16, 4)); nom_vecteur(d, (-16, 4), 'R', -1.6, -.6, 'end')
vect(d, o, (-22, 14)); nom_vecteur(d, (-21, 14), 'F_{ie}', 0, 3.6)
vect(d, (-1.4, 14), (-1.4, 3.6)); nom_vecteur(d, (-1.4, 6), 'P', -2.0, 0, 'end')
vect(d, (0, 0), (17, 0)); nom_vecteur(d, (15, 0), 'T_2', 1.0, -5.4)
vect(d, (1.4, 0), (1.4, 10.4)); nom_vecteur(d, (1.4, 6), 'N_2', 2.0, 0, 'start')
disque(d, o, .9); nom(d, o, 'O_2', -2.4, 3.0, 'end'); disque(d, (0, 0), .8); nom(d, (0, 0), 'I_2', -3.6, -4.6, 'end')
rotation(d, o, 17.5, 2.3, .9); nom(d, o, 'Γ', 0, 21.4, 'middle', kc.ORIENT)
d.save('M9_27_cor_img2', F)

# corrigé : adhérence disponible et adhérence nécessaire à l'avant
d = Dessin()
M_, m_, r_, a_, l_, f_ = 1000.0, 15.0, .30, .25, 1.30, .8
g = d.graphe(0, 0, .10, 20.0)                       # Γ en N·m, force en kN
d.axes(g, 850, 0, 3.0, 'Γ `(N·m)`', '`force (kN)`')
T2f = lambda G__: (M_ + 5 * m_) * G__ / (r_ * (M_ + 6 * m_)) / 1000
acc = lambda G__: 2 * G__ / (r_ * (M_ + 6 * m_))
fN2 = lambda G__: f_ * ((M_ + 4 * m_) * 9.81 / 4 - acc(G__) * (2 * m_ * r_ + (M_ + 4 * m_) * (a_ + r_)) / (4 * l_)) / 1000
d.courbe(g, T2f, 0, 800, 0)
d.courbe(g, fN2, 0, 800, 3)
Gm = 541.0
d.rappel(g, (Gm, 0), (Gm, T2f(Gm)))
d.repere(g, x=200, nom='200'); d.repere(g, x=Gm, nom='540'); d.repere(g, x=800, nom='800')
d.repere(g, y=1, nom='1'); d.repere(g, y=2, nom='2')
d.brut(kc.point(g.P(Gm, T2f(Gm)), 1.2), g.P(Gm - 6, T2f(Gm) - .03), g.P(Gm + 6, T2f(Gm) + .03))
d.nommer(g, 800, T2f(800), 'T_2', 1.6, 0)
d.nommer(g, 800, fN2(800), 'f N_2', 1.6, 1.4)
d.save('M9_27_cor_img3', F)

# ---------------------------------------------------------------- M9.28
al = .36
ux, uy = (cos(al), sin(al)), (-sin(al), cos(al))


def P(s, h):
    return (s * ux[0] + h * uy[0], s * ux[1] + h * uy[1])


def wagon(d):
    rw = 7.0
    ligne(d, P(-4, 0), P(92, 0))
    solide(d, P(10, 15), P(70, 15), P(66, 34), P(14, 34))
    for s in (22, 58):
        ligne(d, P(s, 15), P(s, rw))
        cercle(d, P(s, rw), rw)
        disque(d, P(s, rw), .7)
    disque(d, P(40, 27), .8)


d = Dessin()
wagon(d)
G = P(40, 27)
nom(d, G, 'G', -3.0, 1.4, 'end')
vect(d, G, P(66, 27)); nom_vecteur(d, P(63, 27), 'F', -1.6, 3.6)
ligne(d, (0, 0), (56, 0))
arc(d, (0, 0), 13, 0, al, 'α', 3.4)
nom(d, (0, 0), 'O', .5, -4.2)
cote(d, P(40, 0), P(40, 26.2), '', 'h'); nom(d, P(40, 9), 'c', 2.6, -.6)
for s in (22, 58):
    ligne(d, P(s, 34.6), P(s, 43.6), True)
cote(d, P(22, 41), P(58, 41), '', 'h'); nom(d, P(40, 46), '2l')
ligne(d, P(58, 7), add(P(58, 7), u(al + 2.2), 7.0)); nom(d, add(P(58, 7), u(al + 2.2), 4.0), 'r', 1.4, 2.0)
E = P(84, 20)
fx(d, E, add(E, ux, 10)); nom_vecteur(d, add(E, ux, 10), 'u_x', 1.6, 0, 'start', couleur='#000')
fx(d, E, add(E, uy, 10)); nom_vecteur(d, add(E, uy, 10), 'u_y', -1.6, 1.0, 'end', couleur='#000')
pesanteur(d, -8, 44, 13)
d.save('M9_28_enon_img1', F)

d = Dessin()
wagon(d)
G = P(40, 27)
nom(d, G, 'G', -2.0, 2.6, 'end')
vect(d, G, P(66, 27)); nom_vecteur(d, P(63, 27), 'F', -1.6, 3.6)
vect(d, G, (G[0], G[1] - 17)); nom_vecteur(d, (G[0], G[1] - 14), 'P', 2.4, 0, 'start')
for s, n_, t_ in ((22, 'N_b', 'T'), (58, 'N_a', 'T')):
    vect(d, P(s, 0), P(s, 18 if s < 30 else 23)); nom_vecteur(d, P(s, 16 if s < 30 else 21), n_, -2.0, .4, 'end')
    vect(d, P(s, 0), P(s - 13, 0)); nom_vecteur(d, P(s - 12, -5.4), t_, 0, 0)
    disque(d, P(s, 0), .8)
nom(d, (0, 0), 'O', .5, -4.2)
d.save('M9_28_cor_img1', F)

# ---------------------------------------------------------------- M9.32
ALPHA = .66
LL = 30.0
O = (0.0, 0.0)
Pp = (-LL * sin(ALPHA), -LL * cos(ALPHA))
Q = (LL * sin(ALPHA), -LL * cos(ALPHA))
Rp = (0.0, -2 * LL * cos(ALPHA))
B = (0.0, Rp[1] - 22)


def losange(d):
    hachures(d, -9, 9.4, 0, sens=1)
    ligne(d, (0, -1), (0, Rp[1] + 1), True)
    for a, b in ((O, Pp), (O, Q), (Pp, Rp), (Q, Rp)):
        ligne(d, a, b)
    ressort(d, (0, Rp[1] - 1.6), B, 8, 3.4)
    hachures(d, -9, 9.4, B[1])
    disque(d, O, .9); disque(d, B, .9)
    disque(d, Pp, 1.7); disque(d, Q, 1.7); disque(d, Rp, 1.7)


d = Dessin()
losange(d)
fx(d, (0, 2.6), (0, 14)); nom(d, (0, 14), 'z', 2.0, -.6, 'start')
nom(d, O, 'O', -3.0, -1.4, 'end'); nom(d, B, 'B', -3.6, 2.6, 'end')
nom(d, Pp, 'P', -3.6, 0, 'end'); nom(d, Q, 'Q', 3.6, 0, 'start'); nom(d, Rp, 'R', 4.0, -.6, 'start')
nom(d, Pp, 'm', 4.2, 0, 'start'); nom(d, Q, 'm', -4.2, 0, 'end'); nom(d, Rp, 'm_1', -3.6, -.6, 'end')
for p_, s_, dx in ((seg(O, Pp, .5), 'l', -2.6), (seg(O, Q, .5), 'l', 2.6), (seg(Pp, Rp, .5), 'l', -2.6), (seg(Q, Rp, .5), 'l', 2.6)):
    nom(d, p_, s_, dx, 0)
arc(d, O, 11, -PI / 2, -PI / 2 + ALPHA, 'α', 3.0)
nom(d, (0, B[1] + 11), 'k', 6.4, 0, 'start')
tour = [(6.0 * cos(a), 8.0 + 2.2 * sin(a)) for a in (math.radians(195 + 150 * k / 40) for k in range(41))]
coins_t = [(x, -y) for x, y in tour]
d.brut(kc.poly(coins_t, color=kc.ORIENT, width=.3), *coins_t)
d.brut(kc.arrow(coins_t[-3], coins_t[-1], color=kc.ORIENT, width=.3, L=1.6, W=1.3), *coins_t[-3:])
nom(d, (0, 8), 'ω', -8.4, -1.6, 'end', kc.ORIENT)
pesanteur(d, Q[0] + 16, -2, 12)
d.save('M9_32_enon_img1', F)

d = Dessin()
losange(d)
nom(d, O, 'O', -3.0, -1.4, 'end')
for p_, s, noms in ((Pp, -1, ('P', 'm')), (Q, 1, ('Q', 'm'))):
    vect(d, p_, (p_[0] + s * 15, p_[1])); nom_vecteur(d, (p_[0] + s * 13, p_[1]), 'F_{ie}', 0, 3.4)
    vect(d, p_, (p_[0], p_[1] - 12)); nom_vecteur(d, (p_[0], p_[1] - 10), 'P', s * 2.4, 0, 'start' if s > 0 else 'end')
    disque(d, p_, 1.7)
nom(d, Pp, 'P', -1.0, 3.8, 'end'); nom(d, Q, 'Q', 1.0, 3.8, 'start')
vect(d, (-6.4, Rp[1]), (-6.4, Rp[1] - 13)); nom_vecteur(d, (-6.4, Rp[1] - 11), 'P_1', -2.0, 0, 'end', couleur=kc.VIEUX_ROSE)
vect(d, (6.4, Rp[1]), (6.4, Rp[1] - 17)); nom_vecteur(d, (6.4, Rp[1] - 15), 'T', 2.4, 0, 'start')
ligne(d, (-6.4, Rp[1]), (-2.0, Rp[1]), True); ligne(d, (2.0, Rp[1]), (6.4, Rp[1]), True)
nom(d, Rp, 'R', 4.0, 1.4, 'start')
arc(d, O, 11, -PI / 2, -PI / 2 + ALPHA, 'α', 3.0)
d.save('M9_32_cor_img1', F)


def ep(a, s):
    return 4 * (1 - math.cos(a)) - 2 * s * s * math.sin(a) ** 2 + 2 * (1 - math.cos(a)) ** 2


# énergie potentielle (m1 = m, kl = mg), comptée depuis α = 0, en unités mgl
d = Dessin()
g = d.graphe(0, 0, .62, 11.0)                       # α en degrés
d.axes(g, 100, -1.6, 4.0, 'α', '(E_p − E_p(0)) / mgl')
for s, coul in ((.7, 1), (1.0, 3), (1.5, 0)):
    d.courbe(g, lambda a, s=s: ep(math.radians(a), s), 0, 75 if s < 1.2 else 90, coul)
ae = math.degrees(math.acos(4 / 6.5))
d.rappel(g, (ae, 0), (ae, ep(math.radians(ae), 1.5)))
d.repere(g, x=30, nom='30°', cote='b'); d.repere(g, x=ae, nom='52°', cote='h'); d.repere(g, x=90, nom='90°', cote='b')
d.repere(g, y=-1, nom='−1'); d.repere(g, y=2, nom='2')
for a_, s_, coul, nom_ in ((75, .7, 1, 'ω = 0,7 ω_c'), (75, 1.0, 3, 'ω = ω_c'), (90, 1.5, 0, 'ω = 1,5 ω_c')):
    d.texte(g.X(a_) + 1.4, g.Y(ep(math.radians(a_), s_)), nom_, 'start', COURBES[coul])
d.save('M9_32_cor_img2', F)

# positions d'équilibre en fonction de la vitesse angulaire
d = Dessin()
g = d.graphe(0, 0, 18.0, .48)
d.axes(g, 4.3, 0, 104, 'ω / ω_c', 'α_e')
d.courbe(g, lambda s: math.degrees(math.acos(min(1.0, 2 / (s * s + 1)))), 1.0, 4.0, 0)
d.brut(kc.line(g.P(0, 0), g.P(1, 0), color=kc.COURBES[0], width=.4), g.P(0, 0), g.P(1, 0))
d.brut(kc.line(g.P(1, 0), g.P(4.0, 0), color=kc.COURBES[3], width=.4, dashed=True), g.P(1, 0), g.P(4.0, 0))
d.rappel(g, (0, 90), (4.0, 90))
for x_ in (1, 2, 3, 4):
    d.repere(g, x=x_, nom=str(x_))
d.repere(g, y=30, nom='30°'); d.repere(g, y=60, nom='60°'); d.repere(g, y=90, nom='90°')
d.nommer(g, 2.3, 72, '`stable`', 1.0, 4.0)
d.nommer(g, 2.5, 0, '`instable`', 0, -2.4, 'middle')
d.nommer(g, .5, 0, '`stable`', 0, -2.4, 'middle')
d.save('M9_32_cor_img3', F)
print('figures écrites')
