import json, html, sys
E = html.escape

IC = {
 'tel': '<svg viewBox="0 0 24 24"><path d="M6.6 10.8a15.1 15.1 0 0 0 6.6 6.6l2.2-2.2a1 1 0 0 1 1-.25 11.4 11.4 0 0 0 3.6.57 1 1 0 0 1 1 1V20a1 1 0 0 1-1 1A17 17 0 0 1 3 4a1 1 0 0 1 1-1h3.5a1 1 0 0 1 1 1c0 1.25.2 2.45.57 3.57a1 1 0 0 1-.25 1z"/></svg>',
 'wa': '<svg viewBox="0 0 24 24"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm0 18.2a8.2 8.2 0 0 1-4.2-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8s-.4-.1-.6.1-.7.8-.8 1-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.3-.4.3-.4.7-1.4a.5.5 0 0 0 0-.4l-.8-1.9c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2 5.2 5.2 0 0 0 1.1 2.7 11.9 11.9 0 0 0 4.6 4c1.7.7 2.4.8 3.2.6a2.8 2.8 0 0 0 1.8-1.3 2.3 2.3 0 0 0 .2-1.3c-.1-.1-.3-.2-.5-.3z"/></svg>',
 'mail': '<svg viewBox="0 0 24 24"><path d="M3 5h18a1 1 0 0 1 1 1v12a1 1 0 0 1-1 1H3a1 1 0 0 1-1-1V6a1 1 0 0 1 1-1zm9 7.2L4.3 7H4v.6l8 5.6 8-5.6V7h-.3z"/></svg>',
 'pin': '<svg viewBox="0 0 24 24"><path d="M12 2a7 7 0 0 0-7 7c0 5.2 7 13 7 13s7-7.8 7-13a7 7 0 0 0-7-7zm0 9.5A2.5 2.5 0 1 1 12 6.5a2.5 2.5 0 0 1 0 5z"/></svg>',
 'fb': '<svg viewBox="0 0 24 24"><path d="M14 8V6.5c0-.7.2-1.1 1.2-1.1H17V2.2A23 23 0 0 0 14.6 2C12.2 2 10.6 3.5 10.6 6.1V8H8v3.4h2.6V22H14V11.4h2.7l.4-3.4z"/></svg>',
 'ig': '<svg viewBox="0 0 24 24"><path d="M12 7a5 5 0 1 0 0 10 5 5 0 0 0 0-10zm0 8.2a3.2 3.2 0 1 1 0-6.4 3.2 3.2 0 0 1 0 6.4zM17.3 5.5a1.2 1.2 0 1 0 0 2.4 1.2 1.2 0 0 0 0-2.4zM12 2c-2.7 0-3 0-4.1.1C4.3 2.2 2.2 4.3 2.1 7.9 2 9 2 9.3 2 12s0 3 .1 4.1c.1 3.6 2.2 5.7 5.8 5.8C9 22 9.3 22 12 22s3 0 4.1-.1c3.6-.1 5.7-2.2 5.8-5.8.1-1.1.1-1.4.1-4.1s0-3-.1-4.1c-.1-3.6-2.2-5.7-5.8-5.8C15 2 14.7 2 12 2zm0 1.8c2.7 0 3 0 4 .1 2.6.1 3.9 1.4 4 4 .1 1 .1 1.3.1 4s0 3-.1 4c-.1 2.6-1.4 3.9-4 4-1 .1-1.3.1-4 .1s-3 0-4-.1c-2.6-.1-3.9-1.4-4-4-.1-1-.1-1.3-.1-4s0-3 .1-4c.1-2.6 1.4-3.9 4-4 1-.1 1.3-.1 4-.1z"/></svg>',
 'lupa': '<svg viewBox="0 0 24 24"><path d="M10 3a7 7 0 0 1 5.6 11.2l5.1 5.1-1.4 1.4-5.1-5.1A7 7 0 1 1 10 3zm0 2a5 5 0 1 0 0 10 5 5 0 0 0 0-10z"/></svg>',
 'in': '<svg viewBox="0 0 24 24"><path d="M4.98 3.5a2.5 2.5 0 1 1 0 5 2.5 2.5 0 0 1 0-5zM3 9.5h4V21H3zM9.5 9.5h3.8v1.6h.1c.5-1 1.8-2 3.8-2 4 0 4.8 2.6 4.8 6V21h-4v-5.2c0-1.3 0-2.9-1.8-2.9s-2 1.4-2 2.8V21h-4z"/></svg>',
}

