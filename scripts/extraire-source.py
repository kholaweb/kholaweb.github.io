"""Extraction d'un exercice depuis ses sources, pour écrire sa page.

    py scripts/extraire-source.py E1.5 --sortie <dossier temporaire>

Lit les .docx de Word/<discipline>/<chapitre>/<exercice>/ (équations MathType traduites
en LaTeX par le lecteur des ouvrages Kholor) et rend en PNG les PDF du miroir de
l'ancien site, qui servent de référence visuelle. Rien n'est modifié dans les sources.
"""
import os, re, sys, json, zipfile, glob

ICI = os.path.dirname(os.path.abspath(__file__))
RACINE = os.path.dirname(ICI)
MIROIR = os.path.join(os.path.expanduser('~'), 'Documents', 'Kholaweb Reloaded')
OUTILS = os.path.join(os.path.expanduser('~'), 'Documents', 'kholor', 'kholor_edition',
                      'kholor_claude_code', 'kholor_production', 'relecture')
sys.path.insert(0, OUTILS)
sys.dont_write_bytecode = True
from extraire_exercice import Livre, jetons, style_de, q, W, R   # noqa: E402

V = 'urn:schemas-microsoft-com:vml'
sys.stdout.reconfigure(encoding='utf-8', errors='backslashreplace')


def fiche(code):
    inv = json.load(open(os.path.join(RACINE, 'data', 'inventaire.json'), encoding='utf-8'))
    for e in inv['exercices']:
        if e['code'] == code:
            return e
    sys.exit('code inconnu : %s' % code)


def ligne(p, livre, rapport):
    morceaux = []
    for j in jetons(p, livre, rapport):
        if j[0] == 'txt':
            morceaux.append(j[1])
        elif j[0] == 'eq':
            morceaux.append('$%s$' % j[1] + (' (%s)' % j[2] if j[2] else ''))
        elif j[0] == 'tab':
            morceaux.append(' \u2192 ')
        elif j[0] == 'br':
            morceaux.append(' \u21b5 ')
        elif j[0] == 'img':
            morceaux.append('[image %s]' % livre.cible.get(j[1] or j[2], '?'))
    for im in p.iter(q(V, 'imagedata')):
        parent = im.getparent()
        while parent is not None and parent.tag != q(W, 'object'):
            parent = parent.getparent()
        if parent is None:                       # image ordinaire, non l'aperçu d'une équation
            morceaux.append('[image %s]' % livre.cible.get(im.get(q(R, 'id')), '?'))
    return ''.join(morceaux).strip()


def lire_docx(chemin, sortie):
    livre = Livre(chemin)
    rapport, lignes = [], []
    for el in livre.corps:
        nom = el.tag.split('}')[1]
        paragraphes = [el] if nom == 'p' else list(el.iter(q(W, 'p')))
        for p in paragraphes:
            t = ligne(p, livre, rapport)
            if not t:
                continue
            num = p.find(q(W, 'pPr') + '/' + q(W, 'numPr'))
            marque = ('#' if num is not None else '') + ('|tab' if nom == 'tbl' else '')
            lignes.append('%-4s %s' % (marque, t))
    base = os.path.splitext(os.path.basename(chemin))[0]
    for n in livre.z.namelist():
        if n.startswith('word/media/'):
            os.makedirs(os.path.join(sortie, base), exist_ok=True)
            open(os.path.join(sortie, base, os.path.basename(n)), 'wb').write(livre.z.read(n))
    return lignes, rapport


def rendre_pdf(chemin, sortie):
    import fitz
    base = os.path.splitext(os.path.basename(chemin))[0]
    noms = []
    for i, page in enumerate(fitz.open(chemin)):
        nom = os.path.join(sortie, '%s_p%d.png' % (base, i + 1))
        page.get_pixmap(dpi=110).save(nom)
        noms.append(nom)
    return noms


def main():
    code = sys.argv[1]
    sortie = sys.argv[sys.argv.index('--sortie') + 1] if '--sortie' in sys.argv else '.'
    sortie = os.path.join(sortie, code.replace('.', '_'))
    os.makedirs(sortie, exist_ok=True)
    e = fiche(code)
    dossier = os.path.join(RACINE, 'Word', *e['dossierSource'].split('/'))
    docs = sorted(f for f in glob.glob(os.path.join(dossier, '*.docx'))
                  if not os.path.basename(f).startswith('~$'))
    # « complet » double les fichiers enon et cor : on ne le lit qu'à défaut
    separes = [f for f in docs if 'complet' not in os.path.basename(f).lower()]
    choisis = separes if len(separes) >= 2 else docs
    print('%s  %s  | %s' % (code, e['titre'], e['dossierSource']))
    for f in choisis:
        lignes, rapport = lire_docx(f, sortie)
        print('\n===== %s' % os.path.basename(f))
        print('\n'.join(lignes))
        for r in sorted(set(rapport)):
            print('  ! ' + r)
    miroir = os.path.join(MIROIR, *e['dossierSource'].split('/'))
    pdfs = e['miroir'].get('pdfEnonce', []) + e['miroir'].get('pdfCorrige', []) + e['miroir'].get('pdfEnsemble', [])
    print('\nRéférence visuelle :')
    for nom in pdfs:
        for png in rendre_pdf(os.path.join(miroir, nom), sortie):
            print('  ' + png)


if __name__ == '__main__':
    main()
