"""Schémas des exercices M7.14 et M7.15."""
import io, os

ICI = os.path.dirname(os.path.abspath(__file__))
# Les outils de tracé sont ceux des schémas du chapitre M9.
_source = io.open(os.path.join(ICI, '..', 'm9', 'figures_M9.py'), encoding='utf-8').read()
exec(_source.split('# M9.1 : ascenseur')[0])
F = os.path.join(ICI, 'figures')
colorer(globals(), trajectoires=True, vecteurs=('F',), vitesses=('v',), materiels=())


def poly(d, pts, couleur, ep=None):
    c = [pt(*q) for q in pts]
    d.brut(kc.poly(c, color=couleur, width=ep or kc.TC), *c)


def pointilles(d, pts):
    for i in range(0, len(pts) - 1, 2):
        ligne(d, pts[i], pts[i + 1])


def cercle_pts(o, r, a0, a1, n=120):
    return [(o[0] + r * cos(a0 + (a1 - a0) * i / n), o[1] + r * sin(a0 + (a1 - a0) * i / n)) for i in range(n + 1)]


# M7.14 : les deux orbites à l'échelle
d = Dessin()
r1, r2, rT, r = 11.0, 42.16, 7.0, 24.0
r1, r2, rT, r = [x * 1.0 for x in (r1, r2, rT, r)]
astre(d, (0, 0), rT)
poly(d, cercle_pts((0, 0), r1, 0, 2 * PI), kc.ACIER, .25)
poly(d, cercle_pts((0, 0), r2, 0, 2 * PI), kc.ACIER, .25)
pointilles(d, cercle_pts((0, 0), r, 0, 2 * PI, 90))
a = .9
S = (r * cos(a), r * sin(a))
ligne(d, (0, 0), S, True)
nom(d, (S[0] * .62, S[1] * .62), 'r', 2.2, -.8, 'start')
disque(d, S, 1.2)
t = (-sin(a), cos(a))
vect(d, S, (S[0] + 14 * t[0], S[1] + 14 * t[1])); nom_vecteur(d, (S[0] + 14 * t[0], S[1] + 14 * t[1]), 'F', -2.4, 1.4, 'end')
for rr, ang, nm in ((r1, -2.5, 'r_1'), (r2, -.55, 'r_2')):
    q = (rr * cos(ang), rr * sin(ang))
    vect(d, (0, 0), q, kc.ORANGE)
    k_ = .72 if nm == 'r_2' else 1.0
    d.texte(q[0] * k_ + (2.0 if nm == 'r_2' else -1.6), -(q[1] * k_) + (-.6 if nm == 'r_2' else 3.4), nm,
            'start' if nm == 'r_2' else 'end', kc.ORANGE)
nom(d, (0, 0), '`Terre`', 0, 9.0)
d.save('M7_14_enon_img1', F)

# M7.15, énoncé : ellipse de transfert (à l'échelle)
d = Dessin()
RT, RM = 30.0, 45.69
astre(d, (0, 0), 3.0); nom(d, (0, 0), 'S', 0, 4.6)
poly(d, cercle_pts((0, 0), RT, 0, 2 * PI), kc.ACIER, .25)
poly(d, cercle_pts((0, 0), RM, 0, 2 * PI), kc.ACIER, .25)
am = (RT + RM) / 2; c = (RM - RT) / 2; bm = math.sqrt(am * am - c * c)
ell = [(c * -1 + am * cos(t), bm * sin(t)) for t in [PI * i / 120 for i in range(121)]]
# périhélie à droite (Terre au départ), aphélie à gauche (Mars à l'arrivée)
ell = [(-c + am * cos(t), bm * sin(t)) for t in [PI * i / 120 for i in range(121)]]
poly(d, ell, kc.VIEUX_ROSE, .5)
vect(d, ell[55], ell[61], kc.VIEUX_ROSE)
disque(d, (RT, 0), 1.4); disque(d, (-RM, 0), 1.4)
nom(d, (RT, 0), '`Terre au départ`', -1.0, -7.0, 'end')
nom(d, (-RM, 0), '`Mars à l’arrivée`', -2.6, 2.6, 'end')
ligne(d, (-RM, 0), (RT, 0), True)
d.save('M7_15_enon_img1', F)

# M7.15, corrigé : approche hyperbolique de Mars (unité : 1000 km)
d = Dessin()
u = 2.3
rp, mu, vi = 3.690, 4.283e13, 2648.0
a = mu / vi ** 2 / 1e6
e = 1 + rp / a
p = a * (e * e - 1)
tmax = math.acos(-1 / e)


def hyp(t):
    rr = p / (1 + e * cos(t))
    return (rr * cos(t) * u, rr * sin(t) * u)


t0, t1 = -.91 * tmax, .72 * tmax
ts = [t0 + (t1 - t0) * i / 300 for i in range(301)]
poly(d, [hyp(t) for t in ts], kc.VIEUX_ROSE, .5)
astre(d, (0, 0), 3.39 * u)
nom(d, (0, 3.39 * u), '`Mars`', 0, 2.8)
# la sonde parcourt l'hyperbole dans le sens des t croissants
vect(d, hyp(ts[50]), hyp(ts[62]), kc.VIEUX_ROSE)
# asymptote d'arrivée : passe par le centre de l'hyperbole (à a e du foyer)
C = (a * e * u, 0.0)
dirv = (cos(-tmax), sin(-tmax))
A0 = (C[0] - 7 * u * dirv[0], C[1] - 7 * u * dirv[1])
A1 = (C[0] + 27 * u * dirv[0], C[1] + 27 * u * dirv[1])
ligne(d, A0, A1, True)
nom(d, A1, '`asymptote`', 2.4, .6, 'start')
s_ = -(C[0] * dirv[0] + C[1] * dirv[1])
H = (C[0] + s_ * dirv[0], C[1] + s_ * dirv[1])
vect(d, (0, 0), H, kc.ORANGE); d.texte(H[0] * .75 + 1.8, -(H[1] * .75) - .6, 'b', 'start', kc.ORANGE)
ligne(d, (0, 0), (rp * u, 0), True)
disque(d, (rp * u, 0), .7)
nom(d, (rp * u, 0), 'r_p', 2.2, 0, 'start')
d.save('M7_15_cor_img1', F)
print('figures écrites', H, math.hypot(*H) / u)
