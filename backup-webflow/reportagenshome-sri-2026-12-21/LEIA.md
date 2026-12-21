# Home: wasreportagenshome recusado por SRI → 1.1.8 (21/12/2026, 00h35)

Causa: o registro 1.1.7 (07/12) tem integrity sha384-E0Rt6w3Q…, mas o arquivo v1/home/wasreportagenshome-1.1.7.js foi editado depois de registrado; o Worker serve o arquivo novo (sha384-48Ikv1z7…), e o navegador recusava.
Correção: v1/home/wasreportagenshome-1.1.8.js = mesmo conteúdo servido hoje + 1 linha de comentário; registrado "wasreportagenshome" 1.1.8 (sha384-2dtBJoGfNh520lRwZjA3YeOAgo1ZPyW/OMJQYRMuhcG3bq3ArP3Zlcef1kdLvRcx, conferido no navegador sobre o arquivo do Worker); set_page_scripts na Home (64deae254b5dc28b31804160) com a mesma ordem, só trocando 1.1.7 → 1.1.8. Espelho publicado 00h34; a home carrega a 1.1.8 (200) e o script roda.
Achado: a faixa #faixa-reportagens que ele monta vai para #rodizio-reserva (oculta), porque o rodízio das capas 2.2.x roda depois e já escolhe a Grande reportagem do topo (hoje "Navios da ciência"). Ou seja, o script não muda nada visível desde o rodízio 2.x. Pergunta ao Alberto (C): tirar o wasreportagenshome da home?
Desfazer: set_page_scripts com wasreportagenshome 1.1.7 (volta a ser recusado) ou remove_page_script wasreportagenshome; publicar só o espelho.
