# Plan de migración Solquisa (WordPress → Squarespace)

> Exportado del documento original: https://claude.ai/artifact/VkoWm1bTHKGUJ8ogBWkAHJ (8-dic-2026). Si hay diferencias, el documento original es la versión vigente.

Sitio destino: www.grupoqaisa.com (Squarespace, ya en producción). Fuente: carpeta `solquisa-site` + respaldo All-in-One WP Migration del 29-oct-2025 (base de datos incluida). Fecha del análisis: 8-dic-2026.

## 1. Resumen

- El sitio de Pixel es **WordPress 6.8 + Elementor Pro**, con un tema vacío ("Tema Desde Cero"): todo el diseño vive en Elementor, no en código PHP. No hay lógica a medida que migrar; es contenido + diseño.
- El contenido real es pequeño: **9 páginas**, **105 productos** en un catálogo (tipo de contenido personalizado "catalogo") repartidos en **8 líneas** (categorías), **1 formulario** de contacto y un botón de **WhatsApp**.
- **No hay PDFs** en el sitio (ni en uploads ni en la base de datos). Si existen fichas técnicas u hojas de seguridad, hay que pedirlas aparte.
- **Hallazgo clave:** grupoqaisa.com **ya tiene páginas de Solquisa** (/solquisa, /linea-profesional-de-lavanderia, /sanibirra, etc.). La migración es un **reemplazo** de esas páginas, así que hay que conservar o redirigir sus URLs para no perder SEO.
- Recomendación: **reconstruir el diseño a mano en Squarespace 7.1** (no hay importador útil para Elementor) y cargar el catálogo como una **colección tipo Blog** con una categoría por línea.

## 2. Inventario

### Páginas (WordPress)

| Página | Contenido | Destino en Squarespace |
| --- | --- | --- |
| Home | Hero, textos, CTA, formulario | Página /solquisa (landing de marca) |
| Nuestros Productos | Grid de 11 líneas con imagen + botón | /solquisa/productos |
| Línea de lavandería y desmanchadores | Banner, texto, 2 sublíneas, sección reutilizable "Soluciones de limpieza" | Página de línea |
| Línea de cocinas y restaurantes | Igual (cocinas + parrillera) | Página de línea |
| Línea de habitaciones y áreas públicas | Igual (habitaciones + limpieza y desinfección) | Página de línea |
| Soluciones Químicas Personalizadas | Texto | Página simple |
| Contáctanos | Formulario | Página de contacto compartida o por marca |
| Gracias | Página post-envío | Página oculta /gracias |
| Grupo Qaisa | Vacía (el menú enlaza a grupoqaisa.com) | No migrar |
| Privacy Policy (borrador), Hello world | Plantillas por defecto | No migrar |

Plantillas de Elementor Theme Builder: Header (logo, menú, buscador), Footer (logo Solquisa, "Somos parte de" + logo Grupo Qaisa, teléfonos (506) 2272-7380 / 8692-7451, serviciocliente@grupoqaisa.com, Curridabat, redes FB/IG/LinkedIn), Archivo de categoría (banner por línea + grid de productos con paginación), Resultados de búsqueda.

### Catálogo (105 productos)

Cada producto tiene solo: **título, descripción corta, imagen y línea**. No hay precios, fichas ni campos extra. Por línea: Lavanderías 30 · Lechería 15 · Cocinas 14 · Desmanchadores 14 · Cervecerías/SaniBirra 14 · Habitaciones 11 · Parrillas 4 · Limpieza y desinfección 3.

