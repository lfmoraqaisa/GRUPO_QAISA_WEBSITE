# Prototipo de Solquisa para Squarespace

Maqueta estática del sitio completo de Solquisa, para ver el diseño antes de construirlo en Squarespace 7.1. No es el sitio real: los formularios no envían nada (solo llevan a la página de Gracias).

## Cómo abrirlo

Abrir `index.html` con doble clic. La barra negra de arriba lleva a las páginas principales y el menú azul funciona como en el sitio.

| Archivo | Página en Squarespace |
| --- | --- |
| `index.html` | `/solquisa` (inicio de la marca) |
| `productos.html` | `/solquisa/productos` (Nuestros productos: 9 tarjetas de línea) |
| `lavanderia.html` | `/solquisa/lavanderia` (30 productos, 5 sublíneas) |
| `desmanchadores.html` | `/solquisa/desmanchadores` (14 productos, 2 sublíneas) |
| `habitaciones.html` | `/solquisa/habitaciones` (11 productos) |
| `limpieza-desinfeccion.html` | `/solquisa/limpieza-desinfeccion` (3 productos) |
| `cocinas.html` | `/solquisa/cocinas` (19 productos, 5 sublíneas) |
| `parrillas.html` | `/solquisa/parrillas` (4 productos) |
| `lecheria.html` | `/solquisa/lecheria` (15 productos) |
| `sanibirra.html` | `/solquisa/sanibirra` (14 productos) |
| `soluciones-quimicas.html` | `/solquisa/soluciones-quimicas` |
| `producto.html#<slug>` | Entrada del blog Catálogo (una plantilla para los 110 productos) |
| `buscar.html` | Búsqueda del sitio |
| `contacto.html` | `/solquisa/contacto` |
| `gracias.html` | `/solquisa/gracias` (a donde redirigen los formularios) |
| `hoteleria.html` | `/solquisa/hoteleria` (landing del Sector hotelero, sistema visual propio) |
| `gracias-hoteleria.html` | `/solquisa/hoteleria/gracias` |

Los 110 productos usan las descripciones corregidas de `data/solquisa/catalogo-productos-fichas.csv` (columna `descripcion_propuesta` cuando existe) y sus fotos originales.

Para verlo como en un celular: en Chrome, F12 y luego el ícono de teléfono (Ctrl+Shift+M).

## Qué se lleva a Squarespace y qué no

- `css/squarespace-custom.css`: **se pega** en Diseño › CSS personalizado. Antes hay que cambiar los `#collection-...` por los ID reales de cada página (explicado al inicio del archivo).
- `css/hoteleria.css`: **se pega al final** del mismo CSS personalizado. Solo afecta a las dos páginas del Sector hotelero.
- `css/sitio-base.css`: imita lo que Squarespace hace solo con Estilos del sitio (fuentes Quicksand, colores, botones píldora, menú, formularios). No se pega: se configura en el panel.
- `css/maquetacion.css`: dónde va cada bloque. No se pega: se hace acomodando bloques en Fluid Engine.
- `js/`: solo para el prototipo (menú móvil, ficha, buscador, formulario de 2 pasos). En Squarespace eso lo hace la plataforma, salvo lo indicado abajo.
- Las clases del HTML (`page-section`, `header-nav-item`, `summary-item`, `sqs-block-button-element`, `form-wrapper`...) son las que genera Squarespace, por eso el CSS personalizado funciona igual allá.

Cada `<section class="page-section">` es una sección de Squarespace. Los productos de cada sublínea son un bloque Resumen (Summary) del blog Catálogo filtrado por categoría (línea) y etiqueta (sublínea).

## Diferencias con lo que Squarespace puede hacer

- **Formulario de 2 pasos (Sector hotelero):** el bloque Formulario nativo es de un solo paso. Opciones: un solo formulario con los 7 campos (los 3 desplegables arriba y los datos de contacto abajo), o un bloque de Código con un formulario propio que envíe a un servicio externo. Decisión pendiente (ver `docs/decisiones-y-pendientes.md`).
- **Buscador:** en Squarespace se usa la búsqueda nativa (`/search`), que indexa las entradas del Catálogo; los resultados se ven con el estilo de la plantilla, no exactamente como en `buscar.html`. Los filtros por línea del prototipo no existen allá.
- **Ficha de producto:** el pie de todas las entradas del blog es el mismo, por eso la ficha cierra con la banda de asesoría y no con "productos relacionados".
- **Menú:** la carpeta Productos de Squarespace no tiene subtítulos de grupo; se pueden simular con enlaces sin destino o dejar la lista plana.

## Pendientes de contenido que se ven en el prototipo

- Sector hotelero: logos de clientes y 2 fotos (marcadas como "Foto pendiente").
- Tarjetas de "Nuestros productos": Pixel solo dejó en `uploads` las fotos con ícono de Habitaciones, Limpieza, Cocinas y Parrillas; las demás usan los mosaicos de Inicio.

## Cómo regenerarlo

`_generador/` tiene los scripts que arman todas las páginas desde el CSV:

1. `prep.py` lee el CSV, convierte las fotos de `wp-content/uploads` a `img/p-*.webp` y deja `catalogo.json`.
2. `build2.py OUTDIR catalogo.json` escribe todas las páginas y `js/catalogo.js` (usa `comun.py`).

Las rutas de entrada están al inicio de cada script; hay que ajustarlas a donde esté la copia de `solquisa-site`.

Especificación completa: `docs/especificacion-diseno-squarespace.md`.
