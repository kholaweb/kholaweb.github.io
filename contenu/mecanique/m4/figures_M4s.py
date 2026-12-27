"""Schémas des exercices M4.9 et M4.12."""
import io, os

ICI = os.path.dirname(os.path.abspath(__file__))
# Les outils de tracé sont ceux des schémas du chapitre M9.
_source = io.open(os.path.join(ICI, '..', 'm9', 'figures_M9.py'), encoding='utf-8').read()
exec(_source.split('# M9.1 : ascenseur')[0])
F = os.path.join(ICI, 'figures')
colorer(globals(), vecteurs=('g',), materiels=())


def poly(d, pts, couleur, ep=None):
    c = [pt(*q) for q in pts]
    d.brut(kc.poly(c, color=couleur, width=ep or kc.TC), *c)


# M4.9 : trois états de la catapulte
d = Dessin()
hachures(d, -2, 84, 0)
fx(d, (-4, 0), (-4, 48)); nom(d, (-4, 48), 'z', -2.4, -1.0, 'end')
y0, y1, y2 = 32, 24, 13
for x, ys, objet, titre in ((14, y0, False, 'longueur à vide'), (42, y1, True, 'équilibre'), (70, y2, True, 'lâcher')):
    ressort(d, (x, 0), (x, ys), 8, 2.4)
    rect(d, x - 8, ys, x + 8, ys + 2.4)
    if objet:
        disque(d, (x, ys + 3.75), 1.7); nom(d, (x, ys + 3.75), 'A', 3.6, .2, 'start')
    d.texte(x, 6.6, '`%s`' % titre, 'middle')
ligne(d, (-4, y0), (80, y0), True)
ligne(d, (28, y1), (56, y1), True); ligne(d, (56, y2), (80, y2), True)
nom(d, (-4, y0), '0', -2.0, 0, 'end')
ligne(d, (-4, y1), (28, y1), True); ligne(d, (-4, y2), (56, y2), True)
nom(d, (-4, y1), '−d', -2.0, 0, 'end'); nom(d, (-4, y2), '−d − b', -2.0, 0, 'end')
pesanteur(d, 88, 40, 12)
d.save('M4_9_enon_img1', F)

# M4.12 : enregistrement x(t)
x0, a, tau = 10.0, 0.8, .25


def arche(n):
    """n-ième demi-oscillation : centre, abscisse initiale."""
    c = a if n % 2 == 0 else -a
    xn = (-1) ** n * (x0 - 2 * n * a)
    return c, xn


def x_de(t):
    n = int(t / tau)
    if n >= 6:
        return (x0 - 12 * a)
    c, xn = arche(n)
    return c + (xn - c) * math.cos(math.pi * (t - n * tau) / tau)


d = Dessin()
St, Sx = 48.0, 2.6
for i in range(1, 9):
    d.brut(kc.line(pt(i * tau * St, -11 * Sx), pt(i * tau * St, 11 * Sx), color='#c8c8c8', width=.15),
           pt(i * tau * St, -11 * Sx), pt(i * tau * St, 11 * Sx))
for c in range(-10, 11, 2):
    d.brut(kc.line(pt(0, c * Sx), pt(2.0 * St, c * Sx), color='#c8c8c8', width=.15),
           pt(0, c * Sx), pt(2.0 * St, c * Sx))
fx(d, (0, 0), (2.1 * St, 0)); nom(d, (2.1 * St, 0), 't `(s)`', 1.6, 0, 'start')
fx(d, (0, -11 * Sx), (0, 12.6 * Sx)); nom(d, (0, 12.6 * Sx), 'x `(cm)`', 1.6, 0, 'start')
for c in (-8, -4, 0, 4, 8):
    nom(d, (0, c * Sx), str(c).replace('-', '−'), -1.6, 0, 'end')
for i, s in ((2, '0,50'), (4, '1,00'), (6, '1,50'), (8, '2,00')):
    ligne(d, (i * tau * St, -.8), (i * tau * St, .8))
    d.texte(i * tau * St, 11 * Sx + 5.0, '`%s`' % s, 'middle')
poly(d, [(t * St, x_de(t) * Sx) for t in [2.0 * i / 800 for i in range(801)]], kc.ACIER)
for n, s, dy in ((0, '10,0', 2.6), (1, '−8,4', -2.8), (2, '6,8', 2.6), (3, '−5,2', -2.8)):
    q = (n * tau * St, arche(n)[1] * Sx)
    disque(d, q, .6)
    nom(d, q, '`%s`' % s, 1.4 if n == 0 else 0, dy, 'start' if n == 0 else 'middle')
d.save('M4_12_enon_img1', F)

# M4.12, corrigé : portrait de phase
d = Dessin()
S = 4.0
fx(d, (-11 * S, 0), (13 * S, 0)); nom(d, (13 * S, 0), 'x `(cm)`', 1.6, 2.6, 'start')
fx(d, (0, -11 * S), (0, 10 * S)); nom(d, (0, 10 * S), ('dx/dt', 'ω_o'), 2.0, 0, 'start')
for n in range(6):
    c, xn = arche(n)
    R = abs(xn - c)
    s = -1 if n % 2 == 0 else 1
    pts = [((c + (xn - c) * math.cos(math.pi * i / 60)) * S, s * R * math.sin(math.pi * i / 60) * S) for i in range(61)]
    poly(d, pts, kc.ACIER)
    if n < 3:
        vect(d, pts[28], pts[33], kc.ACIER)
ligne(d, (-a * S, -.1), (-a * S, .1))
poly(d, [(-a * S, 0), (a * S, 0)], kc.VIEUX_ROSE, 1.0)
disque(d, (x0 * S, 0), .8); disque(d, ((x0 - 12 * a) * S, 0), .6)
nom(d, (x0 * S, 0), 'x_o', 1.4, 2.6, 'start')
for c in (-a, a):
    ligne(d, (c * S, -1.0), (c * S, 1.0))
nom(d, (a * S, 0), 'a', .2, -3.4); nom(d, (-a * S, 0), '−a', -.8, -3.4)
d.save('M4_12_cor_img1', F)
print('figures écrites')
