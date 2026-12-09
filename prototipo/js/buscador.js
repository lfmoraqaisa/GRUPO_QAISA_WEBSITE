/* Buscador del prototipo: filtra los 110 productos por nombre, descripción, línea y sublínea.
   En Squarespace se usa la página de búsqueda nativa (/search), que indexa las entradas del Catálogo. */
(function () {
  var C = window.CATALOGO, q = document.getElementById('q'), res = document.getElementById('resultados'),
      conteo = document.getElementById('conteo'), linea = '';
  function norm(s) { return s.normalize('NFD').replace(/[̀-ͯ]/g, '').toLowerCase(); }
  function esc(s) { return s.replace(/[&<>"]/g, function (c) { return {'&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;'}[c]; }); }
  C.productos.forEach(function (p) { p._t = norm(p.t + ' ' + p.d + ' ' + p.sub + ' ' + C.lineas[p.l].n); });
  function pinta() {
    var palabras = norm(q.value).split(/[^a-z0-9]+/).filter(Boolean);
    var r = C.productos.filter(function (p) {
      return (!linea || p.l === linea) && palabras.every(function (w) { return p._t.indexOf(w) > -1; });
    });
    res.innerHTML = r.map(function (p) {
      return '<a class="summary-item category-' + p.l + '" href="producto.html#' + p.s + '"><div class="summary-thumbnail-container"><img src="img/' + p.img + '" alt="" loading="lazy"></div>' +
        '<span class="etiqueta-linea">' + esc(C.lineas[p.l].n) + '</span><h3 class="summary-title">' + esc(p.t) + '</h3><p class="summary-excerpt">' + esc(p.d) + '</p></a>';
    }).join('');
    conteo.textContent = r.length ? (r.length === 1 ? '1 producto' : r.length + ' productos') + (q.value.trim() ? ' para “' + q.value.trim() + '”' : '')
                                  : 'No encontramos productos para “' + q.value.trim() + '”. Pruebe con otra palabra o escríbanos por WhatsApp.';
  }
  document.getElementById('chips').addEventListener('click', function (e) {
    var b = e.target.closest('.chip'); if (!b) return;
    linea = b.dataset.l;
    [].forEach.call(this.children, function (c) { c.classList.toggle('activo', c === b); });
    pinta();
  });
  q.addEventListener('input', pinta);
  function desdeHash() { var h = decodeURIComponent(location.hash.slice(1)); if (h) q.value = h.replace(/-/g, ' '); pinta(); }
  window.addEventListener('hashchange', desdeHash);
  desdeHash();
  var cab = document.querySelector('.header-search input'); if (cab) cab.value = q.value;
})();
