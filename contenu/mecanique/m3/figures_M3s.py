"""Schémas des exercices M3.17 et M3.19."""
import io, os

ICI = os.path.dirname(os.path.abspath(__file__))
# Les outils de tracé sont ceux des schémas du chapitre M9.
_source = io.open(os.path.join(ICI, '..', 'm9', 'figures_M9.py'), encoding='utf-8').read()
exec(_source.split('# M9.1 : ascenseur')[0])
F = os.path.join(ICI, 'figures')
colorer(globals(), vecteurs=('g',), materiels=('M',))


def poly(d, pts, couleur, ep=None):
    c = [pt(*q) for q in pts]
    d.brut(kc.poly(c, color=couleur, width=ep or kc.TC), *c)


# M3.17 : cercle tournant
d = Dessin()
R = 22.0
orbite(d, (0, 0), R)
ligne(d, (0, -R - 5), (0, R + 10), True)
th = .85
M = (R * sin(th), -R * cos(th))
ligne(d, (0, 0), M)
arc(d, (0, 0), 11, -PI / 2, -PI / 2 + th, 'θ', 3.0)
disque(d, M, 1.3); nom(d, M, 'M', 3.0, -.8, 'start')
disque(d, (0, 0), .6); nom(d, (0, 0), 'C', -2.6, 0, 'end')
rotation(d, (0, R + 6), 4.0, -2.6, .9)
d.texte(6.6, -(R + 6) + 1.0, 'Ω', 'start', kc.ORIENT)
pesanteur(d, R + 10, 12, 14)
d.save('M3_17_enon_img1', F)


def u(t, lam=2.0):
    return 1 - cos(t) - lam / 2 * sin(t) ** 2


def rebroussement(K, t_hors, t_dans):
    """Abscisse où u = K, entre un point hors de la courbe et un point de la courbe."""
    for _ in range(50):
        t = (t_hors + t_dans) / 2
        if u(t) > K:
            t_hors = t
        else:
            t_dans = t
    return t_dans


def branches(K, t0=-3.45, t1=3.45, n=4000):
    """Morceaux (θ, y ≥ 0) où u(θ) <= K, prolongés jusqu'aux points où y s'annule."""
    morceaux_, cur, prec = [], [], None
    for i in range(n + 1):
        t = t0 + (t1 - t0) * i / n
        e = 2 * (K - u(t))
        if e >= 0:
            if not cur and prec is not None:
                cur.append((rebroussement(K, prec, t), 0.0))
            cur.append((t, sqrt(e)))
        elif cur:
            cur.append((rebroussement(K, t, prec), 0.0))
            morceaux_.append(cur); cur = []
        prec = t
    if cur:
        morceaux_.append(cur)
    return morceaux_


# M3.17 : portrait de phase (mêmes échelles sur les deux axes)
d = Dessin()
S = 16.0
fx(d, (-60, 0), (62, 0)); nom(d, (62, 0), 'θ', 1.6, 2.6, 'start')
fx(d, (0, -42), (0, 43)); nom(d, (0, 43), ('dθ/dt', 'ω_o'), 2.0, 0, 'start')
for y in (-2, -1.5, -1, -.5, .5, 1, 1.5, 2):
    ligne(d, (-.8, y * S), (.8, y * S))
# graduations reportées hors des courbes : à gauche et en bas
ligne(d, (-62, -2 * S), (-62, 2 * S))
for y in (-2, -1, 0, 1, 2):
    ligne(d, (-62.8, y * S), (-62, y * S))
    nom(d, (-62, y * S), str(y).replace('-', '−'), -2.4, 0, 'end')
yb = -45.0
ligne(d, (-PI * S, yb), (PI * S, yb))
for deg in (-180, -120, -60, 0, 60, 120, 180):
    x = math.radians(deg) * S
    ligne(d, (x, yb - .8), (x, yb))
    nom(d, (x, yb), '%s°' % str(deg).replace('-', '−'), 0, -3.6)
