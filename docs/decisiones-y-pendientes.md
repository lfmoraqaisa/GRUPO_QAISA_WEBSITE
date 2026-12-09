# Decisiones y pendientes

Última actualización: 9-dic-2026.

## Decisiones tomadas

- **Ubicación de Solquisa:** todo el diseño de Solquisa vive bajo `https://www.grupoqaisa.com/solquisa`. Las páginas actuales de Solquisa en grupoqaisa.com se reemplazan y sus URLs viejas se redirigen 301.
- **Fuente de verdad del contenido:** el sitio de desarrollo de Pixel (más nuevo que el respaldo de oct-2025). El catálogo tiene 110 productos.
- **Método:** reconstrucción manual en Squarespace 7.1. Catálogo como colección Blog: categoría = línea, etiqueta = sublínea.
- **Textos de productos:** se corrigen contra las fichas técnicas de ventas ("HT ..."). Las propuestas están en `data/solquisa/catalogo-productos-fichas.csv` (columnas `accion`, `descripcion_propuesta`, `linea_propuesta`, `sublinea_propuesta`, `ficha_usada`, `nota_revision`).
- **Tipografía:** Quicksand (gratuita) en lugar de Natom Pro, que es de pago. No se compra la licencia de Natom.
- **Diseño de Qaisa:** pendiente de Pixel; no bloquea Solquisa.
- **WhatsApp comercial del Sector hotelero:** +506 8692-7451 (el mismo de Solquisa), lunes a viernes de 7:00 a. m. a 5:00 p. m., hora de Costa Rica. Confirmado por Taahut el 9-dic-2026.

## Pendientes

### Confirmar con ventas

- **NYH Detergente líquido alto desempeño:** el texto actual dice "reforzado con sales cuaternarias de amonio y glutaraldehído, acción virucida", pero la ficha NY-H (GQ-HT-D-225) no menciona nada de eso. Puede ser otra fórmula. No publicar el texto hasta confirmar.
- **FREE-OD Concentrado (línea lechera):** el texto habla de control de moscas y de "dos versiones" (grado alimenticio / exteriores); la ficha Y-210 no lo menciona. Confirmar si existen las dos versiones.

### Decisiones abiertas

- **Formulario de 2 pasos de "Sector hotelero"** (/solquisa-hoteleria): Squarespace no tiene formularios por pasos. Opciones: un solo formulario con los mismos campos (simple, nativo) o simular los 2 pasos con código (requiere plan con inyección de código).

### Diseño y contenido (ver `especificacion-diseno-squarespace.md`)

- **Sector hotelero:** faltan logos de clientes, 2 fotos, y las páginas de política de privacidad y términos a las que enlaza.
- **Ficha de producto:** Pixel no la diseñó. Decidir si las entradas del catálogo tienen página propia en Squarespace (propuesta en la especificación).
- Corregir textos: párrafo repetido en "Nuestros productos" y "estaremos encantado" en Gracias.

### Revisión de contenido

- Fichas de las líneas **lechería**, **cervecería (SaniBirra)** y **parrillas** todavía no se han revisado contra las fichas técnicas.
- 3 productos en la sublínea "Título pendiente" y el Desengrasante descarbonizador sin línea principal (ver columna `revisar`).

## Qué NO va en este repo

Credenciales, `wp-config.php`, dumps `.sql`, respaldos `.wpress` y los reportes de Copilot sobre el sitio de WordPress (contienen contraseñas y llaves). Se quedan solo en local; ver `.gitignore`.
