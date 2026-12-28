# -*- coding: utf-8 -*-
"""Couleurs de la charte des livres Kholor (schemas_svg.md) sur les figures des pages.

Le noir porte la construction ; une couleur par catégorie d'objets étudiés. Un script
de figures appelle, après ses propres outils :

    from couleurs import colorer
    colorer(globals())

Règle des angles (auteur, 25 décembre 2026) : l'arc va de la direction fixe (a0) vers
l'élément repéré (a1), où se place la pointe.
"""
import math

import kholor_svg as k
import schemas

EP = .25                                  # trait d'un vecteur étudié
GRECS = {'ω': '\U0001D714', 'γ': '\U0001D6FE', 'σ': '\U0001D70E', 'μ': '\U0001D707',
         'λ': '\U0001D706', 'τ': '\U0001D70F', 'ρ': '\U0001D70C'}
UNITAIRES = ('u', 'e', 'n', 't', 'k')     # vecteurs de base et unitaires : noirs


def decoupe(nom):
    """« v_o » -> (« v », « o ») ; « u_{θ} » -> (« u », « θ »)."""
    base, _, indice = nom.partition('_')
    return base, indice.strip('{}.`')


def nom_fleche(d, x, y, nom, couleur, anchor='middle'):
    """Lettre surmontée d'une flèche, dans la couleur du vecteur ; (x, y) en repère SVG."""
    base, indice = decoupe(nom)
    base = base.strip('`')
    prime = base.endswith("'")
    if prime:
        base = base[:-1] + '′'
    grec = base in GRECS or (len(base) == 1 and not base.isascii())
    lettre = GRECS.get(base, base)
    sub = ''.join(GRECS.get(c, c) for c in indice).replace('θ', '\U0001D703') or None
    it = not grec
    coord = sub in ('x', 'y', 'z', 'X', 'Y', 'Z') or (lettre in ('u', 'e') and sub == 'r')  # coordonnée : indice en italique
    w = k._width(lettre, 'i' if it else 'r', k.FS) + (k._width(sub, 'i' if coord else 'r', k.FSS) if sub else 0)
    x0 = x - (w / 2 if anchor == 'middle' else w if anchor == 'end' else 0)
    d.brut(k.vlabel(x0, y, lettre, sub, color=couleur, it=it, sub_it=coord), (x0 - .4, y - 4.4), (x0 + w + .4, y + 1.6))


class DessinCouleur(schemas.Dessin):
    # lettres reconnues comme noms de vecteurs ; chaque script peut les ajuster
    vitesses = ('v', 'V')
    vecteurs = ('a', 'g', 'F', 'f', 'R', 'T', 'N', 'P', 'p', 'γ', 'ω', 'Ω', 'Γ', 'J', 'L', 'σ')
    champs = ('B', 'E')
    unitaires = UNITAIRES
    materiels = ('M', 'm', 'M_1', 'M_2', 'm_1', 'm_2', "M'")

    def couleur_de(self, nom):
        if not isinstance(nom, str):
            return None
        base = decoupe(nom)[0].strip("`'′")
        if base in self.vitesses:
            return k.PRUNE
        if base in self.champs:
            return k.ACIER
        if base in self.vecteurs:
            return k.VIEUX_ROSE
        return None

    def fleche(self, a, b, nom=None, cote=None, couleur=None):
        couleur = couleur or self.couleur_de(nom)
        unitaire = isinstance(nom, str) and decoupe(nom)[0].strip("`'′") in self.unitaires
        if not couleur and not unitaire:
            return super().fleche(a, b, nom, cote)
        c, u, n, cote = self._repere(a, b, cote)
        if couleur:
            self.brut(k.arrow(a, b, color=couleur, width=EP), a, b)
        else:
            self.brut(k.arrow(a, b), a, b)
        if nom is None:
            return
        vx, vy = schemas.VECT[cote]
        x, y = c[0] + vx * 1.6, c[1] + vy * 1.6
        anchor = 'start' if vx > 0 else 'end' if vx < 0 else 'middle'
        y += -.3 if vy < 0 else 4.6 if vy > 0 else 1.1
        nom_fleche(self, x, y, nom, couleur or '#000', anchor)

    def point(self, p, nom=None, cote='h', ecart=1.6):
        if nom in self.materiels:
            self.brut(k.point_materiel(p, 2.0), (p[0] - 1, p[1] - 1), (p[0] + 1, p[1] + 1))
            self.etiquette(p, nom, cote, max(ecart, 2.0))
        else:
            super().point(p, nom, cote, ecart)


