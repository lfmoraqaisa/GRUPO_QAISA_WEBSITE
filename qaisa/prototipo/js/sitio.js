// Solo para el prototipo: menú móvil y envío del formulario (en Squarespace lo hace la plataforma).
(function(){
  var b=document.querySelector('.burger'),n=document.querySelector('.header-nav');
  if(b&&n)b.addEventListener('click',function(){var a=n.classList.toggle('abierto');b.setAttribute('aria-expanded',a)});
  // Preselecciona la línea en Contáctenos cuando se llega desde "Consultar por esta línea"
  var s=document.getElementById('f-linea'),m=location.search.match(/linea=([\w-]+)/);
  if(s&&m)s.value=m[1];
})();
function enviar(f){location.href='gracias.html';return false}