Cada línea tiene además (vía ACF): banner, título corto, color de texto (azul #0E78B2, rosado #D32853, verde, naranja) y orientación del texto (izquierda/derecha).

Exportado a `catalogo-productos.csv` (adjunto).

### Assets

- 206 archivos originales en uploads (~62 MB): 66 fotos de producto (WebP), 11 banners (PNG pesados, ~57 MB en total los PNG), 42 íconos/SVG, 8 logos, 75 imágenes decorativas. Listado en `inventario-assets.csv` (la columna "uso" es una estimación por nombre).
- **Fuente Natom Pro** (4 archivos .woff: light, regular, medium, bold) + Montserrat (Google Fonts).

## 3. Plugins y funciones → equivalente en Squarespace

| WordPress | Qué hace aquí | Squarespace |
| --- | --- | --- |
| Elementor + Elementor Pro | Todo el diseño, header/footer, plantillas | Reconstrucción manual con el editor Fluid Engine + secciones guardadas; CSS personalizado para detalles |
| Elementor Form | Formulario (nombre, correo, teléfono, WhatsApp, empresa, categoría, mensaje) → guarda en BD, envía correo a serviciocliente@grupoqaisa.com y redirige a /gracias | Bloque Formulario con los mismos campos (lista desplegable para categoría), almacenamiento por correo y/o Google Sheets, redirección post-envío a /gracias |
| Custom Post Type UI + ACF Pro | Tipo "catalogo" y campos de banner por categoría | Colección Blog "Catálogo" (oculta del menú): 1 entrada por producto, categoría = línea. Los banners/colores de línea se hacen directamente en cada página de línea |
| Unlimited Elements (Listing Grid, paginación, búsqueda AJAX) | Grid de productos por línea + buscador | Bloque Resumen (Summary) filtrado por categoría en cada página de línea; búsqueda nativa de Squarespace (indexa entradas de blog) |
| Simple Custom Post Order | Orden manual de productos | Orden por fecha de publicación del blog (se ajustan fechas para forzar orden) o "destacados" |
| Joinchat (WhatsApp) | Botón flotante a +506 8692-7451 | Snippet HTML/CSS en Inyección de código (footer), o botón en el header |
| SEOPress | Títulos/descripciones SEO | Ajustes SEO nativos por página y por entrada |
| Elementor Snippets (5) | CSS: colores de línea, orientación de banners, ajuste de media query | CSS personalizado del sitio |
| Fuente personalizada Natom | Tipografía de marca | Subir .woff en el panel de CSS personalizado + @font-face (requiere plan con CSS/código; verificar licencia web de Natom) |
| Tema: firma "Diseño y Desarrollo Pixel" en footer | Crédito de la agencia | No migrar (decisión de ustedes) |
| Akismet, Duplicate Page, All-in-One Migration, Hello Dolly | Utilidades de admin | No aplica |

## 4. Navegación propuesta (ambas marcas)

- **Inicio** (Grupo Qaisa: quiénes somos + bloques de las dos marcas)
- **Solquisa** (landing) → Productos → Lavandería y desmanchadores (Lavandería, Desmanchadores) · Cocinas y restaurantes (Cocinas, Parrillera) · Habitaciones y áreas públicas (Habitaciones, Limpieza y desinfección) · Lechería · SaniBirra · Soluciones químicas personalizadas
- **Qaisa** (landing) → líneas actuales (pretratamiento de metales, pintura en polvo, poliuretanos, especialidades químicas, Surgy Clean) hasta que llegue el diseño nuevo
- **Nosotros**, **Contacto**
- Footer común de Grupo Qaisa con datos de ambas marcas.

URLs sugeridas: `/solquisa/...` y `/qaisa/...` para separar marcas. Las URLs actuales (p. ej. /linea-profesional-de-lavanderia, /sanibirra, /linea-de-sanitizacion-lechera) se redirigen 301 a las nuevas con "Mapeo de URL" en Squarespace.

## 5. Fases

1. **Preparación (1–2 días).** Respaldo/duplicado del sitio Squarespace actual; confirmar versión (7.0 vs 7.1) y plan; inventario de URLs actuales de grupoqaisa.com; pedir a Pixel un export **actualizado** (el respaldo es de oct-2025) y la licencia de Natom.
2. **Sistema de diseño (1–2 días).** Colores, tipografías (Natom + Montserrat), estilos de botón, header y footer en Site Styles + CSS.
3. **Assets (1 día).** Descargar originales, convertir banners PNG a WebP/JPG optimizado, renombrar, subir.
4. **Catálogo (1–2 días).** Crear colección Catálogo, cargar 105 productos desde el CSV (manual o vía import XML generado por nosotros; imágenes probablemente a mano), asignar categorías.
5. **Páginas (3–4 días).** Landing Solquisa, Productos, páginas de línea con banner + Resumen filtrado, Soluciones químicas, Contacto, Gracias.
6. **Funciones (½ día).** Formulario, WhatsApp, búsqueda, SEO por página.
7. **QA y publicación (1–2 días).** Revisión en móvil/tablet, textos, redirecciones 301, prueba de formulario, publicar.
8. **Qaisa (después).** Cuando Pixel entregue el diseño de Qaisa, repetir fases 2–7 sobre la misma estructura.

## 6. Riesgos

- **Sitio en producción:** trabajar en páginas ocultas/desactivadas o en un sitio duplicado para no romper grupoqaisa.com.
- **SEO:** las páginas actuales de Solquisa ya indexadas pierden tráfico si no hay redirecciones.
- **Respaldo desactualizado:** la base de datos es de oct-2025, pero la carpeta trae imágenes de 2026 (p. ej. pulidor de cubertería, restaurador de cubertería), así que puede haber productos nuevos que el CSV no incluye. Conviene comparar contra el sitio renderizado.
- **Calidad de contenido:** hay descripciones que no corresponden a su producto (p. ej. "Jabón líquido antibacterial neutro" tiene la descripción de un aromatizante). Revisión de textos antes de cargar.
- **Formulario:** en WordPress envía copia a un correo de la agencia (pixelcr.com). En Squarespace solo debe ir a su correo.
- **Fidelidad de diseño:** Elementor permite cosas (posiciones absolutas, animaciones) que en Squarespace requieren CSS; algunos detalles se simplificarán.
- **Licencia de Natom Pro:** confirmar que permite uso web.
- **Plan de Squarespace:** CSS e inyección de código requieren plan de pago que lo incluya.

## 7. Qué necesito de ustedes

- Acceso de colaborador al Squarespace de grupoqaisa.com (o confirmar versión y plan).
- Credenciales del sitio de desarrollo solo para comparar contenido renderizado y capturas de diseño.
- Decidir si la página de inicio es de Grupo Qaisa (recomendado) o de Solquisa.

## 8. Actualización tras revisar el sitio de desarrollo (8-dic-2026)

Decisión: todo el diseño de Solquisa vive bajo **www.grupoqaisa.com/solquisa**.

El sitio en pxdev3.com es más nuevo que el respaldo. El CSV ya está actualizado con los datos del sitio en vivo:

- **110 productos** (5 nuevos de cocinas: Desengrasante descarbonizador, Blanqueador y sanitizante para utensilios, Restaurador y Pulidor para cubertería, Abrillantador de acero inoxidable) y 4 descripciones actualizadas.
- **Sublíneas nuevas** dentro de cada línea, p. ej. Lavandería → Dosificación automática / Aplicación manual / Aditivos / Blanqueadores / Acabado final; Desmanchado → Aplicación localizada / Recuperación por inmersión; Cocinas → Desengrasantes / Lavado manual / Sanitización / Higiene y acabado. En Squarespace: categoría = línea y etiqueta (tag) = sublínea, con un bloque Resumen por sublínea en cada página de línea.
- **Página nueva "Sector hotelero"** (/solquisa-hoteleria) con formulario de 2 pasos (tipo de operación, número de habitaciones, necesidad principal, y luego datos de contacto) y su página de gracias. El formulario nativo de Squarespace no tiene pasos: se hace en un solo formulario con los mismos campos o, si se quiere el efecto de 2 pasos, con un poco de código.
- Menú actual: Cocinas y Parrillera aparecen como enlaces directos a sus categorías.
- **Por revisar antes de cargar** (columna "revisar" del CSV): 14 productos con descripción repetida, varias claramente copiadas de otro producto (Blanqueador líquido clorado 80, S-Fresh, Clorosol espuma, Jabón líquido antibacterial neutro); 3 productos en la sublínea "Título pendiente"; el Desengrasante descarbonizador no tiene línea principal.
