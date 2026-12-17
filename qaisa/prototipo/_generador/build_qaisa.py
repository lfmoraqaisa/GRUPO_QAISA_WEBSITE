# -*- coding: utf-8 -*-
"""Genera el prototipo estático de QAISA (grupoqaisa.com) desde el diseño en PDF.

Uso:  python build_qaisa.py SVG_DIR OUT_DIR
  SVG_DIR: carpeta con los vectores sacados del PDF (logo, mapa, íconos) por extraer_pdf.py
  OUT_DIR: carpeta del prototipo (escribe *.html; css/ y img/ ya deben existir)
"""
import sys, os, html, re, json
E = html.escape
SVG_DIR, OUT = sys.argv[1], sys.argv[2]

def svg(nombre, cls=''):
    s = open(os.path.join(SVG_DIR, nombre + '.svg'), encoding='utf-8').read()
    s = s.replace(' xmlns="http://www.w3.org/2000/svg"', '', 1)
    return s.replace('<svg ', f'<svg class="{cls}" aria-hidden="true" focusable="false" ', 1) if cls else s.replace('<svg ', '<svg aria-hidden="true" focusable="false" ', 1)

# ---------------------------------------------------------------- contenido
LINEAS = [
 dict(slug='desengrasantes', titulo='Desengrasantes', corta='Limpieza de superficies metálicas.', img='linea-desengrasantes',
      desc='Productos que eliminan grasas, aceites y cualquier suciedad que se encuentran en las superficies. Su función es preparar el metal para las siguientes etapas del proceso.',
      benef='Mejora la adhesión de los recubrimientos y el acabado final.',
      opciones=['Contamos con productos para utilizarse en sistemas en frio o en caliente.']),
 dict(slug='pasivadores', titulo='Pasivadores', corta='Protección del metal y anclaje de pintura.', img='linea-pasivadores',
      desc='Productos formulados a base de compuestos orgánicos poco contaminantes que forman una película protectora anclada físicamente sobre la superficie metálica.',
      benef='Aumenta la resistencia a la corrosión y mejora el anclaje de la pintura.',
      opciones=['Todos nuestros pasivadores son libres de cromo.'],
      socios=[('socio-bulk-chemicals', 'BULK CHEMICAL: Bulk Chemicals Inc')]),
 dict(slug='fosfatos', titulo='Fosfatos', corta='Preparación para recubrimientos.', img='linea-fosfatos',
      desc='Productos formadores de capa anclada químicamente al metal que retrasa el proceso normal de corrosión y promueve la adhesión de recubrimientos sobre las superficies metálicas.',
      benef='Mejora la resistencia a la corrosión.',
      opciones=['Contamos con productos para utilizarse de manera manual, por sistemas de aspersión o por inmersión']),
 dict(slug='decapantes-y-pulidores', titulo='Decapantes y pulidores de metales', corta='Remoción de óxidos en el metal.', img='linea-decapantes',
      desc='Productos que atacan y disuelven los óxidos de las superficies metálicas mejorando el aspecto y la homogeneidad.',
      benef='Desoxida, desengrasa y mejora el anclaje de las superficies metálicas.'),
 dict(slug='removedores-de-pinturas', titulo='Removedores de pinturas', corta='Remoción de capas de pintura.', img='linea-removedores',
      desc='Producto base solventes utilizados para la remoción de recubrimientos de pintura.',
      benef='Remoción sin alterar la superficie metálica.',
      opciones=['Contamos con productos líquidos y en gel']),
 dict(slug='pintura-en-polvo', titulo='Pintura en polvo', corta='Acabados para piezas metálicas.', img='linea-pintura-en-polvo',
      desc='Proceso de acabado final para piezas metálicas mediante un recubrimiento en polvo, aplicado mediante la inducción de un campo eléctrico y posteriormente polimerizado.',
      benef='Alta resistencia a la intemperie, abrasión y rayos UV. Resistencia a la corrosión. Libre de solventes y residuos tóxicos. Permite darle una amplia variedad de acabados al metal.',
      opciones=['Contamos con resinas epóxicas, híbridas y poliéster. Adicionalmente contamos con pinturas base y films con acabado madera para procesos de sublimado.',
                'Contamos con suministro de equipos y sistemas de aplicación de pintura en polvo, así como sistemas de purificación y tratamiento de aguas.'],
      socios=[('socio-cin', 'CIN: CIN Performance Coatings | Soluciones de Alto Desempeño'),
              ('socio-decoral', 'DECORAL: Powder, Transfer film, Machinery | Everything to decorate metal'),
              ('socio-wagner', 'WAGNER GROUP: Powder coating for industrial applications'),
              ('socio-inprisa', 'INPRISA: Inprisa | Maquinaria para el tratamiento de superficies y aguas')],
      extra_cta=('Solicitar catálogo de colores', 'contactenos.html?linea=pintura-en-polvo&asunto=catalogo-colores')),
 dict(slug='anticorrosivos', titulo='Anticorrosivos', corta='Protección frente a la oxidación.', img='linea-anticorrosivos',
      desc='Productos que protegen contra la oxidación ambiental sin alterar el aspecto de la superficie metálica. Pueden ser utilizados como acabado final o en etapas de espera entre procesos.'),
 dict(slug='lubricantes', titulo='Lubricantes', corta='Reducción de fricción industrial.', img='linea-lubricantes',
      desc='Productos a base de aceites y siliconas que reducen la fricción en procesos de corte, conformado o ensamblaje.'),
 dict(slug='poliuretanos', titulo='Poliuretanos', corta='Aditivos para espumas flexibles.', img='linea-poliuretanos',
      desc='Abastecimiento de aditivos para el mercado de fabricación de espumas de poliuretano flexibles.',
      aditivos=['Diversa variedad de tensoactivos siliconados.', 'Catalizador octoato de estaño.', 'Pigmentos, diversos colores.',
                'Aditivos antiflama.', 'Antiestáticos.', 'Antibacteriales.', 'Aditivos para fabricación de espuma marina.',
                'Sistemas premezclados de espumas especiales tales como: alta resiliciencia, hypersoft, visco elástica e imitación de aglomerada.',
                'Adhesivos base disolvente para espuma-espuma, espuma-tela y espuma-madera en la industria colchonera y mueblera.',
                'Desmoldante para espuma flexible.'],
      socios=[('socio-momentive', 'MOMENTIVE: Momentive Performance Materials | Sustainable Silicone Solutions'),
              ('socio-repi', 'REPI: Repi - Colori e additivi industriali per materie plastiche e poliuretano'),
              ('socio-purcom', 'PURCOM: plataforma de soluções em poliuretano - purcom')]),
]
ICONO_LINEA = {'desengrasantes': 'l-desengrasantes', 'pasivadores': 'l-pasivadores', 'fosfatos': 'l-fosfatos',
               'decapantes-y-pulidores': 'l-decapantes', 'removedores-de-pinturas': 'l-removedores', 'pintura-en-polvo': 'l-pintura',
               'anticorrosivos': 'l-anticorrosivos', 'lubricantes': 'l-lubricantes', 'poliuretanos': 'l-poliuretanos'}

