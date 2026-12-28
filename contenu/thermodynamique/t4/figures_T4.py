"""Schémas des exercices T4.1 à T4.12."""
import io, os

ICI = os.path.dirname(os.path.abspath(__file__))
# Les outils de tracé sont ceux des schémas du chapitre M9.
_source = io.open(os.path.join(ICI, '..', '..', 'mecanique', 'm9', 'figures_M9.py'), encoding='utf-8').read()
exec(_source.split('# M9.1 : ascenseur')[0])
F = os.path.join(ICI, 'figures')


def lentille(d, x, h, conv=True, nom_=None, centre=None):
    if conv:
        fx(d, (x, 0), (x, h)); fx(d, (x, 0), (x, -h))
    else:
        ligne(d, (x, -h), (x, h))
        for s in (1, -1):
            ligne(d, (x, s * h), (x - 1.6, s * (h + 1.8))); ligne(d, (x, s * h), (x + 1.6, s * (h + 1.8)))
    if nom_:
        nom(d, (x, h), nom_, 0, 2.8 if conv else 3.6)
    if centre:
        nom(d, (x, 0), centre, -2.8, -2.8)


def axe(d, x0, x1):
    ligne(d, (x0, 0), (x1, 0))
    fx(d, (x1 - 6, 0), (x1, 0))


def rayon(d, p, q, t=.55, pointille=False):
    if pointille:
        ligne(d, p, q, True)
    else:
        m = (p[0] + t * (q[0] - p[0]), p[1] + t * (q[1] - p[1]))
        fx(d, p, m)
        ligne(d, m, q)


def chemin(p, pente, lentilles, x_fin):
    """Points successifs d'un rayon traversant des lentilles minces [(x, f'), …]."""
    pts = [p]
    x, y = p
    for xl, f in lentilles:
        y += pente * (xl - x); x = xl
        pts.append((x, y))
        pente -= y / f
    pts.append((x_fin, y + pente * (x_fin - x)))
    return pts


def trajet(d, p, pente, lentilles, x_fin, fleches=(0,)):
    pts = chemin(p, pente, lentilles, x_fin)
    for k, (a, b) in enumerate(zip(pts, pts[1:])):
        if k in fleches:
            rayon(d, a, b)
        else:
            ligne(d, a, b)
    return pts


# ---------------------------------------------------------------- outils propres
def plaque(d, x, trous, h=20, nom_=None):
    """Plan opaque en x percé aux ordonnées « trous »."""
    bords = [-h] + [v for t in sorted(trous) for v in (t - .9, t + .9)] + [h]
    for y0, y1 in zip(bords[::2], bords[1::2]):
        ligne(d, (x, y0), (x, y1))
    if nom_:
        nom(d, (x, h), nom_, 0, 3.0)


def ecran(d, x, h=20, nom_='(E)'):
    ligne(d, (x, -h), (x, h)); nom(d, (x, h), nom_, -4.6, -1.0)


def repere_graphe(d, ox, oy, sx, sy, x0, x1, y0, y1, nx, ny, xt=(), yt=()):
    fx(d, (ox + sx * x0, oy), (ox + sx * x1 + 4, oy)); fx(d, (ox, oy + sy * y0), (ox, oy + sy * y1 + 4))
    nom(d, (ox + sx * x1 + 4, oy), nx, 1.6, -1.0, 'start'); nom(d, (ox, oy + sy * y1 + 4), ny, 0, 2.6)
    for v, s in xt:
        ligne(d, (ox + sx * v, oy - .8), (ox + sx * v, oy + .8)); nom(d, (ox + sx * v, oy), s, 0, -3.4)
    for v, s in yt:
        ligne(d, (ox - .8, oy + sy * v), (ox + .8, oy + sy * v)); nom(d, (ox, oy + sy * v), s, -4.2, -.8)


def graphe(d, f, ox, oy, sx, sy, x0, x1, pointille=False):
    pts = [(ox + sx * t, oy + sy * f(t)) for t in [x0 + (x1 - x0) * k / 600 for k in range(601)]]
    if pointille:
        for k in range(0, 600, 8):
            ligne(d, pts[k], pts[k + 4])
    else:
        trace(d, [pt(*p) for p in pts])


def sauve(d, n):
    d.save(n, F)


