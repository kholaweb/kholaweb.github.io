# -*- coding: utf-8 -*-
"""Pages des recueils montrées dans les carrousels de l'accueil.

    py -X utf8 scripts/extraits.py

Le choix des pages est conservé dans data/extraits.json : pour chaque recueil,
le PDF (chemin à partir de Documents/kholor) et ses pages, sommaire d'abord,
puis débuts d'exercice et milieux de corrigé dans l'ordre du livre.

Le script fabrique img/extraits/<code>-<rang>.png, -grand.jpg et -zoom.jpg,
puis récrit dans index.htm ce qui se trouve entre les repères
<!-- extraits:xx --> et <!-- /extraits:xx -->.
"""
import html, json, re
from pathlib import Path

import fitz
from PIL import Image

RACINE = Path(__file__).resolve().parent.parent
LIVRES = Path.home() / 'Documents' / 'kholor'
IMG = RACINE / 'img' / 'extraits'
LARGEURS = (('.png', 497, None), ('-grand.jpg', 1000, 80), ('-zoom.jpg', 2001, 68))


def legendes(code, page):
    """Texte court (vignette) et légende de l'agrandissement."""
    if page['genre'] == 'sommaire':
        return 'le sommaire', f'Recueil Kholor {code} — Le sommaire'
    nom = f"{code}.{page['exercice']}"
    partie = 'énoncé' if page['genre'] == 'enonce' else 'extrait du corrigé'
    return (f"exercice {nom}, {partie} : {page['titre']}",
            f"Recueil Kholor {code} — {nom} · {page['titre']} ({partie})")


def images(code, livre):
    doc = fitz.open(LIVRES / livre['pdf'])
    for rang, page in enumerate(livre['pages'], 1):
        p = doc[page['page'] - 1]
        for suffixe, largeur, qualite in LARGEURS:
            e = largeur / p.rect.width
            pix = p.get_pixmap(matrix=fitz.Matrix(e, e), alpha=False)
            im = Image.frombytes('RGB', (pix.width, pix.height), pix.samples)
            cible = IMG / f'{code.lower()}-{rang}{suffixe}'
            if qualite is None:
                im.quantize(colors=128, dither=Image.Dither.NONE).save(cible, optimize=True)
            else:
                im.save(cible, quality=qualite, optimize=True, progressive=True)


def vignettes(code, livre):
    c = code.lower()
    lignes = []
    for rang, page in enumerate(livre['pages'], 1):
        court = html.escape(legendes(code, page)[0])
        lignes.append(f'          <a href="#page-{c}-{rang}" aria-label="Agrandir : {court}">'
                      f'<img src="img/extraits/{c}-{rang}.png" alt="Extrait du recueil {code} : {court}" '
                      'loading="lazy"></a>')
    return '\n'.join(lignes)


def agrandissements(tous):
    blocs = []
    for code, livre in tous.items():
        c = code.lower()
        for rang, page in enumerate(livre['pages'], 1):
            court, longue = (html.escape(t) for t in legendes(code, page))
            blocs.append(
                f'<div class="zoom" id="page-{c}-{rang}">\n'
                f'  <a class="zoom-fond" href="#extraits-{c}" aria-label="Fermer l\'agrandissement"></a>\n'
                f'  <a class="zoom-fermer" href="#extraits-{c}">Fermer</a>\n'
                f'  <img src="img/extraits/{c}-{rang}-grand.jpg" alt="Extrait du recueil {code} : {court}" loading="lazy">\n'
                f'  <p class="zoom-legende">{longue}</p>\n'
                '</div>')
    return '\n'.join(blocs)


def remplir(texte, repere, contenu):
    motif = re.compile(rf'(<!-- extraits:{repere} -->\n).*?([ \t]*<!-- /extraits:{repere} -->)', re.S)
    texte, n = motif.subn(lambda m: m[1] + contenu + '\n' + m[2], texte)
    if n != 1:
        raise SystemExit(f'repère « extraits:{repere} » trouvé {n} fois dans index.htm')
    return texte


tous = json.loads((RACINE / 'data' / 'extraits.json').read_text(encoding='utf8'))
IMG.mkdir(parents=True, exist_ok=True)
accueil = RACINE / 'index.htm'
octets = accueil.read_bytes()
fin = '\r\n' if b'\r\n' in octets else '\n'
texte = octets.decode('utf8').replace('\r\n', '\n')
for code, livre in tous.items():
    images(code, livre)
    texte = remplir(texte, code.lower(), vignettes(code, livre))
    print(code, len(livre['pages']), 'pages')
texte = remplir(texte, 'zoom', agrandissements(tous))
accueil.write_bytes(texte.replace('\n', fin).encode('utf8'))
poids = sum(p.stat().st_size for p in IMG.glob('*') if p.suffix in ('.png', '.jpg'))
print(f'images : {poids / 1e6:.1f} Mo')
