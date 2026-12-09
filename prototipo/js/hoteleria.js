/* Formulario de 2 pasos del Sector hotelero (solo prototipo).
   Ojo: el bloque Formulario nativo de Squarespace es de un solo paso; ver README. */
(function () {
  var f = document.getElementById('h-form');
  if (f) {
    var p1 = document.getElementById('paso1'), p2 = document.getElementById('paso2');
    function paso(n) {
      p1.hidden = n !== 1; p2.hidden = n !== 2;
      document.getElementById('h-paso').textContent = 'PASO ' + n + ' DE 2';
      document.getElementById('h-etapa').textContent = n === 1 ? 'SU OPERACIÓN' : 'SUS DATOS';
      document.getElementById('h-barra').style.width = n === 1 ? '50%' : '100%';
      (n === 1 ? p1 : p2).querySelector('select, input').focus();
    }
    function valido(fs) {
      var campos = fs.querySelectorAll('select, input');
      for (var i = 0; i < campos.length; i++) { if (!campos[i].checkValidity()) { campos[i].reportValidity(); return false; } }
      return true;
    }
    document.getElementById('h-continuar').addEventListener('click', function () { if (valido(p1)) paso(2); });
    document.getElementById('h-volver').addEventListener('click', function () { paso(1); });
    f.addEventListener('submit', function (e) { e.preventDefault(); if (valido(p2)) location.href = 'gracias-hoteleria.html'; });
  }
  var c = document.getElementById('copiar');
  if (c) c.addEventListener('click', function () {
    var t = document.getElementById('wa-num').textContent;
    try { navigator.clipboard.writeText(t).then(function () { c.textContent = 'Copiado'; }, function () { c.textContent = 'Copie: ' + t; }); }
    catch (e) { c.textContent = 'Copie: ' + t; }
  });
})();
