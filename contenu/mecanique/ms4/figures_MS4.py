"""Schémas des exercices MS4.1 à MS4.4 (mécanique du solide avec frottement)."""
import math, os, sys
ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(ICI, '..', '..', '..', 'scripts'))
import schemas             # noqa: E402,F401  (chemin de kholor_svg)
from couleurs import colorer  # noqa: E402
from kholor_svg import Graphe, R  # noqa: E402

F = os.path.join(ICI, 'figures')
os.makedirs(F, exist_ok=True)
colorer(globals())
NOIR = '#000'


def pt(x, y):
    return (x, -y)


def sol(d, x0, x1, y):
    guide(d, (x0, y), (x1, y))
    x = x0 + 1.5
    while x <= x1:
        d.fil(pt(x, y), pt(x - 1.5, y - 1.8))
        x += 3.2


def rappel(d, a, b):
    d.fil(pt(*a), pt(*b), pointille=True)


def cote(d, a, b, nom_, dx=0.0, dy=0.0, ancre='middle'):
    """Cote à double pointe, en noir."""
    m = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
    d.fleche(pt(*m), pt(*a))
    d.fleche(pt(*m), pt(*b))
    nom(d, m, nom_, dx, dy, ancre)


def axe(d, a, b, nom_, dx=0.0, dy=0.0):
    d.fleche(pt(*a), pt(*b))
    nom(d, b, nom_, dx, dy)


def vitesse(d, a, b, nom_, dx=0.0, dy=0.0, ancre='middle'):
    vect(d, a, b, kc.PRUNE)
    nom_vecteur(d, b, nom_, dx=dx, dy=dy, ancre=ancre, couleur=kc.PRUNE)


def repere(d, x, y):
    """Lettre de sous-figure."""
    nom(d, (x, y), '`(a)`' if x is None else x)


# ══ MS4.1 : règle sur deux doigts ═══════════════════════════════════════
L_, E_ = 44, 3.0          # demi-longueur et épaisseur de la règle
I1, I2 = -22, 32
RD = 3.4


def regle(d):
    rect(d, -L_, 0, L_, E_)
    for x in (I1, I2):
        cercle(d, (x, -RD), RD, plein=True)
        disque(d, (x, 0), .5)
    g = (0, E_ / 2)
    disque(d, g, .6)


d = Dessin()
regle(d)
nom(d, (0, E_ / 2), 'G', -2.4, 3.6)
nom(d, (I1, 0), 'I_1', -3.6, -8.6); nom(d, (I2, 0), 'I_2', 3.8, -8.6)
nom(d, (I1, 0), '`(1)`', 0, -13.0); nom(d, (I2, 0), '`(2)`', 0, -13.0)
rappel(d, (0, E_ / 2), (0, 13))
rappel(d, (I1, 0), (I1, 13)); rappel(d, (I2, 0), (I2, 13))
cote(d, (I1, 11), (0, 11), 'x_1', dy=2.8)
cote(d, (0, 11), (I2, 11), 'x_2', dy=2.8)
vitesse(d, (I2 - RD, -RD), (I2 - 14, -RD), 'v', dy=-3.2)
axe(d, (L_ + 3, E_ / 2), (L_ + 14, E_ / 2), 'x', 0, -3.2)
d.save('MS4_1_enon_img1', F)

d = Dessin()
regle(d)
nom(d, (0, E_ / 2), 'G', -2.6, 3.6)
nom(d, (I1, 0), 'I_1', -4.4, -5.4); nom(d, (I2, 0), 'I_2', 4.6, -5.4)
g = (0, E_ / 2)
vect(d, g, (0, g[1] - 22)); nom_vecteur(d, (0, g[1] - 19), 'P', dx=2.0, ancre='start')
n1, n2, t = 13.0, 9.0, 8.0
vect(d, (I1, 0), (I1, n1)); nom_vecteur(d, (I1, n1 - 2), 'N_1', dx=-1.8, ancre='end')
vect(d, (I2, 0), (I2, n2)); nom_vecteur(d, (I2, n2 - 1), 'N_2', dx=1.8, ancre='start')
vect(d, (I1, 0), (I1 + t, 0)); nom_vecteur(d, (I1 + t, 0), 'T_1', dx=1.0, dy=6.4)
vect(d, (I2, 0), (I2 - t, 0)); nom_vecteur(d, (I2 - t, 0), 'T_2', dx=-1.0, dy=6.4)
axe(d, (L_ + 3, E_ / 2), (L_ + 14, E_ / 2), 'x', 0, -3.2)
axe(d, (L_ + 3, E_ / 2), (L_ + 3, E_ / 2 + 11), 'z', 2.6, -.6)
d.save('MS4_1_cor_img1', F)

