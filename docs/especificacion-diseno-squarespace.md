# Especificación de diseño Solquisa para Squarespace

Versión 2, 9-dic-2026. Base: las 76 capturas del OneNote "Diseño" (sitio de desarrollo de Pixel, `pxdev3.com/solquisa`) más 23 capturas tomadas del mismo sitio para las páginas que faltaban, todas en `docs/referencias-visuales/`, y el CSS de Elementor del respaldo (`wp-content/uploads/elementor/css`). Los colores salen del CSS y se comprobaron contra las capturas.

Todo vive bajo `https://www.grupoqaisa.com/solquisa`.

## 1. Sistema de diseño

### Colores

| Uso | Hex | Dónde se ve |
| --- | --- | --- |
| Azul marino de marca | `#1F3D84` | Menú/header, textos del footer, botones secundarios, títulos de tarjetas en Inicio |
| Azul marino oscuro | `#172E64` | Fondo real de la barra de menú y overlay de la banda CTA |
| Azul pizarra | `#324A6D` | Íconos y textos de contacto del footer, subrayado del menú activo |
| Verde de marca | `#63B12B` | Logo, botones principales ("Solicite una cotización", "Enviar", "¡Haga clic…!"), íconos del footer, lupa del buscador |
| Verde claro | `#82C15C` | Bloque "¿Quiénes somos?" de Inicio |
| Fondo footer | `#F3F2EE` | Footer |
| Fondo suave | `#F6F8FA` | Fondos de secciones de producto |
| Gris de inputs | `#C8D5DC` / `#E8E8E8` | Campos del buscador y del formulario |
| Texto | `#000000` | Descripciones de producto |

Color por línea (títulos de sección, nombre de producto, línea divisoria, banner):

| Línea | Color | Banner |
| --- | --- | --- |
| Lavandería | `#D32853` rosado | Rosado con galones de producto |
| Desmanchadores | `#D32853` rosado | Rosado |
| Habitaciones y zonas comunes | `#0E78B2` azul | Azul con foto de habitación |
| Limpieza y desinfección profesional | `#0E78B2` azul | Azul claro |
| Cocinas y restaurantes | `#E86E00` naranja | Naranja |
| Parrillas y asadores | `#E86E00` naranja | Naranja |
| Lechería | `#859923` verde oliva | Verde con foto de planta lechera |
| Cervecerías (SaniBirra) | `#CB9400` mostaza (banner); títulos de sección en gris azulado | Mostaza con foto de cervecería |
| Soluciones químicas personalizadas | `#3F227C` morado | Morado con foto de laboratorio |

### Tipografía

- **Quicksand** (Google Fonts, reemplaza a Natom Pro del diseño de Pixel): títulos, menú, nombres y descripciones de producto, botones. Es la fuente redondeada de todo el sitio.
- **Montserrat** (Google Fonts, disponible nativo en Squarespace): textos del footer y algunos párrafos (18px, peso 500, `#1F3D84`).

Escala usada en el sitio (escritorio):

| Elemento | Tamaño | Peso | Notas |
| --- | --- | --- | --- |
| Título de banner (H1) | 40–50px | 400 | MAYÚSCULAS, blanco |
| Título de sección / sublínea (H2) | 40px | 400–700 | MAYÚSCULAS, color de la línea, con línea divisoria de 2px debajo |
| Nombre de producto (H3) | 20px | 500 | MAYÚSCULAS, color de la línea |
| Descripción de producto | 18px | 400 | Centrada, negro |
| Menú | 18px | 400 | Blanco sobre `#172E64` |
| Botones | 18–23px | 500–700 | Píldora (radio 50–100px) |

**Decisión (9-dic-2026): se usa Quicksand en lugar de Natom.** Natom Pro es una fuente comercial (Mostardesign) sin licencia web comprobada, y no se va a comprar. Quicksand es gratuita (Google Fonts), redondeada y muy parecida, y Squarespace la ofrece de forma nativa, así que no hace falta CSS para cargarla.

Equivalencias de peso: Natom light → Quicksand 300, regular → 400, medium → 500, bold → 700. Quicksand se ve un poco más ancha: si algún título largo de banner no cabe, bajar 2–4px el tamaño.

No subir los archivos `natompro-*.woff` a Squarespace.

### Componentes

