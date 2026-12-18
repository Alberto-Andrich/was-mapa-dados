# Dossiê de saída — 18/12/2026, 06h10 (Brasília)

Conta que entrega: a sessão que fez a Hemeroteca / Jornais e revistas. Agent_id no Webflow: `opus-5.5|claude-chat|gt7k2`.
Cobre tudo o que foi feito, corrigido, combinado e anotado desde o **DOSSIE-SAIDA-2026-12-16.md** (16/12, 14h30) até agora.
Complementa o **DOSSIE-RETORNO-2026-12-18.md**, da outra conta. Lá, a seção 2.9 ("Feito por OUTRA sessão em paralelo") é exatamente o trabalho descrito aqui.

---

## 0. Regras combinadas neste período (valem junto com as do dossiê de 16/12)

1. **Quem publica, até segunda ordem, é a outra conta** (Alberto, 17/12 22h00). Esta conta não publicou nada, nem no espelho: preparou e testou tudo em rascunho e avisou o Alberto.
2. Continua valendo: o site oficial só no dia do lançamento e por ordem do Alberto. No espelho, publicar só com `publish_site`, `customDomains:[]` e `publishToWebflowSubdomain:true`.
3. **Nome no menu:** Conteúdo › Acervo › **"Jornais e revistas"**, decidido pelo Alberto às 22h05 de 17/12. Traduções: EN *Newspapers and magazines*; ES *Periódicos y revistas*; FR *Journaux et magazines*. Observação: o menu já tinha "Diarios y revistas" e "Journaux et revues" no dicionário DT. A página usa os novos nomes; o rótulo do menu ainda usa os antigos. Uniformizar se o Alberto quiser.
   - Título editorial da página: "Quando a aventura virou notícia".
   - "Hemeroteca histórica" aparece só no texto de abertura.
4. **Direitos das imagens da Hemeroteca:**
   - **BnF / Gallica em espera** (Alberto, 22h28: "achando bem complicado"). Para a BnF, o uso comercial é pago, e ser associação sem fins lucrativos não é critério automático. Hoje o site não tem anúncios nem vendas, mas vai abrir vendas e provavelmente anúncios. Por isso, jornais da Gallica entram **só com ficha própria e link, sem imagem**, até haver autorização escrita da BnF (reproduction@bnf.fr). O e-mail à BnF foi oferecido e ainda não pedido.
   - **Prioridade: acervos dos EUA.** Na página Rights and Access, a Library of Congress (Chronicling America) diz que os jornais estão em domínio público ou sem restrição conhecida; jornais dos EUA com mais de 95 anos estão em domínio público. Pode usar imagem, miniatura e download, inclusive com vendas e anúncios. Crédito: "Library of Congress, Chronicling America".
5. **Regras do projeto Hemeroteca** (PDF `WAS_2027_Hemeroteca_Projeto_e_Mandato.pdf`, recebido em 17/12 21h55):
   - não alterar o padrão do portal;
   - nada é publicado sem aprovação do Presidente;
   - imagem só com prova de direitos;
   - "external-first": priorizar link para a fonte original;
   - campos de permissão por ação: `link_allowed`, `embed_allowed`, `thumbnail_allowed`, `download_allowed`, `preserve_allowed`, `translate_allowed`, `commercial_allowed`;
   - meta dos 100 primeiros registros: 20 polares, 15 montanhismo, 15 Brasil, 15 arqueologia, 10 oceanos, 10 aviação, 10 espaço, 5 ciência.
6. **Acesso à loc.gov:**
   - O navegador do Claude (built-in) é barrado pela Cloudflare em loop. Não adianta o Alberto clicar ali.
   - No **Chrome do Alberto** (Claude in Chrome), funciona: ele clica uma vez em "Verify you are human". O Alberto autorizou abrir abas no Chrome dele (17/12 22h30).
   - Cada grupo de abas novo pede o clique de novo.
   - A API da LOC é lenta; consultas em paralelo estouram o tempo. Funciona fazer **uma busca por vez, filtrando por cidade**: `/collections/chronicling-america/?q=TERMO&dates=AAAA-MM-DD/AAAA-MM-DD&fa=location_city:CIDADE&fo=json&c=30&at=results`, via `fetch` dentro da aba da loc.gov, com limite de 40 s.
   - A ferramenta do Chrome bloqueia a saída de texto que pareça URL com `?sp=`. Imprima só lccn, edição e página.
7. **Gallica:** a API funciona no navegador do Claude.
   - `/services/Issues?ark=ark:/12148/<ark-do-título>/date&date=AAAA` lista as edições do ano (filtre pela data em texto, por exemplo "08 mars").
   - `/services/ContentSearch?ark=<ark-da-edição>&query=TERMO` diz em quais páginas o termo aparece.
   - O robots.txt pede intervalo de 5 s entre acessos; usar com moderação.
   - Arks dos títulos: Le Petit Parisien `cb34419111x`, Le Matin `cb328123058`, Le Petit Journal `cb32895690j`, Le Figaro `cb34355551z`, Excelsior `cb32771891w`.
