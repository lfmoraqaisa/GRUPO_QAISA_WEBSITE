"""Genera el prototipo completo de Solquisa.  Uso: python3 build2.py OUTDIR catalogo.json"""
import json, sys, os
sys.path.insert(0, os.path.dirname(__file__))
from comun import IC, E, contacto_lista, CTA, footer, FORM

OUT = sys.argv[1]
CAT = json.load(open(sys.argv[2], encoding='utf-8'))
os.makedirs(f'{OUT}/js', exist_ok=True)

DESC_SITE = ('Prototipo estático del sitio de Solquisa (productos químicos de limpieza industrial de Grupo Qaisa) '
             'preparado para reconstruirse en Squarespace 7.1: inicio, nuestros productos, 8 líneas con sus 110 productos, '
             'ficha de producto, buscador, soluciones químicas, sector hotelero con formulario de 2 pasos, contacto y páginas de gracias.')

# ------------------------------------------------------------------ líneas
# clave, archivo, body id, nombre corto, H1 banner, subtítulo, banner, texto a la izquierda, intro, orden de sublíneas, color
LINEAS = [
 dict(k='lavanderia', f='lavanderia.html', id='LAVANDERIA', n='Línea de lavandería', c='#D32853',
      h1='Limpieza y desinfección de lavanderías', ban='banner-lavanderia.jpg', izq=False,
      sub='Brindamos soluciones completas para el lavado y desinfección de prendas textiles en la industria hotelera, hospitalaria y comercial.',
      intro='Detergentes, blanqueadores, aditivos y suavizantes para lavanderías industriales, con fichas técnicas y acompañamiento de nuestro equipo.',
      orden=['PRODUCTOS DE APLICACIÓN MANUAL', 'PRODUCTOS PARA DOSIFICACIÓN AUTOMÁTICA', 'ADITIVOS DE LAVADO Y CONTROL DEL PROCESO',
             'BLANQUEADORES Y DESINFECTANTES', 'ACABADO FINAL Y CUIDADO DE LOS TEXTILES']),
 dict(k='desmanchadores', f='desmanchadores.html', id='DESMANCHADORES', n='Línea de desmanchadores', c='#D32853',
      h1='Soluciones de desmanchado profesional', ban='banner-desmanchadores.jpg', izq=True,
      sub='Eliminación eficaz de manchas difíciles en textiles y superficies, ideal para lavanderías y hoteles.',
      intro='Nuestra experiencia y conocimiento técnico nos permiten brindar al mercado soluciones diferenciadas para la restauración de prendas manchadas.',
      orden=['DESMANCHADORES DE APLICACIÓN LOCALIZADA', 'PRODUCTOS DE RECUPERACIÓN POR INMERSIÓN O EN LAVADO']),
 dict(k='habitaciones', f='habitaciones.html', id='HABITACIONES', n='Línea de habitaciones', c='#0E78B2',
      h1='Higiene para habitaciones y zonas comunes', ban='banner-habitaciones.jpg', izq=False,
      sub='Productos diseñados para mantener espacios impecables y seguros en hoteles, oficinas y centros de atención.',
      intro='Contamos con productos que brindan soluciones integrales para la limpieza y desinfección de habitaciones y áreas públicas.', orden=[]),
 dict(k='limpieza', f='limpieza-desinfeccion.html', id='LIMPIEZA', n='Limpieza y desinfección', c='#0E78B2',
      h1='Limpieza y desinfección profesional', ban='banner-limpieza.jpg', izq=False,
      sub='Soluciones efectivas para la higiene y desinfección de todo tipo de instalaciones industriales y comerciales.',
      intro='Brindamos al mercado soluciones profesionales que aseguran la limpieza y desinfección de sus instalaciones.', orden=[]),
 dict(k='cocinas', f='cocinas.html', id='COCINAS', n='Línea de cocinas', c='#E86E00',
      h1='Limpieza profesional de cocinas y restaurantes', ban='banner-cocinas.jpg', izq=False,
      sub='Fórmulas poderosas para la limpieza de superficies, utensilios y equipos en cocinas industriales.',
      intro='Ofrecemos al mercado soluciones profesionales que aseguran la limpieza y desinfección de cocinas y restaurantes.',
      orden=['LAVADO MANUAL DE VAJILLA Y UTENSILIOS', 'LAVADO EN MÁQUINAS LAVAPLATOS', 'DESENGRASANTES PROFESIONALES',
             'SANITIZACIÓN Y DESINFECCIÓN', 'HIGIENE Y ACABADO']),
 dict(k='parrillas', f='parrillas.html', id='PARRILLAS', n='Línea parrillera', c='#E86E00',
      h1='Limpieza potente para parrillas y asadores', ban='banner-parrillas.jpg', izq=True,
      sub='Productos formulados para remover grasa y residuos en áreas de cocina con alto uso de calor y fuego directo.',
      intro='Desengrasantes, pulidores, protectores e iniciadores de fuego para mantener parrillas y asadores limpios y en buen estado.', orden=[]),
 dict(k='lecheria', f='lecheria.html', id='LECHERIA', n='Lechería', c='#859923',
      h1='Higiene total para la industria lechera', ban='banner-lecheria.jpg', izq=False,
      sub='Soluciones sanitizantes que aseguran la limpieza de equipos, utensilios y áreas en procesos lácteos.',
      intro='Brindamos al sector lechero soluciones completas para una efectiva limpieza y desinfección.', orden=[]),
 dict(k='sanibirra', f='sanibirra.html', id='SANIBIRRA', n='SaniBirra', c='#CB9400',
      h1='Sanitización profesional para cervecerías', ban='banner-sanibirra.jpg', izq=False,
      sub='Línea especializada para la limpieza y desinfección en procesos de producción cervecera artesanal e industrial.',
      intro='De la mano del sector cervecero hemos desarrollado productos que cubren las necesidades generales de limpieza y desinfección.', orden=[]),
]
LX = {l['k']: l for l in LINEAS}