def colorer(g, trajectoires=False, **listes):
    """Remplace les outils d'un script (repère à ordonnées vers le haut) par leur version
    en couleur. listes : vitesses, vecteurs, champs, materiels. trajectoires : les courbes
    de la première couleur sont des trajectoires (bleu acier) et non des graphes."""
    classe = type('Dessin', (DessinCouleur,), {cle: tuple(v) for cle, v in listes.items()})
    g['Dessin'] = classe
    g['kc'] = k
    pi = math.pi
    cos, sin = math.cos, math.sin

    def pt(x, y):
        return (x, -y)

    def fond(d, svg):
        d.corps.insert(0, svg)

    def disque(d, p, r=1.3):
        """r >= 1,2 : point matériel ; sinon point géométrique."""
        q = pt(*p)
        svg = k.point_materiel(q, min(2 * r, 2.7)) if r >= 1.2 else k.point(q, 2 * r)
        d.brut(svg, pt(p[0] - r, p[1] - r), pt(p[0] + r, p[1] + r))

    def cercle(d, o, r, ry=None, plein=False):
        ry = r if ry is None else ry
        if plein:
            fond(d, k.ellipse(pt(*o), r, ry, color='none', fill=k.FOND_SOLIDE))
        d.brut(k.ellipse(pt(*o), r, ry, color=k.PRUNE, width=k.TS),
               pt(o[0] - r, o[1] - ry), pt(o[0] + r, o[1] + ry))

    def barre(d, p, q):
        d.brut(k.line(pt(*p), pt(*q), color=k.PRUNE, width=.8), pt(*p), pt(*q))

    def guide(d, a, b):
        d.brut(k.line(pt(*a), pt(*b), color=k.PRUNE, width=k.TS), pt(*a), pt(*b))

    def solide(d, *coins):
        """Contour prune et fond pâle d'un polygone."""
        c = [pt(*q) for q in coins]
        fond(d, k.poly(c, color='none', closed=True, fill=k.FOND_SOLIDE))
        d.brut(k.poly(c, color=k.PRUNE, width=k.TS, closed=True), *c)

    def rect(d, x0, y0, x1, y1):
        solide(d, (x0, y0), (x1, y0), (x1, y1), (x0, y1))

    def nom(d, p, s, dx=0.0, dy=0.0, ancre='middle', couleur='#000'):
        d.texte(p[0] + dx, -(p[1] + dy) + 1.1, s, ancre, couleur)

    def nom_vecteur(d, p, s, dx=0.0, dy=0.0, ancre='middle', couleur=None):
        nom_fleche(d, p[0] + dx, -(p[1] + dy) + 1.1, s, couleur or d.couleur_de(s) or '#000', ancre)

    def vect(d, p, q, couleur=k.VIEUX_ROSE):
        d.brut(k.arrow(pt(*p), pt(*q), color=couleur, width=EP), pt(*p), pt(*q))

    def longueur(d, p, q):
        vect(d, p, q, k.ORANGE)

    def pesanteur(d, x, y, h=10):
        vect(d, (x, y), (x, y - h))
        nom_vecteur(d, (x, y - h / 2), 'g', dx=1.6, ancre='start')

    def echantillons(o, r, a0, a1):
        return [pt(o[0] + r * cos(a0 + (a1 - a0) * i / 12), o[1] + r * sin(a0 + (a1 - a0) * i / 12))
                for i in range(13)]

    def arc(d, o, r, a0, a1, nom_=None, ecart=1.8, pointe=True):
        """Angle étudié : de la direction fixe a0 vers a1, où se place la pointe.
        pointe=False : angle d'un solide ou angle non orienté."""
        fleche = pointe and r * abs(a1 - a0) > 2.6      # arc trop court pour porter une pointe
        d.brut(k.arc(pt(*o), r, math.degrees(a0), math.degrees(a1), color=k.ORANGE, width=.25,
                     fleche=fleche), *echantillons(o, r, a0, a1))
        if nom_:
            m = (a0 + a1) / 2
            d.texte(o[0] + (r + ecart) * cos(m), -(o[1] + (r + ecart) * sin(m)) + 1.1, nom_,
                    'middle', k.ORANGE)

    def rotation(d, o, r, a0, a1):
        d.brut(k.arc(pt(*o), r, math.degrees(a0), math.degrees(a1), color=k.ORIENT, width=.3,
                     fleche=True), *echantillons(o, r, a0, a1))

    def trajectoire(d, pts):
        """Trajectoire : points (x, y), ordonnées vers le haut."""
        c = [pt(*q) for q in pts]
        d.brut(k.poly(c, color=k.ACIER, width=k.TC), *c)

    def astre(d, o, r):
        fond(d, k.circle(pt(*o), r, color='none', fill=k.FOND_ASTRE))
        d.brut(k.circle(pt(*o), r, color=k.PRUNE, width=k.TS), pt(o[0] - r, o[1] - r), pt(o[0] + r, o[1] + r))

    def orbite(d, o, r):
        d.brut(k.circle(pt(*o), r, color=k.ACIER, width=k.TC), pt(o[0] - r, o[1] - r), pt(o[0] + r, o[1] + r))

    # ---- optique : rayons bleu acier, verres et miroirs prune, objets et images vieux rose
    def rayon_trait(d, a, b, pointille=False):
        d.brut(k.line(pt(*a), pt(*b), dashed=pointille, color=k.ACIER, width=.25), pt(*a), pt(*b))

    def rayon_tete(d, a, b):
        d.brut(k.arrow(pt(*a), pt(*b), color=k.ACIER, width=.25), pt(*a), pt(*b))

    def rayon(d, p, q, t=.55, pointille=False):
        """Portion de rayon de p à q, avec la flèche de son sens de parcours."""
        if pointille:
            rayon_trait(d, p, q, True)
        else:
            m = (p[0] + t * (q[0] - p[0]), p[1] + t * (q[1] - p[1]))
            rayon_tete(d, p, m)
            rayon_trait(d, m, q)

    def composant(d, a, b, epais=None):
        d.brut(k.line(pt(*a), pt(*b), color=k.PRUNE, width=epais or k.TS), pt(*a), pt(*b))

    def composant_fleche(d, a, b):
        d.brut(k.arrow(pt(*a), pt(*b), color=k.PRUNE, width=k.TS), pt(*a), pt(*b))

    def verre(d, *coins):
        """Fond pâle d'un verre, sans contour."""
        fond(d, k.poly([pt(*q) for q in coins], color='none', closed=True, fill=k.FOND_SOLIDE))

    def virtuel(d, a, b):
        """Objet ou image virtuels : tirets vieux rose."""
        d.brut(k.line(pt(*a), pt(*b), dashed=True, color=k.VIEUX_ROSE, width=.3), pt(*a), pt(*b))

    g.update(rayon=rayon, rayon_trait=rayon_trait, rayon_tete=rayon_tete, composant=composant,
             composant_fleche=composant_fleche, verre=verre, virtuel=virtuel)

    # ---- thermodynamique : liquides bleu acier, transformations dans la couleur de la courbe
    def surface(d, a, b):
        """Surface libre d'un liquide."""
        d.brut(k.line(pt(*a), pt(*b), color=k.ACIER, width=.25), pt(*a), pt(*b))

    def liquide(d, *coins):
        c = [pt(*q) for q in coins]
        fond(d, k.poly(c, color='none', closed=True, fill=k.FOND_ASTRE))
        d.brut(k.poly(c, color=k.ACIER, width=.25, closed=True), *c)

    def transformation(d, a, b):
        """Segment d'un diagramme, dans la couleur de la courbe."""
        d.brut(k.line(pt(*a), pt(*b), color=k.COURBES[0], width=k.TC), pt(*a), pt(*b))

    def fleche_courbe(d, a, b):
        d.brut(k.arrow(pt(*a), pt(*b), color=k.COURBES[0], width=k.TC), pt(*a), pt(*b))

    g.update(surface=surface, liquide=liquide, transformation=transformation, fleche_courbe=fleche_courbe)

    trace0 = g.get('trace')

    def trace(d, pts, couleur=0):
        """Points en repère SVG (ordonnées vers le bas)."""
        if couleur == 'acier' or (trajectoires and couleur == 0):
            d.brut(k.poly(pts, color=k.ACIER, width=k.TC), *pts)
        else:
            trace0(d, pts, couleur)

    arc_pts0 = g.get('arc_pts')

    def arc_pts(d, o, r, a0, a1, couleur=None):
        if couleur == 'guide':
            pts = [pt(o[0] + r * cos(a0 + (a1 - a0) * i / 90), o[1] + r * sin(a0 + (a1 - a0) * i / 90)) for i in range(91)]
            d.brut(k.poly(pts, color=k.PRUNE, width=k.TS), *pts)
        else:
            arc_pts0(d, o, r, a0, a1, couleur)

    if trace0:
        g['trace'] = trace
    if arc_pts0:
        g['arc_pts'] = arc_pts
    g.update(astre=astre, orbite=orbite)
    g.update(fond=fond, disque=disque, cercle=cercle, barre=barre, guide=guide, solide=solide,
             rect=rect, nom=nom, nom_vecteur=nom_vecteur, vect=vect, longueur=longueur,
             pesanteur=pesanteur, arc=arc, rotation=rotation, trajectoire=trajectoire)
