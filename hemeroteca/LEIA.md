# Hemeroteca (Jornais e revistas) — pasta de trabalho

Esta pasta é só de pesquisa. Nada daqui vai para o site (o Worker só publica `v1/`).
Quem publica, até segunda ordem, é a outra conta.

## Nome no menu (decidido em 17/12/2026, 22:05)
- Menu Conteúdo > Acervo: **"Jornais e revistas"** (EN Newspapers and magazines, ES Periódicos y revistas, FR Journaux et magazines).
- Título da página: "Quando a aventura virou notícia". "Hemeroteca histórica" aparece só no texto de apresentação.

## Lote 01 (17/12/2026, 22:10)
- Arquivo: `inventario-lote-01.csv`, 28 candidatos (14 do Polo Sul, 14 da Endurance), todos da Gallica (BnF).
- Como foram achados: a API Issues da Gallica lista as edições do dia, e a API ContentSearch procura o termo ("Amundsen" ou "Shackleton") no OCR.
- Status: **candidatos**. O termo foi achado, mas a matéria ainda não foi lida nem conferida.
- Direitos (BnF): o reuso não comercial é livre com crédito "Source gallica.bnf.fr / BnF"; o uso comercial é pago (licença BnF). "preserve_allowed" ainda não foi confirmado.
- Library of Congress: a verificação da Cloudflare bloqueia o navegador automatizado. Fica para o fim, com as páginas abertas pelo Chrome do usuário.
- Decisão em 17/12/2026, 22:28: a BnF fica em espera, porque é burocrática. Hoje o site da WAS não tem anúncios nem vendas, mas pretende abrir vendas e provavelmente anúncios. Para a BnF, o uso comercial é pago; ser associação sem fins lucrativos não é critério automático. Se a Gallica for usada, será só com ficha própria e link, sem imagem, até a BnF autorizar por escrito (reproduction@bnf.fr). A prioridade passa a ser acervos dos EUA (LOC / Chronicling America).
- Para desfazer: apagar esta pasta. Nada no site depende dela.

## Lote 01, EUA (17/12/2026, 22:45)
- Arquivo: `inventario-lote-01-eua.csv`, 23 candidatos da Chronicling America (LOC).
- Como foram achados: a busca da loc.gov, aberta no Chrome do usuário depois que ele passou pela verificação da Cloudflare (o navegador do Claude é barrado). A API é lenta; uma busca por vez, filtrando por cidade (fa=location_city), funcionou.
- Direitos (página Rights and Access da LOC): a LOC considera os jornais de domínio público ou sem restrição conhecida de copyright; jornais dos EUA com mais de 95 anos estão integralmente em domínio público. Por isso todos os campos de permissão estão como "sim", inclusive o comercial.
- Do PDF do projeto: foram confirmados 7 dos 8 itens (coluna no_pdf_do_projeto). A Washington Times de 29/12/1913 não apareceu na busca por "shackleton"; no lugar dela entraram a Evening Star e a Washington Herald do mesmo dia.