GRUPOS = [
 ('Lavandería y desmanchadores', ['lavanderia', 'desmanchadores']),
 ('Habitaciones y áreas públicas', ['habitaciones', 'limpieza']),
 ('Cocinas y parrillas', ['cocinas', 'parrillas']),
 ('Industria', ['lecheria', 'sanibirra']),
]


def header(activo):
    folder = '<li><a href="productos.html"><b>Todos los productos</b></a></li>'
    for g, ks in GRUPOS:
        folder += f'<li class="folder-grupo">{E(g)}</li>' + ''.join(f'<li><a href="{LX[k]["f"]}">{E(LX[k]["n"])}</a></li>' for k in ks)
    folder += '<li class="folder-grupo">A la medida</li><li><a href="soluciones-quimicas.html">Soluciones químicas</a></li>'

    def item(n, h, key):
        cls = 'header-nav-item' + (' header-nav-item--active' if key == activo else '')
        return f'<li class="{cls}"><a href="{h}">{n}</a></li>'
    return f'''<div class="proto-bar"><b>Prototipo local · no es el sitio real</b>
<a href="index.html">Inicio</a><a href="productos.html">Productos</a><a href="lavanderia.html">Una línea</a><a href="producto.html#dcs">Ficha</a><a href="buscar.html">Buscador</a><a href="hoteleria.html">Sector hotelero</a><a href="contacto.html">Contacto</a><a href="gracias.html">Gracias</a></div>
<header class="header">
 <div class="header-top"><a class="header-title-logo" href="index.html"><img src="img/logo-solquisa.png" alt="Solquisa, innovación química" width="182" height="86"></a></div>
 <nav class="header-nav" id="nav">
  <button class="burger" aria-expanded="false" aria-controls="menu">☰ Menú</button>
  <ul class="header-nav-list" id="menu">
   {item('Inicio', 'index.html', 'inicio')}
   <li class="header-nav-item header-nav-folder{' header-nav-item--active' if activo == 'productos' else ''}"><a href="productos.html">Productos ▾</a><ul class="header-nav-folder-content">{folder}</ul></li>
   {item('Sector hotelero', 'hoteleria.html', 'hotel')}
   {item('Línea de cocinas', 'cocinas.html', 'cocinas')}
   {item('Línea parrillera', 'parrillas.html', 'parrillas')}
   {item('Contáctanos', 'contacto.html', 'contacto')}
   {item('Grupo Qaisa', 'https://www.grupoqaisa.com/', 'gq')}
   <li class="header-search"><form role="search" onsubmit="return buscar(this)"><input type="search" placeholder="Buscar productos" aria-label="Buscar productos"><button type="submit" aria-label="Buscar">{IC['lupa']}</button></form></li>
  </ul>
 </nav>
</header>'''


FONTS_SQ = 'family=Quicksand:wght@300;400;500;600;700&family=Montserrat:wght@400;500;600'


def page(fname, title, body_id, activo, main, extra_js='', con_footer=True, body_cls=''):
    doc = f'''<!DOCTYPE html>
<html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(title)}</title>
<meta name="claude:search" content="{E(DESC_SITE)}">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?{FONTS_SQ}&display=swap" rel="stylesheet">
<link rel="stylesheet" href="css/sitio-base.css"><link rel="stylesheet" href="css/maquetacion.css"><link rel="stylesheet" href="css/squarespace-custom.css">
</head><body id="{body_id}"{f' class="{body_cls}"' if body_cls else ''}>
{header(activo)}
<main>
{main}
</main>
{footer() if con_footer else ''}
<script src="js/sitio.js"></script>{extra_js}
</body></html>'''
    open(f'{OUT}/{fname}', 'w', encoding='utf-8').write(doc)


def card(p):
    return (f'<a class="summary-item" href="producto.html#{p["s"]}"><div class="summary-thumbnail-container">'
            f'<img src="img/{p["img"]}" alt="{E(p["t"].title())}" loading="lazy"></div>'
            f'<h3 class="summary-title">{E(p["t"])}</h3><p class="summary-excerpt">{E(p["d"])}</p></a>')


def ancla(s):
    import re, unicodedata
    s = unicodedata.normalize('NFD', s)
    s = ''.join(c for c in s if unicodedata.category(c) != 'Mn')
    return re.sub(r'[^a-z0-9]+', '-', s.lower()).strip('-')


def banner(img, h1, sub, izq, extra=''):
    return f'''<section class="page-section banner-linea{' texto-izquierda' if izq else ''}">
 <div class="section-background"><img src="img/{img}" alt=""></div>
 <div class="content"><div class="texto-banner"><h1>{E(h1)}</h1>
  <p>{E(sub)}</p>{extra}</div></div></section>'''


