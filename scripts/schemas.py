"""Schémas de circuits des pages d'exercices, à la charte des livres (kholor_svg).

Un Dessin enregistre ses éléments et calcule seul ses dimensions. Étiquettes :
lettres en italique, chiffres et signes en romain ; « R_1 » indice romain, « u_{AB} »
indice italique (points), « R_{.th} » forcé en romain ; « ' » devient un prime.
Une étiquette ('num', 'den') s'écrit en fraction. Côtés : h, b, g, d (haut, bas,
gauche, droite) et hg, hd, bg, bd.
"""
import math, os, re, sys
sys.path.insert(0, os.path.join(os.path.expanduser('~'), 'Documents', 'kholor', 'kholor_edition',
                                'kholor_claude_code', 'kholor_production'))
sys.dont_write_bytecode = True
from kholor_svg import (line, resistor, vsource, isource, node, terminal, head, arrow, rich, frac,
                        point, group, save, poly, Graphe, COURBES, CR, RL, FS, switch_open, switch_closed, var_arrow, f)
from kholor_svg import ground

CW, CG = 6.75, 1.6            # condensateur : longueur des armatures, écartement (mm)
LB, LN = 8.625, 4             # bobine : longueur, nombre de spires

VECT = {'h': (0, -1), 'b': (0, 1), 'g': (-1, 0), 'd': (1, 0),
        'hg': (-.75, -.75), 'hd': (.75, -.75), 'bg': (-.75, .75), 'bd': (.75, .75)}


def morceaux(s):
    """Découpe une étiquette en (texte, style, position) pour kholor_svg.rich."""
    s = s.replace("'", '′').replace('-', '−')
    out = []

    def ajouter(c, style, pos):
        if out and out[-1][1] == style and out[-1][2] == pos:
            out[-1] = (out[-1][0] + c, style, pos)
        else:
            out.append((c, style, pos))

    i = 0
    while i < len(s):
        c = s[i]
        if c == '`':                                  # passage en romain
            j = s.index('`', i + 1)
            ajouter(s[i + 1:j], 'r', False)
            i = j + 1
            continue
        if c in '_^' and i + 1 < len(s):
            pos = True if c == '_' else 'sup'
            if s[i + 1] == '{':
                j = s.index('}', i)
                contenu, i = s[i + 2:j], j + 1
            else:
                contenu, i = s[i + 1], i + 2
            romain = contenu.startswith('.')
            contenu = contenu.lstrip('.')
            points = re.fullmatch(r'[A-Z]{1,3}[0-9]?', contenu)
            for d in contenu:
                if pos == 'sup' and 'α' <= d <= 'ω':      # exposant : lettres de formule
                    ajouter(chr(0x1D6FC + ord(d) - ord('α')), 'r', pos)
                    continue
                italique = not romain and d.isalpha() and (points or d in 'nkxyzj' or pos == 'sup')
                ajouter(d, 'i' if italique else 'r', pos)
            continue
        if 'α' <= c <= 'ω':                           # grecques en italique mathématique
            ajouter(chr(0x1D6FC + ord(c) - ord('α')), 'r', False)
        else:
            ajouter(c, 'i' if (c.isalpha() and c not in 'Ω…') else 'r', False)
        i += 1
    return out


