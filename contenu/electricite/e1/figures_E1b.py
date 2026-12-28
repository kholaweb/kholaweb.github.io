"""Figures des exercices E1.12 et E1.14.  py contenu/electricite/e1/figures_E1b.py"""
import os, sys
ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(ICI, '..', '..', '..', 'scripts'))
sys.dont_write_bytecode = True
from schemas import Dessin, planche   # noqa: E402
from kholor_svg import circle, CR   # noqa: E402

F = os.path.join(ICI, 'figures')


# ── E1.12 : le pont
def pont(haut_droite, bas_droite):
    d = Dessin()
    T, A, B, N = (50.0, 0.0), (30.0, 20.0), (70.0, 20.0), (50.0, 40.0)
    d.res(T, A, 'R', 'g')
    d.res(B, T, haut_droite, 'd')
    d.res(N, A, 'R', 'g')
    d.res(B, N, bas_droite, 'd')
    d.fil(T, (12.0, 0.0))
    d.tension((12.0, 40.0), (12.0, 0.0), 'E', 'g')
    d.fil((12.0, 40.0), N)
    d.fleche((33.0, 20.0), (67.0, 20.0), 'u', 'h')
    d.noeud(T); d.noeud(N)
    d.point(A, 'A', 'g'); d.point(B, 'B', 'd')
    return d


pont('R', 'R(1+α)').save('E1_12_enon_img1', F)
pont('R(1-α)', 'R(1+α)').save('E1_12_cor_img1', F)


# ── E1.14 : les deux montages
def appareil(d, c, lettre):
    d.brut(circle(c, CR), (c[0] - CR, c[1] - CR), (c[0] + CR, c[1] + CR))
    d.texte(c[0], c[1] + 1.3, '`%s`' % lettre)


def montage(d, x0, longue, repere):
    y, yv = 22.0, 6.0
    xa, xr1, xr2 = x0 + 13.0, x0 + 24.0, x0 + 44.0
    g = x0 + (4.0 if longue else 21.0)        # départ de la branche du voltmètre
    dr = x0 + 49.0
    d.fil((x0, y), (xa - CR, y))
    appareil(d, (xa, y), 'A')
    d.fil((xa + CR, y), (xr1, y))
    d.res((xr1, y), (xr2, y))
    d.texte((xr1 + xr2) / 2, y - 3.0, 'R')
    d.fil((xr2, y), (x0 + 56.0, y))
    xv = (g + dr) / 2
    d.fil((g, y), (g, yv), (xv - CR, yv))
    appareil(d, (xv, yv), 'V')
    d.fil((xv + CR, yv), (dr, yv), (dr, y))
    d.noeud((g, y)); d.noeud((dr, y))
    # courants
    d.courant((xa + CR, y), (xr1 - (1.0 if longue else 3.0), y), None)
    d.texte(xa + CR + 2.6, y + 4.4, 'i_A')
    d.courant((xr2, y), (dr, y), None)
    d.texte((xr2 + dr) / 2 + .6, y - 2.0, 'i')
    if longue:
        d.courant((xv + CR, yv), (dr, yv), None)
        d.texte(xv + CR + 5.0, yv + 4.4, 'i_V')
    else:
        d.courant((g, y), (g, yv + 4.0), None)
        d.texte(g - 1.6, (y + yv) / 2 + 1.0, 'i_V', 'end')
    # tensions : flèches opposées aux courants
    d.fleche((xr2 + 1.0, y + 6.0), (xr1 - 1.0, y + 6.0), None)
    d.texte((xr1 + xr2) / 2, y + 10.0, 'u')
    d.fleche((xv + 8.0, yv - 5.6), (xv - 8.0, yv - 5.6), None)
    d.texte(xv, yv - 7.2, 'u_V')
    d.texte(x0 + 28.0, y + 17.0, '`%s`' % repere)


d = Dessin()
montage(d, 0.0, False, '(a)')
montage(d, 68.0, True, '(b)')
d.save('E1_14_enon_img1', F)

if __name__ == '__main__':
    planche(F, os.path.join(os.environ['TEMP'], 'planche_E1b.png'), 'E1_1')