# ------------------------------------------------------------------ páginas de línea
for L in LINEAS:
    prods = sorted([p for p in CAT if p['l'] == L['k']], key=lambda p: p['o'])
    subs = L['orden'] or []
    for p in prods:
        if p['sub'] not in subs:
            subs.append(p['sub'])
    nav = ''
    if len(subs) > 1:
        nav = '<div class="sublineas-nav">' + ''.join(f'<a href="#{ancla(s)}">{E(s.capitalize())}</a>' for s in subs) + '</div>'
    secs = ''
    for i, s in enumerate(subs):
        items = ''.join(card(p) for p in prods if p['sub'] == s)
        n = sum(1 for p in prods if p['sub'] == s)
        secs += (f'<section class="page-section{" seccion-gris" if i % 2 else ""}" id="{ancla(s)}"><div class="content">'
                 f'<h2 class="titulo-sublinea">{E(s)}</h2><div class="summary-item-list">{items}</div></div></section>')
    main = f'''{banner(L["ban"], L["h1"], L["sub"], L["izq"])}
<section class="page-section" style="padding-bottom:20px"><div class="content"><p class="intro-linea">{E(L["intro"])}</p>
<p class="conteo-linea">{len(prods)} productos</p>{nav}</div></section>
{secs}
{CTA}'''
    page(L['f'], f'Solquisa · {L["n"]} (prototipo)', f'collection-{L["id"]}', 'cocinas' if L['k'] == 'cocinas' else 'parrillas' if L['k'] == 'parrillas' else 'productos', main)

# ------------------------------------------------------------------ catálogo para ficha y buscador
js = {'lineas': {L['k']: dict(n=L['n'], f=L['f'], c=L['c']) for L in LINEAS},
      'productos': [dict(t=p['t'], s=p['s'], l=p['l'], sub=p['sub'], d=p['d'], img=p['img']) for p in sorted(CAT, key=lambda p: ([L['k'] for L in LINEAS].index(p['l']), p['o']))]}
open(f'{OUT}/js/catalogo.js', 'w', encoding='utf-8').write(
    '/* Catálogo de Solquisa (110 productos) generado desde data/solquisa/catalogo-productos-fichas.csv.\n'
    '   Solo lo usa el prototipo (ficha y buscador). En Squarespace cada producto es una entrada del blog "Catálogo". */\n'
    'window.CATALOGO = ' + json.dumps(js, ensure_ascii=False, separators=(',', ':')) + ';\n')

# ------------------------------------------------------------------ INICIO
mos = [('Lavandería y desmanchadores', 'tile-lavanderia.jpg', '#D32853', 'lavanderia.html'), ('Lechería', 'tile-lecheria.jpg', '#859923', 'lecheria.html'),
       ('Habitaciones y áreas públicas', 'tile-habitaciones.jpg', '#0E78B2', 'habitaciones.html'), ('Cocinas y restaurantes', 'tile-cocinas.jpg', '#E86E00', 'cocinas.html'),
       ('SaniBirra', 'tile-sanibirra.jpg', '#CB9400', 'sanibirra.html'), ('Especialidades químicas', 'tile-especialidades.jpg', '#3F227C', 'soluciones-quimicas.html')]
mos_html = ''.join(f'<a class="mosaico" href="{h}" style="--tono:{c}"><img src="img/{i}" alt="" loading="lazy"><span>{E(n)}</span></a>' for n, i, c, h in mos)
inicio = f'''<section class="page-section" style="padding-top:34px">
 <div class="content grid-hero">
  <div class="tarjeta hero-a"><img src="img/lab2.jpg" alt="">
   <h1>Expertos en limpieza industrial, aliados en cada proceso</h1>
   <p>Más de 20 años combinando productos de alta calidad con asesoría técnica personalizada para cuidar su negocio como si fuera nuestro.</p>
   <p><a class="sqs-block-button-element sqs-button-element--primary" href="#cotizar">Solicite una cotización</a></p></div>
  <div class="tarjeta hero-b"><h2>¿Por qué elegirnos?</h2>
   <p>Capacitamos a su equipo, damos seguimiento técnico y brindamos soluciones mediante productos de alta calidad, amigables con el ambiente.<em>Reciba lo que necesita, donde lo necesita, con respaldo real.</em></p></div>
 </div></section>
<section class="page-section" style="padding-top:20px">
 <div class="content"><h2 class="titulo-verde">Categorías de productos</h2><div class="grid-3">{mos_html}</div>
 <p class="centrado" style="margin-top:30px"><a class="sqs-block-button-element sqs-button-element--secondary" href="productos.html">Ver todas las líneas</a></p></div></section>
<section class="page-section" style="padding-top:10px">
 <div class="content quienes">
  <div class="quienes-texto"><h2>¿Quiénes somos?</h2>
   <p>En Solquisa somos una empresa 100% costarricense con más de 20 años ofreciendo productos químicos de alta calidad para la limpieza profesional en sectores como hotelería, lavandería, lecherías e industria alimentaria.</p>
   <p>Nos caracterizamos por un servicio cercano, visitas técnicas, capacitaciones certificadas y fórmulas propias desarrolladas en nuestro laboratorio. Brindamos asesoría personalizada, soporte continuo y entregas en todo el país con nuestra flotilla.</p>
   <div class="somos-parte">Somos parte de: <img src="img/logo-grupo-qaisa.png" alt="Grupo Qaisa"></div></div>
  <img src="img/lab.jpg" alt="Laboratorio de Solquisa" loading="lazy">
 </div></section>
<section class="page-section form-azul formulario-oscuro" id="cotizar">
 <div class="content"><h2>¿Desea más información?</h2><p class="intro">Por favor, complete el formulario a continuación para que podamos atender sus consultas o necesidades.</p>{FORM}</div></section>'''
