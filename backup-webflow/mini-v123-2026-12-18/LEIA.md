# Mini mapa v123 (18/12/2026, Brasília)

Item técnico do dossiê 2210: "Modo Plano: o círculo de destaque fica 5 s no meio do mapa".

- Causa: ao abrir, o radar (2 círculos pulsantes, 5,2 s) ia para o centro da vista local quando a config não tinha `globo` nem alvo nem `cfg.c`. Nos perfis (k='V') e nos mapas que abrem no Plano (`cfg.pl`), esse centro é o meio do retângulo da rota, não um lugar.
- Correção (`ferramentas/mini/gerar_v123.py`): sem alvo nem `cfg.c`, o radar só aparece se a config não for de perfil nem abrir no Plano. O radar dos botões e dos cliques continua igual.
- Rodapé do modelo de Grandes exploradores: `rodape-template-antes.html` (v122) e `rodape-template-depois.html` (v123), relido pela API e idêntico.
- **Desfazer:** gravar `rodape-template-antes.html` no rodapé do modelo (page_id 6b0837c0a87db1ef502abea0) e publicar o espelho.
- Gravado e publicado às 18/12 22h52; conferido às 18/12 22h53 em abel-tasman (abre no Plano): mini-mapa-v123 carregado, nenhum .wmm-alvo nos primeiros 8 s; temas escuro e claro escolhido.
