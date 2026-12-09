/* Comportamiento común del prototipo. En Squarespace esto lo hace la plataforma
   (menú móvil, buscador, redirección del formulario a /solquisa/gracias). */
(function () {
  var nav = document.getElementById('nav');
  if (nav) {
    var b = nav.querySelector('.burger');
    b.addEventListener('click', function () {
      var o = nav.classList.toggle('open');
      b.setAttribute('aria-expanded', o);
    });
  }
  window.slugTexto = function (s) {
    return s.normalize('NFD').replace(/[̀-ͯ]/g, '').toLowerCase()
      .replace(/[^a-z0-9]+/g, '-').replace(/^-+|-+$/g, '');
  };
  window.buscar = function (f) {
    var q = f.querySelector('input').value.trim();
    location.href = 'buscar.html' + (q ? '#' + slugTexto(q) : '');
    return false;
  };
  // Formularios de Solquisa: en Squarespace, "Después de enviar" → redirigir a la página de Gracias.
  window.enviar = function () { location.href = 'gracias.html'; return false; };
})();