# ══ MS4.2 : assiette et nappe ═══════════════════════════════════════════
R_, r_ = 25, 5              # rayons du guéridon et de l'assiette


def assiette(d, x, y):
    solide(d, (x - r_, y), (x + r_, y), (x + r_ + 3.5, y + 4.5), (x - r_ - 3.5, y + 4.5))


d = Dessin()
# (a) de profil
solide(d, (-R_, -3), (R_, -3), (R_, 0), (-R_, 0))
solide(d, (-3, -18), (3, -18), (3, -3), (-3, -3))
solide(d, (-9, -21), (9, -21), (9, -18), (-9, -18))
d.brut(kc.line(pt(-R_, .6), pt(R_, .6), color=kc.ACIER, width=1.1), pt(-R_, .6), pt(R_, .6))
assiette(d, 0, 1.2)
disque(d, (0, 1.2), .5); nom(d, (0, 1.2), 'O', -2.4, -2.6)
vect(d, (R_, .6), (R_ + 14, .6)); nom_vecteur(d, (R_ + 11, .6), 'F', dy=3.0)
axe(d, (-9, 11), (9, 11), 'x', 2.6, -.4)
nom(d, (-R_ - 6, -12), '`(a)`')
# (b) vue de dessus
cy = -52
cercle(d, (0, cy), R_, plein=True)
d.brut(kc.ellipse(pt(0, cy), r_, r_, color=kc.PRUNE, width=kc.TS, fill='#fff'),
       pt(-r_, cy - r_), pt(r_, cy + r_))
disque(d, (0, cy), .5); nom(d, (0, cy), 'O', -2.3, 1.0)
d.fleche(pt(0, cy), pt(r_ * .5, cy - r_ * .866))
nom(d, (r_ * .5, cy - r_ * .866), 'r', 2.6, -1.2)
d.fleche(pt(0, cy), pt(-R_ * .707, cy - R_ * .707))
nom(d, (-R_ * .45, cy - R_ * .45), 'R', -1.0, 2.2)
vect(d, (R_, cy), (R_ + 14, cy)); nom_vecteur(d, (R_ + 11, cy), 'F', dy=3.0)
nom(d, (-R_ - 6, cy - 20), '`(b)`')
d.save('MS4_2_enon_img1', F)

d = Dessin()
# (a) l'assiette seule
assiette(d, 0, 0)
g = (0, 2.2)
disque(d, g, .5)
vect(d, g, (0, -12)); nom_vecteur(d, (0, -10), 'P', dx=1.8, ancre='start')
vect(d, (3, 0), (3, 14)); nom_vecteur(d, (3, 12), 'N', dx=1.8, ancre='start')
vect(d, (3, 0), (14, 0)); nom_vecteur(d, (14, 0), 'T', dx=1.0, dy=-3.6)
nom(d, (-R_ - 6, 2), '`(a)`')
# (b) la nappe seule
y = -34
rect(d, -R_, y - 1.6, R_, y)
disque(d, (-8, y - .8), .5)
vect(d, (-8, y - .8), (-8, y - 6)); nom_vecteur(d, (-8, y - 5), "P'", dx=-1.8, ancre='end')
vect(d, (-16, y - .8), (-16, y + 18.4)); nom_vecteur(d, (-16, y + 17), 'N_{.g}', dx=-1.8, ancre='end')
vect(d, (3, y), (3, y - 14)); nom_vecteur(d, (3, y - 12), "N'", dx=1.8, ancre='start')
vect(d, (3, y), (-8, y)); nom_vecteur(d, (-5, y), "T'", dy=3.8)
vect(d, (R_, y - .8), (R_ + 15, y - .8)); nom_vecteur(d, (R_ + 12, y - .8), 'F', dy=3.4)
nom(d, (-R_ - 6, y), '`(b)`')
axe(d, (20, -15), (31, -15), 'x', 1.6, -3.2)
axe(d, (20, -15), (20, -5), 'z', 2.4, -.6)
d.save('MS4_2_cor_img1', F)