SERVICIOS = [('s-asesoria', 'Asesoría técnica', 'Orientación para elegir la solución adecuada para su proceso.'),
             ('s-investigacion', 'Investigación y desarrollo', 'Formulamos y evaluamos opciones para aplicaciones específicas.'),
             ('s-medida', 'Desarrollo a la medida', 'Desarrollamos productos adaptados a su aplicación industrial.')]

TEL, TEL_HREF = '+506 2280-9261', 'tel:+50622809261'
CORREO = 'serviciocliente@grupoqaisa.com'
MAPS = 'https://www.google.com/maps/search/?api=1&query=Grupo+Qaisa+Sabanilla+Costa+Rica'

# ---------------------------------------------------------------- piezas comunes
def head(titulo, coleccion):
    return f'''<!DOCTYPE html>
<html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(titulo)} · QAISA (prototipo)</title>
<meta name="claude:search" content="Prototipo estático del sitio de QAISA (grupoqaisa.com, químicos auxiliares para la industria) armado desde el diseño en PDF de Figma, preparado para reconstruirse en Squarespace 7.1: Inicio, Nosotros, Productos con 9 líneas, páginas de línea y Contáctenos.">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Poppins:ital,wght@0,400;0,500;0,600;0,700;1,500;1,600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="css/sitio-base.css"><link rel="stylesheet" href="css/maquetacion.css"><link rel="stylesheet" href="css/squarespace-custom.css">
</head><body id="collection-{coleccion}" class="header--transparente">
<div class="proto-bar"><b>Prototipo local · no es el sitio real</b><a href="index.html">Inicio</a><a href="nosotros.html">Nosotros</a><a href="productos.html">Productos</a><a href="linea-desengrasantes.html">Una línea</a><a href="linea-pintura-en-polvo.html">Línea con socios</a><a href="contactenos.html">Contáctenos</a><a href="comparar.html">Comparar con el PDF</a></div>
'''