def sinc(v):
    return 1.0 if abs(v) < 1e-12 else math.sin(v) / v


# ---------------------------------------------------------------- outils propres
def boite(d, x0, y0, x1, y1):
    for p, q in (((x0, y0), (x1, y0)), ((x1, y0), (x1, y1)), ((x1, y1), (x0, y1)), ((x0, y1), (x0, y0))):
        guide(d, p, q)


def noir(d, x0, y0, x1, y1):
    """Piston ou cale : solide."""
    rect(d, x0, y0, x1, y1)


def point(d, p, s, dx, dy):
    disque(d, p, .8); nom(d, p, s, dx, dy)


def chemin_(d, f, ox, oy, sx, sy, x0, x1, fleche=None):
    """Arc de courbe de x0 à x1, avec une flèche dans le sens de parcours."""
    graphe(d, f, ox, oy, sx, sy, min(x0, x1), max(x0, x1))
    if fleche is not None:
        pas = (x1 - x0) * .04
        fleche_courbe(d, (ox + sx * fleche, oy + sy * f(fleche)), (ox + sx * (fleche + pas), oy + sy * f(fleche + pas)))


def segment(d, p, q):
    m = (p[0] + .56 * (q[0] - p[0]), p[1] + .56 * (q[1] - p[1]))
    fleche_courbe(d, p, m); transformation(d, m, q)


# ---------------------------------------------------------------- T4.1
d = Dessin()
boite(d, -40, -14, -10, 14); boite(d, 10, -14, 40, 14)
for s in (2, -2):
    guide(d, (-10, s), (-1.2, s)); guide(d, (1.2, s), (10, s))
ligne(d, (-3, -5), (3, 5)); ligne(d, (-3, 5), (3, -5)); ligne(d, (-3, 5), (3, 5)); ligne(d, (-3, -5), (3, -5))
nom(d, (-25, -1), 'A', 0, 0); nom(d, (25, -1), 'B', 0, 0); nom(d, (0, 9), 'R', 0, 0)
nom(d, (25, -9), '`vide`', 0, 0)
sauve(d, 'T4_1_enon_img1')

# ---------------------------------------------------------------- T4.4 et T4.5
for n_, z1, z2 in (('T4_4_enon_img1', 'z', 'z_{.e}'), ('T4_5_enon_img1', 'z_{.i}', 'z')):
    d = Dessin()
    for p, q in (((-22, -28), (10, -28)), ((10, -28), (10, -8)), ((10, -8), (-2, -8)), ((-2, -8), (-2, 26)),
                 ((-10, 26), (-10, -8)), ((-10, -8), (-22, -8)), ((-22, -8), (-22, -28))):
        guide(d, p, q)
    cercle(d, (-6, 16), 4, plein=True)
    fx(d, (18, -28), (18, 32)); nom(d, (18, 32), 'z', 3.0, 0) if False else None
    ligne(d, (-2, 16), (18, 16), True); ligne(d, (-2, 6), (18, 6), True)
    nom(d, (18, 16), z1, 4.0, -1.0); nom(d, (18, 6), z2, 4.0, -1.0)
    sauve(d, n_)

# ---------------------------------------------------------------- T4.8
d = Dessin()
ox, oy, sx, sy = -30, -22, 52, 9
P = lambda v, p: (ox + sx * v, oy + sy * p)
repere_graphe(d, ox, oy, sx, sy, 0, 1.15, 0, 5.6, 'V', 'P', xt=[(1, 'V_1')], yt=[(1, 'P_1'), (5, 'P_2')])
VB = 5 ** (-1 / 1.4)
chemin_(d, lambda v: v ** -1.4, ox, oy, sx, sy, 1, VB, .6)
segment(d, P(VB, 5), P(.2, 5))
pts = [P(t, 1 / t) for t in [.2 + .8 * k / 120 for k in range(121)]]
for k in range(0, 120, 4):
    ligne(d, pts[k], pts[k + 2])
ligne(d, P(1, 0), P(1, 1), True); ligne(d, P(0, 1), P(1, 1), True); ligne(d, P(0, 5), P(.2, 5), True)
point(d, P(1, 1), 'A', 1.4, 3.0); point(d, P(VB, 5), 'B', 2.6, 1.4); point(d, P(.2, 5), 'C', -.6, 3.4)
sauve(d, 'T4_8_cor_img1')

