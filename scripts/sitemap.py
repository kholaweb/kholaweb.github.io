"""Ecrit sitemap.xml et robots.txt a partir des adresses canoniques des pages.

  python scripts/sitemap.py
"""
import re
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
SITE = 'https://hdehaan.pages-perso.free.fr/'

pages = [RACINE / 'index.htm'] + sorted((RACINE / 'exercices').rglob('*.html'))
adresses = []
for page in pages:
    m = re.search(r'<link rel="canonical" href="([^"]+)"', page.read_text(encoding='utf-8', errors='replace'))
    if m and m.group(1).startswith(SITE):
        adresses.append(m.group(1))

xml = ['<?xml version="1.0" encoding="UTF-8"?>',
       '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
xml += ['  <url><loc>%s</loc></url>' % a for a in adresses]
xml.append('</urlset>')
(RACINE / 'sitemap.xml').write_text('\n'.join(xml) + '\n', encoding='utf-8', newline='\n')
(RACINE / 'robots.txt').write_text('User-agent: *\nDisallow:\n\nSitemap: %ssitemap.xml\n' % SITE,
                                   encoding='utf-8', newline='\n')
print(len(adresses), 'adresses')
