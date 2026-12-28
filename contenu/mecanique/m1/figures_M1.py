"""Schémas des exercices M1.1 à M1.11 : les trajectoires sont tracées à partir de leurs équations."""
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


def polaire(d, r, th, L=9.0, ortho=True, nom='M'):
    """Point M(r, th), rayon vecteur, angle et base polaire. Rend M."""
    M = (r * cos(th), r * sin(th))
    d.fil((0, 0), pt(*M), pointille=True)
    vecteur(d, M, (L * cos(th), L * sin(th)), 'u_r', 'd')
    if ortho:
        vecteur(d, M, (-L * sin(th), L * cos(th)), 'u_θ', 'h')
    d.point(pt(*M), nom, 'bd', 1.4)
    return M


from couleurs import colorer   # noqa: E402
colorer(globals(), trajectoires=True)


# M1.1 : cardioïde
a = 36.0
card = lambda t: (a / 2 * (1 + cos(t)) * cos(t), a / 2 * (1 + cos(t)) * sin(t))
d = Dessin()
axes(d, -12, 46, -28, 30)
courbe(d, card, 0, 2 * PI)
M = polaire(d, a / 2 * (1 + cos(1.0)), 1.0)
arc(d, (0, 0), 7, 0, 1.0, 'θ')
d.texte(a + 1.0, 3.2, 'a', 'start')
d.save('M1_1_cor_img1', F)

# M1.2 : hélice sur un cylindre (vue tournée, parties cachées en tirets)
R, H, f0 = 16.0, 42.0, -.6
proj = lambda th, z: (R * sin(th + f0), z - .35 * R * cos(th + f0))


def arc_cyl(d, f, t0, t1, couleur, tirets=False, n=300):
    pts = [f(t0 + (t1 - t0) * k / n) for k in range(n + 1)]
    ch = 'M ' + ' L '.join('%.3f %.3f' % (x, -y) for x, y in pts)
    d.brut('<path d="%s" fill="none" stroke="%s" stroke-width="%s"%s/>'
           % (ch, couleur, .2 if tirets else .3, ' stroke-dasharray="1.2 0.9"' if tirets else ''), *[pt(*p) for p in pts])


d = Dessin()
cercle = lambda z: (lambda a: (R * sin(a), z - .35 * R * cos(a)))
arc_cyl(d, cercle(H), 0, 2 * PI, '#000')
arc_cyl(d, cercle(0), -PI / 2, PI / 2, '#000')
arc_cyl(d, cercle(0), PI / 2, 3 * PI / 2, '#000', True)
d.fil(pt(-R, 0), pt(-R, H)); d.fil(pt(R, 0), pt(R, H))
d.fil(pt(0, 0), pt(0, H), pointille=True)
d.fleche(pt(0, H), pt(0, H + 14)); d.texte(1.4, -H - 12, 'z', 'start')
ax, ay = proj(0, 0), proj(PI / 2, 0)
d.fleche(pt(0, 0), pt(1.55 * ax[0], 1.55 * ax[1])); d.texte(1.55 * ax[0] - 1.4, -1.55 * ax[1] + 2.0, 'x', 'end')
d.fleche(pt(0, 0), pt(1.55 * ay[0], 1.55 * ay[1])); d.texte(1.55 * ay[0] + 1.2, -1.55 * ay[1] + 2.0, 'y', 'start')
helice = lambda t: proj(t, H * (1 - t / (2 * PI)))
bornes = [0.0, PI / 2 - f0, 3 * PI / 2 - f0, 2 * PI]
arc_cyl(d, helice, bornes[0], bornes[1], COURBES[0])
arc_cyl(d, helice, bornes[1], bornes[2], COURBES[0], True)
arc_cyl(d, helice, bornes[2], bornes[3], COURBES[0])
d.point(pt(*helice(1.35)), 'M', 'hg', 1.2)
d.point(pt(*helice(0)), 'H', 'bg', 1.4); d.point(pt(*helice(2 * PI)), 'B', 'bd', 1.4)
d.texte(1.6, 3.0, 'O', 'start')
d.save('M1_2_enon_img1', F)