def header(activo):
    items = [('index.html', 'Inicio'), ('nosotros.html', 'Nosotros'), ('productos.html', 'Productos'), ('contactenos.html', 'Contáctenos')]
    lis = ''.join(f'<li class="header-nav-item{" header-nav-item--active" if n == activo else ""}"><a href="{h}"{" aria-current=page" if n == activo else ""}>{n}</a></li>' for h, n in items)
    return f'''<header class="header">
 <div class="header-inner">
  <a class="header-title-logo" href="index.html" aria-label="QAISA, inicio">{svg('logo-header', 'logo')}</a>
  <nav class="header-nav" aria-label="Principal"><ul class="header-nav-list" id="menu">{lis}</ul></nav>
  <a class="header-search" href="buscar.html" aria-label="Buscar">{svg('ic-buscar')}</a>
  <button class="burger" aria-expanded="false" aria-controls="menu" aria-label="Abrir menú"><span></span><span></span><span></span></button>
 </div>
</header>
'''

def footer():
    return f'''<footer class="footer-sections">
 <div class="footer-card">
  <div class="footer-marca">{svg('logo-footer', 'logo')}<p>Soluciones químicas para procesos industriales.</p></div>
  <div class="footer-col"><h4>Navegación</h4><ul><li><a href="index.html">Inicio</a></li><li><a href="nosotros.html">Nosotros</a></li><li><a href="productos.html">Productos</a></li><li><a href="contactenos.html">Contáctenos</a></li></ul></div>
  <div class="footer-col"><h4>Servicios</h4><ul><li><a href="index.html#servicios">Asesoría técnica</a></li><li><a href="index.html#servicios">Investigación y desarrollo</a></li><li><a href="index.html#servicios">Desarrollo a la medida</a></li></ul></div>
  <div class="footer-col"><h4>Contacto</h4><ul><li><a href="{MAPS}" target="_blank" rel="noopener">Sabanilla, Costa Rica</a></li><li><a href="{TEL_HREF}">{TEL}</a></li><li><a href="mailto:{CORREO}">{CORREO}</a></li></ul></div>
 </div>
</footer>
<script src="js/sitio.js"></script>
</body></html>'''

def boton(txt, href, var='primary'):
    return f'<a class="sqs-block-button-element sqs-button-element--{var}" href="{href}">{E(txt)}</a>'

def hero_pagina(titulo, img, bajada=None, seccion='HERO', alto='pagina'):
    p = f'<p class="hero-bajada">{E(bajada)}</p>' if bajada else ''
    return f'''<section class="page-section hero hero--{alto}" data-section-id="{seccion}">
 <div class="section-background"><img src="img/{img}.jpg" alt="" fetchpriority="high"></div>
 <div class="content"><h1>{E(titulo)}</h1>{p}</div>
</section>'''