8. **Tema claro/escuro em páginas novas:** classes que começam com `wn` são ignoradas pelo passe automático do tema (seletor `EXC` em `tema-1.1.29.js`: `[class^="wn"]`). A página Jornais usa o prefixo `wnj-` e define as cores dos dois temas no próprio script.
   - Padrão do claro: fundo #f7f5f0, cartão #fff, linhas #d9d4ca, texto #1a1d21, secundário #4a5361, discreto #5f6873, vermelho e links #a3180f.
   - Escuro: links #ef5a48, porque #b90000 em texto pequeno não passa AA.
9. **Teste sem publicar:** dá para conferir uma página nova antes da publicação.
   - Abrir uma página publicada parecida no espelho (aqui, `/conteudo/mapas`), limpar o conteúdo de `#inicio .dw-wrap` e injetar o script do Worker com `<script src>` dentro de `page.evaluate`.
   - Depois, rodar `wasVerificarTemas()` do `v1/verificador/verificar-contraste-1.0.1.js` passando a raiz do conteúdo novo.
10. **Webflow, páginas:** `create_page` com `duplicateOf` funciona. Em página recém-criada, `add_page_script` dá 404; use `set_page_scripts`.
    - Os IDs de idioma que temos (en `6b084c53…66dc` etc.) são do CMS e **não servem** para `bulk_update_pages`, que pede "secondary locale". O locale primário das páginas é `6b084c5316d65d07bf2c66d2`. Ainda falta descobrir os IDs dos idiomas secundários das páginas, com `data_sites_tool` ou `data_localization_tool`.

---

## 1. Linha do tempo (Brasília)

**16/12**
- 14h30: o Alberto mandou parar tudo e fazer o dossiê de saída.
- 20h20 a 20h29: o dossiê foi ampliado três vezes, a pedido dele, para cobrir desde sexta, 11/12, com varredura da conversa e dos LEIA. Arquivo: `DOSSIE-SAIDA-2026-12-16.md`.

**17/12, certificados**
- 18h57: **certificado nº 028, Alvanir Silveira de Oliveira**.
- 20h31: **certificado nº 029, Danilo Alves España**. Detalhes na seção 2.

**17/12, Hemeroteca**
- 21h55: o Alberto enviou o PDF da Hemeroteca e perguntou se dava para desenvolver sem atrapalhar a outra conta. Resposta: sim, com cuidados.
  - Sem risco: pesquisa, inventário, documentação e protótipo numa pasta própria.
  - Riscos: o publish do Webflow vale para o site inteiro; coleções novas no CMS contam no limite do plano; não mexer em arquivos do site todo sem coordenar; integrações por último; repositório compartilhado (`pull --rebase`, ENTRADAS só acrescentando).
- 21h59: o Alberto mandou começar a pesquisa do primeiro lote (Polo Sul e Endurance).
- 22h00: regra nova, "quem publica é a outra conta".
- 22h02 a 22h05: nome do menu decidido, "Jornais e revistas".
- 22h07: a LOC estava bloqueada, e o Alberto escolheu começar pela Gallica (opção 2).
- 22h10: lote 01 da Gallica, com 28 candidatos.
- 22h23 a 22h28: discussão dos direitos da BnF; o Alberto decidiu priorizar os EUA.
- 22h30 a 22h45: LOC pelo Chrome do Alberto; lote 01 EUA, com 23 candidatos.
- 23h05: pedido do Alberto: "implementar essa página e conectar no menu Conteúdo, Jornais e Revistas. Não publique."
- 23h10 a 23h16: página criada e testada, menu 3.28 preparado e LEIA e ENTRADAS escritos.

**18/12**
- 06h02: o Alberto pediu este dossiê.
- 06h05: conferência.
  - A página `/conteudo/jornais-e-revistas` **já está publicada no espelho** (HTTP 200, com o script 1.0.1); a outra conta publicou.
  - O **espelho ainda carrega `menu-3.27.js`**, enquanto o rodapé em rascunho no Webflow já chama `menu-3.28.js`. Provavelmente o publish aconteceu antes da troca do rodapé. **Falta publicar de novo** para o link do menu aparecer.

---

## 2. Certificados (Conselho Editorial)

| Nº | Nome (como o Alberto escreveu) | Arquivo |
|---|---|---|
| 028 | Alvanir Silveira de Oliveira | `WAS-ED-2027-028_Alvanir_Silveira_de_Oliveira_Editorial_Council.pdf` |
| 029 | Danilo Alves España | `WAS-ED-2027-029_Danilo_Alves_Espana_Editorial_Council.pdf` |

