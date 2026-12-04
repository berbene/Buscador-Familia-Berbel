"""Genera arbol.html (creador de árboles) a partir de arbol_plantilla.html.

Incrusta las tipografías (Crimson Text y Source Sans 3, licencia SIL OFL, carpeta fuentes/).
Los datos NO se copian: arbol.html los lee de index.html (el buscador), así que basta con
actualizar el buscador como siempre. Con --datos se crea además una copia autónoma para
probarla sin conexión (arbol_prueba.html, que no se sube).
"""
import argparse, base64, json, re
from pathlib import Path

AQUI = Path(__file__).parent
a = argparse.ArgumentParser()
a.add_argument('--datos', action='store_true', help='crear también arbol_prueba.html con los datos dentro')
a = a.parse_args()

fuentes = {f.stem: base64.b64encode(f.read_bytes()).decode() for f in sorted((AQUI / 'fuentes').glob('*.woff'))}
plantilla = (AQUI / 'arbol_plantilla.html').read_text(encoding='utf-8')
html = plantilla.replace('/*FUENTES*/', 'window.FUENTES=' + json.dumps(fuentes) + ';')
(AQUI / 'arbol.html').write_text(html, encoding='utf-8')
print(f'arbol.html: {len(html) / 1e6:.2f} MB')
if a.datos:
    idx = (AQUI / 'index.html').read_text(encoding='utf-8')
    m = re.search(r'<script>window\.DATOS_GZ_B64="[^"]+";</script>', idx)
    prueba = html.replace('<!--DATOS_INCRUSTADOS-->', m.group(0))
    (AQUI / 'arbol_prueba.html').write_text(prueba, encoding='utf-8')
    print(f'arbol_prueba.html: {len(prueba) / 1e6:.2f} MB')
