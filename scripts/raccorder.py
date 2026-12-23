"""Raccorde au site les pages composées : sommaire, navigation, catalogue,
redirection 301 et page de rubrique héritée.

    py scripts/raccorder.py E1.5 E1.6 ...

Les fichiers sont modifiés par substitution d'octets : leurs fins de ligne et leur
encodage (windows-1252 pour la page héritée) restent intacts. Relancer le script
ne change rien de plus. Composer les pages ensuite.
"""
import re, sys
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
CAT = RACINE / 'data' / 'exercises.json'
sys.stdout.reconfigure(encoding='utf-8', errors='backslashreplace')


def remplacer(fichier, ancien, nouveau):
    b = fichier.read_bytes()
    n = b.count(ancien.encode('ascii'))
    if n:
        fichier.write_bytes(b.replace(ancien.encode('ascii'), nouveau.encode('ascii')))
    return n


def main(codes):
    for code in codes:
        texte = CAT.read_bytes().decode('utf-8')
        m = re.search(r'"code": "%s",.*?"externalUrl": "([^"]+)",\s*"hasCorrige": \w+,\s*"contentFile": (null|"[^"]*")'
                      % re.escape(code), texte, re.S)
        if not m:
            sys.exit('%s : entrée introuvable dans le catalogue' % code)
        ancien = m.group(1).split('hdehaan.free.fr/', 1)[1]          # electricite/e_1/e_1_5/e_1_5_enon.htm
        discipline = ancien.split('/')[0]
        chapitre = code.split('.')[0].lower()
        nom = code.lower().replace('.', '_') + '.html'
        nouveau = 'exercices/%s/%s/%s' % (discipline, chapitre, nom)

        bloc = m.group(0)
        bloc2 = re.sub(r'"hasCorrige": \w+', '"hasCorrige": true', bloc)
        bloc2 = re.sub(r'"contentFile": (null|"[^"]*")', '"contentFile": "%s"' % nouveau, bloc2)
        CAT.write_bytes(texte.replace(bloc, bloc2).encode('utf-8'))

        n_index = remplacer(RACINE / 'index.htm', 'href="%s"' % ancien, 'href="%s"' % nouveau)
        n_herite = remplacer(RACINE / 'page_base_electricite.htm', 'href="%s"' % ancien, 'href="%s"' % nouveau)
        n_pages = sum(remplacer(p, 'href="../../../%s"' % ancien, 'href="%s"' % nom)
                      for p in (RACINE / 'exercices' / discipline / chapitre).glob('*.html'))

        dossier = '/'.join(ancien.split('/')[:-1])
        regle = 'RedirectMatch 301 ^/%s(/.*)?$ /%s' % (dossier, nouveau)
        ht = RACINE / '.htaccess'
        b = ht.read_bytes()
        ajout = 0
        if regle.encode('ascii') not in b:
            fin = b'\r\n' if b'\r\n' in b else b'\n'
            dernieres = list(re.finditer(rb'^([ \t]*)RedirectMatch 301 [^\r\n]*', b, re.M))
            d = dernieres[-1]
            ht.write_bytes(b[:d.end()] + fin + d.group(1) + regle.encode('ascii') + b[d.end():])
            ajout = 1
        print('%s → %s | sommaire %d, page héritée %d, voisines %d, redirection +%d'
              % (code, nouveau, n_index, n_herite, n_pages, ajout))


if __name__ == '__main__':
    main(sys.argv[1:])