- **Botón principal:** píldora verde `#63B12B`, texto blanco Quicksand. Botón secundario: píldora `#1F3D84`.
- **Tarjeta de producto:** foto del galón sobre blanco, nombre en mayúsculas y color de línea, descripción centrada debajo. Grilla de **3 columnas** en escritorio; paginación numérica (círculo azul marino en la página activa).
- **Encabezado de sublínea:** título centrado en mayúsculas y color de la línea + línea divisoria del mismo color.
- **Tarjetas con esquinas redondeadas** (radio ~20–30px) en Inicio y en los mosaicos de categorías.
- **Buscador:** campo píldora gris claro con botón lupa verde, dentro del menú.

## 2. Elementos globales

### Header (todas las páginas)

1. Franja blanca con el **logo Solquisa centrado** ("Innovación química").
2. Barra azul marino `#172E64` a todo el ancho, menú centrado: **Inicio · Productos ▾ · Grupo Qaisa · Contáctanos · Línea De Cocinas · Línea Parrillera** + buscador.
3. Submenú de Productos (fondo azul marino, 2 niveles): Lavandería y Desmanchadores › (Línea De Lavandería, Línea De Desmanchadores) · Habitaciones y Áreas Públicas › (Línea De Habitaciones, Línea Limpieza y Desinfección) · Lechería.

Squarespace: header con logo centrado y navegación debajo ("Header layout: logo centrado, navegación abajo"); fondo de nav por CSS. Los submenús de 2 niveles no son nativos: usar carpetas de primer nivel (Lavandería y desmanchadores, Habitaciones y áreas públicas…) o CSS. Nota: el menú no muestra SaniBirra ni Soluciones químicas; se llega desde los mosaicos de Inicio.

### Banda CTA (al final de cada página de línea)

Foto de laboratorio con overlay azul (`rgba(31,61,132,0.8)`), texto blanco: "**Obtenga asesoría profesional, productos certificados y seguimiento** personalizado para su negocio, con nuestro equipo especializado" + botón verde "¡Haga clic y le brindaremos el mejor servicio!" → Contacto. Guardarla como **sección guardada** en Squarespace y reutilizarla.

### Footer

Fondo `#F3F2EE`, 3 columnas:
1. Logo Solquisa, "Somos parte de:" + logo Grupo Qaisa.
2. Texto: "Solquisa es una empresa costarricense especializada en productos de limpieza industrial con fórmulas propias, calidad garantizada y asesoría técnica especializada." + íconos Facebook, Instagram, LinkedIn (círculos verdes).
3. Contacto con íconos verdes: (506) 2272-7380 · WhatsApp (506) 8692-7451 · serviciocliente@grupoqaisa.com · Curridabat, San José, Costa Rica.

Como el footer de Squarespace es único para todo grupoqaisa.com, este footer va como **sección guardada al final de cada página de Solquisa** (y el footer global del sitio queda para Grupo Qaisa), o se ajusta el footer global para que sirva a ambas marcas.

## 3. Páginas

Capturas de referencia entre paréntesis (`docs/referencias-visuales/`).

### Inicio de Solquisa — `/solquisa` (01-inicio)

1. **Hero dividido en 2 tarjetas redondeadas** sobre azul: izquierda (2/3) foto de bodega + galones, "EXPERTOS EN LIMPIEZA INDUSTRIAL, ALIADOS EN CADA PROCESO", subtítulo "Más de 20 años combinando productos de alta calidad con asesoría técnica personalizada…", botón verde "Solicite una cotización". Derecha (1/3) "¿POR QUÉ ELEGIRNOS?" con texto y frase en cursiva negrita "Reciba lo que necesita, donde lo necesita, con respaldo real."
2. **"CATEGORÍAS DE PRODUCTOS"** (título verde): 6 mosaicos de foto con overlay de color de línea, 3×2: Lavandería y desmanchadores (rosado), Lechería (verde), Habitaciones y áreas públicas (azul), Cocinas y restaurantes (naranja), SaniBirra (mostaza), Especialidades químicas (morado). Cada uno enlaza a su línea.
3. **"¿QUIÉNES SOMOS?"**: tarjeta verde `#82C15C` a la izquierda con texto + "Somos parte de: Grupo Qaisa", foto de laboratorio a la derecha.
4. **"¿DESEA MÁS INFORMACIÓN?"** + **formulario** sobre fondo azul: Nombre completo, Correo, Teléfono oficina, WhatsApp, Empresa, Categoría de interés (desplegable), Mensaje, botón verde "Enviar".
5. Footer.