# M1.3 : limaçon r = b - c cos θ, b = 1,5 c (creux et inflexions)
b, c = 36.0, 24.0
lim = lambda t: ((b - c * cos(t)) * cos(t), (b - c * cos(t)) * sin(t))
d = Dessin()
axes(d, -68, 34, -48, 50)
lim0 = lambda t: ((40 - 16 * cos(t)) * cos(t), (40 - 16 * cos(t)) * sin(t))
courbe(d, lim0, 0, 2 * PI)
th = 1.0
r = 40 - 16 * cos(th)
M = (r * cos(th), r * sin(th))
d.fil((0, 0), pt(*M), pointille=True)
ur, ut = (cos(th), sin(th)), (-sin(th), cos(th))
vecteur(d, M, (13 * ur[0], 13 * ur[1]), 'u_r', 'd')
vecteur(d, M, (13 * ut[0], 13 * ut[1]), 'u_θ', 'bg')
arc(d, (0, 0), 7, 0, th, 'θ')
d.point(pt(*M), 'M', 'd', 1.6)
d.save('M1_3_enon_img1', F)

d = Dessin()
axes(d, -68, 40, -48, 50)
courbe(d, lim, 0, 2 * PI)
thI = math.acos((b * b + 2 * c * c) / (3 * b * c))
for s, nom, cote in ((1, 'I', 'hd'), (-1, "I'", 'bd')):
    rI = b - c * cos(thI)
    d.point(pt(rI * cos(thI), s * rI * sin(thI)), nom, cote, 1.6)
vecteur(d, (b - c, 0), (6, 0), 'a', 'h')
vecteur(d, (-(b + c), 0), (42, 0), 'a', 'h')
d.save('M1_3_cor_img1', F)

# M1.4 : cycloïde
l = 8.0
cyc = lambda t: (l * (t - sin(t)), l * (1 - cos(t)))
d = Dessin()
axes(d, -5, 4 * PI * l + 8, -4, 2 * l + 9)
courbe(d, cyc, 0, 4 * PI)
t = 2.2
M = cyc(t)
vecteur(d, M, (6 * (1 - cos(t)), 6 * sin(t)), 'v', 'h')
vecteur(d, M, (9 * sin(t), 9 * cos(t)), 'a', 'd')
d.point(pt(*M), 'M', 'hg', 1.4)
for n in (1, 2):
    d.fil((2 * PI * l * n, -.7), (2 * PI * l * n, .7)); d.texte(2 * PI * l * n, 3.8, '`2`πl' if n == 1 else '`4`πl')
d.save('M1_4_cor_img1', F)


# M1.5, M1.6, M1.11 : spirales logarithmiques
def spirale(nom, f, t0, t1, th, vit=None, box=None, point='M'):
    d = Dessin()
    axes(d, *box)
    courbe(d, lambda t: (f(t) * cos(t), f(t) * sin(t)), t0, t1, 900)
    M = polaire(d, f(th), th, ortho=not vit, nom=point)
    arc(d, (0, 0), 6, 0, th, 'θ')
    if vit:
        vx, vy = vit
        n = 13 / sqrt(vx * vx + vy * vy)
        vr, vt = vx * n, vy * n
        v = (vr * cos(th) - vt * sin(th), vr * sin(th) + vt * cos(th))
        vecteur(d, M, v, 'v', 'g')
        arc(d, M, 4.5, th, math.atan2(v[1], v[0]), 'α', 2.0)
    d.save(nom, F)


spirale('M1_5_cor_img1', lambda t: 7 * exp(t), -5, 1.85, .9, box=(-42, 36, -16, 48))
spirale('M1_11_cor_img1', lambda t: 7 * exp(t), -5, 1.85, .9, box=(-42, 36, -16, 48))