page('index.html', 'Solquisa · Inicio (prototipo)', 'collection-INICIO', 'inicio', inicio)

# ------------------------------------------------------------------ NUESTROS PRODUCTOS
tarjetas = [
 ('Línea profesional de lavandería', 'Brindamos soluciones completas para el lavado y desinfección de prendas textiles en la industria hotelera, hospitalaria y comercial.', 'tile-lavanderia.jpg', '#D32853', 'lavanderia.html'),
 ('Línea profesional de desmanchadores', 'Nuestra experiencia y conocimiento técnico nos permiten brindar al mercado soluciones diferenciadas para la restauración de prendas manchadas.', 'card-desmanchadores.jpg', '#D32853', 'desmanchadores.html'),
 ('Línea de sanitización lechera', 'Brindamos al sector lechero soluciones completas para una efectiva limpieza y desinfección.', 'tile-lecheria.jpg', '#859923', 'lecheria.html'),
 ('Línea profesional de habitaciones', 'Contamos con productos que brindan soluciones integrales para la limpieza y desinfección de habitaciones y áreas públicas.', 'card-habitaciones.jpg', '#0E78B2', 'habitaciones.html'),
 ('Línea profesional de limpieza y desinfección', 'Brindamos al mercado soluciones profesionales que aseguran la limpieza y desinfección de sus instalaciones.', 'card-limpieza.jpg', '#0E78B2', 'limpieza-desinfeccion.html'),
 ('Línea de especialidades químicas', 'Desde nuestro laboratorio de investigación y desarrollo contamos con personal capacitado para brindar soluciones a problemas específicos de la industria.', 'tile-especialidades.jpg', '#3F227C', 'soluciones-quimicas.html'),
 ('Línea profesional de cocinas y restaurantes', 'Ofrecemos al mercado soluciones profesionales que aseguran la limpieza y desinfección de cocinas y restaurantes.', 'card-cocinas.jpg', '#E86E00', 'cocinas.html'),
 ('Línea profesional parrillera', 'Productos formulados para remover grasa y residuos en áreas con alto uso de calor y fuego directo.', 'card-parrillas.jpg', '#E86E00', 'parrillas.html'),
 ('Línea de sanitización cervecera', 'De la mano del sector cervecero hemos desarrollado productos que cubren las necesidades generales de limpieza y desinfección.', 'tile-sanibirra.jpg', '#CB9400', 'sanibirra.html'),
]
tj = ''.join(f'<div class="tarjeta-linea" style="--linea:{c}"><a href="{h}" class="tl-img"><img src="img/{i}" alt="" loading="lazy"></a>'
             f'<h3>{E(t)}</h3><p>{E(d)}</p><a class="sqs-block-button-element tl-boton" href="{h}">Ver más</a></div>' for t, d, i, c, h in tarjetas)
encuentre = [('Mantenga espacios impecables y frescos', 'tile-habitaciones.jpg', '#0E78B2', 'habitaciones.html'),
             ('Garantice higiene e inocuidad en la producción láctea', 'tile-lecheria.jpg', '#859923', 'lecheria.html'),
             ('Textiles limpios, sin manchas y con mayor vida útil', 'tile-lavanderia.jpg', '#D32853', 'lavanderia.html'),
             ('Proteja sus equipos cerveceros y conserve el sabor de cada lote', 'tile-sanibirra.jpg', '#CB9400', 'sanibirra.html'),
             ('Productos personalizados para necesidades de limpieza', 'tile-especialidades.jpg', '#3F227C', 'soluciones-quimicas.html'),
             ('Garantice cocinas limpias y sin rastro de grasa', 'tile-cocinas.jpg', '#E86E00', 'cocinas.html')]
enc = ''.join(f'<a class="mosaico mosaico-frase" href="{h}" style="--tono:{c}"><img src="img/{i}" alt="" loading="lazy"><span>{E(n)}</span></a>' for n, i, c, h in encuentre)
prod = f'''{banner('banner-productos.jpg', 'Nuestros productos', 'Nos destacamos por ofrecer productos industriales innovadores, desde soluciones para limpieza y lavandería hasta especialidades químicas, todos desarrollados con fórmulas exclusivas que garantizan calidad y eficiencia.', False,
 '<p><a class="sqs-block-button-element sqs-button-element--secondary" href="contacto.html">Cotiza tus productos</a></p>')}
<section class="page-section seccion-gris"><div class="content"><div class="grid-3 grid-tarjetas">{tj}</div></div></section>
<section class="page-section"><div class="content"><h2 class="titulo-verde">Encuentre sus soluciones de limpieza</h2><div class="grid-3">{enc}</div></div></section>
{CTA}'''
page('productos.html', 'Solquisa · Nuestros productos (prototipo)', 'collection-PRODUCTOS', 'productos', prod)

