"""Schéma de l'exercice M5.6."""
import io, os

ICI = os.path.dirname(os.path.abspath(__file__))
# Les outils de tracé sont ceux des schémas du chapitre M9.
_source = io.open(os.path.join(ICI, '..', 'm9', 'figures_M9.py'), encoding='utf-8').read()
exec(_source.split('# M9.1 : ascenseur')[0])
F = os.path.join(ICI, 'figures')
colorer(globals(), vecteurs=('g',), materiels=('m',))

d = Dessin()
th, L = .50, 36.0
O = (0, 0)
M = (L * sin(th), L * cos(th))
hachures(d, -12, 12, -10)
rect(d, -1.0, -10, 1.0, 0)
nom(d, (-1.0, -5), '`lame élastique`', -2.2, 0, 'end')
ligne(d, O, (0, L + 6), True)
barre(d, O, M)
disque(d, M, 1.6); nom(d, M, 'm', 3.4, .4, 'start')
disque(d, O, .7); nom(d, O, 'O', -2.6, 1.0, 'end')
arc(d, O, 17, PI / 2, PI / 2 - th, 'θ', 3.2)
nom(d, (M[0] / 2, M[1] / 2), 'L', 3.0, -.6, 'start')
pesanteur(d, L * sin(th) + 14, 30, 13)
d.save('M5_6_enon_img1', F)
print('figures écrites')