class Dessin:
    def __init__(self):
        self.corps = []
        self.x0 = self.y0 = float('inf')
        self.x1 = self.y1 = float('-inf')

    def boite(self, *points, r=0.0):
        for x, y in points:
            self.x0, self.y0 = min(self.x0, x - r), min(self.y0, y - r)
            self.x1, self.y1 = max(self.x1, x + r), max(self.y1, y + r)

    def brut(self, svg, *points):
        self.corps.append(svg)
        self.boite(*points)

    # ---------------------------------------------------------------- texte
    def texte(self, x, y, s, anchor='middle', color='#000'):
        if isinstance(s, tuple):
            svg, w = frac(x, y, morceaux(s[0]), morceaux(s[1]), anchor, color)
            haut, bas = 4.6, 3.4
        else:
            svg, w = rich(x, y, morceaux(s), anchor, color)
            haut, bas = 2.8, 1.2
        x0 = x - (w / 2 if anchor == 'middle' else w if anchor == 'end' else 0)
        self.brut(svg, (x0, y - haut), (x0 + w, y + bas))

    def etiquette(self, p, s, cote, ecart=2.2):
        """Étiquette posée à côté du point p."""
        if s is None:
            return
        vx, vy = VECT[cote]
        x, y = p[0] + vx * ecart, p[1] + vy * ecart
        anchor = 'start' if vx > 0 else 'end' if vx < 0 else 'middle'
        grand = isinstance(s, tuple)
        if vy < 0:
            y -= 2.6 if grand else 0.3
        elif vy > 0:
            y += 4.0 if grand else 2.5
        else:
            y += 1.1
        self.texte(x, y, s, anchor)

    # ---------------------------------------------------------------- fils et points
    def fil(self, *pts, pointille=False):
        for a, b in zip(pts, pts[1:]):
            self.brut(line(a, b, dashed=pointille), a, b)

    def noeud(self, p, nom=None, cote='h', ecart=1.6):
        self.brut(node(p), p)
        self.etiquette(p, nom, cote, ecart)

    def borne(self, p, nom=None, cote='g', ecart=1.6):
        self.brut(terminal(p), (p[0] - .7, p[1] - .7), (p[0] + .7, p[1] + .7))
        self.etiquette(p, nom, cote, ecart)

    def point(self, p, nom=None, cote='h', ecart=1.6):
        self.brut(point(p), p)
        self.etiquette(p, nom, cote, ecart)

    # ---------------------------------------------------------------- dipôles
    @staticmethod
    def _repere(a, b, cote, t=0.5):
        c = (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t)
        d = math.hypot(b[0] - a[0], b[1] - a[1])
        u = ((b[0] - a[0]) / d, (b[1] - a[1]) / d)
        n = (-u[1], u[0])
        if cote is None:
            cote = 'h' if abs(u[0]) >= abs(u[1]) else 'd'
        v = VECT[cote]
        if n[0] * v[0] + n[1] * v[1] < 0:
            n = (-n[0], -n[1])
        return c, u, n, cote

    def res(self, a, b, nom=None, cote=None, pointille=False, t=0.5, variable=False):
        c, u, n, cote = self._repere(a, b, cote, t)
        if variable:
            self.brut(var_arrow(c), (c[0] - 4.6, c[1] - 4.0), (c[0] + 4.6, c[1] + 4.0))
        self.brut(resistor(a, b, c, dashed=pointille), a, b, (c[0] + n[0] * 1.6, c[1] + n[1] * 1.6),
                  (c[0] - n[0] * 1.6, c[1] - n[1] * 1.6))
        if nom is not None:
            oblique = min(abs(u[0]), abs(u[1])) > 0.2
            if oblique:
                cote = ('hd' if n[1] < 0 else 'bd') if n[0] > 0 else ('hg' if n[1] < 0 else 'bg')
                self.etiquette(c, nom, cote, 2.4)
            else:
                self.etiquette(c, nom, cote, 4.4 if variable else 2.6)

    def cond(self, a, b, nom=None, cote=None, t=0.5):
        """Condensateur entre a et b."""
        c, u, n, cote = self._repere(a, b, cote, t)
        nx, ny = -u[1], u[0]
        p0 = (c[0] - u[0] * CG / 2, c[1] - u[1] * CG / 2)
        p1 = (c[0] + u[0] * CG / 2, c[1] + u[1] * CG / 2)
        svg = line(a, p0) + line(p1, b)
        for p in (p0, p1):
            armature = ((p[0] - nx * CW / 2, p[1] - ny * CW / 2), (p[0] + nx * CW / 2, p[1] + ny * CW / 2))
            svg += line(*armature)
            self.boite(*armature)
        self.brut(svg, a, b)
        self.etiquette((c[0] + n[0] * 2.6, c[1] + n[1] * 2.6), nom, cote, 1.6)

    def bob(self, a, b, nom=None, cote=None, t=0.5):
        """Bobine entre a et b, les spires tournées vers l'étiquette."""
        c, u, n, cote = self._repere(a, b, cote, t)
        sens = 1 if u[1] * n[0] - u[0] * n[1] > 0 else 0
        p0 = (c[0] - u[0] * LB / 2, c[1] - u[1] * LB / 2)
        p1 = (c[0] + u[0] * LB / 2, c[1] + u[1] * LB / 2)
        rayon = LB / (2 * LN)
        d = 'M %s %s' % (f(p0[0]), f(p0[1]))
        for k in range(1, LN + 1):
            q = (p0[0] + u[0] * 2 * rayon * k, p0[1] + u[1] * 2 * rayon * k)
            d += ' A %s %s 0 0 %d %s %s' % (f(rayon), f(rayon), sens, f(q[0]), f(q[1]))
        self.brut(line(a, p0) + '<path class="s" d="%s"/>' % d + line(p1, b), a, b,
                  (c[0] + n[0] * 1.3, c[1] + n[1] * 1.3))
        self.etiquette(c, nom, cote, 2.4)

    def aop(self, x, y, plus_en_haut=False):
        """Amplificateur opérationnel : entrées à gauche en x, sortie à droite. Rend les
        positions des entrées inverseuse « m », non inverseuse « p » et de la sortie « s »."""
        haut, bas, sortie = (x, y - 8), (x, y + 8), (x + 14, y)
        self.fil(haut, bas, sortie, haut)
        m, p = (x, y - 4), (x, y + 4)
        if plus_en_haut:
            m, p = p, m
        self.texte(m[0] + 2.4, m[1] + 1.2, '-')
        self.texte(p[0] + 2.4, p[1] + 1.2, '+')
        return {'m': m, 'p': p, 's': sortie}

    def diode(self, a, b, nom=None, cote=None, t=0.5):
        """Diode entre a (anode) et b (cathode)."""
        c, u, n, cote = self._repere(a, b, cote, t)
        h, w = 3.6, 3.8
        base = (c[0] - u[0] * h / 2, c[1] - u[1] * h / 2)
        pointe = (c[0] + u[0] * h / 2, c[1] + u[1] * h / 2)
        g = [(base[0] + n[0] * k * w / 2, base[1] + n[1] * k * w / 2) for k in (1, -1)]
        barre = [(pointe[0] + n[0] * k * w / 2, pointe[1] + n[1] * k * w / 2) for k in (1, -1)]
        self.fil(a, base)
        self.fil(pointe, b)
        self.fil(g[0], pointe, g[1], g[0])
        self.fil(*barre)
        self.etiquette(c, nom, cote, 3.0)

    def masse(self, p, haut=False):
        """Symbole de masse sous le point p (au-dessus si haut)."""
        x, y = p
        if haut:
            self.fil(p, (x, y - 2.4))
            for k, w in enumerate((5.0, 3.2, 1.4)):
                self.fil((x - w / 2, y - 2.4 - .9 * k), (x + w / 2, y - 2.4 - .9 * k))
        else:
            self.fil(p, (x, y + 2.4))
            for k, w in enumerate((5.0, 3.2, 1.4)):
                self.fil((x - w / 2, y + 2.4 + .9 * k), (x + w / 2, y + 2.4 + .9 * k))

    # ---------------------------------------------------------------- graphes
    def graphe(self, ox, oy, sx, sy):
        return Graphe(ox, oy, sx, sy)

    def axes(self, g, x1, y0, y1, nom_x='t', nom_y=None, x0=0):
        self.brut(g.axes(x0, x1, y0, y1), g.P(x0, y0), g.P(x1, y1))
        self.texte(g.X(x1) + 1.0, g.Y(0) + 3.6, nom_x, 'start')
        if nom_y:
            self.texte(g.X(0) + 1.8, g.Y(y1) + 2.2, nom_y, 'start')

    def courbe(self, g, fx, x0, x1, couleur=0, n=400):
        xs = [x0 + (x1 - x0) * k / n for k in range(n + 1)]
        ys = [fx(x) for x in xs]
        self.brut(g.points(xs, ys, COURBES[couleur]), *[g.P(x, y) for x, y in zip(xs, ys)])

    def bode(self, ox, oy, sx, sy, x0, x1, y0, y1, nom_y, xt=(), yt=(), nom_x='X', cote_x='h'):
        """Axes d'un diagramme de Bode (abscisse X = log x) avec ses graduations."""
        g = self.graphe(ox, oy, sx, sy)
        self.axes(g, x1, y0, y1, nom_x, nom_y, x0)
        for v in xt:
            self.repere(g, x=v, nom=str(v).replace('.', '{,}').replace('{,}', ','), cote=cote_x)
        for v, nom, *cote in yt:
            self.repere(g, y=v, nom=nom, cote=cote[0] if cote else None)
        return g

    def asymptote(self, g, *pts):
        """Ligne brisée en tirets, donnée en coordonnées du graphe."""
        self.fil(*[g.P(*p) for p in pts], pointille=True)

    def nommer(self, g, x, y, s, dx=0.0, dy=0.0, anchor='start'):
        """Texte posé près du point (x, y) du graphe, décalé de (dx, dy) mm."""
        self.texte(g.X(x) + dx, g.Y(y) + dy, s, anchor)

    def repere(self, g, x=None, y=None, nom=None, cote=None):
        """Graduation nommée sur un axe : abscisse x ou ordonnée y."""
        if x is not None:
            p = g.P(x, 0)
            self.fil((p[0], p[1] - .7), (p[0], p[1] + .7))
            self.etiquette(p, nom, cote or 'b', 1.8)
        else:
            p = g.P(0, y)
            self.fil((p[0] - .7, p[1]), (p[0] + .7, p[1]))
            self.etiquette(p, nom, cote or 'g', 1.8)

    def rappel(self, g, a, b):
        """Pointillé entre deux points donnés en coordonnées du graphe."""
        self.brut(line(g.P(*a), g.P(*b), dots=True), g.P(*a), g.P(*b))

    def _source(self, forme, a, b, nom, cote, t, fleche=True):
        """Source centrée sur [ab], flèche à côté dirigée vers b."""
        c, u, n, cote = self._repere(a, b, cote, t)
        vertical = abs(u[1]) > abs(u[0])
        e1 = (c[0] - u[0] * CR, c[1] - u[1] * CR)
        e2 = (c[0] + u[0] * CR, c[1] + u[1] * CR)
        self.brut(line(a, e1) + forme(c, vertical) + line(e2, b), a, b,
                  (c[0] - CR, c[1] - CR), (c[0] + CR, c[1] + CR))
        if fleche:
            p = (c[0] + n[0] * 5.4 - u[0] * 4.3, c[1] + n[1] * 5.4 - u[1] * 4.3)
            q = (c[0] + n[0] * 5.4 + u[0] * 4.3, c[1] + n[1] * 5.4 + u[1] * 4.3)
            self.brut(arrow(p, q), p, q)
        if nom is not None:
            self.etiquette((c[0] + n[0] * 5.4, c[1] + n[1] * 5.4), nom, cote, 1.6)

    def tension(self, a, b, nom=None, cote=None, t=0.5, fleche=True):
        """Source de tension ; la borne positive est du côté de b."""
        self._source(vsource, a, b, nom, cote, t, fleche)

    def courant_source(self, a, b, nom=None, cote=None, t=0.5):
        """Source de courant qui débite de a vers b."""
        self._source(isource, a, b, nom, cote, t)

    def pile(self, a, b, t=0.5):
        """Symbole de pile, borne positive (trait long) du côté de b."""
        c, u, n, _ = self._repere(a, b, 'h', t)
        m, p = (c[0] - u[0] * .8, c[1] - u[1] * .8), (c[0] + u[0] * .8, c[1] + u[1] * .8)
        self.fil(a, m)
        self.fil(p, b)
        self.fil((m[0] - n[0] * 1.4, m[1] - n[1] * 1.4), (m[0] + n[0] * 1.4, m[1] + n[1] * 1.4))
        self.fil((p[0] - n[0] * 2.8, p[1] - n[1] * 2.8), (p[0] + n[0] * 2.8, p[1] + n[1] * 2.8))

    def interrupteur(self, a, b, ouvert=True, nom=None, cote='d'):
        self.brut((switch_open if ouvert else switch_closed)(a, b), a, b,
                  ((a[0] + b[0]) / 2 - 3.6, (a[1] + b[1]) / 2), ((a[0] + b[0]) / 2 + 3.6, (a[1] + b[1]) / 2))
        self.etiquette(((a[0] + b[0]) / 2, (a[1] + b[1]) / 2), nom, cote, 3.2)

    # ---------------------------------------------------------------- flèches
    def courant(self, a, b, nom=None, cote=None, t=0.5):
        """Pointe de courant posée sur le fil [ab], dirigée vers b."""
        c, u, n, cote = self._repere(a, b, cote, t)
        tip = (c[0] + u[0] * .9, c[1] + u[1] * .9)
        self.brut(head(tip, u), (tip[0] - 1.8, tip[1] - 1.0), (tip[0] + 1.0, tip[1] + 1.0))
        self.etiquette(c, nom, cote, 1.7)

    def fleche(self, a, b, nom=None, cote=None):
        """Flèche de tension (ou cote) de a vers b, avec son nom."""
        c, u, n, cote = self._repere(a, b, cote)
        self.brut(arrow(a, b), a, b)
        self.etiquette(c, nom, cote, 1.6)

    # ---------------------------------------------------------------- sortie
    def save(self, nom, dossier, marge=1.0):
        w, h = self.x1 - self.x0 + 2 * marge, self.y1 - self.y0 + 2 * marge
        os.makedirs(dossier, exist_ok=True)
        save(nom, round(w, 2), round(h, 2), group(''.join(self.corps), marge - self.x0, marge - self.y0), dossier)