for x in (-PI / 3 * S, PI / 3 * S):
    ligne(d, (x, yb), (x, 0), True)
for K, coul, ep in ((-.24, kc.ACIER, .25), (-.18, kc.ACIER, .25), (-.08, kc.ACIER, .25), (0.0, kc.VIEUX_ROSE, .4),
                    (.4, kc.ACIER, .25), (1.2, kc.ACIER, .25), (2.0, kc.VIEUX_ROSE, .4), (2.8, kc.ACIER, .25)):
    for m in branches(K):
        for s in (1, -1):
            poly(d, [(t * S, s * y * S) for t, y in m], coul, ep)
d.save('M3_17_enon_img2', F)

# M3.17, corrigé : u(θ)
d = Dessin()
Sx, Sy = 16.0, 14.0
fx(d, (-56, 0), (60, 0)); nom(d, (60, 0), 'θ', 1.6, 2.6, 'start')
fx(d, (0, -8), (0, 34)); nom(d, (0, 34), 'u', 1.6, 0, 'start')
for deg in (-180, -60, 60, 180):
    x = math.radians(deg) * Sx
    ligne(d, (x, -.8), (x, .8))
    nom(d, (x, 0), '%s°' % str(deg).replace('-', '−'), 0, 3.6)
poly(d, [(t * Sx, u(t) * Sy) for t in [-PI + 2 * PI * i / 300 for i in range(301)]], kc.ACIER)
ligne(d, (-PI / 3 * Sx, -Sy / 4), (PI / 3 * Sx, -Sy / 4), True)
ligne(d, (-PI * Sx, 2 * Sy), (PI * Sx, 2 * Sy), True)
nom(d, (PI / 3 * Sx, -Sy / 4), '−1/4', 2.0, -.4, 'start')
nom(d, (0, 2 * Sy), '2', -1.8, 2.0, 'end')
d.save('M3_17_cor_img1', F)


def morse(x):
    return (1 - math.exp(-x)) ** 2 - 1


# M3.19 : potentiel de Morse (abscisse : α(r − re), ordonnée : Ep/D)
for nom_fig, cor in (('M3_19_enon_img1', False), ('M3_19_cor_img1', True)):
    d = Dessin()
    Sx, Sy = (15.0, 24.0) if not cor else (26.0, 26.0)
    xmax = 4.2 if not cor else 2.4
    X0 = -1.5
    fx(d, (X0 * Sx, 0), ((xmax + .4) * Sx, 0)); nom(d, ((xmax + .4) * Sx, 0), 'r', 1.6, 2.6, 'start')
    fx(d, (X0 * Sx, -1.25 * Sy), (X0 * Sx, 1.25 * Sy)); nom(d, (X0 * Sx, 1.25 * Sy), 'E_p', 1.6, 0, 'start')
    nom(d, (X0 * Sx, 0), '0', -1.6, 0, 'end')
    xs = [-.82 + (xmax + .82) * i / 300 for i in range(301)]
    poly(d, [(x * Sx, morse(x) * Sy) for x in xs if morse(x) <= 1.2], kc.ACIER)
    ligne(d, (0, 0), (0, -Sy), True); nom(d, (0, 0), 'r_e', 0, 3.4)
    ligne(d, (X0 * Sx, -Sy), (0, -Sy), True); nom(d, (X0 * Sx, -Sy), '−D', -1.6, 0, 'end')
    disque(d, (0, -Sy), .7)
    if cor:
        poly(d, [(x * Sx, (x * x - 1) * Sy) for x in [-.95 + 2.3 * i / 150 for i in range(151)]], kc.VIEUX_ROSE)
        nom_c = lambda p, s, c, a: d.texte(p[0], -p[1], s, a, c)
        nom_c((1.25 * Sx, .75 * Sy), '`parabole`', kc.VIEUX_ROSE, 'end')
        nom_c((2.0 * Sx, -.42 * Sy), '`Morse`', kc.ACIER, 'middle')
    d.save(nom_fig, F)
print('figures écrites')
