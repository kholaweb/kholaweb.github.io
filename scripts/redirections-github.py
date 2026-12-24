# -*- coding: utf-8 -*-
"""Ecrit, pour GitHub Pages, une page de renvoi a chaque ancienne adresse d'exercice refait.

GitHub Pages ne lit pas .htaccess : les redirections 301 n'y agissent pas, et l'ancienne
arborescence electricite/ n'est pas dans le depot. Les regles RedirectMatch de .htaccess
restent la seule liste ; ce script la traduit en pages « meta refresh ».

    py scripts/redirections-github.py

preparer-free.py ne recopie pas ces dossiers : sur free.fr les anciennes pages restent en
place et .htaccess les redirige.
"""
import re
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
ANCIEN = RACINE.parent / 'Kholaweb Reloaded'
REGLE = re.compile(r'^\s*RedirectMatch 301 \^/(\S+?)\(/\.\*\)\?\$ /(\S+)\s*$', re.M)
PAGE = '''<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="utf-8">
<title>Page déplacée</title>
<meta name="robots" content="noindex">
<meta http-equiv="refresh" content="0; url={cible}">
</head>
<body>
<p>Cet exercice a changé d'adresse : <a href="{cible}">suivre le lien</a>.</p>
</body>
</html>
'''

regles = REGLE.findall((RACINE / '.htaccess').read_text(encoding='utf-8', errors='replace'))
ecrits, sans_cible = 0, []
for dossier, cible in regles:
    if not (RACINE / cible).exists():
        sans_cible.append(cible)
        continue
    nom = dossier.rsplit('/', 1)[-1]
    noms = {nom + '_enon.htm'}
    if (ANCIEN / dossier).is_dir():
        noms |= {p.name for p in (ANCIEN / dossier).glob('*.htm')}
    for n in sorted(noms):
        p = RACINE / dossier / n
        p.parent.mkdir(parents=True, exist_ok=True)
        relatif = '../' * (dossier.count('/') + 1) + cible
        p.write_text(PAGE.format(cible=relatif), encoding='utf-8', newline='\n')
        ecrits += 1

print(len(regles), 'règles,', ecrits, 'pages de renvoi,', len(sans_cible), 'cible(s) absente(s)')