- Modelo v3: `gerar_certificado_ed_v3.py "Nome" NNN saida.pdf "December 17, 2026"`. Rodado no container, porque o Mac não tem Playwright.
- Pasta: `/Volumes/SSD-01/_WAS/_SITE/_BACKUPS CLAUDE AI/Certificados`. Registro: `registro_certificados.csv`, com `.bak` "antes-028" e "antes-029".
- Sobre o nº 029: o site usa "Danilo Espanha". Ofereci refazer com essa grafia; **o Alberto não respondeu**.
- A "planilha do registro" citada em `APROVACAO_MODELO_v3.md` não foi encontrada. **Pendente** desde os nºs 026 e 027.
- Lembrete: nenhum certificado usa o número 13.

---

## 3. Hemeroteca / Jornais e revistas: o que existe agora

### 3.1 Pasta `hemeroteca/` (repo; fora de `v1/`, não vai para o site)
- `LEIA.md`: histórico completo, decisões, como desfazer.
- `inventario-lote-01.csv`: **28 candidatos da Gallica**, de 1912 a 1916, nos jornais Le Petit Parisien, Le Matin, Le Petit Journal, Le Figaro e Excelsior. Permissões: comercial "não"; preserve "a confirmar".
- `inventario-lote-01-eua.csv`: **23 candidatos da Chronicling America**, com todas as permissões "sim". A coluna `no_pdf_do_projeto` mostra que 7 dos 8 itens do PDF foram confirmados. O que faltou foi a Washington Times de 29/12/1913, que não aparece na busca por "shackleton".
- Status de todos: "candidato". O termo foi achado no OCR, mas a matéria ainda não foi lida.
- `gerar_jornais.py`: gera `v1/acervo/jornais.json` a partir de uma seleção curada.
  - Lê `hemeroteca/imagens-loc.json`, se existir, com chaves `lccn/data/página` e URL da imagem como valor, para preencher as capas.
  - Rodar com `python3 hemeroteca/gerar_jornais.py`.

### 3.2 Página no site
- **Página Webflow `6b24966343e5a0682f03e1c2`**, `/conteudo/jornais-e-revistas`, pasta Conteúdo (`64deae254b5dc28b318041ef`). Foi duplicada da página Mapas (`6b13879a104624a9d9a63e50`), que não foi alterada.
- SEO em PT definido. **Faltam** os títulos e o SEO em EN/ES/FR (ver regra 10). O h1 já sai traduzido pelo script.
- Script registrado **`wasacervojornais` 1.0.1**, aplicado no rodapé só desta página: `v1/acervo/jornais-pagina-1.0.1.js`, SRI `sha384-dunYfNxeT71tpI/6+0I4BusnHRUPLDgDQuxj/dEYtDBR/+cEyIhaSgtPKjeKYxIr`.
  - A 1.0.0 ficou registrada e sem uso.
  - Mudanças da 1.0.1: o selo "Capa" foi para baixo e os links no escuro passaram a #ef5a48.
- Dados: `v1/acervo/jornais.json`. Dados podem ser atualizados sem versão nova; o `.js` não se edita.
- Conteúdo: **29 páginas de 15 jornais (EUA e França), em 5 momentos**:
  - 1912, o Polo Sul é conquistado;
  - 1913, a tragédia de Scott;
  - 1913, Shackleton anuncia a expedição;
  - 1916, Shackleton está vivo;
  - 1916, todos salvos.
  - Cada momento tem texto de contexto em 4 línguas e links para páginas do site: `/historic-expeditions/amundsen-south-pole`, `/explorers/roald-amundsen`, `/historic-expeditions/terra-nova-expedition`, `/explorers/robert-falcon-scott`, `/historic-expeditions/endurance` e `/explorers/ernest-shackleton`.
- Cartões: jornal, cidade e país, idioma, data, página, selo "Capa" quando é a página 1, "Menciona Amundsen/Scott/Shackleton" e link "Ver a página na Library of Congress ↗" ou "na Gallica (BnF) ↗".
  - **Ainda não há imagens.** No lugar delas aparece um cabeçalho desenhado com o nome do jornal.
- Nota de direitos no fim da página, nas 4 línguas.
- Conferido antes da publicação:
  - 29 cartões;
  - contraste com **0 alertas** no claro e no escuro;
  - celular de 390 px sem rolagem lateral;
  - datas e links certos em FR e EN.
  - Depois que a outra conta publicou, ainda não foi conferido no espelho. Fazer por amostragem: 1 idioma, 2 temas.

