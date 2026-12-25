"""Schémas des exercices M10.1 à M10.5."""
import math, os, sys
ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(ICI, '..', '..', '..', 'scripts'))
from schemas import Dessin, planche, COURBES   # noqa: E402

F = os.path.join(ICI, 'figures')
PI, cos, sin, exp, sqrt = math.pi, math.cos, math.sin, math.exp, math.sqrt


def trace(d, pts, couleur=0):
    """Ligne continue colorée passant par les points (en mm, ordonnées vers le bas)."""
    ch = 'M ' + ' L '.join('%.3f %.3f' % p for p in pts)
    d.brut('<path d="%s" fill="none" stroke="%s" stroke-width="0.3"/>' % (ch, COURBES[couleur]), *pts)


def courbe(d, f, t0, t1, n=600, couleur=0):
    """Courbe paramétrée f(t) = (x, y) en mm, y compté vers le haut."""
    pts = [f(t0 + (t1 - t0) * k / n) for k in range(n + 1)]
    trace(d, [(x, -y) for x, y in pts], couleur)


def pt(x, y):
    return (x, -y)


def axes(d, x0, x1, y0, y1, nx='x', ny='y', origine=True):
    d.fleche(pt(x0, 0), pt(x1, 0)); d.fleche(pt(0, y0), pt(0, y1))
    d.texte(x1 + 1.0, 3.2, nx, 'start'); d.texte(1.4, -y1 + 1.0, ny, 'start')
    if origine:
        d.texte(-1.4, 3.4, 'O', 'end')


def vecteur(d, p, v, nom=None, cote='h'):
    d.fleche(pt(*p), pt(p[0] + v[0], p[1] + v[1]), nom, cote)


def arc(d, o, r, a0, a1, nom=None, ecart=1.8):
    """Arc de centre o (y vers le haut) entre les angles polaires a0 et a1."""
    p, q = (o[0] + r * cos(a0), o[1] + r * sin(a0)), (o[0] + r * cos(a1), o[1] + r * sin(a1))
    d.brut('<path class="s" d="M %.3f %.3f A %.3f %.3f 0 %d 0 %.3f %.3f"/>'
           % (p[0], -p[1], r, r, 1 if a1 - a0 > PI else 0, q[0], -q[1]), pt(*p), pt(*q))
    if nom:
        m = (a0 + a1) / 2
        d.texte(o[0] + (r + ecart) * cos(m), -(o[1] + (r + ecart) * sin(m)) + 1.1, nom)


def polaire(d, r, th, L=9.0, ortho=True):
    """Point M(r, th), rayon vecteur, angle et base polaire. Rend M."""
    M = (r * cos(th), r * sin(th))
    d.fil((0, 0), pt(*M), pointille=True)
    vecteur(d, M, (L * cos(th), L * sin(th)), 'u_r', 'd')
    if ortho:
        vecteur(d, M, (-L * sin(th), L * cos(th)), 'u_θ', 'h')
    d.point(pt(*M), 'M', 'bd', 1.4)
    return M




def disque(d, p, r=1.3):
    d.brut('<circle cx="%.3f" cy="%.3f" r="%.2f" fill="#000"/>' % (p[0], -p[1], r), pt(p[0] - r, p[1] - r), pt(p[0] + r, p[1] + r))


def cercle(d, o, r, ry=None):
    ry = r if ry is None else ry
    d.brut('<ellipse class="s" cx="%.3f" cy="%.3f" rx="%.3f" ry="%.3f"/>' % (o[0], -o[1], r, ry),
           pt(o[0] - r, o[1] - ry), pt(o[0] + r, o[1] + ry))


def ligne(d, a, b, pointille=False):
    d.fil(pt(*a), pt(*b), pointille=pointille)


def ressort(d, a, b, n=8, l=1.6):
    """Ressort en dents de scie de a à b."""
    dx, dy = b[0] - a[0], b[1] - a[1]
    L = sqrt(dx * dx + dy * dy); ux, uy = dx / L, dy / L; nx, ny = -uy, ux
    debut, fin = .2 * L, .8 * L
    pts = [a, (a[0] + debut * ux, a[1] + debut * uy)]
    for k in range(n):
        s = debut + (fin - debut) * (k + .5) / n
        e = l if k % 2 == 0 else -l
        pts.append((a[0] + s * ux + e * nx, a[1] + s * uy + e * ny))
    pts += [(a[0] + fin * ux, a[1] + fin * uy), b]
    for p, q in zip(pts, pts[1:]):
        ligne(d, p, q)


def pesanteur(d, x, y, h=10):
    d.fleche(pt(x, y), pt(x, y - h)); d.texte(x + 1.4, -y + h / 2, 'g', 'start')