# ══ MS4.3 : fixe-glisse ═════════════════════════════════════════════════
def ressort(d, a, b, n=5, h=2.6):
    (x0, y), (x1, _) = a, b
    pas = (x1 - x0 - 6) / (2 * n)
    pts = [(x0, y), (x0 + 3, y)]
    pts += [(x0 + 3 + pas * (2 * i + 1) / 2 + pas * i * 0, y) for i in range(0)]
    for i in range(2 * n):
        pts.append((x0 + 3 + pas * (i + .5), y + (h if i % 2 == 0 else -h)))
    pts += [(x1 - 3, y), (x1, y)]
    d.fil(*[pt(*q) for q in pts])


d = Dessin()
sol(d, 0, 74, 0)
rect(d, 12, 0, 34, 18)
B, A = (34, 9), (60, 9)
ressort(d, B, A)
disque(d, B, .5); nom(d, B, 'B', -2.6, 0)
disque(d, A, .5); nom(d, A, 'A', 0, 3.6)
vitesse(d, A, (A[0] + 12, A[1]), 'u', dy=3.2)
axe(d, (0, 0), (84, 0), 'x', 1.4, 2.6)
axe(d, (0, 0), (0, 27), 'z', 2.6, -.6)
nom(d, (0, 0), 'O', -2.2, -2.6)
pesanteur(d, 68, 28)
d.save('MS4_3_enon_img1', F)

d = Dessin()
sol(d, 0, 74, 0)
rect(d, 22, 0, 46, 18)
c = (34, 9)
disque(d, c, .6)
vect(d, c, (34, -10)); nom_vecteur(d, (34, -8), 'P', dx=1.8, ancre='start')
vect(d, (38, 0), (38, 19)); nom_vecteur(d, (38, 18), 'N', dx=1.8, ancre='start')
vect(d, (38, 0), (17, 0)); nom_vecteur(d, (17, 0), 'T', dx=1.0, dy=3.4)
vect(d, (46, 9), (62, 9)); nom_vecteur(d, (59, 9), 'F', dy=3.2)
axe(d, (58, 17), (69, 17), 'x', 1.4, 2.4)
axe(d, (58, 17), (58, 27), 'z', 2.6, -.6)
d.save('MS4_3_cor_img1', F)

# portrait de phase et graphes, en unités de fs·Mg/k avec w = 1
X1, X0, P_ = 1.0, 0.65, 0.30
phi = math.atan2(P_, X1 - X0)
amp = math.hypot(X1 - X0, P_)
T_ = math.pi + 2 * phi
X2 = 2 * X0 - X1

d = Dessin()
gr = Graphe(8, 40, 52, 52)
s = gr.axes(-.02, 1.32, -.58, .66, 'X', '')
s += gr.rappel(X1, P_, vers='x') + gr.rappel(X2, P_, vers='x')
s += gr.points([X0 + amp * math.cos(phi - th) for th in [i * T_ / 200 for i in range(201)]],
               [amp * math.sin(phi - th) for th in [i * T_ / 200 for i in range(201)]],
               width=.5)
s += gr.points([X2, X1], [P_, P_], color=kc.COURBES[1], width=.5)
for th, col in ((T_ * .28, kc.COURBES[0]), (T_ * .72, kc.COURBES[0])):
    a, b = [(X0 + amp * math.cos(phi - v), amp * math.sin(phi - v)) for v in (th - .06, th + .06)]
    s += kc.arrow(gr.P(*a), gr.P(*b), color=col, width=.5, L=2.0, W=1.6)
