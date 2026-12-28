"""Degage les etiquettes des figures : aucune ne doit recouvrir un trait ou une autre.

  python scripts/degager.py [--essai DOSSIER] [--reseau] fichier.svg ... | @liste

Chaque etiquette recouverte (lettre, indice et fleche de vecteur deplaces
ensemble) est portee a la place libre la plus proche, a 3,5 mm au plus.
Sur un quadrillage, des hachures ou le reseau d'un abaque, ou aucune place
n'est libre, l'etiquette evite les courbes et recoit un petit fond blanc.
A relancer apres toute regeneration d'une figure. Ce qui ne peut pas etre
degage est signale, rien n'est masque.
"""
import copy, io, math, re, sys
from multiprocessing import Pool
from pathlib import Path

import cairosvg
import numpy as np
from PIL import Image
from lxml import etree

PXMM = 10
NS = '{http://www.w3.org/2000/svg}'
SEUIL = 0.04          # mm2 de recouvrement tolere (contact)
PORTEE = 3.5          # deplacement maximal en mm
RESEAU = False        # --reseau : abaques et lignes de courant comptent comme fond


def nom(e):
    return e.tag.replace(NS, '') if isinstance(e.tag, str) else ''


def est_glyphe(e):
    if nom(e) == 'path':
        return 's' not in (e.get('class') or '').split() and e.get('fill') != 'none'
    if nom(e) == 'g' and len(e):
        return all(est_glyphe(f) for f in e if isinstance(f.tag, str))
    return False


def unites(e, out):
    for f in e:
        if not isinstance(f.tag, str) or nom(f) in ('style', 'defs', 'title', 'desc', 'metadata'):
            continue
        if est_glyphe(f):
            out.append(('etiquette', f))
        elif nom(f) == 'g':
            unites(f, out)
        else:
            out.append(('trait', f))


def pale(c):
    c = (c or '').strip().lower()
    if c == 'white':
        return True
    if re.fullmatch(r'#[0-9a-f]{3}', c):
        c = '#' + ''.join(2 * x for x in c[1:])
    if not re.fullmatch(r'#[0-9a-f]{6}', c):
        return False
    r, v, b = (int(c[i:i + 2], 16) for i in (1, 3, 5))
    return 0.299 * r + 0.587 * v + 0.114 * b > 205


def rendu(racine, i, w, h):
    """Masque de l'encre de la seule unite i, fonds pales exclus."""
    r = copy.deepcopy(racine)
    us = []
    unites(r, us)
    for k, (_, e) in enumerate(us):
        if k != i:
            e.getparent().remove(e)
            continue
        for f in e.iter():
            if pale(f.get('fill')):
                f.set('fill', 'none')
            st = f.get('style') or ''
            m = re.search(r'fill:\s*(#[0-9a-fA-F]{6}|#[0-9a-fA-F]{3}|white)', st)
            if m and pale(m.group(1)):
                f.set('style', st.replace(m.group(0), 'fill:none'))
    png = cairosvg.svg2png(bytestring=etree.tostring(r), output_width=w, output_height=h)
    return np.array(Image.open(io.BytesIO(png)).convert('RGBA'))[:, :, 3] > 60


def boite(m):
    ys, xs = np.nonzero(m)
    if not len(xs):
        return None
    return xs.min(), ys.min(), xs.max() + 1, ys.max() + 1


def ecart(a, b):
    return max(a[0] - b[2], b[0] - a[2], 0), max(a[1] - b[3], b[1] - a[3], 0)


def decale(m, dx, dy):
    out = np.zeros_like(m)
    h, w = m.shape
    if abs(dx) >= w or abs(dy) >= h:
        return out
    out[max(dy, 0):h + min(dy, 0), max(dx, 0):w + min(dx, 0)] = \
        m[max(-dy, 0):h + min(-dy, 0), max(-dx, 0):w + min(-dx, 0)]
    return out


def gonfle(m, r):
    out = m.copy()
    for dx in range(-r, r + 1):
        for dy in range(-r, r + 1):
            if dx * dx + dy * dy <= r * r:
                out |= decale(m, dx, dy)
    return out


