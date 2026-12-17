# Prototipo de QAISA para Squarespace

Maqueta estática del sitio de QAISA (grupoqaisa.com), armada desde el diseño de Figma exportado a PDF (`QAISA-Diseno-web.pdf`, 13 páginas). Sirve para ver el diseño funcionando antes de construirlo en Squarespace 7.1. No es el sitio real: el formulario no envía nada (solo lleva a Gracias).

## Cómo abrirlo

Abrir `index.html` con doble clic. La barra negra de abajo lleva a las páginas principales. `comparar.html` pone cada página del PDF al lado de su página del prototipo.

| Archivo | Página del PDF | Página en Squarespace (propuesta) |
| --- | --- | --- |
| `index.html` | 1 · Home (en el sitio: Inicio) | `/` |
| `nosotros.html` | 2 · Nosotros | `/nosotros` |
| `productos.html` | 3 · Productos | `/productos` |
| `contactenos.html` | 4 · Contáctenos | `/contactenos` |
| `linea-desengrasantes.html` | 5 | `/productos-desengrasantes` |
| `linea-pasivadores.html` | 6 | `/productos-pasivadores` |
| `linea-fosfatos.html` | 7 | `/productos-fosfatos` |
| `linea-decapantes-y-pulidores.html` | 8 | `/productos-decapantes-y-pulidores` |
| `linea-removedores-de-pinturas.html` | 9 | `/productos-removedores-de-pinturas` |
| `linea-pintura-en-polvo.html` | 10 | `/productos-pintura-en-polvo` |
| `linea-anticorrosivos.html` | 11 | `/productos-anticorrosivos` |
| `linea-lubricantes.html` | 12 | `/productos-lubricantes` |
| `linea-poliuretanos.html` | 13 | `/productos-poliuretanos` |
| `gracias.html` | no está en el PDF | `/gracias` (a donde redirige el formulario) |
| `buscar.html` | no está en el PDF (lupa del menú) | `/search` nativo |

Las URL de línea son una propuesta: hay que confirmar que no choquen con las páginas de Solquisa que ya viven en grupoqaisa.com.

## Qué tan fiel es al PDF

El PDF de Figma guarda los textos y las formas como vectores, así que casi todo salió exacto y no a ojo:

- **Colores**: leídos de los rellenos del PDF (`#00A39A` teal, `#00635E` teal oscuro, `#7FCFC8` mapa, `#F1F8F7` fondo menta, `#111111` texto, `#C8C8C8` botón gris, etc.). Están en `css/sitio-base.css`.
- **Medidas**: anchos, altos, separaciones y radios de esquina medidos sobre el PDF (contenido de 1232 px en una pantalla de 1440, tarjetas de 397 × 237 px con radio 12, botones de 47 px de alto con radio 7...).
- **Logo, mapa de Centroamérica e íconos**: sacados como SVG de los propios vectores del PDF (`img/para-squarespace/`).
- **Fotos y logos de socios**: son las imágenes que venían dentro del PDF.

Lo que sí es aproximado:

- **Tipografía**: el PDF no guarda el nombre de la fuente. Por la forma de las letras es **Poppins** (Google Fonts, gratis y disponible en Squarespace). Los tamaños sí vienen del PDF.
- **Degradados teal de los banners y sombras**: Figma los exporta como imagen; se reconstruyeron midiendo el color píxel a píxel. Quedan muy cerca, no idénticos.
- **Celular**: el PDF solo trae escritorio. La versión móvil es una adaptación propia.

## Decisiones tomadas al armarlo (fáciles de cambiar)

- **Botones grises (`#C8C8C8`)**: el PDF los trae así en todas las páginas, y se respetaron. Si eran un marcador de Figma y debían ser teal, es un cambio de una línea en Estilos del sitio.
- **Caja de llamada a la acción** al final de las páginas de línea: el PDF la trae en 8 de las 9 (Desengrasantes va sin caja); se usó en las 9 para que sea una sola sección guardada en Squarespace.
- **"Consultar por esta línea"** lleva a Contáctenos con la línea ya elegida en el formulario. **"Solicitar catálogo de colores"** (Pintura en polvo) también lleva al formulario.
- **Mapa de ubicación**: en Contáctenos se usó la captura del PDF con enlace a Google Maps. En Squarespace va el bloque Mapa nativo.
- **"Inicio" en lugar de "Home"** en el menú y el pie, como en Solquisa (pedido de Taahut).
- **Lupa del menú**: lleva a la búsqueda nativa de Squarespace.

## Qué se lleva a Squarespace y qué no

- `css/squarespace-custom.css`: **se pega** en Herramientas del sitio › CSS personalizado. Antes hay que reemplazar los `data-section-id` en MAYÚSCULAS por los códigos reales de cada sección (explicado al inicio del archivo).
- `css/sitio-base.css`: imita lo que Squarespace hace con Estilos del sitio (fuente Poppins, colores, botones, header transparente, formularios). No se pega: se configura en el panel.
- `css/maquetacion.css`: dónde va cada bloque. No se pega: se hace acomodando bloques en Fluid Engine.
- `img/para-squarespace/`: logo blanco (header y banner), logo gris (pie) y mapa, en PNG para subir a Squarespace y en SVG como original.
- `js/sitio.js`: solo para el prototipo (menú móvil y formulario).

Las tarjetas de líneas, de servicios y de Misión/Visión usan las clases de la **sección Lista** de Squarespace (`user-items-list`, `list-item`...), así el CSS personalizado aplica igual allá.

## Cómo regenerarlo

`_generador/` tiene los scripts:

1. `extraer_pdf.py PDF CARPETA_SVG CARPETA_IMG` saca del PDF los vectores (logo, mapa, íconos) y las fotos.
2. `build_qaisa.py CARPETA_SVG CARPETA_PROTOTIPO` escribe todas las páginas. Los textos de cada línea están al inicio del script.