# T4.8, deux étages : chemin ADEFC, et travail gagné (aire DBFE) sur la compression à un étage
d = Dessin()
ox, oy, sx, sy = -38, -28, 86, 11.5
P = lambda v, p: (ox + sx * v, oy + sy * p)
iso = lambda v: 1 / v                                  # isotherme à T1
ad1 = lambda v: v ** -1.4                              # adiabatique issue de A
pm = math.sqrt(5)                                      # pression intermédiaire, en P1
vA, vB, vC, vD, vE = 1.0, 5 ** (-1 / 1.4), .2, pm ** (-1 / 1.4), 1 / pm
ad2 = lambda v: pm * (vE / v) ** 1.4                   # adiabatique issue de E
vF = vE * (pm / 5) ** (1 / 1.4)
arcf = lambda f, a, b: [(a + (b - a) * k / 90, f(a + (b - a) * k / 90)) for k in range(91)]


def aire(d, contour, couleur):
    fond(d, kc.poly([pt(*P(*q)) for q in contour], color='none', closed=True, fill=couleur))


gain, reste = kc.FOND_SOLIDE, '#F0EFEA'
aire(d, arcf(ad1, vD, vB) + [(vF, 5)] + arcf(ad2, vF, vE), gain)
aire(d, arcf(ad1, vA, vD) + arcf(iso, vE, vA), reste)
aire(d, arcf(ad2, vE, vF) + arcf(iso, vC, vE), reste)
repere_graphe(d, ox, oy, sx, sy, 0, 1.12, 0, 5.6, 'V', 'P', xt=[(1, 'V_1')],
              yt=[(1, 'P_1'), (pm, 'P'), (5, 'P_2')])
for k in range(0, 120, 4):
    ligne(d, P(.2 + .8 * k / 120, iso(.2 + .8 * k / 120)), P(.2 + .8 * (k + 2) / 120, iso(.2 + .8 * (k + 2) / 120)))
chemin_(d, ad1, ox, oy, sx, sy, vA, vB, .8)
fleche_courbe(d, P(.45, ad1(.45)), P(.43, ad1(.43)))
segment(d, P(vB, 5), P(vF, 5)); transformation(d, P(vF, 5), P(vC, 5))
# second étage
violet = kc.COURBES[3]
trace(d, [pt(*P(vD, pm)), pt(*P(vE, pm))], 3)
trace(d, [pt(*P(*q)) for q in arcf(ad2, vE, vF)], 3)
for a, b in (((.52, pm), (.50, pm)), ((.33, ad2(.33)), (.315, ad2(.315)))):
    d.brut(kc.arrow(pt(*P(*a)), pt(*P(*b)), color=violet, width=kc.TC), pt(*P(*a)), pt(*P(*b)))
ligne(d, P(1, 0), P(1, 1), True); ligne(d, P(0, 1), P(1, 1), True)
ligne(d, P(0, pm), P(vE, pm), True); ligne(d, P(0, 5), P(vC, 5), True)
point(d, P(vA, 1), 'A', 1.4, 3.0); point(d, P(vB, 5), 'B', 1.8, 2.8); point(d, P(vC, 5), 'C', -.8, 3.2)
point(d, P(vD, pm), 'D', 2.4, 1.8); point(d, P(vE, pm), 'E', -2.0, -3.0); point(d, P(vF, 5), 'F', 0, 3.2)
# légende des deux aires, dans la partie libre du diagramme
for p, couleur, texte in ((4.5, gain, 'W_1 - W_2'), (3.7, reste, 'W_2 - W_m')):
    x, y = P(.62, p)
    d.brut(kc.poly([pt(x, y - 1.5), pt(x + 5, y - 1.5), pt(x + 5, y + 1.5), pt(x, y + 1.5)], color=kc.PRUNE,
                   width=.2, closed=True, fill=couleur), pt(x, y - 1.5), pt(x + 5, y + 1.5))
    nom(d, (x + 7, y), texte, 0, 0, 'start')
sauve(d, 'T4_8_cor_img2')