### 3.3 Menu
- `v1/menu/menu-3.28.js` = 3.27 + `['Jornais e revistas','/conteudo/jornais-e-revistas']`. Antes, o link era vazio e o menu mostrava "em breve".
- O rodapé do site (Custom code › Footer) foi trocado de `menu-3.27.js` para **`menu-3.28.js`**. O conteúdo relido pela API bate com o arquivo.
- Cópias: `backup-webflow/jornais-revistas-2026-12-17/site-footer-antes-3.27.html` e `site-footer-depois-3.28.html`.
- **No espelho publicado ainda está a 3.27** (conferido em 18/12, 06h05). Precisa de um publish da outra conta.
- Quem fizer o próximo menu deve partir da **3.28** e criar a 3.29.

### 3.4 Registros
- `ENTRADAS-NO-SITE.md`: linha "17/12 23h20 · Página de conteúdo · Jornais e revistas…", no fim do arquivo.
- `hemeroteca/LEIA.md`: seções "Lote 01", "Lote 01, EUA" e "Página no site".

---

## 4. Pendências e perguntas abertas

1. **Publicar o espelho de novo** (outra conta), para o menu 3.28 aparecer. Depois, conferir por amostragem: `/conteudo/jornais-e-revistas` em PT, no claro e no escuro, e o link no menu.
2. **Imagens das capas dos EUA:**
   - Abrir no Chrome do Alberto `https://www.loc.gov/resource/<lccn>/<data>/ed-1/?sp=<pág>&fo=json`. Ele clica na verificação.
   - Pegar a URL da imagem (IIIF em `tile.loc.gov`) de cada página e salvar em `hemeroteca/imagens-loc.json`.
   - Rodar `gerar_jornais.py`, fazer push e conferir.
   - Deixei uma aba "Just a moment..." aberta no grupo Claude do Chrome dele, esperando o clique.
3. **Ler as matérias** de cada candidato e trocar "Menciona…" por uma descrição verdadeira da notícia, nas 4 línguas.
4. **Títulos e SEO da página em EN/ES/FR:** achar os IDs de idioma das páginas.
5. **Uniformizar o rótulo do menu** em ES e FR ("Diarios y revistas" e "Journaux et revues" no menu; "Periódicos y revistas" e "Journaux et magazines" na página). Perguntar ao Alberto qual ele prefere.
6. **E-mail à BnF** pedindo autorização de uso no site (oferecido, não pedido). Até lá, a Gallica fica só como link.
7. **Próximos lotes da Hemeroteca:** seguir a meta dos 100 registros (seção 0, item 5), priorizando acervos de uso livre: LOC, BNDigital, Trove e Delpher, cada um com as regras de direitos conferidas.
8. **Integrações por último e coordenadas:** Linha do tempo, Neste dia (8/3, 10/2, 1/6 e 4/9) e perfis de Amundsen, Scott e Shackleton.
9. **Certificados:** grafia do nº 029 ("España" ou "Espanha"); onde está a "planilha do registro".
10. Tudo o que estava parado desde 16/12 continua parado e documentado no `DOSSIE-SAIDA-2026-12-16.md`: fila de perfis a partir de Doba, pendências dos mapas, duplicata de Curaçao etc. Não retomar sem o Alberto pedir. Ver também o dossiê de retorno da outra conta, que pode ter avançado nesses itens.

---

## 5. Avisos técnicos

- **Conflito com o Doba (17/12 22h12):**
  - Ao fazer `git pull`, os JSON do Aleksander Doba em `backup-webflow/exploradores-2026-12-13/` (pt, en, es, fr e foto) tinham sido atualizados pela outra conta.
  - **Ficou a versão da outra conta.** As versões locais desta sessão foram guardadas fora do repo, em `/home/claude/bak-local/`, no container desta sessão, que não passa para o novo chat.
  - Restaram 2 entradas em `git stash` neste container. Nada disso afeta o repositório remoto.
- Os `__pycache__` e os `e0X_*.json` soltos dos geradores do Caribe estão fora do git, como manda a regra. Nunca usar `git add -A`.
- Abas: fechei as minhas no navegador do Claude. No Chrome do Alberto ficou 1 aba da loc.gov (grupo Claude) para o clique de verificação; pode ser fechada.

---

## 6. Como desfazer o que esta sessão fez
- **Página Jornais e revistas:** pôr em rascunho (draft) via API, ou apagá-la no Designer.
- **Menu:** voltar o rodapé do site para `backup-webflow/jornais-revistas-2026-12-17/site-footer-antes-3.27.html` e publicar só o espelho.
- **Dados e scripts:** os arquivos `v1/acervo/jornais*` e `v1/menu/menu-3.28.js` podem ficar no repo; sem a página e o rodapé, não aparecem.
- **Certificados 028 e 029:** voltar `registro_certificados.csv` pelo `.bak` correspondente. Os PDFs ficam na pasta.