def est_fleche(t, p):
    if nom(t) != 'line' or nom(p) != 'polygon' or t.getparent() is not p.getparent():
        return False
    x1, y1, x2, y2 = (float(t.get(k, 0)) for k in ('x1', 'y1', 'x2', 'y2'))
    pts = [float(v) for v in re.split(r'[ ,]+', p.get('points', '').strip()) if v]
    if len(pts) != 6 or abs(y1 - y2) > 0.02 or not 0 < x2 - x1 < 5:
        return False
    return abs(pts[1] - y1) < 0.05 and 0 <= pts[0] - x2 < 1.5


def de_fond(e):
    """Quadrillage, hachure, reseau d'un abaque : trait tres fin ou gris clair."""
    largeur = couleur = None
    while e is not None:
        st = e.get('style') or ''
        if largeur is None:
            m = re.search(r'stroke-width:\s*([\d.]+)', st)
            largeur = m.group(1) if m else e.get('stroke-width')
        if couleur is None:
            m = re.search(r'stroke:\s*(#\w+|white)', st)
            couleur = m.group(1) if m else e.get('stroke')
        e = e.getparent()
    if couleur and couleur.startswith('#') and len(couleur) == 7:
        r, v, b = (int(couleur[i:i + 2], 16) for i in (1, 3, 5))
        if 0.299 * r + 0.587 * v + 0.114 * b > 170:
            return True
    return largeur is not None and float(largeur) <= (0.2 if RESEAU else 0.15)


def chercher(large, moi, autres, w, h, portee):
    """Decalage le plus court qui ne recouvre rien, ou None."""
    if not (large & autres).any():
        return 0, 0
    x0, y0, x1, y1 = boite(large)
    for r in np.arange(4, portee * PXMM + 1, 2):
        libres = []
        for a in range(0, 360, 15):
            dx = int(round(r * math.cos(math.radians(a))))
            dy = int(round(r * math.sin(math.radians(a))))
            if x0 + dx < 0 or y0 + dy < 0 or x1 + dx > w or y1 + dy > h:
                continue
            if not (decale(large, dx, dy) & autres).any():
                # entre deux places libres, la plus degagee
                libres.append(((decale(gonfle(moi, 5), dx, dy) & autres).sum(), dx, dy))
        if libres:
            return min(libres)[1:]
    return None


def au_premier_plan(racine, elements, cadre, vb):
    """Pose un fond blanc (cadre en pixels) puis l'etiquette par-dessus tout."""
    fond = etree.SubElement(racine, NS + 'rect', x='%g' % round(vb[0] + cadre[0] / PXMM - 0.2, 3),
                            y='%g' % round(vb[1] + cadre[1] / PXMM - 0.2, 3),
                            width='%g' % round((cadre[2] - cadre[0]) / PXMM + 0.4, 3),
                            height='%g' % round((cadre[3] - cadre[1]) / PXMM + 0.4, 3), fill='#fff')
    for e in elements:
        chaine, herites, a = [], {}, e.getparent()
        while a is not racine:
            if a.get('transform'):
                chaine.insert(0, a.get('transform'))
            for k in ('fill', 'stroke', 'style'):
                if a.get(k) and k not in herites:
                    herites[k] = a.get(k)
            a = a.getparent()
        enveloppe = etree.SubElement(racine, NS + 'g', herites)
        if chaine:
            enveloppe.set('transform', ' '.join(chaine))
        e.tail = None
        enveloppe.append(e)