### Páginas de línea (plantilla común)

Estructura igual para todas:
1. Header.
2. **Banner** a todo el ancho con el color de la línea, foto de producto a un lado y título + subtítulo blancos al otro (la orientación alterna según la línea).
3. Por cada **sublínea**: título centrado + divisoria (color de línea) y grilla de productos de 3 columnas (bloque Resumen filtrado por categoría + etiqueta).
4. Paginación si aplica.
5. Banda CTA y footer.

| Página | URL Squarespace | Banner (título / subtítulo) | Sublíneas en las capturas | Capturas |
| --- | --- | --- | --- | --- |
| Lavandería | `/solquisa/lavanderia` | LIMPIEZA Y DESINFECCIÓN DE LAVANDERÍAS / "Brindamos soluciones completas para el lavado y desinfección de prendas textiles en la industria hotelera, hospitalaria y comercial." | Productos de aplicación manual · Productos para dosificación automática (Detergentes) · Aditivos de lavado y control del proceso · Blanqueadores y desinfectantes · Acabado final y cuidado de los textiles | 03 |
| Desmanchadores | `/solquisa/desmanchadores` | SOLUCIONES DE DESMANCHADO PROFESIONAL / "Eliminación eficaz de manchas difíciles en textiles y superficies, ideal para lavanderías y hoteles." | Desmanchadores de aplicación localizada · Productos de recuperación por inmersión o en lavado | 04 |
| Habitaciones | `/solquisa/habitaciones` | HIGIENE PARA HABITACIONES Y ZONAS COMUNES / "Productos diseñados para mantener espacios impecables y seguros en hoteles, oficinas y centros de atención." | Limpieza y desinfección para habitaciones y áreas públicas (2 páginas) | 05 |
| Limpieza y desinfección | `/solquisa/limpieza-desinfeccion` | LIMPIEZA Y DESINFECCIÓN PROFESIONAL / "Soluciones efectivas para la higiene y desinfección de todo tipo de instalaciones industriales y comerciales." | Línea profesional de limpieza y desinfección | 06 |
| Lechería | `/solquisa/lecheria` | HIGIENE TOTAL PARA LA INDUSTRIA LECHERA / "Soluciones sanitizantes que aseguran la limpieza de equipos, utensilios y áreas en procesos lácteos." | Línea sanitización lechera | 07 |
| Cervecerías (SaniBirra) | `/solquisa/sanibirra` | SANITIZACIÓN PROFESIONAL PARA CERVECERÍAS / "Línea especializada para la limpieza y desinfección en procesos de producción cervecera artesanal e industrial." | Limpieza y desinfección para equipos de cervecerías (2 páginas) | 08 |
| Cocinas | `/solquisa/cocinas` | LIMPIEZA PROFESIONAL DE COCINAS Y RESTAURANTES / "Fórmulas poderosas para la limpieza de superficies, utensilios y equipos en cocinas industriales." | Lavado manual de vajilla y utensilios · Lavado automático de vajilla · Desengrasantes profesionales · Sanitización y desinfección · Higiene y acabado | 11 |
| Parrillas | `/solquisa/parrillas` | LIMPIEZA POTENTE PARA PARRILLAS Y ASADORES / "Productos formulados para remover grasa y residuos en áreas de cocina con alto uso de calor y fuego directo." | Línea profesional parrillera | 12 |

### Soluciones químicas personalizadas — `/solquisa/soluciones-quimicas` (09)

1. Banner morado: "SOLUCIONES QUÍMICAS PERSONALIZADAS" / "Creamos fórmulas a la medida para resolver necesidades específicas en distintas industrias."
2. Párrafo centrado: "Desarrollamos y fabricamos soluciones químicas a la medida de las necesidades de su empresa…"
3. Subtítulo morado con divisoria "servicio de maquila" + párrafo sobre maquila y marca privada (Private Label) + "Convertimos sus ideas en productos listos para comercializar."
4. Banda CTA y footer.

### Contacto — `/solquisa/contacto` (10)