s += kc.arrow(gr.P(X0 - .06, P_), gr.P(X0 + .06, P_), color=kc.COURBES[1], width=.5, L=2.0, W=1.6)
s += kc.point(gr.P(X1, P_), 1.2) + kc.point(gr.P(X2, P_), 1.2) + kc.point(gr.P(X0, 0), 1.2)
d.brut(s, (2, 0), (84, 72))
d.texte(gr.X(X1) + 1.6, gr.Y(P_) - 1.4, 't_1', 'start')
d.texte(gr.X(X2) - 1.6, gr.Y(P_) - 1.4, 't_2', 'end')
d.texte(gr.X(X0), gr.Y(0) + 4.6, 'X_0')
d.texte(gr.X(X1), gr.Y(0) + 4.6, 'X_1')
d.texte(gr.X(X2), gr.Y(0) + 4.6, 'X_2')
d.texte(gr.X(0) + 2.0, gr.Y(.66) + 2.6, ('X', 'ω'), 'start')
d.brut(kc.point((gr.X(0) + 3.9, gr.Y(.66) - 2.4), .65), (gr.X(0) + 3.5, gr.Y(.66) - 2.8))
d.texte(gr.X(0) - 1.6, gr.Y(0) + 4.0, '0', 'end')
d.save('MS4_3_cor_img2', F)

u = P_
t1 = X1 / u
tau = 2 * (X1 - X0) / u
cycle = T_ + tau
fin = t1 + 2 * cycle + .6


def allongement(t):
    if t <= t1:
        return u * t
    s_ = (t - t1) % cycle
    if t > t1 + 2 * cycle:
        s_ = t - t1 - 2 * cycle + T_ + tau * 0
        return min(X1, X2 + u * (t - (t1 + 2 * cycle - tau)))
    if s_ <= T_:
        return X0 + (X1 - X0) * math.cos(s_) + u * math.sin(s_)
    return X2 + u * (s_ - T_)


def position(t):
    return u * t - allongement(t)


d = Dessin()
ga = Graphe(9, 30, 4.5, 20)
s = ga.axes(0, fin + 1.2, 0, 1.33, 't', 'X')
for t in (t1, t1 + T_):
    s += ga.rappel(t, allongement(t), vers='x')
s += ga.rappel(t1, X1, vers='y') + ga.rappel(t1 + T_, X2, vers='y')
s += ga.courbe(allongement, 0, t1 + 2 * cycle, n=900, width=.4)
d.brut(s, (0, 0), (96, 36))
d.texte(ga.X(t1), ga.Y(0) + 4.4, 't_1'); d.texte(ga.X(t1 + T_), ga.Y(0) + 4.4, 't_2')
d.texte(ga.X(0) - 1.4, ga.Y(X1) + 1.0, 'X_1', 'end')
d.texte(ga.X(0) - 1.4, ga.Y(X2) + 1.0, 'X_2', 'end')
d.texte(ga.X(t1 + T_ + tau / 2), ga.Y(0) - 1.6, 'τ')
d.fleche((ga.X(t1 + T_ + tau / 2), ga.Y(.12)), (ga.X(t1 + T_), ga.Y(.12)))
d.fleche((ga.X(t1 + T_ + tau / 2), ga.Y(.12)), (ga.X(t1 + cycle), ga.Y(.12)))
d.texte(ga.X(fin / 2), ga.Y(0) + 9.4, '`(a)`')
gb = Graphe(9, 80, 4.5, 6.2)
s = gb.axes(0, fin + 1.2, 0, 5.0, 't', ('x_B − x_B(0)' and ''))
for t in (t1, t1 + T_):
    s += gb.rappel(t, position(t), vers='x') if position(t) > .05 else ''
s += gb.courbe(position, 0, t1 + 2 * cycle, n=900, width=.4)
d.brut(s, (0, 46), (96, 84))
d.texte(gb.X(0) + 1.8, gb.Y(5.0) + 2.6, 'x_B', 'start')
d.texte(gb.X(t1), gb.Y(0) + 4.4, 't_1'); d.texte(gb.X(t1 + T_), gb.Y(0) + 4.4, 't_2')
d.texte(gb.X(fin / 2), gb.Y(0) + 9.4, '`(b)`')
d.save('MS4_3_cor_img3', F)

