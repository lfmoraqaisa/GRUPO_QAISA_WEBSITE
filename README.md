# Grupo QAISA Website

Migración del diseño WordPress (Solquisa, desarrollado por la agencia) a Squarespace, donde vive www.grupoqaisa.com. Incluye la página de QAISA y la de Solquisa.

La copia completa del sitio WordPress, el dump SQL y los backups `.wpress` se mantienen solo en local y están excluidos por `.gitignore` porque contienen credenciales y datos personales.

## Estructura

```
docs/
  plan-migracion-solquisa.md     Plan de migración WordPress → Squarespace (inventario, equivalencias, fases, riesgos)
  decisiones-y-pendientes.md     Decisiones tomadas y lo que falta confirmar
  especificacion-diseno-squarespace.md  Colores, tipografías, componentes y secciones por página
  referencias-visuales/          Capturas del sitio de desarrollo de Pixel (del OneNote "Diseño"), por página
data/solquisa/
  catalogo-productos.csv         110 productos del sitio de desarrollo (línea, sublínea, descripción, imagen)
  catalogo-productos-fichas.csv  Mismo catálogo con correcciones propuestas según las fichas técnicas
  inventario-assets.csv          Imágenes, íconos y logos en wp-content/uploads
```

Solquisa se publica bajo `https://www.grupoqaisa.com/solquisa`.