# ------------------------------------------------------------------ SOLUCIONES QUÍMICAS
sol = f'''{banner('banner-soluciones.jpg', 'Soluciones químicas personalizadas', 'Creamos fórmulas a la medida para resolver necesidades específicas en distintas industrias.', False)}
<section class="page-section"><div class="content"><p class="intro-linea">Desarrollamos y fabricamos soluciones químicas a la medida de las necesidades de su empresa. Ya sea para crear un producto exclusivo, fortalecer su marca o desarrollar una formulación específica, ponemos a su disposición nuestro equipo técnico y capacidad de producción.</p></div></section>
<section class="page-section seccion-gris"><div class="content">
 <h2 class="titulo-sublinea">Servicio de maquila</h2>
 <p class="intro-linea">Ofrecemos servicios de maquila, desarrollo de formulaciones y proyectos de marca privada (Private Label), acompañando cada etapa del proceso, desde el diseño del producto hasta el envasado y etiquetado, garantizando calidad, confidencialidad y cumplimiento de los requisitos regulatorios.</p>
 <div class="grid-3 pasos-maquila">
  <div><span>1</span><h3>Desarrollo de la fórmula</h3><p>Nuestro laboratorio diseña o ajusta la formulación según su necesidad.</p></div>
  <div><span>2</span><h3>Producción y envasado</h3><p>Fabricamos, envasamos y etiquetamos con nuestra capacidad instalada.</p></div>
  <div><span>3</span><h3>Su marca, lista para vender</h3><p>Convertimos sus ideas en productos listos para comercializar.</p></div>
 </div></div></section>
{CTA}'''
page('soluciones-quimicas.html', 'Solquisa · Soluciones químicas personalizadas (prototipo)', 'collection-SOLUCIONES', 'productos', sol)

# ------------------------------------------------------------------ FICHA DE PRODUCTO (una plantilla para los 110)
ficha = f'''<article class="entry" id="ficha">
<section class="page-section"><div class="content">
 <p class="migas"><a href="productos.html">Productos</a> › <a id="f-linea-link" href="#"></a> › <span id="f-sub"></span></p>
 <div class="ficha">
  <div class="ficha-img"><img id="f-img" src="" alt=""></div>
  <div><span class="etiqueta-linea" id="f-linea"></span><h1 id="f-titulo"></h1><p class="desc" id="f-desc"></p>
   <ul class="datos"><li><b>Línea</b><span id="f-linea2"></span></li><li><b>Sublínea</b><span id="f-sub2"></span></li></ul>
   <div class="botones"><a class="sqs-block-button-element sqs-button-element--primary" href="contacto.html">Cotizar este producto</a><a class="sqs-block-button-element sqs-button-element--secondary" id="f-wa" href="https://wa.me/50686927451">Consultar por WhatsApp</a></div>
   <p style="margin-top:22px"><a class="volver" id="f-volver" href="#">← Ver todos los productos de la línea</a></p></div>
 </div></div></section>
</article>
<section class="page-section centrado" id="f-noexiste" hidden><div class="content"><h1>Producto no encontrado</h1><p><a class="sqs-block-button-element sqs-button-element--secondary" href="productos.html">Ver todos los productos</a></p></div></section>
{CTA}'''
page('producto.html', 'Solquisa · Ficha de producto (prototipo)', 'collection-CATALOGO', 'productos', ficha,
     '\n<script src="js/catalogo.js"></script><script src="js/ficha.js"></script>')
# la ficha de muestra anterior queda como atajo
open(f'{OUT}/producto-dcs.html', 'w', encoding='utf-8').write(
    '<!DOCTYPE html><html lang="es"><head><meta charset="utf-8"><title>Solquisa · Ficha DCS</title>'
    '<meta http-equiv="refresh" content="0; url=producto.html#dcs"></head><body><a href="producto.html#dcs">Ir a la ficha de DCS</a></body></html>')

# ------------------------------------------------------------------ BUSCADOR
chips = '<button type="button" class="chip activo" data-l="">Todas</button>' + ''.join(
    f'<button type="button" class="chip" data-l="{L["k"]}" style="--linea:{L["c"]}">{E(L["n"])}</button>' for L in LINEAS)
bus = f'''<section class="page-section buscador"><div class="content">
 <h1 class="titulo-sublinea">Buscar productos</h1>
 <form class="buscador-form" role="search" onsubmit="return false"><input id="q" type="search" placeholder="Ej.: cloro, desengrasante, lavaplatos, DCS" aria-label="Buscar productos" autocomplete="off"><span class="lupa">{IC['lupa']}</span></form>
 <div class="chips" id="chips">{chips}</div>
 <p class="conteo" id="conteo" role="status"></p>
 <div class="summary-item-list" id="resultados"></div>
</div></section>
{CTA}'''
page('buscar.html', 'Solquisa · Buscador (prototipo)', 'collection-BUSCAR', '', bus,
     '\n<script src="js/catalogo.js"></script><script src="js/buscador.js"></script>')

# ------------------------------------------------------------------ CONTACTO
cont = f'''<section class="page-section contacto-hero formulario-claro">
 <div class="section-background"><img src="img/cta.jpg" alt=""></div>
 <div class="content contacto-grid">
  <div><h1>¡Contáctenos!</h1><p style="font-size:19px">Complete el formulario y nuestro equipo le responderá para atender sus consultas o necesidades. También puede escribirnos o llamarnos directamente.</p>{contacto_lista()}</div>
  <div class="tarjeta-form"><h2>Envíenos su consulta</h2>{FORM}</div>
 </div></section>'''