# T4.8 : travail à deux étages selon la pression intermédiaire, W/Wm en fonction de u = P/P1
r, al = 5.0, 2 / 7
eta = lambda u: (u ** al + (r / u) ** al - 2) / (al * math.log(r))
d = Dessin()
g = d.graphe(0, 0, 17, 170)                            # axe des abscisses au niveau W = Wm
x0 = .4                                                # l'axe des ordonnées est tracé en P/P1 = 0,4
ab = lambda u: u - x0
d.axes(g, ab(5.5), 0, .34, 'P/P_1', 'W/W_m')
rouge = kc.COURBES[0]
d.courbe(g, lambda X: eta(X + x0) - 1, ab(1), ab(5))
um, e1, e2 = math.sqrt(r), eta(1), eta(math.sqrt(r))
d.rappel(g, (ab(1), 0), (ab(1), e1 - 1)); d.rappel(g, (ab(5), 0), (ab(5), e1 - 1))
d.rappel(g, (0, e1 - 1), (ab(5), e1 - 1))
d.rappel(g, (ab(um), 0), (ab(um), e2 - 1)); d.rappel(g, (0, e2 - 1), (ab(um), e2 - 1))
for u, t in ((1, '1'), (um, '`2,24`'), (3, '3'), (4, '4'), (5, '5')):
    d.repere(g, x=ab(u), nom=t)
for v, t in ((0, '1'), (e2 - 1, '`1,12`'), (e1 - 1, '`1,27`')):
    d.repere(g, y=v, nom=t)
for u, v in ((1, e1), (um, e2), (5, e1)):
    d.brut(kc.point(g.P(ab(u), v - 1), 1.3, rouge), g.P(ab(u), v - 1))
sauve(d, 'T4_8_cor_img3')

# T4.8 : N étages de même taux de compression, WN/Wm en fonction de N
etaN = lambda N: N * (r ** (al / N) - 1) / (al * math.log(r))
d = Dessin()
g = d.graphe(0, 0, 11, 170)
d.axes(g, 9.2, 0, .34, 'N', 'W_N/W_m')
for N in range(1, 9):
    d.repere(g, x=N, nom=str(N))
    d.brut(kc.line(g.P(N, 0), g.P(N, etaN(N) - 1), color=rouge, dots=True), g.P(N, 0), g.P(N, etaN(N) - 1))
    d.brut(kc.point(g.P(N, etaN(N) - 1), 1.3, rouge), g.P(N, etaN(N) - 1))
    d.texte(g.X(N), g.Y(etaN(N) - 1) - 1.8, '`%s`' % ('%.2f' % etaN(N)).replace('.', ','), 'middle', rouge)
d.repere(g, y=0, nom='1')
sauve(d, 'T4_8_cor_img4')

# ---------------------------------------------------------------- T4.6
sc = lambda x: x - 1 - math.log(x)
d = Dessin()
g = d.graphe(0, 0, 20, 30)
d.axes(g, 4.5, 0, 1.95, 'x', 'S_c/nR')
d.courbe(g, sc, .08, 4.0)
xs = [3.0 * k / 300 for k in range(301)]
d.brut(g.points(xs, [(x - 1) ** 2 / 2 for x in xs], rouge, dots=True, ylim=(0, 1.75)),
       g.P(0, 0), g.P(2.85, 1.75))
for x, t in ((1, '1'), (2, '2'), (3, '3'), (4, '4')):
    d.repere(g, x=x, nom=t)
for y, t in ((.5, '`0,5`'), (1, '1'), (1.5, '`1,5`')):
    d.repere(g, y=y, nom=t)
d.texte(g.X(3.15), g.Y(.72), 'x - 1 - `ln` x', 'start', rouge)
d.texte(g.X(2.95), g.Y(1.72), '(x - 1)^2/2', 'start', rouge)
sauve(d, 'T4_6_cor_img1')

# ---------------------------------------------------------------- T4.11
d = Dessin()
boite(d, -36, -13, 36, 13); guide(d, (0, -13), (0, 13))
nom(d, (-18, 5), 'G_1', 0, 0); nom(d, (-18, -5), 'n_1, V_1, T_1, P_1', 0, 0)
nom(d, (18, 5), 'G_2', 0, 0); nom(d, (18, -5), 'n_2, V_2, T_2, P_2', 0, 0)
sauve(d, 'T4_11_enon_img1')

planche(F, os.path.join(os.environ.get('TEMP', ICI), 'planche_T4.png'))
print('figures écrites')