def planche(dossier, sortie, filtre=''):
    """Planche des PNG d'un dossier de figures, pour les contrôler d'un coup d'œil."""
    from PIL import Image, ImageDraw
    fs = sorted(f for f in os.listdir(dossier) if f.endswith('.png') and filtre in f)
    tuiles = []
    for f in fs:
        im = Image.open(os.path.join(dossier, f)).convert('RGBA')
        fond = Image.new('RGBA', im.size, 'white')
        fond.alpha_composite(im)
        k = 4.0 / (600 / 25.4)                       # 4 pixels par millimètre
        tuiles.append((f[:-4], fond.convert('RGB').resize((max(1, int(im.width * k)), max(1, int(im.height * k))))))
    x = y = hl = 0
    pos = []
    for n, im in tuiles:
        if x + im.width > 1800 and x:
            x, y, hl = 0, y + hl + 26, 0
        pos.append((x, y, n, im))
        x += max(im.width, 120) + 30
        hl = max(hl, im.height)
    pl = Image.new('RGB', (1800, y + hl + 26), 'white')
    d = ImageDraw.Draw(pl)
    for x, y, n, im in pos:
        d.text((x + 2, y + 2), n, fill=(160, 0, 0))
        pl.paste(im, (x, y + 18))
    pl.save(sortie)
    print(pl.size, len(tuiles))