page('contacto.html', 'Solquisa · Contacto (prototipo)', 'collection-CONTACTO', 'contacto', cont)

# ------------------------------------------------------------------ GRACIAS
gra = '''<section class="page-section gracias-hero">
 <div class="section-background"><img src="img/gracias-fondo.jpg" alt=""></div>
 <div class="content centrado">
  <img class="logo-blanco" src="img/logo-solquisa.png" alt="Solquisa">
  <h1>¡Muchas gracias!</h1>
  <p>Agradecemos su interés por ponerse en contacto con nosotros mediante el formulario de contacto. Estaremos encantados de atenderle.</p>
  <p><a class="sqs-block-button-element sqs-button-element--primary" href="index.html">Volver al inicio</a></p>
 </div></section>'''
page('gracias.html', 'Solquisa · Gracias (prototipo)', 'collection-GRACIAS', '', gra)

# ------------------------------------------------------------------ SECTOR HOTELERO (otro sistema visual)
FONTS_H = 'family=Manrope:wght@700;800&family=Inter:wght@500;600;700&family=Source+Sans+3:wght@400;600'
CHECK = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M9.5 16.2 5.3 12l-1.4 1.4 5.6 5.6 11-11-1.4-1.4z"/></svg>'
EQUIS = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M18.3 7.1 16.9 5.7 12 10.6 7.1 5.7 5.7 7.1l4.9 4.9-4.9 4.9 1.4 1.4 4.9-4.9 4.9 4.9 1.4-1.4-4.9-4.9z"/></svg>'


def hpage(fname, title, body_id, nav_anclas, main, js=''):
    anclas = ''.join(f'<a href="{h}">{t}</a>' for t, h in nav_anclas)
    doc = f'''<!DOCTYPE html>
<html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(title)}</title>
<meta name="claude:search" content="{E(DESC_SITE)}">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?{FONTS_H}&{FONTS_SQ}&display=swap" rel="stylesheet">
<link rel="stylesheet" href="css/sitio-base.css"><link rel="stylesheet" href="css/maquetacion.css"><link rel="stylesheet" href="css/squarespace-custom.css"><link rel="stylesheet" href="css/hoteleria.css">
</head><body id="{body_id}">
<div class="proto-bar"><b>Prototipo local · no es el sitio real</b><a href="index.html">Inicio Solquisa</a><a href="hoteleria.html">Sector hotelero</a><a href="gracias-hoteleria.html">Gracias hotelería</a></div>
<header class="h-header"><div class="h-wrap">
 <a href="hoteleria.html" class="h-logo"><img src="img/logo-solquisa.png" alt="Solquisa"></a>
 <nav class="h-anclas">{anclas}</nav>
 <a class="h-boton" href="hoteleria.html#formulario">Solicitar asesoría</a>
</div></header>
<main>
{main}
</main>
<footer class="h-footer"><div class="h-wrap">
 <img src="img/logo-solquisa.png" alt="Solquisa">
 <nav><a href="contacto.html">Contacto</a><a href="#">Política de privacidad</a><a href="#">Términos</a></nav>
 <p>© 2026 Solquisa. Innovación química. Todos los derechos reservados.</p>
</div></footer>{js}
</body></html>'''
    open(f'{OUT}/{fname}', 'w', encoding='utf-8').write(doc)


def sel(id_, label, opts):
    o = ''.join(f'<option>{E(x)}</option>' for x in opts)
    return f'<div class="h-campo"><label for="{id_}">{E(label)} *</label><select id="{id_}" required><option value="" disabled selected>Seleccione una opción</option>{o}</select></div>'


def inp(id_, label, ph, tipo='text', ac=''):
    return f'<div class="h-campo"><label for="{id_}">{E(label)} *</label><input id="{id_}" type="{tipo}" placeholder="{E(ph)}" required{f" autocomplete={chr(34)}{ac}{chr(34)}" if ac else ""}></div>'


form_h = f'''<div class="h-form" id="formulario">
 <div class="h-progreso"><span id="h-paso">PASO 1 DE 2</span><span id="h-etapa">SU OPERACIÓN</span></div>
 <div class="h-barra"><i id="h-barra" style="width:50%"></i></div>
 <form id="h-form" novalidate>
  <fieldset id="paso1"><legend><h2>Conozcamos su operación</h2><p>Responda unas preguntas rápidas para ofrecerle una mejor asesoría.</p></legend>
   {sel('h-tipo', '¿Qué tipo de operación representa?', ['Hotel / Resort', 'Hotel boutique', 'Grupo hotelero / varias propiedades', 'Restaurante / cocina industrial', 'Otra empresa'])}
   {sel('h-hab', '¿Cuántas habitaciones tiene aproximadamente la propiedad?', ['Menos de 20', '20–49', '50–99', '100–199', '200 o más', 'No aplica'])}
   {sel('h-nec', '¿Cuál es su principal necesidad?', ['Lavandería', 'Habitaciones / Housekeeping', 'Cocina / desengrase', 'Limpieza y desinfección', 'Varias áreas', 'Otra'])}
   <button type="button" class="h-enviar" id="h-continuar">Continuar →</button>
  </fieldset>
  <fieldset id="paso2" hidden><legend><h2>¿Con quién podemos conversar?</h2><p>Compártanos sus datos y nuestro equipo revisará las necesidades de su operación.</p></legend>
   {inp('h-nombre', 'Nombre', 'Nombre y apellido', ac='name')}
   {inp('h-empresa', 'Hotel / Empresa', 'Nombre de la empresa', ac='organization')}
   {inp('h-tel', 'Teléfono', '+506 0000 0000', 'tel', 'tel')}
   {inp('h-correo', 'Correo electrónico', 'nombre@empresa.com', 'email', 'email')}
   <button type="submit" class="h-enviar">Solicitar asesoría</button>
   <button type="button" class="h-volver" id="h-volver">← Volver al paso anterior</button>
   <p class="h-privacidad">Usamos sus datos únicamente para contactarlo sobre esta solicitud. Consulte la <a href="#">política de privacidad</a>.</p>
  </fieldset>
 </form>
</div>'''

