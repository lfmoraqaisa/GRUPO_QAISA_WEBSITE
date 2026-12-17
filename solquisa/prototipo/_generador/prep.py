import csv, json, os, re, unicodedata, sys
from PIL import Image
U='/mnt/user-data/uploads/solquisa-site/wp-content/uploads/'
OUT='/tmp/onex/proto/img/'
CSV='/mnt/project-files/solquisa-migracion/catalogo-productos-fichas.csv'
def slug(s):
    s=unicodedata.normalize('NFD',s); s=''.join(c for c in s if unicodedata.category(c)!='Mn')
    return re.sub(r'[^a-z0-9]+','-',s.lower()).strip('-')
FIX={'2026/06/desengrasante-descarbonizador-1.webp':'2026/06/desengrasante-descarbonizador-1-e1782743584649.webp','2026/06/blanqueador-y-sanitizante-para-utensilios-de-cocina-1.webp':'2026/06/blanqueador-y-sanitizante-para-utensilios-de-cocina-1-e1782749289392.webp','2026/06/pulidor-de-cubertería-1.webp':'2026/06/pulidor-de-cubertería-1-e1782761633912.webp','2026/06/restaurador-para-cuberteria-1.webp':'2026/06/restaurador-para-cuberteria-1-e1782751923210.webp'}
LK={'LIMPIEZA Y DESINFECCIÓN DE LAVANDERÍAS':'lavanderia','SOLUCIONES DE DESMANCHADO PROFESIONAL':'desmanchadores','HIGIENE PARA HABITACIONES Y ZONAS COMUNES':'habitaciones','LIMPIEZA Y DESINFECCIÓN PROFESIONAL':'limpieza','LIMPIEZA PROFESIONAL DE COCINAS Y RESTAURANTES':'cocinas','LIMPIEZA POTENTE PARA PARRILLAS Y ASADORES':'parrillas','HIGIENE TOTAL PARA LA INDUSTRIA LECHERA':'lecheria','SANITIZACIÓN PROFESIONAL PARA CERVECERÍAS':'sanibirra'}
DEF={'lavanderia':'BLANQUEADORES Y DESINFECTANTES','habitaciones':'LIMPIEZA Y DESINFECCIÓN PARA HABITACIONES Y ÁREAS PÚBLICAS','limpieza':'LÍNEA PROFESIONAL DE LIMPIEZA Y DESINFECCIÓN','lecheria':'LÍNEA SANITIZACIÓN LECHERA','sanibirra':'LIMPIEZA Y DESINFECCIÓN PARA EQUIPOS DE CERVECERÍAS','parrillas':'LÍNEA PROFESIONAL PARRILLERA'}
rows=list(csv.DictReader(open(CSV,encoding='utf-8-sig')))
cat=[]
for x in rows:
    lin=x['linea_propuesta'] or x['linea']; l=LK[lin]
    sub=(x['sublinea_propuesta'] or x['sublinea']) or DEF[l]
    src=FIX.get(x['imagen_uploads'],x['imagen_uploads'])
    base=os.path.splitext(os.path.basename(src))[0]
    base=re.sub(r'-e\d{10,}$','',base)
    fn='p-'+slug(base)+'.webp'
    if not os.path.exists(OUT+fn):
        p=U+src
        if not os.path.exists(p):
            d=os.path.dirname(p); n=unicodedata.normalize('NFC',os.path.basename(p))
            p=os.path.join(d,next(f for f in os.listdir(d) if unicodedata.normalize('NFC',f)==n))
        im=Image.open(p); im=im.convert('RGBA'); im.thumbnail((420,420)); im.save(OUT+fn,'WEBP',quality=82)
    nota=''
    if 'NYH' in x['titulo'].upper() or 'pendiente' in (x['nota_revision'] or '').lower(): nota=x['nota_revision']
    cat.append(dict(t=x['titulo'].strip(),s=x['slug'],l=l,sub=sub,d=(x['descripcion_propuesta'] or x['descripcion']).strip(),img=fn,o=int(x['orden'] or 0),rev=bool(x['revisar'] and not x['accion'])))
json.dump(cat,open('/tmp/onex/catalogo.json','w',encoding='utf-8'),ensure_ascii=False,indent=0)
import collections
print(len(cat), collections.Counter(c['l'] for c in cat))
print(len(set(c['img'] for c in cat)),'imgs')
print([ (c['t'],c['img']) for c in cat if c['t'].startswith('NY')])