# M1.6 (réécrit) : quatre mobiles en poursuite
r6 = 24.0
S = [(r6, 0), (0, r6), (-r6, 0), (0, -r6)]
d = Dessin()
for i in range(4):
    p, q = S[i], S[(i + 1) % 4]
    d.fil(pt(*p), pt(*q), pointille=True)
    v = (p[0] + .42 * (q[0] - p[0]), p[1] + .42 * (q[1] - p[1]))
    vect(d, p, v, kc.PRUNE)
    nom_vecteur(d, ((p[0] + v[0]) / 2 * 1.3, (p[1] + v[1]) / 2 * 1.3), 'v')
for p, nom, dx, dy, anc in zip(S, ('A_1', 'A_2', 'A_3', 'A_4'), (2.4, 0, -2.4, 0), (-.6, 3.4, -.6, -4.2), ('start', 'middle', 'end', 'middle')):
    disque(d, p); d.texte(p[0] + dx, -(p[1] + dy) + 1.0, nom, anc)
d.fleche(pt(0, 0), pt(r6 + 14, 0)); d.texte(r6 + 15, 3.2, 'x', 'start')
disque(d, (0, 0), .7); d.texte(-1.4, 3.6, 'O', 'end')
d.save('M1_6_enon_img1', F)

d = Dessin()
r6, th0 = 30.0, .55
S = [(r6 * cos(i * PI / 2), r6 * sin(i * PI / 2)) for i in range(4)]
for i in range(4):
    d.fil(pt(*S[i]), pt(*S[(i + 1) % 4]), pointille=True)
for i in range(4):
    courbe(d, lambda t: (r6 * exp(-t) * cos(t + i * PI / 2), r6 * exp(-t) * sin(t + i * PI / 2)), 0, 7, 900)
M = [(r6 * exp(-th0) * cos(th0 + i * PI / 2), r6 * exp(-th0) * sin(th0 + i * PI / 2)) for i in range(4)]
for i in range(4):
    d.fil(pt(*M[i]), pt(*M[(i + 1) % 4]))
    disque(d, M[i], 1.3); disque(d, S[i], 1.3)
d.fil(pt(0, 0), pt(*M[0]), pointille=True)
d.fleche(pt(0, 0), pt(r6 + 10, 0)); d.texte(r6 + 11, 3.2, 'x', 'start')
arc(d, (0, 0), 8, 0, th0, 'θ', 2.2)
d.texte(12.6, -11.4, 'A_1', 'middle')
d.texte(-1.6, 3.6, 'O', 'end')
d.save('M1_6_cor_img2', F)



# M1.7 : parabole
a = 11.0
par = lambda t: (a / cos(t / 2) ** 2 * cos(t), a / cos(t / 2) ** 2 * sin(t))
d = Dessin()
axes(d, -30, 24, -36, 38)
courbe(d, par, -2.1, 2.1)
M = polaire(d, a / cos(.55) ** 2, 1.1, nom='A')
arc(d, (0, 0), 5, 0, 1.1, 'θ')
d.texte(a + 1.0, 3.6, 'a', 'start')
d.save('M1_7_cor_img1', F)

# M1.8 : spirale sur un cône
R, pente = 18.0, 1.6
rho = lambda t: R * exp((t - 2 * PI) / 4.5)
proj = lambda th, r: (r * sin(th), pente * r - .2 * r * cos(th))
d = Dessin()
d.brut('<ellipse class="s" cx="0" cy="%.2f" rx="%.2f" ry="%.2f"/>' % (-pente * R, R, .2 * R),
       (-R, -pente * R - .2 * R), (R, -pente * R + .2 * R))