areas = [('Lavandería', '#D32853', ['Ropa de cama y toallas', 'Mantelería de restaurante', 'Desmanchado y blanqueo', 'Neutralizado y suavizado'], 'lavanderia.html'),
         ('Habitaciones', '#0E78B2', ['Limpieza multiuso', 'Baños y sanitarios', 'Vidrios y superficies', 'Aromatización'], 'habitaciones.html'),
         ('Cocina', '#E86E00', ['Desengrase de campanas', 'Pisos antideslizantes', 'Lavado de loza', 'Superficies en contacto con alimentos'], 'cocinas.html'),
         ('Áreas comunes y sanitización', '#76B043', ['Lobby y pasillos', 'Pisos de alto tránsito', 'Zonas húmedas y piscina', 'Desinfección de superficies'], 'limpieza-desinfeccion.html')]
areas_html = ''.join(f'<div class="h-area" style="--acento:{c}"><h3>{E(t)}</h3><ul>' + ''.join(f'<li>{E(x)}</li>' for x in li) + f'</ul><a href="{h}">Ver productos →</a></div>' for t, c, li, h in areas)
si = ['Hotel, resort u hotel boutique', 'Grupo hotelero con varias propiedades', 'Propiedad con lavandería propia', 'Hotel con restaurante y cocina', 'Una operación que compra limpieza de forma recurrente']
no = ['Busca un solo producto por una única vez', 'Necesita una cotización inmediata sin revisar la operación', 'Es consumo doméstico o de una casa de habitación']

hotel = f'''<section class="h-hero"><div class="h-wrap h-hero-grid">
 <div>
  <span class="h-eyebrow">Sector hotelero</span>
  <h1>Soluciones profesionales de limpieza para hoteles que necesitan resultados consistentes</h1>
  <p class="h-lead">Productos y asesoría para lavandería, habitaciones, cocina y áreas comunes, según las necesidades de su operación.</p>
  <ul class="h-checks"><li>{CHECK}Asesoría técnica</li><li>{CHECK}Rendimiento según uso</li><li>{CHECK}Abastecimiento recurrente</li></ul>
 </div>
 {form_h}
</div></section>
<section class="h-logos"><div class="h-wrap"><p class="h-eyebrow centrado">Operaciones hoteleras que trabajan con Solquisa</p>
 <div class="h-logos-grid"><span>Logo de cliente</span><span>Logo de cliente</span><span>Logo de cliente</span><span>Logo de cliente</span></div></div></section>
<section class="h-sec"><div class="h-wrap">
 <span class="h-eyebrow">Por qué Solquisa</span>
 <h2>No vendemos un producto suelto. Resolvemos la limpieza de una operación completa.</h2>
 <p class="h-lead">Un hotel consume en lavandería, habitaciones, cocina y áreas comunes al mismo tiempo. Trabajamos sobre ese conjunto, no sobre una compra aislada.</p>
 <div class="h-3col">
  <div class="h-pilar"><b>01</b><h3>Mejor rendimiento</h3><p>Soluciones según las necesidades de uso y operación: el tipo de suciedad, el equipo disponible y el área donde se aplica. El criterio es el resultado en operación, no el precio por litro.</p></div>
  <div class="h-pilar"><b>02</b><h3>Asesoría técnica</h3><p>Acompañamiento para seleccionar y utilizar correctamente los productos, incluyendo dosificación y uso por parte del personal de housekeeping y lavandería.</p></div>
  <div class="h-pilar"><b>03</b><h3>Abastecimiento para operación profesional</h3><p>Enfoque en necesidades recurrentes. Una sola conversación cubre todas las áreas de consumo de la propiedad, en lugar de un pedido distinto por cada una.</p></div>
 </div></div></section>
<section class="h-sec h-suave" id="areas"><div class="h-wrap">
 <span class="h-eyebrow">Soluciones por área</span>
 <h2>Cada área del hotel tiene una exigencia distinta</h2>
 <div class="h-4col">{areas_html}</div></div></section>
<section class="h-sec" id="para-usted"><div class="h-wrap h-2col">
 <div>
  <span class="h-eyebrow">Antes de escribirnos</span>
  <h2>¿Esta asesoría es para su operación?</h2>
  <p class="h-lead">Preferimos decirlo de entrada. Así usted no pierde tiempo y nosotros llegamos preparados a la conversación.</p>
  <div class="h-listas">
   <div><h3>Sí, si su operación es</h3><ul class="h-si">{''.join(f'<li>{CHECK}{E(x)}</li>' for x in si)}</ul></div>
   <div><h3>Quizá todavía no, si</h3><ul class="h-no">{''.join(f'<li>{EQUIS}{E(x)}</li>' for x in no)}</ul></div>
  </div>
  <p class="h-nota">Si su caso está en la segunda columna igual puede escribirnos: lo orientamos y le indicamos el canal correcto. Esta página está pensada para operaciones con consumo recurrente.</p>
 </div>
 <figure class="h-foto"><span>Foto pendiente</span><figcaption>Lavandería hotelera en operación: equipo y ropa de cama durante el proceso.</figcaption></figure>
</div></section>
<section class="h-sec h-oscuro" id="proceso"><div class="h-wrap">
 <span class="h-eyebrow">Cómo funciona</span>
 <h2>Tres pasos, sin vueltas</h2>
 <ol class="h-pasos">
  <li><b>1</b><h3>Complete el formulario</h3><p>Dos pasos cortos: el tipo de operación que representa y sus datos de contacto.</p></li>
  <li><b>2</b><h3>Revisamos su operación</h3><p>Analizamos el tipo de propiedad, el tamaño y el área donde está la necesidad principal antes de llamarlo.</p></li>
  <li><b>3</b><h3>Le contactamos con una recomendación</h3><p>Un asesor le presenta una propuesta de productos y de abastecimiento alineada a su operación.</p></li>
 </ol></div></section>
<section class="h-sec"><div class="h-wrap"><figure class="h-foto h-foto-ancha"><span>Foto pendiente</span><figcaption>Operación hotelera profesional: housekeeping, cocina o áreas comunes durante el servicio.</figcaption></figure></div></section>
<section class="h-sec h-oscuro h-cta"><div class="h-wrap centrado">
 <h2>Solicite asesoría para su operación</h2>
 <p class="h-lead">Compártanos sus datos y nuestro equipo revisará si las soluciones de Solquisa se ajustan a las necesidades de su hotel.</p>
 <a class="h-boton h-boton-blanco" href="#formulario">Solicitar asesoría →</a>
</div></section>'''
hpage('hoteleria.html', 'Solquisa · Sector hotelero (prototipo)', 'collection-HOTELERIA',
      [('Áreas', '#areas'), ('¿Es para usted?', '#para-usted'), ('Proceso', '#proceso')], hotel, '\n<script src="js/hoteleria.js"></script>')