## Página no site (17/12/2026, 23h20) — NÃO PUBLICADA
Pedido do Alberto às 23h05: "implementar essa página e conectar no menu Conteúdo, Jornais e Revistas. Não publique, quem publica é o outro perfil."
- Página Webflow 6b24966343e5a0682f03e1c2, slug /conteudo/jornais-e-revistas, criada duplicando Mapas (6b13879a104624a9d9a63e50). A página Mapas não foi alterada.
- Script registrado `wasacervojornais` 1.0.1 (v1/acervo/jornais-pagina-1.0.1.js), aplicado no rodapé só desta página. A 1.0.0 ficou registrada sem uso.
- Dados: v1/acervo/jornais.json, gerado por hemeroteca/gerar_jornais.py. São 29 páginas em 5 momentos: Polo Sul 1912, Scott 1913, anúncio do Endurance 1913, Shackleton vivo 1916, resgate 1916. Textos em PT/EN/ES/FR.
- Jornais dos EUA (LOC): link para a página. Jornais franceses (Gallica): só link, sem imagem (decisão sobre a BnF). As imagens dos EUA entram quando a LOC liberar (falta a verificação da Cloudflare no Chrome); no lugar delas aparece um "cabeçalho" desenhado com o nome do jornal.
- Cada cartão diz "Menciona Amundsen/Scott/Shackleton", porque a página foi achada pela busca no texto e a matéria ainda não foi lida.
- Classes `wnj-`: o passe automático do tema ignora classes que começam com "wn", então as cores dos dois temas estão no próprio script (padrão do tema: claro #f7f5f0/#fff/#1a1d21/#4a5361/#5f6873/#a3180f; escuro com links #ef5a48).
- Menu: v1/menu/menu-3.28.js = 3.27 + link de Jornais e revistas. O rodapé do site agora chama menu-3.28.js (antes 3.27). Cópias: backup-webflow/jornais-revistas-2026-12-17/.
- Conferido, sem publicar, injetando o script na página Mapas do espelho: 29 cartões; verificador de contraste 1.0.1 com 0 alertas no claro e no escuro; celular 390 px sem rolagem lateral; FR e EN com datas e links no idioma certo.
- Pendente: títulos e SEO da página em EN/ES/FR (a API recusou os IDs de idioma; o h1 já aparece traduzido pelo script); imagens da LOC; ler as matérias.
### Desfazer
- Página: pôr em rascunho (draft) ou apagar no Designer.
- Menu: voltar o rodapé do site (Custom code › Footer) para backup-webflow/jornais-revistas-2026-12-17/site-footer-antes-3.27.html.

## Publicação (18/12/2026, 06h24)
- A partir de 18/12 06h22, este chat publica (a outra conta parou; decisão do Alberto).
- Espelho publicado às 06h24 com o menu 3.28. Conferido às 06h25: Conteúdo › Acervo › Jornais e revistas com link; página em PT nos temas claro e escuro, cartões legíveis.

## Imagens das páginas dos EUA (18/12/2026, 08h25)
- 13 das 17 páginas da LOC ganharam imagem (IIIF de tile.loc.gov, pct:12.5), lidas uma a uma no JSON de cada página da loc.gov (?fo=json). Lista em `imagens-loc-partes.txt`; o gerador lê `imagens-loc.json`.
- Ficaram sem imagem (a leitura falhou por limite de acesso): The Sun 09/03/1912 (sn83030272), The Sun 01/06/1916 (sn83030272), The Sun 04/09/1916 (sn83030431) e L’Italia 08/03/1912 (sn85066408). Seguem com o cabeçalho desenhado; tentar de novo depois.
- Direitos: Chronicling America, domínio público ou sem restrição conhecida; crédito "Library of Congress, Chronicling America" já está na página.
- Desfazer: apagar `imagens-loc.json` e rodar `python3 hemeroteca/gerar_jornais.py` (ou voltar `v1/acervo/jornais.json` para `backup-webflow/jornais-seo-2026-12-18/jornais-antes-imagens.json`).

## 1.1.0: resumos, modos e busca (18/12/2026, 16h30, Brasília)
Pedidos do Alberto às 15h16 e 15h18: cada cartão conta o que a notícia diz; organizar por tema e por data, com seletor; campo de busca; e (15h40) buscar jornais do mundo todo.
- **OCR**: workflow `.github/workflows/hemeroteca-ocr.yml` baixa o texto (ALTO) das páginas da LOC listadas em `ocr-pedidos.json` para `ocr/`. A Gallica recusa o GitHub Actions (403) e o acesso automático pelo navegador foi barrado: os 12 cartões franceses seguem com a nota "A WAS ainda não leu esta matéria" (pergunta no fim da fila).
- **Resumos**: `resumos.py`, 16 páginas da LOC, nas 4 línguas, escritos a partir do OCR, com a manchete impressa (`h`) quando legível. Onde o jornal erra (Herald 1912: "Scott também está lá"; "terceira tentativa" do Yelcho, que foi a quarta), o resumo diz.
- **Correções achadas no OCR**: a Evening Star 29/12/1913 p. 2 e o Golden Valley Chronicle 08/09/1916 p. 3 mostravam a imagem da capa (arquivo errado no `imagens-loc.json`: 0595→0596 e 1160→1162; imagens refeitas pelo workflow). A Washington Herald 29/12/1913 p. 8 saiu da coleção: o "Shackleton" da página é um cavalo de corrida. Agora são 28 páginas.
- **Página**: `v1/acervo/jornais-pagina-1.1.0.js` (script registrado `wasacervojornais` 1.1.0, aplicado no rodapé da página 6b24966343e5a0682f03e1c2 no lugar da 1.0.2): seletor Por tema (temas "A corrida ao Polo Sul" e "Shackleton e o Endurance", com os momentos dentro) / Por data (linha do tempo por mês, com o momento em cada cartão; `?modo=data`); busca sem acento por jornal, cidade, país, língua, data, ano, pessoa e texto do resumo (`?q=`). Testada no Chrome local (claro, escuro, EN, FR, 390 px) e no espelho publicado às 16h30 (escuro e claro escolhido).
- `jornais.json` v1.1.0: campos novos `temas`, `tm` (tema do momento), `r` (resumo), `h` (manchete).
### Desfazer
Voltar a página para o script `wasacervojornais` 1.0.2 (add_page_script) e publicar; os dados novos são compatíveis com a 1.0.2.

## 1.2.0 (dados): jornais do mundo, lote 02 (18/12/2026, 18h12, Brasília)
Pedido do Alberto às 15h40: jornais do mundo todo, com resumo nas 4 línguas e direitos conferidos. A página continua no script `wasacervojornais` 1.1.0 (os dados novos são compatíveis; só o `jornais.json` mudou, v1.2.0, com `hl` próprio).
- **Acervos testados** (workflow `.github/workflows/hemeroteca-busca.yml`, que grava as respostas em `busca/`; lista em `busca-pedidos.json`):
  - funcionam: Delpher/KB (Holanda, API SRU), Deutsches Zeitungsportal/DDB (Alemanha, índice Solr + ficha por edição), Nasjonalbiblioteket (Noruega, API + ALTO), LOC (EUA);
  - não funcionam pelo GitHub Actions: ANNO (Áustria, página de verificação), BNE (Espanha, 403), Welsh Newspapers (Reino Unido, Cloudflare), Papers Past (Nova Zelândia, Incapsula), Finlândia (500), Mediestream/Dinamarca (API responde vazio), Europeana com a chave `api2demo` (quase nada). Trove precisa de chave. Gallica segue em espera (decisão de 17/12).
- **Direitos** (imagem só quando o reuso, inclusive comercial, é livre):
  - Delpher/KB: a KB declara livres de direitos as publicações com mais de 70 anos; imagem sim, crédito "Delpher (KB)".
  - DDB: licença lida edição por edição (`busca/lic-de-*`). Imagem só com Public Domain Mark, CC0 ou CC BY-SA (com crédito e licença no `fn`). In Copyright, CNE, "unbekannt" e BY-NC-SA: só ficha, resumo e link.
  - Nasjonalbiblioteket: as edições vêm marcadas CC BY-NC-ND (`contentClasses`): só ficha, resumo e link, sem imagem.
  - LOC: domínio público / sem restrição conhecida (EUA, publicados até 1928).
- **Seleção**: `selecionar_lote02.py` → `selecao-lote-02.json` (até 3 jornais distintos por acervo e momento). **Leitura**: textos em `busca/tx-nl-*`, `busca/alto-no-*`, `busca/ddb-*` e `ocr/` (LOC), lidos só em trechos em volta da palavra-chave. **Resumos**: `resumos_mundo.py` (R2, 74 itens), com os erros dos jornais apontados; 8 descartes com motivo em `DESCARTE` (datas erradas na busca, palavra ausente, OCR misturado).
- **Momentos novos**: Dois homens no Polo Norte? (Cook e Peary, 1909), O Italia no gelo e o sumiço de Amundsen (1928), Santos-Dumont voa em Paris (1906), Blériot atravessa a Mancha (1909), Lindbergh chega a Paris (1927); temas novos "O Ártico" e "Os pioneiros da aviação". Os momentos antigos ganharam jornais da Holanda, Alemanha e Noruega.
- **Total**: 102 páginas (EUA 34, Holanda 20, Alemanha 19, Noruega 17, França 12), 75 jornais, 10 momentos, 5 países.
- **Imagens**: `imagens-loc.json` agora também tem chaves `nl/…` (KB) e `de/…` (DDB IIIF); o workflow `jornais-img.yml` instala Pillow e reduz a 700 px as páginas largas.
- Testado no Chrome local com a 1.1.0 (PT claro, FR escuro 390 px): sem erros, cartões novos com cidade, língua, manchete, resumo e "Ver a página em {acervo}".
### Desfazer
Voltar `v1/acervo/jornais.json` para a versão do commit anterior (1.1.0) com `git checkout <commit> -- v1/acervo/jornais.json` e push; ou restaurar `hemeroteca/gerar_jornais.py` (cópia em `backup-webflow/jornais-1.2.0-2026-12-18/gerar_jornais-antes.py`) e rodar.

## 1.3.0 (dados): lote 03 (19/12/2026, 08h55, Brasília)
Fila do dossiê, item 6 (Hemeroteca, próximos lotes). A página continua no script `wasacervojornais` 1.1.0 (dados compatíveis; só o `jornais.json` mudou, v1.3.0).
- **Blériot** agora liga ao perfil novo /explorers/louis-bleriot (o momento não tinha link).
- **4 imagens da LOC que faltavam** (The Sun 09/03/1912 e 01/06/1916, The Sun 04/09/1916, L’Italia 08/03/1912): segmentos lidos pelo JSON da página na loc.gov (`busca/locpg-*`), postos no `imagens-loc.json`.
- **Momentos novos**: Piccard sobe à estratosfera (1931, tema Aviação), Amelia Earhart desaparece no Pacífico (1937, Aviação) e Hillary e Tenzing no topo do Everest (1953, tema novo "As grandes montanhas"), com links aos perfis. Seleção `selecionar_lote03.py` → `selecao-lote-03.json`; resumos nas 4 línguas em `resumos_lote03.py` (R3), com os erros dos jornais apontados (altitude de Piccard, hora do pouso, "Putman", Noonan "piloto", data de início da volta ao mundo, idade de Hillary, bandeiras no topo, distâncias diferentes de Nauru).
- **Direitos**: Delpher com imagem em 1931 e 1937 (mais de 70 anos); **Everest 1953 sem nenhuma imagem** (fotos de agência); LOC de 1937 sem imagem (depois de 1928); NB sem imagem (como antes; os 2 jornais noruegueses de 1953 deram 401 no texto e saíram, ver `DESCARTE3`); DDB só ficha (CNE/InC), e a Badische Presse (CC BY-SA 4.0) também ficou sem imagem porque a miniatura da DDB é a capa da edição, com propaganda do regime, e não a p. 7 da matéria. Jornais com "NSDAP"/"Gauorgan" no título foram evitados na seleção.
- **Total**: 127 páginas (eram 102), 67 com imagem, 13 momentos, 5 temas.
- Testado no Chrome local (PT escuro 1200 px, FR claro 390 px): sem erros, títulos e links novos certos.
### Desfazer
Voltar `v1/acervo/jornais.json` para `backup-webflow/jornais-lote03-2026-12-19/jornais-antes.json` e push (ou restaurar `gerar_jornais-antes.py` da mesma pasta e rodar).