def traiter(args):
    global RESEAU
    chemin, essai, RESEAU = args
    try:
        arbre = etree.parse(chemin)
        racine = arbre.getroot()
        vb = [float(x) for x in racine.get('viewBox').split()]
        w, h = int(vb[2] * PXMM), int(vb[3] * PXMM)
        us = []
        unites(racine, us)
        if not any(k == 'etiquette' for k, _ in us):
            return chemin, 0, 0
        masques = [rendu(racine, i, w, h) for i in range(len(us))]
        boites = [boite(m) for m in masques]

        # groupes : glyphes voisins (lettre et indice), puis fleche de vecteur
        groupes = []
        for i, (k, _) in enumerate(us):
            if k != 'etiquette' or boites[i] is None:
                continue
            g = [i]
            for autre in groupes[:]:
                if any(ecart(boites[i], boites[j])[0] <= 6 and ecart(boites[i], boites[j])[1] <= 3
                       for j in autre):
                    g += autre
                    groupes.remove(autre)
            groupes.append(g)
        # une fleche de vecteur : court segment horizontal suivi de sa pointe
        pris = set()
        for g in groupes:
            x0 = min(boites[j][0] for j in g)
            x1 = max(boites[j][2] for j in g)
            y0 = min(boites[j][1] for j in g)
            for i in range(len(us) - 1):
                k, e = us[i]
                p = us[i + 1][1]
                if (k != 'trait' or i in pris or not est_fleche(e, p) or boites[i] is None
                        or boites[i + 1] is None):
                    continue
                fx0, fy1 = boites[i][0], max(boites[i][3], boites[i + 1][3])
                fx1 = boites[i + 1][2]
                if fx0 >= x0 - 8 and fx1 <= x1 + 10 and y0 - 14 <= fy1 <= y0 + 5:
                    g += [i, i + 1]
                    pris |= {i, i + 1}

        fonds = {i for i, (k, e) in enumerate(us) if k == 'trait' and de_fond(e)}
        deplaces, restes = 0, 0
        for g in groupes:
            moi = np.zeros((h, w), bool)
            for j in g:
                moi |= masques[j]
            autres = np.zeros((h, w), bool)
            avant_plan = np.zeros((h, w), bool)
            for i, m in enumerate(masques):
                if i not in g:
                    autres |= m
                    if i not in fonds:
                        avant_plan |= m
            if (moi & autres).sum() / PXMM ** 2 < SEUIL:
                continue
            large = gonfle(moi, 2)
            choix = chercher(large, moi, autres, w, h, PORTEE)
            cache = False
            if choix is None and fonds:
                choix = chercher(large, moi, avant_plan, w, h, PORTEE + 1.5)
                cache = choix is not None
            if choix is None:
                restes += 1
                continue
            dx, dy = choix
            elements = []
            for j in g:
                e = us[j][1]
                if dx or dy:
                    parent = e.getparent()
                    cadre = etree.Element(NS + 'g', transform='translate(%g %g)' % (dx / PXMM, dy / PXMM))
                    cadre.tail, e.tail = e.tail, None
                    parent.replace(e, cadre)
                    cadre.append(e)
                    masques[j] = decale(masques[j], dx, dy)
                    boites[j] = boite(masques[j])
                elements.append(e)
            if cache:
                au_premier_plan(racine, elements, boite(decale(moi, dx, dy)), vb)
            deplaces += 1

        if deplaces:
            cible = Path(essai) / Path(chemin).name if essai else Path(chemin)
            arbre.write(str(cible), encoding=arbre.docinfo.encoding or 'utf-8', xml_declaration=False)
            png = Path(chemin).with_suffix('.png')
            if png.exists() and not essai:
                ancien = Image.open(png)
                taille, mode = ancien.size, ancien.mode
                ancien.close()
                im = Image.open(io.BytesIO(cairosvg.svg2png(
                    url=str(cible), output_width=taille[0], output_height=taille[1]))).convert('RGBA')
                if mode != 'RGBA':
                    fond = Image.new('RGBA', im.size, 'white')
                    fond.alpha_composite(im)
                    im = fond.convert(mode)
                im.save(png, dpi=(600, 600))
        return chemin, deplaces, restes
    except Exception as x:
        return chemin, -1, str(x)


if __name__ == '__main__':
    args = sys.argv[1:]
    essai = None
    if args and args[0] == '--essai':
        essai, args = args[1], args[2:]
        Path(essai).mkdir(parents=True, exist_ok=True)
    reseau = bool(args) and args[0] == '--reseau'
    if reseau:
        args = args[1:]
    if args and args[0].startswith('@'):
        args = Path(args[0][1:]).read_text(encoding='utf8').splitlines()
    with Pool(8) as pool:
        res = pool.map(traiter, [(a, essai, reseau) for a in args])
    print(sum(1 for r in res if r[1] > 0), 'figures modifiees,',
          sum(r[1] for r in res if r[1] > 0), 'etiquettes deplacees,',
          sum(r[2] for r in res if r[1] >= 0), 'non degagees dans',
          sum(1 for r in res if r[1] >= 0 and r[2]), 'figures,',
          sum(1 for r in res if r[1] < 0), 'erreurs')
    for r in res:
        if r[1] < 0:
            print('  erreur', Path(r[0]).name, r[2][:100])
    import json
    Path('rapports/degagement.json').write_text(json.dumps(res), encoding='utf8')