def cote(d, a, b, nom, s='h'):
    """Cote entre deux points : double flèche et nom."""
    m = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
    d.fleche(pt(*m), pt(*a)); d.fleche(pt(*m), pt(*b))
    dx, dy = {'h': (0, 3.0), 'b': (0, -4.6), 'g': (-2.4, -1.0), 'd': (2.4, -1.0)}[s]
    d.texte(m[0] + dx, -(m[1] + dy) , nom)


def arc_pts(d, o, r, a0, a1, couleur=None):
    pts = [(o[0] + r * cos(a0 + (a1 - a0) * k / 90), o[1] + r * sin(a0 + (a1 - a0) * k / 90)) for k in range(91)]
    if couleur is None:
        for p, q in zip(pts, pts[1:]):
            ligne(d, p, q)
    else:
        trace(d, [(x, -y) for x, y in pts], couleur)


def u(a):
    return (cos(a), sin(a))


def add(p, q, k=1.0):
    return (p[0] + k * q[0], p[1] + k * q[1])


def nom(d, p, s, dx=0.0, dy=0.0, ancre='middle'):
    d.texte(p[0] + dx, -(p[1] + dy) + 1.1, s, ancre)


def barre(d, p, q):
    d.brut('<path d="M %.3f %.3f L %.3f %.3f" fill="none" stroke="#000" stroke-width="0.9" stroke-linecap="round"/>'
           % (p[0], -p[1], q[0], -q[1]), pt(*p), pt(*q))


def hachures(d, x0, x1, y, sens=-1, pas=2.4):
    ligne(d, (x0, y), (x1, y))
    x = x0
    while x + 1.6 <= x1 + .01:
        ligne(d, (x, y), (x + 1.6, y + 1.8 * sens))
        x += pas


def amortisseur(d, x, y0, y1):
    m = (y0 + y1) / 2
    ligne(d, (x, y0), (x, m - 2.5)); ligne(d, (x - 3, m - 2.5), (x + 3, m - 2.5))
    ligne(d, (x - 3, m - 2.5), (x - 3, m + 3.5)); ligne(d, (x + 3, m - 2.5), (x + 3, m + 3.5))
    ligne(d, (x, y1), (x, m + 1)); ligne(d, (x - 2.2, m + 1), (x + 2.2, m + 1))


def fx(d, p, q):
    d.fleche(pt(*p), pt(*q))


def rect(d, x0, y0, x1, y1):
    ligne(d, (x0, y0), (x1, y0)); ligne(d, (x1, y0), (x1, y1)); ligne(d, (x1, y1), (x0, y1)); ligne(d, (x0, y1), (x0, y0))


def pendule(d, O, th, l, nomM='M', r=1.6):
    M = (O[0] + l * sin(th), O[1] - l * cos(th))
    barre(d, O, M); disque(d, M, r); disque(d, O, .8)
    nom(d, M, nomM, 2.8, -.4, 'start')
    ligne(d, O, (O[0], O[1] - l - 3), True)
    arc(d, O, 10, -PI / 2, -PI / 2 + th, 'θ', 3.0)
    return M


from couleurs import colorer   # noqa: E402
colorer(globals(), trajectoires=True)


# M10.2 : repère local sur le globe (vue un peu au-dessus de l'équateur)
d = Dessin()
R, lam, phi = 26.0, .75, -.72
beta = math.asin(7.0 / R)


def proj(v, k=1.0):
    return (k * v[0], k * (v[2] * cos(beta) + v[1] * sin(beta)))


r3 = (cos(lam) * cos(phi), cos(lam) * sin(phi), sin(lam))
est = (-sin(phi), cos(phi), 0.0)
nord = (-sin(lam) * cos(phi), -sin(lam) * sin(phi), cos(lam))
O = proj(r3, R)
astre(d, (0, 0), R)
cercle(d, (0, 0), R, 7.0)
cercle(d, (0, R * sin(lam) * cos(beta)), R * cos(lam), R * cos(lam) * sin(beta))
vect(d, (0, -R - 4), (0, R + 14)); nom_vecteur(d, (0, R + 14), 'ω', dx=-2.6, dy=-1.0, ancre='end')
E = proj((cos(phi), sin(phi), 0.0), R)
ligne(d, (0, 0), O, True); ligne(d, (0, 0), E, True)
for u3, k, lettre, dx, dy, anc in ((r3, 17, 'z', 1.8, -1.4, 'start'), (nord, 15, 'y', -1.6, 3.0, 'end'), (est, 15, 'x', 2.0, .4, 'start')):
    q = proj(u3, k)
    vecteur(d, O, q); nom(d, (O[0] + q[0], O[1] + q[1]), lettre, dx, dy, anc)