def tarjetas_lineas():
    items = []
    for l in LINEAS:
        items.append(f'''<li class="list-item" data-linea="{l['slug']}"><a href="linea-{l['slug']}.html">
  <div class="list-item-media"><img src="img/{l['img']}.jpg" alt="" loading="lazy"></div>
  <div class="list-item-content"><h3 class="list-item-content__title"><span class="ic">{svg('ic-' + ICONO_LINEA[l['slug']])}</span>{E(l['titulo'])}</h3>
   <p class="list-item-content__description">{E(l['corta'])}</p><span class="list-item-content__button">Ver línea →</span></div></a></li>''')
    return '<ul class="user-items-list lista-lineas">' + '\n'.join(items) + '</ul>'

def cta_caja(titulo, botones_html, seccion='CTA'):
    h = f'<h2>{E(titulo)}</h2>' if titulo else ''
    return f'''<section class="page-section cta" data-section-id="{seccion}">
 <div class="content"><div class="cta-caja">{h}<div class="cta-botones">{botones_html}</div></div></div>
</section>'''

def escribir(nombre, s):
    open(os.path.join(OUT, nombre), 'w', encoding='utf-8').write(s)
    print('ok', nombre, len(s))

# ---------------------------------------------------------------- HOME
servicios_html = ''.join(f'<li class="list-item"><span class="ic">{svg("ic-" + ic)}</span><div><h3 class="list-item-content__title">{E(t)}</h3><p class="list-item-content__description">{E(d)}</p></div></li>' for ic, t, d in SERVICIOS)
pin = svg('pin')
inicio = head('Inicio', 'INICIO') + header('Inicio') + f'''<main>
<section class="page-section hero hero--inicio" data-section-id="HERO-INICIO">
 <div class="section-background"><img src="img/hero-inicio.jpg" alt="Investigadora de QAISA revisando una muestra en el laboratorio" fetchpriority="high"></div>
 <div class="content">
  <div class="hero-logo">{svg('logo-hero', 'logo')}</div>
  <h1><span class="h1-linea1">Químicos auxiliares</span> <em>para la industria</em></h1>
  <p class="hero-bajada">Desarrollamos productos para aplicaciones específicas y brindamos asesoría técnica para su proceso.</p>
  <div class="botones">{boton('Ver líneas de producto', 'productos.html')}{boton('Solicitar asesoría técnica', 'contactenos.html', 'secondary')}</div>
 </div>
</section>
<section class="page-section lineas" data-section-id="LINEAS">
 <div class="content"><h2 class="titulo-seccion">Líneas de producto</h2>{tarjetas_lineas()}</div>
</section>
<section class="page-section acerca" data-section-id="ACERCA">
 <div class="acerca-texto"><h2>Acerca de QAISA</h2>
  <p>Atendemos procesos en metalmecánica, perfilería de aluminio, pintura en polvo, automotriz, poliuretanos e industria médica.</p>
  {boton('Conocer QAISA', 'nosotros.html')}</div>
 <div class="acerca-foto"><img src="img/acerca.jpg" alt="Laboratorio de QAISA" loading="lazy"></div>
</section>
<section class="page-section servicios" data-section-id="SERVICIOS" id="servicios">
 <div class="content"><ul class="user-items-list lista-servicios">{servicios_html}</ul></div>
</section>
<section class="page-section cobertura" data-section-id="COBERTURA">
 <div class="content cobertura-grid">
  <div><h2>Cobertura en <span class="mayus">Centroamérica</span></h2>
   <ul class="paises"><li>{pin}Costa Rica</li><li>{pin}El Salvador</li><li>{pin}Honduras</li></ul>
   <p class="nota">También atendemos consultas de exportación a otros países de Centroamérica.</p></div>
  <div class="mapa">{svg('mapa')}</div>
 </div>
</section>
{cta_caja('¿En qué proceso podemos ayudarle?', boton('Contáctenos', 'contactenos.html'))}
</main>
''' + footer()
escribir('index.html', inicio)

