# Nathaniel Palmer (13/12/2026, 15h52–16h05)

- **Perfil criado nas 4 línguas:** item `6b1ee96e1f29302286e64dc6`, isDraft false.
  - Foto principal: fileId `6b1ee96e1f29302286e64daf`.
  - Ícone de polo: fileId `6b0c6be3a39f7805db18bf2a`.
- **Ligação com a Península Antártica:**
  - No Palmer, "lugares-por-onde-passou" aponta para a antarctic-peninsula (`6b09550ed6b092df4b98e011`).
  - Na península, Palmer foi acrescentado a "exploradores-que-passaram-por-aqui", nas 4 línguas. A lista anterior está em `peninsula-antes.json`.
- **Reportagem dos continentes:** o rodapé da página `6b1ec11f324727c95a950283` passou a carregar `links-exploradores-1.0.2.js`, com links para Dejnev, Bransfield, Palmer e Lazarev.
  - O rodapé anterior está em `continentes-footer-antes-1.0.2.html`.
  - Enquanto o Worker não servir a 1.0.2, os links não aparecem; a página continua funcionando.
- **Publicação:** só no espelho, tarefa d094a42d.

## Como desfazer
1. Marcar o item do Palmer como isDraft true nas 4 línguas.
2. Voltar a lista da península pelos dados de `peninsula-antes.json`.
3. Colar `continentes-footer-antes-1.0.2.html` no rodapé da reportagem.
4. Publicar só o espelho.
