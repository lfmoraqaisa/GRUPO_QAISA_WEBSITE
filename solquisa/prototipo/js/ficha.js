/* Ficha de producto: una sola plantilla para los 110 productos (producto.html#slug).
   En Squarespace cada producto es una entrada del blog "Catálogo" y el <article>
   lleva la clase category-<línea>, que es la que da el color. */
(function () {
  var C = window.CATALOGO, $ = function (id) { return document.getElementById(id); };
  function cap(s) { s = s.toLowerCase(); return s.charAt(0).toUpperCase() + s.slice(1); }
  function pinta() {
    var s = decodeURIComponent(location.hash.slice(1));
    var p = C.productos.find(function (x) { return x.s === s; });
    $('ficha').hidden = !p; $('f-noexiste').hidden = !!p;
    if (!p) { document.title = 'Solquisa · Producto no encontrado'; return; }
    var L = C.lineas[p.l];
    $('ficha').className = 'entry category-' + p.l;
    $('f-img').src = 'img/' + p.img; $('f-img').alt = cap(p.t);
    $('f-titulo').textContent = p.t; $('f-desc').textContent = p.d;
    $('f-linea').textContent = L.n; $('f-linea2').textContent = L.n;
    $('f-sub').textContent = cap(p.sub); $('f-sub2').textContent = cap(p.sub);
    $('f-linea-link').textContent = L.n; $('f-linea-link').href = L.f;
    $('f-volver').href = L.f; $('f-volver').textContent = '← Ver todos los productos de ' + L.n.toLowerCase().replace(/^línea de /, 'la línea de ');
    $('f-wa').href = 'https://wa.me/50686927451?text=' + encodeURIComponent('Hola, me interesa el producto ' + p.t);
    document.title = 'Solquisa · ' + cap(p.t) + ' (prototipo)';
    window.scrollTo(0, 0);
  }
  window.addEventListener('hashchange', pinta);
  pinta();
})();