d.fil((0, 0), pt(-R, pente * R)); d.fil((0, 0), pt(R, pente * R))
d.fleche(pt(0, 0), pt(0, pente * R + 13)); d.texte(1.4, -pente * R - 11, 'z', 'start')
d.fleche(pt(0, 0), pt(0, -14)); d.texte(-1.6, 14, 'x', 'end')
d.fleche(pt(0, 0), pt(R + 9, 0)); d.texte(R + 10, 3.2, 'y', 'start')
rho = lambda t: R * exp((t - 2 * PI) / 8)
courbe(d, lambda t: proj(t, rho(t)), -12, 2 * PI, 900)
th = 1.4
P = proj(th, rho(th))
H_ = (rho(th) * sin(th), -.2 * rho(th) * cos(th))
d.fil((0, 0), pt(*H_), pointille=True); d.fil(pt(*H_), pt(*P), pointille=True)
d.point(pt(*H_), 'H', 'd', 1.0)
arc_p = [(9 * sin(th * k / 80), -1.8 * cos(th * k / 80)) for k in range(81)]
trace(d, [(x, -y) for x, y in arc_p], 1)
d.fleche(pt(*arc_p[-4]), pt(*arc_p[-1])); d.texte(8.4, 4.6, 'θ', 'start')
d.point(pt(*P), 'M', 'd', 1.2)
d.texte(-1.6, 1.1, 'O', 'end')
d.save('M1_8_enon_img1', F)

# M1.9 : sextique
b = 11.0
sex = lambda t: (4 * b * cos(t / 3) ** 3 * cos(t), 4 * b * cos(t / 3) ** 3 * sin(t))
d = Dessin()
axes(d, -10, 4 * b + 9, -12, 26, origine=False)
courbe(d, sex, 0, 1.5 * PI)
M = polaire(d, 4 * b * cos(1.0 / 3) ** 3, 1.0, 8)
arc(d, (0, 0), 8, 0, 1.0, 'θ')
d.point(pt(4 * b, 0), 'A', 'bd', 1.4); d.point((0, 0), 'B', 'bg', 1.6); d.texte(-1.6, -1.4, 'O', 'end')
d.save('M1_9_cor_img1', F)

# M1.2 (corrigé) : vue de dessus, base cylindrique
d = Dessin()
Rc, th = 22.0, .75
axes(d, -28, 38, -28, 36)
courbe(d, lambda t: (Rc * cos(t), Rc * sin(t)), 0, 2 * PI)
M = polaire(d, Rc, th, L=11, nom='M')
arc(d, (0, 0), 8, 0, th, 'θ')
d.texte(M[0] * .55 - 2.2, -(M[1] * .55) - 1.0, 'r')
d.save('M1_2_cor_img1', F)

# M1.6 (corrigé) : vitesse de A1 dans le triangle OA1A2
d = Dessin()
r6 = 30.0
A1, A2 = (r6, 0.0), (0.0, r6)
d.fil((0, 0), pt(*A1), pointille=True); d.fil((0, 0), pt(*A2), pointille=True)
d.fil(pt(*A1), pt(*A2), pointille=True)
vect(d, A1, (A1[0] - 11.3, 11.3), kc.PRUNE); nom_vecteur(d, (A1[0] - 11.3, 14.2), 'v')
d.fleche(pt(*A1), pt(r6 + 11, 0)); nom_vecteur(d, (r6 + 11, -4.6), 'u_r')
d.fleche(pt(*A1), pt(r6, 12)); nom_vecteur(d, (r6 + 3.6, 10), 'u_θ')
disque(d, A1); d.texte(r6 + .5, 4.6, 'A_1'); disque(d, A2); d.texte(-2.4, -r6 - .6, 'A_2', 'end')
disque(d, (0, 0), .7); d.texte(-1.4, 3.6, 'O', 'end')
d.save('M1_6_cor_img1', F)

planche(F, os.path.join(os.environ.get('TEMP', ICI), 'planche_M1.png'))
print('figures écrites')
