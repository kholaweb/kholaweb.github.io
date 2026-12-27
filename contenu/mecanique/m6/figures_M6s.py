"""Schémas de l'exercice M6.10."""
import io, os

ICI = os.path.dirname(os.path.abspath(__file__))
# Les outils de tracé sont ceux des schémas du chapitre M9.
_source = io.open(os.path.join(ICI, '..', 'm9', 'figures_M9.py'), encoding='utf-8').read()
exec(_source.split('# M9.1 : ascenseur')[0])
F = os.path.join(ICI, 'figures')
colorer(globals(), vecteurs=('F', 'F′'), materiels=('m',))

# énoncé : vue de dessus (angle agrandi)
d = Dessin()
th, h, r = .27, 34.0, 18.0
u = (cos(th), sin(th)); n = (-sin(th), cos(th))
A = (h * u[0], h * u[1]); B = (-A[0], -A[1])
GA = (A[0] + r * n[0], A[1] + r * n[1]); GB = (-GA[0], -GA[1])
ligne(d, (-h - 8, 0), (h + 12, 0), True)
barre(d, B, A)
for G in (GA, GB):
    cercle(d, G, 7.0, plein=True)
    nom(d, G, 'M', 0, 0)
disque(d, A, 1.7); disque(d, B, 1.7)
nom(d, A, 'm', 3.6, -1.6, 'start'); nom(d, B, 'm', -3.6, 1.6, 'end')
disque(d, (0, 0), .8); nom(d, (0, 0), 'O', -1.0, 3.4, 'end')
arc(d, (0, 0), 22, 0, th, 'θ', 3.4)
ligne(d, A, (A[0] + (r - 7.0) * n[0], A[1] + (r - 7.0) * n[1]), True)
nom(d, (A[0] + .32 * r * n[0], A[1] + .32 * r * n[1]), 'r', -2.4, 0, 'end')
d.texte(-h - 2, -22, '`vue de dessus`', 'middle')
cercle(d, (12, -20), 2.2); disque(d, (12, -20), .5); nom(d, (12, -20), 'z', 4.0, 0, 'start')
d.save('M6_10_enon_img1', F)

# corrigé : attraction directe et attraction croisée
d = Dessin()
h, r = 32.0, 22.0
A, B, G = (h, 0), (-h, 0), (h, r)
barre(d, B, A)
cercle(d, G, 6.0, plein=True); nom(d, G, 'M', 0, 0)
disque(d, A, 1.7); disque(d, B, 1.7)
nom(d, A, 'm', 3.6, -1.6, 'start'); nom(d, B, 'm', -3.6, -1.6, 'end')
disque(d, (0, 0), .8); nom(d, (0, 0), 'O', 0, -3.6)
u_ = 1 - 6.0 / math.hypot(2 * h, r)
ligne(d, B, (-h + 2 * h * u_, r * u_), True); ligne(d, A, (h, r - 6), True)
vect(d, A, (h, 12)); nom_vecteur(d, (h, 8), 'F', 3.2, 0, 'start')
k_ = 15.0 / math.hypot(2 * h, r)
Fp = (-h + 2 * h * k_, r * k_)
vect(d, B, Fp); nom_vecteur(d, Fp, 'F′', 1.4, -3.6, 'start')
vect(d, B, (-h, Fp[1]), kc.ACIER)
ligne(d, Fp, (-h, Fp[1]), True)
nom(d, (h, 14), 'r', 3.0, 0, 'start')
cote(d, (-h, -9), (h, -9), 'l', 'b')
d.save('M6_10_cor_img1', F)
print('figures écrites')
