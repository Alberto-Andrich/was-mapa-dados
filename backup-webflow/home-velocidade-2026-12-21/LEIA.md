# Velocidade da home (21/12/2026, chat 67, pedido do Alberto 10h06)

## Medição no espelho (Chrome, 1 página só)
- 1ª visita (sem cache): resposta do servidor do Webflow 2,2 s; carga total ~4,1 s. Visita repetida: 0,05 s / 0,26 s até aparecer / 0,77 s total.
- Bloqueiam o desenho da página no head: webfont.js, **reCAPTCHA api.js** (puxa recaptcha__en.js: 359 KB transferidos, 862 KB de JS, em TODA página, sem formulário na home), tema-1.1.35 (84 KB), 5 scripts pequenos registrados no CDN de scripts do Webflow (waslinkazul, wascards2e5col, wasrolagemmelhorar, wasradarabas, wasinuitcapa: 250–440 ms cada na 1ª visita; injetam CSS, por isso estão no head) e capa-mapa.
- **Fotos baixadas à toa (~1 MB):** as faixas de #materias-home que o rodízio manda para #rodizio-reserva (escondida) já tinham começado a baixar: capa-castelos cas-hero.webp **700 KB**, capa-auroras 77 KB, capa-reportagem-sorteada 90 KB, faixa-reportagens (C18) ~210 KB.
- A foto antiga da capa (capa-v12) ainda baixa até a troca no Designer (B20).

## Feito (espelho, ~10h15)
- capa-mapa **1.1.1** (`v1/home/capa-mapa-1.1.1.js`, registro wascapamapaw 1.1.1, head da home): fotos lazy das faixas só aparecem depois do rodízio (DOMContentLoaded + 80 ms; trava de 6 s). Conferido: cas-hero, inu-hero e ysr não baixam mais; faixas visíveis com foto ao rolar; claro e escuro.
- Desfazer: add_page_script wascapamapaw 1.1.0 na home.

## Próximos (dependem do Alberto)
- reCAPTCHA: desligar em Site settings → Forms (se nenhum formulário precisar) tira ~360 KB e um script bloqueante de todas as páginas.
- B20 (troca da capa no Designer) tira a foto antiga da capa.
- C18 (wasreportagenshome) tira ~210 KB e um script.
- Possível (Claude): juntar o CSS dos 5 scripts pequenos do head numa versão nova do tema e tirar os 5 registros (menos 5 pedidos bloqueantes na 1ª visita).
