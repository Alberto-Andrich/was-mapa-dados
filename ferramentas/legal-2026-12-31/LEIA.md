# Páginas legais e rodapé (31/12/2026). APLICADO
Ordem do Alberto (16h32): publicar hoje, com a análise da Conta 1; o diretor jurídico lê em 4/1/2027.
- Páginas (Webflow): /about/privacy 6b36ae19f9450f662838f9ce; /about/terms 6b36ae19f9450f662838fa01; /about/removal-request 6b36ae1a31c17b44120052eb; /about/children-and-families 6b36ae1a31c17b441200534d. Texto em `v1/legal/` (Worker no oficial, `worker/corpos.js`; script no espelho). Mudar: textos-fonte (particulares) + `gera.py` com versão NOVA.
- Rodapé (componente 8beea769): linha FOOTER-Links, 5 ligações; copyright 2016–2027.
- `worker/porteiro.js`: `SEM_FORM = true` desliga Contato, Newsletter e Reportar um erro (mostra contact@). Religar: `false`, só com as caixas de aceite.
- Cookies: `medicao-1.0.2.js` (Estados Unidos, link da Política, chave was_ck2).
**Desfazer:** `git apply -R ferramentas/legal-2026-12-31/worker.patch`; pôr as 4 páginas em rascunho e apagar a linha dbd84c3e-b8e5-1231-f215-0614f9182f2a do rodapé; publicar.