gh = f'''<section class="h-hero h-gracias"><div class="h-wrap">
 <span class="h-ok">{CHECK} Solicitud de asesoría recibida correctamente</span>
 <h1>Gracias. Recibimos su solicitud.</h1>
 <p class="h-lead">Nuestro equipo revisará la información proporcionada y se pondrá en contacto para conocer mejor las necesidades de su operación.</p>
 <p class="h-enlaces"><a class="h-boton" href="hoteleria.html#areas">Ver las áreas que atendemos</a><a class="h-link" href="index.html">Ir al sitio de Solquisa →</a></p>
</div></section>
<section class="h-sec h-suave"><div class="h-wrap">
 <span class="h-eyebrow">Qué sigue</span><h2>Así continúa el proceso</h2>
 <ol class="h-pasos h-pasos-claros">
  <li><b>1</b><h3>Revisamos su operación</h3><p>Analizamos el tipo de propiedad, el tamaño y el área donde indicó su necesidad principal, antes de llamarlo.</p></li>
  <li><b>2</b><h3>Lo contacta un asesor</h3><p>Un asesor técnico se comunica por el teléfono o el correo que nos indicó, para confirmar detalles de la operación.</p></li>
  <li><b>3</b><h3>Recibe una recomendación</h3><p>Le presentamos productos y un esquema de abastecimiento alineados a las áreas de consumo de su propiedad.</p></li>
 </ol></div></section>
<section class="h-sec"><div class="h-wrap h-2col h-canal">
 <div><span class="h-eyebrow">Canal directo</span><h2>¿Necesita adelantar algo antes de que lo llamemos?</h2>
  <p class="h-lead">Si su operación tiene una urgencia o quiere ampliar lo que nos contó, puede escribirnos por WhatsApp indicando el nombre de su hotel o empresa.</p></div>
 <div class="h-wa"><span class="h-eyebrow">WhatsApp comercial</span>
  <p class="h-wa-num"><span id="wa-num">+506 8692 7451</span><button type="button" id="copiar">Copiar</button></p>
  <p>Horario de atención: lunes a viernes, de 7:00 a. m. a 5:00 p. m. (hora de Costa Rica). Para solicitudes nuevas, el formulario sigue siendo la vía más rápida.</p>
  <p><a class="h-boton h-boton-wa" href="https://wa.me/50686927451?text=Hola%2C%20acabo%20de%20solicitar%20asesor%C3%ADa%20para%20mi%20hotel">Escribir por WhatsApp</a></p></div>
</div></section>'''
hpage('gracias-hoteleria.html', 'Solquisa · Gracias, sector hotelero (prototipo)', 'collection-HOTELERIA-GRACIAS',
      [('Áreas', 'hoteleria.html#areas'), ('Proceso', 'hoteleria.html#proceso')], gh, '\n<script src="js/hoteleria.js"></script>')

print('ok', len(CAT))
