/* Inscrição na newsletter (1/1/2027). Página /contact/mailing-list, 4 línguas. Entra no lugar de #was-insc (posto pelo porteiro).
   Grava no formulário "Cadastrar Mailing" do Webflow: nome, sobrenome, e-mail, idioma e os textos aceitos; a data e a hora são do Webflow. */
(function () {
'use strict';
var box = document.getElementById('was-insc'); if (!box || box.dataset.ok) return; box.dataset.ok = '1';
// O script do Webflow cuida de todo formulário dentro de .w-form e mandaria este por conta própria, sem os textos aceitos: a caixa sai de lá.
var wf = box.closest('.w-form'); if (wf) { wf.parentNode.insertBefore(box, wf); wf.style.setProperty('display', 'none', 'important'); }
var L = Math.max(0, ['pt', 'en', 'es', 'fr'].indexOf((location.pathname.match(/^\/(en|es|fr)(\/|$)/) || [])[1] || 'pt'));
var P = ['', '/en', '/es', '/fr'][L], VERSAO = 'NEWSLETTER-2027-01';
var T = {
  nome: ['Nome', 'First name', 'Nombre', 'Prénom'], sobre: ['Sobrenome', 'Last name', 'Apellido', 'Nom'],
  mail: ['E-mail', 'Email', 'Correo electrónico', 'E-mail'], lingua: ['Idioma da newsletter', 'Newsletter language', 'Idioma del boletín', 'Langue de la newsletter'],
  a: ['Quero receber a newsletter da WAS por e-mail. Posso cancelar quando quiser.', 'I want to receive the WAS newsletter by email. I can unsubscribe at any time.', 'Quiero recibir el boletín de la WAS por correo electrónico. Puedo darme de baja cuando quiera.', 'Je veux recevoir la newsletter de la WAS par e-mail. Je peux me désinscrire quand je veux.'],
  b: ['Concordo que os meus dados sejam enviados aos Estados Unidos e tratados lá por Webflow, Cloudflare e Google. Posso retirar esta concordância.', 'I agree that my data may be sent to the United States and processed there by Webflow, Cloudflare and Google. I can withdraw this consent.', 'Acepto que mis datos se envíen a Estados Unidos y sean tratados allí por Webflow, Cloudflare y Google. Puedo retirar este consentimiento.', 'J’accepte que mes données soient envoyées aux États-Unis et traitées là-bas par Webflow, Cloudflare et Google. Je peux retirer cet accord.'],
  idade: ['Inscrição para maiores de 18 anos. Veja a', 'For people aged 18 or over. See our', 'Inscripción para mayores de 18 años. Consulta la', 'Inscription réservée aux personnes de 18 ans ou plus. Voir la'],
  priv: ['Política de Privacidade', 'Privacy Policy', 'Política de Privacidad', 'Politique de confidentialité'],
  bt: ['Quero me inscrever', 'Sign me up', 'Quiero suscribirme', 'Je m’inscris'], env: ['Enviando…', 'Sending…', 'Enviando…', 'Envoi…'],
  ok: ['Pronto! A sua inscrição foi registrada. Obrigado por acompanhar a WAS.', 'Done! Your subscription is registered. Thank you for following the WAS.', '¡Listo! Tu inscripción está registrada. Gracias por seguir a la WAS.', 'C’est fait ! Votre inscription est enregistrée. Merci de suivre la WAS.'],
  rb: ['Marque a caixa “Não sou um robô”.', 'Please tick the “I’m not a robot” box.', 'Marca la casilla «No soy un robot».', 'Cochez la case « Je ne suis pas un robot ».'],
  er: ['Não foi possível enviar agora. Tente de novo ou escreva para contact@worldadventuresociety.org.', 'We could not send it right now. Please try again or write to contact@worldadventuresociety.org.', 'No fue posible enviarlo ahora. Inténtalo de nuevo o escribe a contact@worldadventuresociety.org.', 'L’envoi n’a pas fonctionné. Réessayez ou écrivez à contact@worldadventuresociety.org.']
};
var t = function (k) { return T[k][L]; };
var css = '#was-insc{box-sizing:border-box;width:100%;max-width:560px;margin:0 auto;padding:8px 0;text-align:left;color:#e6e6e6;font:400 17px/1.5 Lato,system-ui,sans-serif}#was-insc *{box-sizing:border-box}#was-insc .l2{display:grid;grid-template-columns:1fr 1fr;gap:0 16px}#was-insc label.c{display:block;margin:0 0 16px;font-weight:700;color:inherit}#was-insc input.i,#was-insc select{display:block;width:100%;height:48px;margin:6px 0 0;padding:0 12px;border:1px solid #7d8794;border-radius:4px;background:#0b0f14;color:#fff;font:400 17px/1.3 Lato,system-ui,sans-serif}#was-insc label.x{display:flex;gap:12px;align-items:flex-start;margin:0 0 14px;font-weight:400;color:inherit;cursor:pointer}#was-insc label.x input{flex:none;width:22px;height:22px;margin:2px 0 0;accent-color:#b90000}#was-insc p{margin:0 0 16px;color:inherit;font-size:16px}#was-insc a{color:#8fc1ff;text-decoration:underline}#was-insc button{min-height:48px;padding:12px 28px;border:0;border-radius:4px;background:#b90000;color:#fff;font:700 17px/1.3 Montserrat,system-ui,sans-serif;cursor:pointer}#was-insc button[disabled]{opacity:.7;cursor:default}#was-insc :focus-visible{outline:3px solid #8fc1ff;outline-offset:2px}#was-insc .r{min-height:78px;margin:0 0 16px}#was-insc .er{margin:16px 0 0;font-weight:700}#was-insc .ok{display:flex;gap:14px;align-items:center;margin:0;font-weight:700;outline:0}#was-insc .ok svg{flex:none;width:40px;height:40px}#was-insc .ok span{min-width:0}#was-insc [hidden]{display:none!important}'
  + 'html[data-tema="claro"] #was-insc{color:#1b222b}html[data-tema="claro"] #was-insc input.i,html[data-tema="claro"] #was-insc select{background:#fff;color:#1b222b;border-color:#5d6670}html[data-tema="claro"] #was-insc a{color:#0b57a4}html[data-tema="claro"] #was-insc :focus-visible{outline-color:#0b57a4}@media(max-width:520px){#was-insc .l2{grid-template-columns:1fr}}@media(max-width:340px){#was-insc .r{transform:scale(.88);transform-origin:0 0}}';
var st = document.createElement('style'); st.textContent = css; document.head.appendChild(st);
var campo = function (k, tipo, ac, max) { return '<label class="c">' + t(k) + '<input class="i" required name="' + k + '" type="' + tipo + '" autocomplete="' + ac + '" maxlength="' + max + '"></label>'; };
box.innerHTML = '<form><div class="l2">' + campo('nome', 'text', 'given-name', 80) + campo('sobre', 'text', 'family-name', 80) + '</div>' + campo('mail', 'email', 'email', 200)
  + '<label class="c">' + t('lingua') + '<select name="lingua"><option value="PT" lang="pt">Português</option><option value="EN" lang="en">English</option><option value="ES" lang="es">Español</option><option value="FR" lang="fr">Français</option></select></label>'
  + '<label class="x"><input type="checkbox" name="a" required><span>' + t('a') + '</span></label><label class="x"><input type="checkbox" name="b" required><span>' + t('b') + '</span></label>'
  + '<p>' + t('idade') + ' <a href="' + P + '/about/privacy">' + t('priv') + '</a>.</p><div class="r"></div><button type="submit">' + t('bt') + '</button><p class="er" role="alert" hidden></p></form><p class="ok" role="status" tabindex="-1" hidden><svg viewBox="0 0 40 40" aria-hidden="true"><circle cx="20" cy="20" r="20" fill="#1e8540"/><path d="M11 20.5l6.2 6.2L29.5 14.4" fill="none" stroke="#fff" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/></svg><span>' + t('ok') + '</span></p>';
var f = box.querySelector('form'), er = box.querySelector('.er'), ok = box.querySelector('.ok'), bt = f.querySelector('button'), cap = f.querySelector('.r'), wid = null, pedido = false;
f.elements.lingua.value = ['PT', 'EN', 'ES', 'FR'][L];
function desenha() { if (wid === null) try { wid = grecaptcha.render(cap, { sitekey: '6LcfNsAnAAAAAIdITntPXRg6Z41NzgtLRr6yoVeK', theme: document.documentElement.dataset.tema === 'claro' ? 'light' : 'dark' }); } catch (e) {} }
function captcha() { // o robô do Google só é chamado quando a pessoa começa a preencher
  if (pedido) return; pedido = true;
  if (window.grecaptcha && grecaptcha.render) return desenha();
  window.wasInscCap = desenha; var s = document.createElement('script'); s.async = true;
  s.src = 'https://www.google.com/recaptcha/api.js?onload=wasInscCap&render=explicit&hl=' + ['pt-BR', 'en', 'es', 'fr'][L]; document.head.appendChild(s);
}
f.addEventListener('focusin', captcha); f.addEventListener('pointerdown', captcha);
function erro(m) { er.textContent = m; er.hidden = false; }
f.addEventListener('submit', function (ev) {
  ev.preventDefault(); ev.stopImmediatePropagation(); captcha(); if (!f.checkValidity()) { f.reportValidity(); return; }
  var rc = wid !== null ? grecaptcha.getResponse(wid) : ''; if (!rc) return erro(t('rb'));
  er.hidden = true; bt.disabled = true; bt.textContent = t('env');
  var d = new URLSearchParams(), v = function (k) { return f.elements[k].value.trim(); }, c = function (k, x) { d.append('fields[' + k + ']', x); };
  d.append('name', 'Cadastrar Mailing'); d.append('pageId', '64deae254b5dc28b318041c1'); d.append('elementId', 'f7560eab-ece7-534c-0b56-9a03279f4704');
  d.append('domain', document.documentElement.getAttribute('data-wf-domain') || location.host); d.append('source', location.origin + location.pathname); d.append('test', 'false'); d.append('dolphin', 'false');
  c('Nome', v('nome')); c('Sobrenome', v('sobre')); c('E-mail', v('mail')); c('Idioma', v('lingua')); c('Autorização', 'true');
  c('Consentimento', T.a[L]); c('Consentimento Estados Unidos', T.b[L]); c('Versão do texto', VERSAO + '-' + ['PT', 'EN', 'ES', 'FR'][L]); c('Origem', 'Newsletter do portal'); c('g-recaptcha-response', rc);
  fetch('https://webflow.com/api/v1/form/5c8fb586e1e6032286bcf1ef', { method: 'POST', body: d }).then(function (r) { return r.json(); }).then(function (j) {
    if (!j || j.code !== 200) throw 0; f.hidden = true; ok.hidden = false;
    // a moldura da página encolhe até o tamanho do aviso, e a tarja fica verde
    for (var q = box.parentElement, n = 0; q && n < 4 && q.tagName !== 'SECTION' && q.tagName !== 'MAIN'; q = q.parentElement, n++) { q.style.setProperty('min-height', '0', 'important'); q.style.setProperty('height', 'auto', 'important'); if (parseFloat(getComputedStyle(q).borderTopWidth) >= 2) { q.style.setProperty('border-top-color', '#1e8540', 'important'); q.style.setProperty('padding-top', '24px', 'important'); q.style.setProperty('padding-bottom', '24px', 'important'); break; } }
    ok.focus({ preventScroll: true }); box.scrollIntoView({ block: 'center', behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth' });
  }).catch(function () { erro(t('er')); bt.disabled = false; bt.textContent = t('bt'); try { grecaptcha.reset(wid); } catch (e) {} });
});
})();