# ══ MS4.4 : entraînement par frottement ═════════════════════════════════
d = Dessin()
rect(d, 18, 14, 70, 26)
rect(d, 28, 26, 48, 33)
nom(d, (62, 20), 'S_1'); nom(d, (38, 29.5), 'S_2')
nom(d, (48, 29.5), 'm', 3.4, 0)
d.fleche(pt(38, 18), pt(24, 18)); d.fleche(pt(38, 18), pt(52, 18))
axe(d, (0, 0), (80, 0), 'x', 1.6, 2.6)
axe(d, (8, -7), (8, 40), 'z', 2.6, -.6)
nom(d, (8, 0), 'O', -2.4, -2.8)
rappel(d, (18, 14), (18, 0)); rappel(d, (28, 26), (28, 0))
nom(d, (18, 0), 'x_1', 0, -3.6); nom(d, (28, 0), 'x_2', 0, -3.6)
pesanteur(d, 58, 42)
d.save('MS4_4_enon_img1', F)

f_, g_, w, A1 = .1, 9.81, 4 * math.pi, .02
V = f_ * g_ * math.pi / (2 * w)
tA = (math.pi - math.asin(V / (A1 * w))) / w          # sommet bas de v2


def v1(t):
    return -A1 * w * math.sin(w * t)


def v2(t):
    s_ = (t - tA) % .5
    return -V + f_ * g_ * s_ if s_ <= .25 else V - f_ * g_ * (s_ - .25)


d = Dessin()
gr = Graphe(12, 30, 34, 72)
s = gr.axes(0, 2.66, -.34, .34, '', '')
base = gr.Y(-.34)
s += kc.line((gr.X(0), base), (gr.X(2.55), base), color='#222222', width=.2)
for val, texte_ in ((0, '0'), (.5, '0,5'), (1.0, '1'), (1.5, '1,5'), (2.0, '2'), (2.5, '2,5')):
    s += kc.line((gr.X(val), base - .7), (gr.X(val), base + .7), color='#222222', width=.2)
    d.texte(gr.X(val), base + 4.6, texte_)
s += gr.graduations_y([-.2, -.1, .1, .2], noms=[[R('−0,2')], [R('−0,1')], [R('0,1')], [R('0,2')]])
n = 600
s += gr.points([2.5 * i / n for i in range(n + 1)], [v1(2.5 * i / n) for i in range(n + 1)],
               color=kc.ACIER, width=.3, dots=True)
s += gr.points([2.5 * i / n for i in range(n + 1)], [v2(2.5 * i / n) for i in range(n + 1)], width=.45)
A_pt, B_pt = (tA + .5, -V), (tA + .75, V)
s += kc.point(gr.P(*A_pt), 1.3) + kc.point(gr.P(*B_pt), 1.3)
d.brut(s, (0, 4), (104, 56))
d.texte(gr.X(A_pt[0]) + 2.2, gr.Y(A_pt[1]) + 3.0, 'A', 'start')
d.texte(gr.X(B_pt[0]) + 1.8, gr.Y(B_pt[1]) - 1.2, 'B', 'start')
d.texte(gr.X(0) + 2.0, gr.Y(.34) + 2.4, '`vitesse (m/s)`', 'start')
d.texte(gr.X(2.55) + 3.0, gr.Y(-.34) + 1.1, 't `(s)`', 'start')
d.texte(gr.X(.375) - 1.0, gr.Y(.27), 'v_1', 'end', kc.ACIER)
d.texte(gr.X(tA + .25) + 1.8, gr.Y(V) - .8, 'v_2', 'start', kc.COURBES[0])
d.texte(gr.X(0) - 1.6, gr.Y(0) + 1.1, '0', 'end')
d.save('MS4_4_enon_img2', F)

d = Dessin()
rect(d, 0, -6, 52, 0)
rect(d, 14, 0, 36, 10)
c = (25, 5)
disque(d, c, .6)
vect(d, c, (25, -13)); nom_vecteur(d, (25, -11), 'P', dx=1.8, ancre='start')
vect(d, (29, 0), (29, 18)); nom_vecteur(d, (29, 17), 'N', dx=1.8, ancre='start')
vect(d, (29, 0), (43, 0)); nom_vecteur(d, (43, 0), 'T', dx=1.0, dy=3.4)
axe(d, (58, 0), (69, 0), 'x', 1.4, 2.4)
axe(d, (58, 0), (58, 11), 'z', 2.6, -.6)
d.save('MS4_4_cor_img1', F)