Fondo de foto azul, galones de producto a la izquierda; a la derecha "¡CONTÁCTENOS!" + "Puedes completar el formulario a continuación para que podamos atender sus consultas o necesidades." y el mismo formulario de Inicio (campos con fondo gris claro, botón verde "Enviar"). Redirige a `/solquisa/gracias`.

### Buscador (13)

Campo píldora en el menú. En Squarespace: bloque Buscar en el header (vía CSS o un enlace a `/search`), que indexa las entradas del catálogo.

### Páginas que no estaban en el OneNote

Capturadas del sitio de desarrollo el 9-dic-2026 (capturas 14 a 20). La lista completa de páginas publicadas sale de la REST API de WordPress.

#### Nuestros productos — `/solquisa/productos` (20)

No está en el menú pero existe. Banner verde con foto de bodega: "NUESTROS PRODUCTOS" + párrafo (tiene una frase repetida, hay que corregirla: "…especialidades químicas, todos Nos destacamos por ofrecer…") + botón píldora azul marino "Cotiza tus productos". Debajo, **8 tarjetas** en grilla de 3 columnas: foto con esquinas redondeadas y un ícono en círculo del color de la línea, título en color de línea, descripción corta y botón píldora "Ver más" del mismo color:

Lavandería · Desmanchadores · Sanitización lechera · Habitaciones · Limpieza y desinfección · Especialidades químicas · Cocinas y restaurantes · Sanitización cervecera (logo SaniBirra en el ícono). Cierra con la sección "Encuentre sus soluciones de limpieza".

Es la mejor página "índice de productos" para Squarespace: más completa que los mosaicos de Inicio.

#### Páginas de grupo (18, 19)

`/linea-de-lavanderia-y-desmanchadores` y `/linea-de-habitaciones-y-areas-publicas`: banner a todo el ancho con foto y overlay del color de la línea, curva blanca abajo, título en mayúsculas con subrayado fino y botón blanco "Cotiza tus productos". Debajo, 2 tarjetas (las 2 líneas del grupo) con el mismo estilo de "Nuestros productos", y la sección **"Encuentre sus soluciones de limpieza"**: 6 fotos circulares con frase corta (Mantenga espacios impecables y frescos · Garantice higiene e inocuidad en la producción láctea · Textiles limpios, sin manchas y con mayor vida útil · Proteja sus equipos cerveceros… · Productos personalizados… · Garantice cocinas limpias…). Esa sección está a medio terminar (título en Roboto celeste, otra tipografía); en Squarespace conviene rehacerla con el estilo del sitio.

Recomendación: no hacen falta como páginas propias en Squarespace; las carpetas del menú y "Productos" cubren lo mismo. Sus URLs se redirigen 301 a `/solquisa/productos`.

#### Sector hotelero — `/solquisa/hoteleria` (14)

**Es un diseño distinto al resto del sitio**, una landing de campaña con su propio estilo:

- Tipografías: **Manrope** 800 (títulos), **Inter** 700 (subtítulos), **Source Sans 3** (texto). Las tres están en Google Fonts y Squarespace tiene Manrope e Inter de forma nativa.
- Colores: azul noche `#111A38` (títulos y bandas oscuras), azul botón `#263C80`, verde de acento `#76B043`, fondos `#F2F6FC` y `#E8EDF9`, texto `#4C5676`.
- Header propio y mínimo: logo a la izquierda y anclas "Áreas · ¿Es para usted? · Proceso" + botón "Solicitar asesoría". Sin el menú general.

Secciones:
1. **Hero** en 2 columnas: etiqueta "SECTOR HOTELERO", H1 "Soluciones profesionales de limpieza para hoteles que necesitan resultados consistentes", texto y 3 viñetas con check verde (Asesoría técnica · Rendimiento según uso · Abastecimiento recurrente). A la derecha, la **tarjeta del formulario** en azul noche con barra de progreso "PASO 1 DE 2".
2. **Logos de clientes**: 4 espacios vacíos ("Logotipo de cliente"), pendientes de contenido.
3. **Por qué Solquisa**: "No vendemos un producto suelto. Resolvemos la limpieza de una operación completa." + 3 columnas (Mejor rendimiento · Asesoría técnica · Abastecimiento para operación profesional).
4. **Soluciones por área**: "Cada área del hotel tiene una exigencia distinta", 4 tarjetas (Lavandería · Habitaciones · Cocina · Áreas comunes y sanitización) con lista de usos.
5. **¿Esta asesoría es para su operación?**: dos listas ("Sí, si su operación es…" / "Quizá todavía no, si…") + nota destacada + foto (pendiente: hoy es un marcador).
6. **Cómo funciona**: banda azul noche, "Tres pasos, sin vueltas" con 3 pasos numerados en cuadros verdes.
7. Foto grande (pendiente: marcador).
8. **CTA final** en azul noche: "Solicite asesoría para su operación" + botón blanco.
9. Footer mínimo: logo, Contacto · Política de privacidad · Términos, "© 2026 Solquisa".