# ---------------------------------------------------------------- NOSOTROS
valores = [('n-compromiso', 'oscuro', 'Nuestro compromiso', 'Aportar soluciones a las necesidades de nuestros clientes con innovación y servicio técnico especializado.'),
           ('n-mision', 'medio', 'Misión', 'Investigar, fabricar y comercializar productos químicos para la industria, con atención al cliente y respeto al ambiente.'),
           ('n-vision', 'claro', 'Visión', 'Fortalecer nuestra posición regional con productos innovadores y un servicio técnico que aporte valor a nuestros clientes.')]
val_html = ''.join(f'<li class="list-item"><span class="ic ic--{tono}">{svg("ic-" + ic)}</span><h3 class="list-item-content__title">{E(t)}</h3><p class="list-item-content__description">{E(d)}</p></li>' for ic, tono, t, d in valores)
nosotros = head('Nosotros', 'NOSOTROS') + header('Nosotros') + f'''<main>
{hero_pagina('Acerca de QAISA', 'hero-nosotros', 'Desarrollamos soluciones químicas y brindamos acompañamiento técnico para procesos industriales.', 'HERO-NOSOTROS', 'alto')}
<section class="page-section intro" data-section-id="INTRO">
 <div class="content centrado"><h2>De la metalmecánica a nuevas industrias</h2>
  <p>QAISA nació atendiendo necesidades de metalmecánica, perfilería de aluminio y pintura en polvo. Con investigación y desarrollo amplió su trabajo a sectores como automotriz, poliuretanos e industria médica.</p></div>
</section>
<section class="page-section valores" data-section-id="VALORES">
 <div class="content"><ul class="user-items-list lista-valores">{val_html}</ul>
  <p class="centrado boton-abajo">{boton('Solicitar asesoría técnica', 'contactenos.html')}</p></div>
</section>
</main>
''' + footer()
escribir('nosotros.html', nosotros)

# ---------------------------------------------------------------- PRODUCTOS
productos = head('Productos', 'PRODUCTOS') + header('Productos') + f'''<main>
{hero_pagina('Líneas de producto', 'hero-productos', 'Explore las soluciones de QAISA según la aplicación de su proceso.', 'HERO-PRODUCTOS', 'alto')}
<section class="page-section lineas lineas--pagina" data-section-id="LINEAS">
 <div class="content">{tarjetas_lineas()}</div>
</section>
{cta_caja('¿Cuál línea se ajusta a su proceso?', boton('Solicitar asesoría técnica', 'contactenos.html'))}
</main>
''' + footer()
escribir('productos.html', productos)

# ---------------------------------------------------------------- CONTÁCTENOS
opts = ''.join(f'<option value="{l["slug"]}">{E(l["titulo"])}</option>' for l in LINEAS)
contacto = head('Contáctenos', 'CONTACTENOS') + header('Contáctenos') + f'''<main>
{hero_pagina('Contáctenos', 'hero-contacto', 'Consulte sobre una línea de producto o solicite asesoría técnica.', 'HERO-CONTACTO', 'alto')}
<section class="page-section contacto" data-section-id="CONTACTO">
 <div class="content">
  <div class="contacto-caja">
   <div class="contacto-datos"><h2>Contáctenos</h2>
    <ul>
     <li><span class="ic">{svg('ic-c-ubicacion')}</span><div><b>Ubicación</b><a href="{MAPS}" target="_blank" rel="noopener">Sabanilla, Costa Rica</a></div></li>
     <li><span class="ic">{svg('ic-c-correo')}</span><div><b>Correo electrónico</b><a href="mailto:{CORREO}">{CORREO}</a></div></li>
     <li><span class="ic">{svg('ic-c-telefono')}</span><div><b>Teléfono</b><a href="{TEL_HREF}">{TEL}</a></div></li>
    </ul></div>
   <div class="form-wrapper"><h2>Envíenos su consulta</h2>
    <form action="gracias.html" onsubmit="return enviar(this)">
     <div class="form-item"><label for="f-nombre">Nombre completo</label><input class="field-element" id="f-nombre" name="nombre" required autocomplete="name"></div>
     <div class="form-item"><label for="f-empresa">Empresa</label><input class="field-element" id="f-empresa" name="empresa" autocomplete="organization"></div>
     <div class="form-item"><label for="f-correo">Correo electrónico</label><input class="field-element" id="f-correo" name="correo" type="email" required autocomplete="email"></div>
     <div class="form-item"><label for="f-linea">Línea de interés (opcional)</label><select class="field-element" id="f-linea" name="linea"><option value=""></option>{opts}<option value="otra">Otra / no estoy seguro</option></select></div>
     <div class="form-item"><label for="f-msg">Cuéntenos sobre su proceso</label><textarea class="field-element" id="f-msg" name="mensaje" rows="4"></textarea></div>
     <button class="sqs-block-button-element sqs-button-element--primary form-submit-button" type="submit">Enviar consulta</button>
    </form></div>
  </div>
  <a class="mapa-ubicacion" href="{MAPS}" target="_blank" rel="noopener"><img src="img/mapa-ubicacion.jpg" alt="Mapa de la ubicación de Grupo Qaisa en Sabanilla" loading="lazy"></a>
  <p class="centrado">{boton('Ver ubicación en Google Maps', MAPS, 'tertiary').replace('<a ', '<a target="_blank" rel="noopener" ', 1)}</p>
 </div>
</section>
</main>
''' + footer()
escribir('contactenos.html', contacto)

