/* WAS ajustes 1.0.1 (13/12/2026) = 1.0.0 + selos de idioma no tema escuro com contorno completo (o tema 1.1.27 tirava a borda de baixo) e mais contraste. Base 1.0.0: pequenas correcoes de CSS do site inteiro, carregadas pelo script de site wasrolagemmelhorar (evita trocar o HEAD).
   1) 20h23 (Alberto): mini mapa em tela cheia ocupa a tela toda (o limite de altura 61.5vh e a proporcao 2:1 do tema 1.1.19 so valem fora da tela cheia).
   2) 20h25 (Alberto): em tela cheia a ficha volta a largura original (sem o corte de 2/3 da versao na pagina). */
(function(){var st=document.createElement('style');st.id='was-ajustes-101';
st.textContent='html .wmm-cheia>.wmm:not(.x1){aspect-ratio:auto!important;max-height:none!important;height:auto!important;flex:1 1 auto!important;min-height:0!important;--wf:clamp(280px,32%,380px)!important}html:not([data-tema="claro"]) .was-idi-c:not(.x1){border:1px solid #9aa3ad!important;color:#fff!important;background-color:transparent!important}html:not([data-tema="claro"]) .was-idi-c.o:not(.x1){background-color:#e6e9ed!important;border-color:#e6e9ed!important;color:#0b0f14!important}';
(document.head||document.documentElement).appendChild(st)})();