Formulario (2 pasos):
- Paso 1: ¿Qué tipo de operación representa? (Hotel / Resort · Hotel boutique · Grupo hotelero / varias propiedades · Restaurante / cocina industrial · Otra empresa); ¿Cuántas habitaciones tiene aproximadamente? (Menos de 20 · 20–49 · 50–99 · 100–199 · 200 o más · No aplica); ¿Cuál es su principal necesidad? (Lavandería · Habitaciones / Housekeeping · Cocina / desengrase · Limpieza y desinfección · Varias áreas · Otra). Todos obligatorios. Botón "Continuar →".
- Paso 2: Nombre, Hotel / Empresa, Teléfono (+506), Correo electrónico. Todos obligatorios.

Pendientes de contenido en esta página: logos de clientes, 2 fotos, y la política de privacidad y términos a los que enlaza.

#### Gracias del Sector hotelero — `/solquisa/hoteleria/gracias` (15)

Mismo estilo que Sector hotelero: check verde "Solicitud de asesoría recibida correctamente", H1 "Gracias. Recibimos su solicitud.", enlaces "Ver las áreas que atendemos" e "Ir al sitio de Solquisa"; bloque "Así continúa el proceso" (3 pasos); "¿Necesita adelantar algo antes de que lo llamemos?" con tarjeta de WhatsApp comercial. En el sitio de Pixel el número era un marcador; el correcto es **+506 8692-7451**, con horario de **lunes a viernes, de 7:00 a. m. a 5:00 p. m. (hora de Costa Rica)**.

#### Gracias general — `/solquisa/gracias` (16)

Página de pantalla completa con foto de bosque y overlay azul: logo blanco, "¡MUCHAS GRACIAS!", divisoria verde, texto "Agradecemos su interés por ponerse en contacto con nosotros mediante el formulario de contacto, estaremos encantado de atenderle" (corregir a "encantados") y botón verde "Volver al inicio". Footer reducido de 2 filas con redes, dirección, correo y teléfonos. Aquí se ve el botón flotante de WhatsApp (verde `#25D366`, abajo a la derecha).

#### Ficha de producto (17)

Existe la URL (`/catalogo/<producto>/`) pero **no tiene diseño**: solo el texto en Times sobre blanco, sin foto ni título. Pixel no la diseñó. En Squarespace las entradas del catálogo tendrán página propia; propuesta simple: foto a la izquierda, nombre en el color de la línea, descripción y botón "Cotizar" a Contacto. Si se prefiere no exponerlas, se desactiva el enlace en los Resúmenes.

#### Páginas vacías

`/productos` y `/grupo-qaisa` no tienen contenido (solo el crédito de Pixel). No se migran.

## 4. Notas para construir en Squarespace

- **Banners:** sección con imagen de fondo a todo el ancho; el texto en un bloque de texto en Fluid Engine. Exportar los banners de `uploads` a WebP/JPG (los PNG pesan hasta ~5 MB).
- **Mosaicos de Inicio:** imagen con overlay de color + texto; se hace con bloques de imagen ("Overlap" o "Card") y CSS para el color por mosaico.
- **Grillas de producto:** bloque Resumen (Summary) en vista Grid, 3 columnas, mostrando título + extracto; filtrado por categoría (línea) y etiqueta (sublínea). El color del título por línea va por CSS con el ID de la sección.
- **CSS personalizado necesario:** fondo de la barra de menú, colores por línea en Resúmenes, divisorias de sublínea, botones píldora (también se pueden fijar en Site Styles), buscador en el header.
- **Botón de WhatsApp flotante** (Joinchat en WP): no aparece en las capturas, pero existe en el sitio; se agrega con inyección de código.
- **Diferencias aceptables:** animaciones de Elementor y posiciones absolutas de los galones sobre los banners se simplifican.