disque(d, O, 1.0); nom(d, O, 'O', -2.4, -.6, 'end')
nom(d, (0, 0), 'T', -2.0, 2.4, 'end')
am = (lam / 2)
M = proj((cos(am) * cos(phi), cos(am) * sin(phi), sin(am)), 12)
arc_lam = [pt(*proj((cos(lam * k / 20) * cos(phi), cos(lam * k / 20) * sin(phi), sin(lam * k / 20)), 10)) for k in range(21)]
(x0, y0), (x1, y1) = arc_lam[-3], arc_lam[-1]
h = math.hypot(x1 - x0, y1 - y0)
d.brut(kc.poly(arc_lam, color=kc.ORANGE, width=.25) + kc.head(arc_lam[-1], ((x1 - x0) / h, (y1 - y0) / h), kc.ORANGE), *arc_lam)
nom(d, M, 'λ', 1.2, 0, 'start', kc.ORANGE)
d.save('M10_2_enon_img1', F)

# M10.3 : planète et satellite
d = Dessin()
astre(d, (0, 0), 16); astre(d, (60, 0), 9)
fx(d, (0, 0), (80, 0))
disque(d, (0, 0), .8); disque(d, (60, 0), .8); disque(d, (65.5, 0), 1.2)
nom(d, (0, 0), 'O', -2.0, -3.4, 'end'); nom(d, (60, 0), 'C', -1.0, -3.6, 'end'); nom(d, (65.5, 0), 'P', .4, 2.8, 'start')
nom(d, (0, 16), 'M', 0, 3.0); nom(d, (60, 9), 'm', 0, 3.0)
m = (30, -22)
fx(d, m, (0, -22)); fx(d, m, (60, -22)); nom(d, m, 'd', 0, 3.0)
ligne(d, (0, -17), (0, -24), True); ligne(d, (60, -10), (60, -24), True)
d.save('M10_3_enon_img1', F)

# M10.4 : voie vue de dessus
d = Dessin()
al = .65
fx(d, (0, 0), (0, 36)); fx(d, (0, 0), (40, 0))
nom(d, (0, 36), 'y `(nord)`', 2.4, 0, 'start'); nom(d, (40, 0), 'x `(est)`', 0, -3.8)
e, n = (sin(al), cos(al)), (cos(al), -sin(al))
for k in (2.0, -2.0):
    ligne(d, add((0, 0), n, k), add(add((0, 0), e, 44), n, k))
M = add((0, 0), e, 22); disque(d, M, 1.8)
vect(d, M, add(M, e, 15), kc.PRUNE); nom_vecteur(d, add(M, e, 15), 'v', dx=-2.4, dy=1.0, ancre='end')
arc(d, (0, 0), 11, PI / 2, PI / 2 - al, 'α', 3.0)
nom(d, (0, 0), 'O', -2.0, -3.2, 'end')
d.save('M10_4_enon_img1', F)

# M10.5 : pendule
d = Dessin()
fx(d, (0, 0), (0, 46)); fx(d, (0, 0), (36, 0)); fx(d, (0, 0), (-20, -16))
nom(d, (0, 46), 'z', -2.4, -1.0, 'end'); nom(d, (36, 0), 'y', 0, -3.6); nom(d, (-20, -16), 'x', -1.6, -2.0, 'end')
O1, A = (0, 34), (17, 3)
barre(d, O1, A); disque(d, O1, .9); disque(d, A, 1.8)
nom(d, O1, 'O_1', -2.0, .6, 'end'); nom(d, A, 'A', 2.8, -1.0, 'start'); nom(d, (0, 0), 'O', -2.0, 1.4, 'end')
nom(d, (8.5, 18.5), 'l', 2.4, 0, 'start')
pesanteur(d, 30, 32, 10)
d.save('M10_5_enon_img1', F)

d = Dessin()
xm, k = 30.0, .1
fx(d, (-36, 0), (40, 0)); fx(d, (0, -36), (0, 40)); nom(d, (40, 0), 'x', 0, -3.6); nom(d, (0, 40), 'y', 2.4, 0, 'start')
W, Wp = 1.0, k
courbe(d, lambda t: (xm * (cos(Wp * t) * cos(W * t) + Wp / W * sin(Wp * t) * sin(W * t)),
                     xm * (Wp / W * cos(Wp * t) * sin(W * t) - sin(Wp * t) * cos(W * t))), 0, 10 * PI, 1200)
disque(d, (xm, 0), 1.2); nom(d, (xm, 0), 'x_m', 1.0, 2.8, 'start'); nom(d, (0, 0), 'O', -2.0, -3.2, 'end')
d.save('M10_5_cor_img1', F)

planche(F, os.path.join(os.environ.get('TEMP', ICI), 'planche_M10.png'))
print('figures écrites')