# ---------------------------------------------------------------- GRACIAS (no está en el PDF)
gracias = head('Gracias', 'GRACIAS') + header('') + f'''<main>
{hero_pagina('¡Gracias por escribirnos!', 'hero-contacto', 'Recibimos su consulta. Nuestro equipo técnico le responderá pronto.', 'HERO-GRACIAS', 'alto')}
{cta_caja('', boton('Volver a Inicio', 'index.html') + boton('Ver líneas de producto', 'productos.html', 'secondary'))}
</main>
''' + footer()
escribir('gracias.html', gracias)

# ---------------------------------------------------------------- BUSCAR (Squarespace /search)
buscar = head('Buscar', 'BUSCAR') + header('') + f'''<main>
{hero_pagina('Buscar', 'hero-productos', None, 'HERO-BUSCAR')}
<section class="page-section buscar" data-section-id="BUSCAR"><div class="content">
 <form class="buscar-form" onsubmit="return false"><input class="field-element" type="search" id="q" placeholder="Buscar en el sitio" aria-label="Buscar en el sitio" autofocus></form>
 <ul class="resultados" id="res"></ul></div></section>
</main>
<script>
const P={json.dumps([[l['titulo'], 'linea-'+l['slug']+'.html', l['desc']] for l in LINEAS], ensure_ascii=False)};
const q=document.getElementById('q'),r=document.getElementById('res');
const n=s=>s.normalize('NFD').replace(/[\\u0300-\\u036f]/g,'').toLowerCase();
function pinta(){{const t=n(q.value.trim());r.innerHTML=t?P.filter(p=>n(p[0]+' '+p[2]).includes(t)).map(p=>`<li><a href="${{p[1]}}">${{p[0]}}</a><p>${{p[2]}}</p></li>`).join('')||'<li>Sin resultados.</li>':''}}
q.addEventListener('input',pinta);
</script>
''' + footer()
escribir('buscar.html', buscar)