def contacto_lista():
    return f'''<ul class="contacto-lista">
<li><span class="ic">{IC['tel']}</span><a href="tel:+50622727380">(506) 2272-7380</a></li>
<li><span class="ic">{IC['wa']}</span><a href="https://wa.me/50686927451">(506) 8692-7451</a></li>
<li><span class="ic">{IC['mail']}</span><a href="mailto:serviciocliente@grupoqaisa.com">serviciocliente@grupoqaisa.com</a></li>
<li><span class="ic">{IC['pin']}</span>Curridabat, San José, Costa Rica</li></ul>'''

CTA = '''<section class="page-section banda-cta">
 <div class="section-background"><img src="img/cta.jpg" alt="" loading="lazy"></div>
 <div class="content">
  <h2><strong>Obtenga asesoría profesional, productos certificados y seguimiento</strong> personalizado para su negocio, con nuestro equipo especializado</h2>
  <p style="margin-top:22px"><a class="sqs-block-button-element sqs-button-element--primary" href="contacto.html">¡Haga clic y le brindaremos el mejor servicio!</a></p>
 </div></section>'''

def footer():
    return f'''<footer class="footer-sections footer-solquisa">
 <div class="footer-grid">
  <div class="footer-logo"><img src="img/logo-solquisa.png" alt="Solquisa" loading="lazy"><p>Somos parte de:</p><img class="gq" src="img/logo-grupo-qaisa.png" alt="Grupo Qaisa" loading="lazy"></div>
  <div class="footer-texto"><p>Solquisa es una empresa costarricense especializada en productos de limpieza industrial con fórmulas propias, calidad garantizada y asesoría técnica especializada.</p>
   <div class="iconos"><a href="#" aria-label="Facebook">{IC['fb']}</a><a href="#" aria-label="Instagram">{IC['ig']}</a><a href="#" aria-label="LinkedIn">{IC['in']}</a></div></div>
  {contacto_lista()}
 </div>
 <div class="legal"><span>© 2026 Solquisa · Grupo Qaisa</span><span>Prototipo de diseño para Squarespace</span></div>
</footer>
<a class="wa-flotante" href="https://wa.me/50686927451" aria-label="Escribir por WhatsApp">{IC['wa']}</a>'''

FORM = '''<div class="form-wrapper"><form onsubmit="return enviar(this)">
 <div class="form-item"><label for="f-nombre">Nombre completo *</label><input class="field-element" id="f-nombre" required autocomplete="name"></div>
 <div class="form-item"><label for="f-correo">Correo *</label><input class="field-element" id="f-correo" type="email" required autocomplete="email"></div>
 <div class="form-item"><label for="f-tel">Teléfono oficina</label><input class="field-element" id="f-tel" type="tel" autocomplete="tel"></div>
 <div class="form-item"><label for="f-wa">WhatsApp</label><input class="field-element" id="f-wa" type="tel"></div>
 <div class="form-item"><label for="f-emp">Empresa</label><input class="field-element" id="f-emp" autocomplete="organization"></div>
 <div class="form-item"><label for="f-cat">Categoría de interés</label><select class="field-element" id="f-cat">
  <option>Lavandería y desmanchadores</option><option>Habitaciones y áreas públicas</option><option>Cocinas y restaurantes</option><option>Lechería</option><option>SaniBirra (cervecerías)</option><option>Soluciones químicas personalizadas</option></select></div>
 <div class="form-item full"><label for="f-msg">Mensaje</label><textarea class="field-element" id="f-msg"></textarea></div>
 <button class="sqs-block-button-element sqs-button-element--primary form-submit-button" type="submit">Enviar</button>
</form>
</div>'''

