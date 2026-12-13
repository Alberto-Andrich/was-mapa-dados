# Ajustes depois do tema 1.1.10 (13/12/2026, ~14h50-15h00)

1. **Tema 1.1.11**: na gaveta do Mapa da aventura, no tema claro, os simbolos brancos da legenda (Grandes cumes, Polos, mastro das bandeirinhas, borda do Mergulho, "Aa") ficavam apagados no fundo branco. Agora tem cor escura. O mapa e os marcadores nao mudam.
   - HEAD do site: so a linha do tema trocou (1.1.10 -> 1.1.11).
   - **Como desfazer:** recolocar no HEAD as 2 linhas de `backup-webflow/tema-claro-2026-12-13/site-head-antes-1.1.11.html` e publicar so o espelho.
2. **Formulario "Reporte um erro"** (/contato/reportar-erro, que aparece dentro da janela "Ajude a melhorar"): os placeholders de nome, e-mail e celular ficavam em portugues em EN/ES/FR.
   - Script registrado `wasreportarerroplaceholders` 1.0.0, aplicado so no rodape dessa pagina (id 6b10f6cfefc8083c5299018d). Copia em `v1/melhorar/reportar-erro-placeholders-1.0.0.js`.
   - O codigo livre do rodape da pagina (que ja traduzia o resto) nao foi mexido. Campos, nomes, data-name e reCAPTCHA iguais. Nenhum envio real.
   - **Como desfazer:** remover o script da pagina (remove_page_script wasreportarerroplaceholders) e publicar so o espelho.
3. **Daniel Boone**: `icone-do-cabecalho` estava vazio. Agora usa `perereca-travessia.svg` (fileId 6b0c6be4a39f7805db18bf67), da categoria Desertos e grandes travessias, nas 4 linguas.
   - Backup: `daniel-boone-antes.json` (o campo era null).
   - **Como desfazer:** voltar o campo para vazio nas 4 linguas e publicar so o espelho.
   - **Observacao:** nenhum dos 139 Grandes exploradores tem esse campo preenchido; o quadrado vermelho fica vazio em todos os perfis e nas paginas de categoria. Nao mexi nos outros.

Publicacao so no espelho: tarefa 8bb306bb (customDomains vazio).
