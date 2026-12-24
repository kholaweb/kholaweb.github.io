"""Typographie des formules, selon les règles des ouvrages Kholor.

Indice « o » et indices abréviatifs (maximum, coupure, caractéristique) en romain ;
exponentielle en romain. Les indices qui nomment un point, une branche ou un rang
restent en italique.
"""
import re

FORMULE = re.compile(r'(\\\(.*?\\\)|\\\[.*?\\\])', re.S)
INDICE = re.compile(r'_(?:\{(o|m|c|e|co|eq|th)\}|(o|m|c|e)(?![A-Za-z]))')
# « e » suivi d'un exposant qui commence comme un argument de temps ou de phase
EXPONENTIELLE = re.compile(r'(?<![A-Za-z\\{_])e\^\{(?=-|r_|\\left\(r_|\\mathrm\{j\})')


def formule(tex):
    tex = INDICE.sub(lambda m: r'_{\mathrm{%s}}' % (m.group(1) or m.group(2)), tex)
    return EXPONENTIELLE.sub(lambda m: r'\mathrm{e}^{', tex)


def page(texte):
    """Applique les règles aux seules formules d'une page HTML."""
    return FORMULE.sub(lambda m: formule(m.group(1)), texte)
