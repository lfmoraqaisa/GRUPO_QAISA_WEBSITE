# -*- coding: utf-8 -*-
"""Saca del PDF de Figma (QAISA-Diseno-web.pdf) los vectores y las fotos que usa el prototipo.

Uso:  python extraer_pdf.py QAISA-Diseno-web.pdf CARPETA_SVG CARPETA_IMG
Requiere: pip install pymupdf pillow
Las coordenadas son puntos del PDF (página de 1440 de ancho). Si Pixel manda otra versión
del PDF y algo se movió, se corrigen aquí.
"""
import sys, os, pymupdf
from PIL import Image
PDF, SVG_DIR, IMG_DIR = sys.argv[1:4]
os.makedirs(SVG_DIR, exist_ok=True); os.makedirs(IMG_DIR, exist_ok=True)
d = pymupdf.open(PDF)
def svg(pg,x0,y0,x1,y1,out,fillover=None,skipfill=()):
    p=d[pg-1];clip=pymupdf.Rect(x0,y0,x1,y1);parts=[]
    for dr in p.get_drawings():
        r=dr['rect']
        if not clip.contains(r): continue
        f=dr.get('fill')
        if not f: continue
        hx='#%02x%02x%02x'%tuple(int(round(v*255)) for v in f)
        if hx in skipfill: continue
        if r.width>=(x1-x0)*0.98 and r.height>=(y1-y0)*0.98: continue
        dd=[]
        last=None
        for it in dr['items']:
            if it[0]=='l':
                a,b=it[1],it[2]
                if last is None or abs(last.x-a.x)>.01 or abs(last.y-a.y)>.01: dd.append(f'M{a.x-x0:.2f} {a.y-y0:.2f}')
                dd.append(f'L{b.x-x0:.2f} {b.y-y0:.2f}');last=b
            elif it[0]=='c':
                a,c1,c2,b=it[1:5]
                if last is None or abs(last.x-a.x)>.01 or abs(last.y-a.y)>.01: dd.append(f'M{a.x-x0:.2f} {a.y-y0:.2f}')
                dd.append(f'C{c1.x-x0:.2f} {c1.y-y0:.2f} {c2.x-x0:.2f} {c2.y-y0:.2f} {b.x-x0:.2f} {b.y-y0:.2f}');last=b
            elif it[0]=='re':
                q=it[1];dd.append(f'M{q.x0-x0:.2f} {q.y0-y0:.2f}H{q.x1-x0:.2f}V{q.y1-y0:.2f}H{q.x0-x0:.2f}Z');last=None
            elif it[0]=='qu':
                q=it[1];dd.append(f'M{q.ul.x-x0:.2f} {q.ul.y-y0:.2f}L{q.ur.x-x0:.2f} {q.ur.y-y0:.2f}L{q.lr.x-x0:.2f} {q.lr.y-y0:.2f}L{q.ll.x-x0:.2f} {q.ll.y-y0:.2f}Z');last=None
        if dr.get('closePath'): dd.append('Z')
        rule='evenodd' if dr.get('even_odd') else 'nonzero'
        col=fillover or hx
        op=dr.get('fill_opacity') or 1
        parts.append(f'<path fill="{col}" fill-rule="{rule}"{"" if op==1 else f" fill-opacity=\"{op:.2f}\""} d="{"".join(dd)}"/>')
    s=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {x1-x0:.0f} {y1-y0:.0f}">'+''.join(parts)+'</svg>'
    open(out,'w').write(s)

C = 'currentColor'
VECTORES = [  # página, x0, y0, x1, y1, nombre, color forzado
 (1, 100, 170, 400, 325, 'logo-hero', None), (1, 110, 22, 230, 85, 'logo-header', None),
 (1, 80, 3122, 300, 3224, 'logo-footer', None), (1, 728, 2250, 1296, 2680, 'mapa', None),
 (1, 105, 2405, 125, 2430, 'pin', None), (1, 1303, 41, 1325, 63, 'ic-buscar', C),
 (1, 123, 1006, 145, 1032, 'ic-l-desengrasantes', C), (1, 540, 1006, 562, 1032, 'ic-l-pasivadores', C),
 (1, 956, 1007, 980, 1031, 'ic-l-fosfatos', C), (1, 113, 1258, 138, 1284, 'ic-l-decapantes', C),
 (1, 539, 1265, 562, 1288, 'ic-l-removedores', C), (1, 957, 1265, 980, 1287, 'ic-l-pintura', C),
 (1, 123, 1521, 144, 1545, 'ic-l-anticorrosivos', C), (1, 541, 1521, 561, 1545, 'ic-l-lubricantes', C),
 (1, 956, 1522, 980, 1542, 'ic-l-poliuretanos', C), (1, 123, 2055, 153, 2083, 'ic-s-asesoria', C),
 (1, 542, 2053, 568, 2083, 'ic-s-investigacion', C), (1, 960, 2054, 985, 2082, 'ic-s-medida', C),
 (2, 138, 685, 160, 711, 'ic-n-compromiso', C), (2, 554, 686, 579, 711, 'ic-n-mision', C),
 (2, 970, 688, 997, 708, 'ic-n-vision', C), (4, 166, 733, 186, 759, 'ic-c-ubicacion', C),
 (4, 164, 821, 188, 841, 'ic-c-correo', C), (4, 164, 905, 188, 929, 'ic-c-telefono', C)]
for pg, x0, y0, x1, y1, n, col in VECTORES:
    svg(pg, x0, y0, x1, y1, os.path.join(SVG_DIR, n + '.svg'), col)

# Fotos incrustadas (xref del PDF -> nombre). Los xref cambian si cambia el PDF.
FOTOS = {24: 'hero-inicio', 402: 'hero-nosotros', 509: 'hero-productos', 635: 'hero-contacto', 180: 'acerca', 691: 'mapa-ubicacion',
 90: 'linea-desengrasantes', 103: 'linea-pasivadores', 114: 'linea-fosfatos', 123: 'linea-decapantes', 132: 'linea-removedores',
 141: 'linea-pintura-en-polvo', 150: 'linea-anticorrosivos', 159: 'linea-lubricantes', 168: 'linea-poliuretanos',
 856: 'socio-bulk-chemicals', 1107: 'socio-cin', 1115: 'socio-decoral', 1123: 'socio-wagner', 1131: 'socio-inprisa',
 1334: 'socio-momentive', 1342: 'socio-repi', 1350: 'socio-purcom'}
for x, n in FOTOS.items():
    pix = pymupdf.Pixmap(d, x)
    if pix.n - pix.alpha > 3: pix = pymupdf.Pixmap(pymupdf.csRGB, pix)
    tmp = os.path.join(IMG_DIR, '_tmp.png'); pix.save(tmp)
    im = Image.open(tmp).convert('RGB'); os.remove(tmp)
    if n.startswith('socio'): im.save(os.path.join(IMG_DIR, n + '.png'), optimize=True); continue
    tope = 1280 if n.startswith('linea') else 1600
    if im.width > tope: im = im.resize((tope, round(im.height * tope / im.width)), Image.LANCZOS)
    im.save(os.path.join(IMG_DIR, n + '.jpg'), quality=78, optimize=True, progressive=True)
print('listo')
