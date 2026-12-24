"""Outils communs aux schémas d'électronique : cycle à hystérésis et chronogrammes."""
import os, sys
ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(ICI, '..', '..', 'scripts'))
from schemas import Dessin, planche, line, head, arrow, COURBES   # noqa: E402,F401


def aller(d, a, b, t=.5):
    """Pointe qui marque le sens de parcours sur le segment [ab], en rouge."""
    dx, dy = b[0] - a[0], b[1] - a[1]
    n = (dx * dx + dy * dy) ** .5
    u = (dx / n, dy / n)
    tip = (a[0] + dx * t + u[0] * 1.2, a[1] + dy * t + u[1] * 1.2)
    d.brut(head(tip, u, COURBES[0], 2.6, 1.8), (tip[0] - 2.6, tip[1] - 1.4), (tip[0] + 1, tip[1] + 1.4))


def trait(d, *pts):
    for a, b in zip(pts, pts[1:]):
        d.brut(line(a, b, color=COURBES[0], width=.3), a, b)


def cycle_inverseur(nom_x, nom_y, seuil, moins_seuil, nom):
    """Cycle d'un comparateur inverseur à hystérésis."""
    d = Dessin()
    d.brut(arrow((-34, 0), (36, 0)), (-34, 0), (36, 0))
    d.brut(arrow((0, 22), (0, -23)), (0, 22), (0, -23))
    d.texte(36, 3.8, nom_x, 'end'); d.texte(1.8, -21, nom_y, 'start')
    s, v = 16, 14
    trait(d, (-30, -v), (s, -v), (s, v), (30, v))
    trait(d, (s, v), (-s, v), (-s, -v))
    aller(d, (-s, -v), (s, -v), .72); aller(d, (s, -v), (s, v), .3)
    aller(d, (s, v), (-s, v), .72); aller(d, (-s, v), (-s, -v), .3)
    d.texte(s + 1.6, 3.8, seuil, 'start'); d.texte(-s - 1.6, 3.8, moins_seuil, 'end')
    d.texte(-1.6, -v - 1.6, nom, 'end'); d.texte(1.6, v + 4.2, ('-' + nom) if isinstance(nom, str) else nom, 'start')
    return d


def chrono(d, oy, h, T, x_max, courbe, nom, niveaux=(), rappels=(), graduations=(), nom_t='t'):
    """Un chronogramme : axe à l'ordonnée oy, demi-hauteur h (mm) pour la valeur 1,
    T millimètres par unité de temps."""
    d.brut(arrow((0, oy), (x_max * T + 5, oy)), (0, oy), (x_max * T + 5, oy))
    d.brut(arrow((0, oy + h + 3), (0, oy - h - 5)), (0, oy + h + 3), (0, oy - h - 5))
    d.texte(x_max * T + 5, oy + 3.8, nom_t, 'end'); d.texte(1.8, oy - h - 3, nom, 'start')
    pts = [(x * T, oy - y * h) for x, y in courbe]
    trait(d, *pts)
    for val, s in niveaux:
        d.fil((-.7, oy - val * h), (.7, oy - val * h))
        d.texte(-1.6, oy - val * h + 1.1, s, 'end')
    for t, val in rappels:
        d.fil((t * T, oy), (t * T, oy - val * h), pointille=True)
    for t, s in graduations:
        d.fil((t * T, oy - .7), (t * T, oy + .7))
        d.texte(t * T + 1.0, oy + 4.2, s, 'start')