# ---------------------------------------------------------------- LÍNEAS
for l in LINEAS:
    tarjetas = [f'<div class="info-card info-card--desc"><h2>Descripción</h2><p>{E(l["desc"])}</p></div>']
    if l.get('benef'):
        tarjetas.append(f'<div class="info-card info-card--benef"><h2>Beneficios</h2><p>{E(l["benef"])}</p></div>')
    if l.get('opciones'):
        tarjetas.append('<div class="info-card info-card--ancha"><h2>Opciones disponibles</h2>' + ''.join(f'<p>{E(o)}</p>' for o in l['opciones']) + '</div>')
    if l.get('aditivos'):
        tarjetas.append('<div class="info-card info-card--ancha"><h2>Aditivos y sistemas</h2>' + ''.join(f'<p>{E(o)}</p>' for o in l['aditivos']) + '</div>')
    grid_cls = 'info-grid' + ('' if l.get('benef') else ' info-grid--una')
    socios = ''
    if l.get('socios'):
        t = 'Socio comercial' if len(l['socios']) == 1 else 'Socios comerciales'
        socios = f'<h2 class="titulo-socios">{t}</h2><ul class="socios">' + ''.join(f'<li><span class="socio-logo"><img src="img/{img}.png" alt="" loading="lazy"></span><p>{E(txt)}</p></li>' for img, txt in l['socios']) + '</ul>'
    botones = boton('Consultar por esta línea', f'contactenos.html?linea={l["slug"]}')
    if l.get('extra_cta'):
        botones += f'<a class="enlace-secundario" href="{l["extra_cta"][1]}">{E(l["extra_cta"][0])}</a>'
    pagina = head(l['titulo'], 'LINEA-' + l['slug'].upper()) + header('Productos') + f'''<main>
{hero_pagina(l['titulo'], l['img'], None, 'HERO-LINEA')}
<section class="page-section linea" data-section-id="LINEA">
 <div class="content">
  <p class="volver"><a href="productos.html">← Todas las líneas</a></p>
  <div class="{grid_cls}">{''.join(tarjetas)}</div>
  {socios}
 </div>
</section>
{cta_caja('', botones)}
</main>
''' + footer()
    escribir(f'linea-{l["slug"]}.html', pagina)

# ---------------------------------------------------------------- COMPARAR CON EL PDF
PAGS = [('index.html', 'Inicio'), ('nosotros.html', 'Nosotros'), ('productos.html', 'Productos'), ('contactenos.html', 'Contáctenos')] + \
       [(f'linea-{l["slug"]}.html', l['titulo']) for l in LINEAS]
filas = ''.join(f'''<li><figure><img src="img/pdf/pdf-{i+1:02d}.jpg" alt="Página {i+1} del PDF: {E(t)}" loading="lazy"><figcaption>PDF, página {i+1}: {E(t)}</figcaption></figure>
 <iframe src="{h}" title="Prototipo: {E(t)}" loading="lazy"></iframe></li>''' for i, (h, t) in enumerate(PAGS))
comparar = f'''<!DOCTYPE html><html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Comparar con el PDF · QAISA (prototipo)</title>
<link rel="stylesheet" href="css/sitio-base.css">
<style>
body{{background:#e9eeee;padding-bottom:60px}}
header.cmp{{padding:28px max(4vw,16px) 8px;max-width:1500px;margin:auto}}
header.cmp h1{{font-size:28px;margin:0 0 6px}} header.cmp p{{margin:0;color:#41484A;max-width:900px}}
ul.cmp{{list-style:none;padding:0 max(4vw,16px);margin:24px auto;max-width:1500px;display:grid;gap:36px}}
ul.cmp li{{display:grid;grid-template-columns:1fr 1fr;gap:18px;align-items:start}}
ul.cmp figure{{margin:0;background:#fff;border-radius:10px;overflow:hidden;box-shadow:0 2px 10px rgba(0,0,0,.08)}}
ul.cmp figcaption{{font:600 13px/1.3 Poppins,sans-serif;padding:10px 12px;color:#00635E}}
ul.cmp iframe{{width:100%;height:1100px;border:0;border-radius:10px;background:#fff;box-shadow:0 2px 10px rgba(0,0,0,.08)}}
@media (max-width:900px){{ul.cmp li{{grid-template-columns:1fr}}}}
</style></head><body>
<div class="proto-bar"><b>Prototipo local · no es el sitio real</b><a href="index.html">Inicio</a><a href="nosotros.html">Nosotros</a><a href="productos.html">Productos</a><a href="contactenos.html">Contáctenos</a></div>
<header class="cmp"><h1>Diseño (PDF) contra prototipo</h1><p>A la izquierda cada página del PDF de Figma; a la derecha la página del prototipo, que se puede recorrer con scroll y clic.</p></header>
<ul class="cmp">{filas}</ul></body></html>'''
escribir('comparar.html', comparar)
