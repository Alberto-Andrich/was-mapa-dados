# Heróis Invisíveis (13/12/2026)

Pedido do Alberto (14h28): nova seção "Heróis Invisíveis" para não exploradores que tornaram as explorações possíveis.
Regra: cada perfil separa o que é fato confirmado, o que não é confirmado e o que é especulação.

## Estrutura escolhida (sem precisar do Designer)
- Os perfis ficam na coleção **Grandes exploradores** (6b0837c0a87db1ef502abe95), no mesmo template
  (/explorers/<slug>). Assim têm a mesma cara dos perfis de exploradores, nas 4 línguas.
- Marcação: `categorias` = "Heróis Invisíveis" (traduzido por língua); `categoria-principal` vazio
  (não entram nas páginas de categoria); `paises` vazio (não entram em "Explore por país");
  `publicado-em` = data real (a assinatura do Conselho mostra essa data; 1900 aparecia como "Publicado em 1 jan. 1900", corrigido); por isso o perfil pode aparecer em "Últimos publicados" do índice de exploradores; kicker "Heróis Invisíveis · …".
- Página da seção: /mundo-was/herois-invisiveis (id 6b1ed8bdc9fcd0593566d25b), cópia da página
  "continentes" com as seções da reportagem retiradas; a lista vem de v1/herois/herois-1.0.0.js
  + v1/herois/herois.json (Worker). Contagens calculadas dos dados.
- Gerador dos perfis: ferramentas/herois/render.py + h_<nome>.py (texto nas 4 línguas).

## Menu (pendente)
- O menu fica no footer do site (48 KB) e o bloco de links extras no head (20 KB); mexer exige
  regravar o bloco inteiro, e o head está sendo alterado pelo tema claro. O link pronto está em
  menu-snippet.html: colar no head do site logo depois de "fim menu territorios" e publicar o espelho.

## Como desfazer
- Perfis: marcar os itens como rascunho (isDraft true) e publicar o espelho. Nada apagado.
- Página: marcar 6b1ed8bdc9fcd0593566d25b como draft e publicar o espelho.

## Estado em 13/12 ~15h15
- Perfil publicado (4 línguas): Eratóstenes, item 6b1edb2532f8e0f592386528, /explorers/eratosthenes. Ícone do cabeçalho: bússola (mesmo da página da seção).
- Prontos no gerador, ainda NÃO no CMS: Ptolomeu (h_ptolomeu.py) e Pei Xiu (h_peixiu.py). Para criar: python3 render.py h_ptolomeu h_peixiu e gravar saida/<slug>-<lang>.json no CMS (PT primeiro, depois EN/ES/FR com o mesmo id), depois marcar "pub": true em v1/herois/herois.json.
- Fotos: as capas (v1/leves-h) ainda não foram geradas — o workflow "Fotos capas" estourou o tempo (20 min) com a lista longa de hoje; disparei de novo. Quando a foto existir no Worker, preencher foto-principal (URL do Worker) do Eratóstenes nas 4 línguas.

## Estado em 13/12 ~15h35 (fork de continuação)
- Menu: bloco "13/12 WAS menu: Heróis Invisíveis" inserido no HEAD do site logo depois de "fim menu territorios". Desfazer: apagar do comentário até "fim menu herois" (ou colar site-head-antes-menu-herois.html) e publicar só o espelho.
- "Últimos publicados" (página Grandes exploradores 6b06eba4a94eb08bc36d10e3): trocado o script registrado wasultimospublicados 1.1.0 por wasultimospublicadossemherois 1.1.1 (hospedado no Worker: v1/exploradores/wasultimospublicados-1.1.1.js, SRI sha384). Tira da lista os itens com kicker contendo "invisív"/"invisib". Desfazer: set_page_scripts com wasultimospublicados 1.1.0 (footer) e publicar o espelho.
- Totais de Grandes exploradores: os heróis têm categoria-principal e países vazios, então não entram nas páginas de categoria nem em "Explore por país".
- Ptolomeu publicado nas 4 línguas: item 6b1ee3cec854890e51b7c16f, /explorers/ptolemy; herois.json com "pub": true.
- Pei Xiu: payloads prontos em ferramentas/herois/saida/pei-xiu-*.final.json (com o ícone da bússola: fileId 6b1edd84ccd7eaaea886b7c2), ainda NÃO no CMS.
- Fotos: as capas de Eratóstenes, Ptolomeu e Pei Xiu ainda não existem no Worker (pipeline de capas em conserto). Quando existirem, preencher foto-principal nas 4 línguas.

## 13/12, 15h45: fotos principais de Eratóstenes e Ptolomeu
- **Eratóstenes** (`6b1edb2532f8e0f592386528`): fileId `6b1ee5dd6653390a4317638d`, a pintura de Strozzi, nas 4 línguas.
- **Ptolomeu** (`6b1ee3cec854890e51b7c16f`): fileId `6b1ee7d1324727c95a9b7cb0`, a gravura do século XVI, nas 4 línguas.
- **Conferido no espelho:** Eratóstenes em EN e Ptolomeu em FR.
- **Como desfazer:** deixar o campo `foto-principal` vazio nas 4 línguas e publicar só o espelho.

## Piri Reis (13/12/2026, ~15h52)
- Item `6b1ee8c03abe361cc1c8bea4`, slug `piri-reis`, nas 4 línguas, com isDraft false.
- Foto principal: fileId `6b1ee8bf3abe361cc1c8be9f`, do mapa de 1513, domínio público.
- Ícone: bússola, nas 4 línguas.
- Texto: `ferramentas/herois/h_pirireis.py`; payloads em `ferramentas/herois/saida/piri-reis-*.final.json`.
- `v1/herois/herois.json`: piri-reis com `"pub": true`.
- Pendência: no corpo FR do CMS há um erro de digitação, "inféchie" (o certo é "infléchie"). O arquivo do repositório está correto.
- Como desfazer: marcar o item como rascunho (isDraft true) nas 4 línguas, voltar `"pub": false` no herois.json e publicar só o espelho.

## Al-Idrisi (13/12)
- Item 6b1ee8d377f1448270af7672, publicado nas 4 línguas, em /explorers/al-idrisi. Foto: Tabula Rogeriana (fileId 6b1ee8d377f1448270af7662). Ícone: bússola. Texto em ferramentas/herois/h_alidrisi.py; payloads em saida/al-idrisi-*.final.json. herois.json com "pub": true.
- Como desfazer: marcar o item como rascunho nas 4 línguas, voltar "pub" para false em v1/herois/herois.json e publicar só o espelho.

## Martin Waldseemüller (13/12)
- Item 6b1ee8fcdcd4bf0df8cbebf2, slug martin-waldseemuller, criado nas 4 línguas (isDraft false), com o ícone de bússola e a foto-principal (o mapa de 1507, fileId 6b1ee8fbdcd4bf0df8cbebed).
- Texto: ferramentas/herois/h_waldseemuller.py; saída em ferramentas/herois/saida/martin-waldseemuller-*.json.
- herois.json: "pub": true.
- Como desfazer: marcar o item como rascunho nas 4 línguas, voltar "pub": false no herois.json e publicar só o espelho. Nada foi apagado.

## Gerardus Mercator (13/12/2026)
- Item: 6b1ee9da515f1539ce875fc0, slug gerardus-mercator, criado nas 4 línguas com isDraft false.
- Gerador: ferramentas/herois/h_mercator.py. Payloads em ferramentas/herois/saida/gerardus-mercator-*.final.json.
- Fotos (commons-capas.txt): Gerardus Mercator2.jpg, retrato de Hogenberg de 1574; Mercator 1569 world map composite.jpg, foto de Krücken. Ambas em domínio público.
- Como desfazer: marcar o item como rascunho (isDraft true) nas 4 línguas, pôr "pub": false no v1/herois/herois.json e publicar só o espelho. Nada foi apagado.

## 13/12, 16h05: Abraham Ortelius
- **Item:** `6b1eeb7dfd1d30f753d25746`, em /explorers/abraham-ortelius, nas 4 línguas, com isDraft false.
- **Arquivos:** gerador `ferramentas/herois/h_ortelius.py` e saída em `ferramentas/herois/saida/abraham-ortelius-*.final.json`.
- **Fotos:**
  - foto-principal: o mapa Typus Orbis Terrarum de 1570, fileId `6b1eeb7dfd1d30f753d25729`.
  - no corpo: o mesmo mapa e o retrato de Rubens, servidos pelo Worker (v1/leves-h).
- **Ícone:** bússola.
- **Lista da seção:** herois.json marcado com "pub": true.
- **Como desfazer:** marcar o item como rascunho nas 4 línguas, voltar "pub" para false no herois.json e publicar só o espelho.

## Bartolomeu de Gusmão (13/12/2026, 16h04)
- Item 6b1eeb7082e7fe3f352b72eb, slug bartolomeu-de-gusmao, criado nas 4 línguas e publicado (isDraft false).
- Ícone: bússola. Foto principal: retrato imaginado por Benedito Calixto, 1902 (fileId 6b1eeb6e82e7fe3f352b7264, domínio público). No corpo: a gravura da Passarola de 1709, marcada como imagem fantasiosa.
- Bloco "fato, dúvida e especulação": as demonstrações de agosto de 1709 confirmadas; datas e lugares de cada tentativa em dúvida; a Passarola e o voo tripulado como lenda.
- Botão para o perfil de Santos-Dumont. O perfil de Santos-Dumont não foi alterado.
- Texto em ferramentas/herois/h_gusmao.py; payloads em saida/bartolomeu-de-gusmao-*.final.json. herois.json com "pub": true.
- Como desfazer: marcar o item como rascunho (isDraft true) nas 4 línguas, voltar "pub" para false no herois.json e publicar só o espelho.

## Abraão Zacuto (13/12, 16h05)
- Item 6b1eeb2ff5ae49fdc4e2e96c nas 4 línguas, com isDraft false. Gerador: ferramentas/herois/h_zacuto.py. Payloads: saida/abraham-zacuto-*.final.json.
- Foto principal (fileId 6b1eeb2ef5ae49fdc4e2e94d): retrato imaginado de Eulogia Merle (MUNCYT), CC BY-SA 4.0. No corpo também aparece a página do Almanach Perpetuum, que é de domínio público.
- Ícone: bússola, nas 4 línguas. Em v1/herois/herois.json, o item ficou com "pub": true.
- Os links para Vasco da Gama estão no texto e nos botões. O campo de relação no perfil de Gama não foi alterado.
- Como desfazer: marcar o item como rascunho (isDraft true) nas 4 línguas, voltar "pub" para false no herois.json e publicar só o espelho. Nada foi apagado.

## John Harrison (13/12, ~16h05)
- Item 6b1eeba57c5d8da4c5843880, slug john-harrison, nas 4 línguas (isDraft false), com o ícone da bússola.
- Foto principal: retrato de Thomas King, c. 1767, Royal Museums Greenwich, domínio público (fileId 6b1eeba57c5d8da4c584384c). No corpo, também o K1 de Larcum Kendall (foto de Richard Ash, CC BY-SA 2.0).
- Texto: ferramentas/herois/h_harrison.py; saída em ferramentas/herois/saida/john-harrison-*.json. herois.json com "pub": true.
- Link para James Cook no texto e num botão (não há campo de relacionados na coleção).
- Como desfazer: marcar o item como rascunho nas 4 línguas, voltar "pub": false no herois.json e publicar só o espelho. Nada foi apagado.

## Pedro Nunes (13/12)
- Item 6b1eebe31f29302286e710b0, slug pedro-nunes, nas 4 línguas (isDraft false). Ícone: bússola. Foto principal: estátua do Padrão dos Descobrimentos, de Alvesgaspar, CC BY-SA 3.0 (fileId 6b1eebe31f29302286e710ab). No corpo, também a página de rosto do De arte atque ratione navigandi (1573, domínio público).
- Texto: ferramentas/herois/h_pedronunes.py; payloads em saida/pedro-nunes-*.final.json. herois.json com "pub": true.
- Como desfazer: marcar o item como rascunho nas 4 línguas, voltar "pub": false em v1/herois/herois.json e publicar só o espelho.

- 13/12 · Heróis Invisíveis · Matthew Henson: já tinha perfil em Grandes exploradores (/explorers/matthew-henson). Só foi marcado "pub": true em v1/herois/herois.json, sem perfil duplicado. Como desfazer: voltar "pub" para false.
## 13/12, 16h06: perfil de Inō Tadataka
- O perfil foi publicado nas 4 línguas: item `6b1eec0bfd1d30f753d2804d`, em /explorers/ino-tadataka. O texto está em `ferramentas/herois/h_ino.py`.
- As capas ficaram prontas pelo workflow "Fotos capas (agora)":
  - Folha de Kyushu do Museu Nacional de Tóquio (Daderot, domínio público), que virou a `foto-principal` com o fileId `6b1eec0bfd1d30f753d28043`.
  - Retrato de Aoki Katsujirō (domínio público).
- `v1/herois/herois.json`: o Inō passou a "pub": true.
- **Como desfazer:**
  1. Marcar o item como rascunho (isDraft true) nas 4 línguas.
  2. Voltar "pub": false no `herois.json`.
  3. Publicar só o espelho.

## Colin Archer (13/12/2026)
- Item 6b1eecba31b70066b73876c5, slug colin-archer, criado nas 4 línguas (isDraft false), com ícone da bússola e foto-principal (desenhos do Fram, fileId 6b1eecb931b70066b73876b4, domínio público). Retrato no corpo: Nasjonalbiblioteket, CC BY 2.0.
- Texto: ferramentas/herois/h_colinarcher.py; payloads em saida/colin-archer-*.final.json. Links no texto para Nansen, Johansen e Amundsen. herois.json com "pub": true.
- Como desfazer: marcar o item como rascunho (isDraft true) nas 4 línguas, voltar "pub": false no herois.json e publicar só o espelho. Nada foi apagado.

## Lady Jane Franklin (13/12, ~16h10)
- Item `6b1eecbaf5ae49fdc4e3923b`, slug `jane-franklin`, nas 4 línguas com isDraft false.
- Foto principal: retrato de Amélie Romilly (1816), domínio público, Commons `LadyJaneFranklin.jpg`, fileId `6b1eecb9f5ae49fdc4e39193`.
- Ícone: bússola. Texto em `ferramentas/herois/h_janefranklin.py`, com formas femininas ("heroína invisível"); payloads em `saida/jane-franklin-*.final.json`.
- Links no texto: o perfil de John Franklin e a Descoberta "hms-terror-mast". O herois.json está com "pub": true.
- Como desfazer: marcar o item como rascunho nas 4 línguas, voltar "pub": false no herois.json e publicar só o espelho.

## Matteo Ricci (13/12/2026)
- Item 6b1eecb5c386f50ff5411609 (/explorers/matteo-ricci), nas 4 línguas, isDraft false, com ícone de bússola e foto-principal: o retrato de 1610 por You Wenhui, fileId 6b1eecb5c386f50ff5411604.
- Imagens do corpo pelo raw.githubusercontent: o retrato e o Kunyu Wanguo Quantu (cópia de c. 1604).
- Texto em ferramentas/herois/h_ricci.py; payloads em saida/matteo-ricci-*.final.json. herois.json com "pub": true.
- Como desfazer: marcar o item como rascunho (isDraft true) nas 4 línguas, pôr "pub": false no herois.json e publicar só o espelho. Nada foi apagado.
## Maria Sibylla Merian (13/12/2026)
- Item 6b1eedcf622fbae3425b1859 (/explorers/maria-sibylla-merian), nas 4 línguas, isDraft false, com ícone de bússola, formas no feminino ("heroína invisível") e foto-principal: o retrato de 1679 atribuído a Jacob Marrel, fileId 6b1eee894d8162bf80344e11.
- Imagens do corpo pelo Worker: o retrato e a prancha 18 da Metamorphosis insectorum Surinamensium (exemplar da KB). Capas geradas via commons-capas.txt.
- Texto em ferramentas/herois/h_merian.py; payloads em saida/maria-sibylla-merian-*.final.json. herois.json com "pub": true.
- Como desfazer: marcar o item como rascunho (isDraft true) nas 4 línguas, pôr "pub": false no herois.json e publicar só o espelho. Nada foi apagado.
## Sacagawea (13/12/2026)
- Item 6b1eee6af4971897ea729fa6 (/explorers/sacagawea), nas 4 línguas, isDraft false, com ícone de bússola, formas no feminino e foto-principal: paisagem da Lewis and Clark National Historic Trail em Idaho (BLM, domínio público), fileId 6b1eee69f4971897ea729f8a. Não há retrato autêntico; no corpo, a estátua de Leonard Crunelle (1910) aparece rotulada como representação posterior.
- Bloco fato / dúvida / especulação: grafia do nome, mito da "guia", morte em 1812 x tese de 1884 em Wind River. Links para Lewis e Clark e para a expedição.
- Texto em ferramentas/herois/h_sacagawea.py; payloads em saida/sacagawea-*.final.json. herois.json com "pub": true.
- Como desfazer: marcar o item como rascunho (isDraft true) nas 4 línguas, pôr "pub": false no herois.json e publicar só o espelho. Nada foi apagado.
## Bungaree (13/12/2026)
- Item 6b1eee539558554e0a5588e3 (/explorers/bungaree), nas 4 línguas, isDraft false, com ícone de bússola e foto-principal: o retrato por Augustus Earle, c. 1826 (domínio público), fileId 6b1eee539558554e0a5588cd.
- Imagens do corpo pelo Worker: o retrato e a carta geral da Terra Australis de Matthew Flinders (1814). Capas geradas via commons-capas.txt. Flinders não tem perfil na WAS, então não há link.
- Texto em ferramentas/herois/h_bungaree.py; payloads em saida/bungaree-*.final.json. herois.json com "pub": true.
- Como desfazer: marcar o item como rascunho (isDraft true) nas 4 línguas, pôr "pub": false no herois.json e publicar só o espelho. Nada foi apagado.
## Susi e Chuma (13/12/2026)
- Item 6b1eee7777f1448270b15515 (/explorers/susi-and-chuma), nas 4 línguas, isDraft false, com ícone de bússola. Categoria principal e países vazios.
- Imagens do corpo pelo Worker: foto de Susi e Chuma em Newstead Abbey, 1874 (Wellcome V0018859, domínio público) e a gravura da árvore de Chitambo (Wellcome V0018860). Capas geradas via commons-capas.txt; foto-principal entra quando a capa existir.
- Texto em ferramentas/herois/h_susichuma.py; payloads em saida/susi-and-chuma-*.final.json. herois.json com "pub": true.
- Como desfazer: marcar o item como rascunho (isDraft true) nas 4 línguas, pôr "pub": false no herois.json e publicar só o espelho. Nada foi apagado.

## Jeanne Baret (2026-12-13)
- Item 6b1eee486653390a431b35a5 em Grandes exploradores (6b0837c0a87db1ef502abe95), PT/EN/ES/FR, gerado por ferramentas/herois/h_baret.py.
- Capa: Commons "Jeanne Barret Madlla Bare.jpg" (gravura imaginária, domínio público); figura: buganvília (SAplants, CC BY-SA 4.0).
- render.py: título "Por que…" agora aceita override feminino (chave 'porq').
- Como desfazer: isDraft true nos 4 locales do item e publicar só o espelho; em v1/herois/herois.json voltar "pub": false para jeanne-baret. Não apagar o item.

## Tupaia (13/12/2026)
- Item 6b1eee8a6653390a431b543d (/explorers/tupaia), nas 4 línguas, isDraft false, com ícone de bússola. Categoria principal e países vazios. foto-principal: o mapa de Tupaia, c. 1769 (British Library, domínio público), fileId 6b1eee8a6653390a431b5411.
- Imagens do corpo pelo Worker: o mapa, "Canoas perto do Taiti" e "Um maori e Joseph Banks trocando uma lagosta" (desenhos de Tupaia, atribuição de 1997). Capas geradas via commons-capas.txt (commit c929f2b).
- Bloco fato / dúvida / especulação: leitura do mapa (Di Piazza e Pearthree 2007; Eckstein e Schwarz 2019), ilhas não identificadas, causa da morte. Links para James Cook e Joseph Banks.
- Texto em ferramentas/herois/h_tupaia.py; payloads em saida/tupaia-*.final.json. herois.json com "pub": true.
- Como desfazer: marcar o item como rascunho (isDraft true) nas 4 línguas, pôr "pub": false para tupaia no herois.json e publicar só o espelho. Nada foi apagado.

## Nain Singh e Kintup (13/12/2026)
- Item 6b1eeed777f1448270b173c3 (/explorers/nain-singh-and-kintup), nas 4 línguas, isDraft false, com ícone de bússola. Categoria principal e países vazios. foto-principal: mapa de Henry Trotter (1877) da viagem de Nain Singh de Ladakh a Assam (domínio público), fileId 6b1eeed777f1448270b173a8.
- Imagens do corpo pelo Worker: o mapa, "Nain-singh.jpg" (autor desconhecido) e "Kinthup.jpg" (G. Burrard, 1914), todas domínio público. Capas via commons-capas.txt (commit ea433f6).
- Bloco fato / dúvida / especulação: distância total percorrida, destino dos troncos, data da morte de Kintup; motivo da desconfiança como especulação.
- Texto em ferramentas/herois/h_nainsingh.py; payloads em saida/nain-singh-and-kintup-*.final.json. herois.json com "pub": true.
- Como desfazer: marcar o item como rascunho (isDraft true) nas 4 línguas, pôr "pub": false para nain-singh-and-kintup no herois.json e publicar só o espelho. Nada foi apagado.

## Ahmad ibn Majid (13/12/2026)
- Item novo 6b1eeedf0711d256a74ef7fb em Grandes exploradores (PT/EN/ES/FR), slug ahmad-ibn-majid; foto-principal fileId 6b1eeede0711d256a74ef7bd. Nada antigo foi alterado.
- herois.json: "pub" de ahmad-ibn-majid passou de false para true.
- Como desfazer: pôr isDraft true no item nas 4 línguas (não apagar), voltar "pub": false em v1/herois/herois.json e publicar só o espelho.

## Francis Beaufort (13/12/2026)
- Item 6b1eeea947bd4f764c17d645 na coleção Grandes exploradores, criado em PT/EN/ES/FR (isDraft false), ícone bússola, categorias "Heróis Invisíveis" localizada, países vazios. Gerador: ferramentas/herois/h_beaufort.py.
- Publicado só no espelho (was-mirror.webflow.io/explorers/francis-beaufort). Site oficial não tocado.
- v1/herois/herois.json: francis-beaufort "pub": true.
- Pendente: foto-principal vazia até a Action "Fotos capas" gerar v1/leves-h/Sir_Francis_Beaufort_by_Stephen_Pearce-49ee63b5-1600.webp (já está em commons-capas.txt); depois subir no PT e reutilizar o fileId em EN/ES/FR.
- Como desfazer: isDraft true nas 4 línguas do item 6b1eeea947bd4f764c17d645 (não apagar), "pub": false em herois.json, publicar o espelho.

## Samuel Fritz (13/12/2026)
- Item novo 6b1ef05a394fe5d4c1665ff7 em Grandes exploradores (PT/EN/ES/FR, isDraft false), slug samuel-fritz; foto-principal fileId 6b1ef05a394fe5d4c1665fe1 (mapa de 1707, LoC/WDL, domínio público); ícone bússola; categorias "Heróis Invisíveis" localizada; países vazios. Nada antigo foi alterado.
- Bloco fato / dúvida / especulação: número de missões, data da morte, primazia do mapa de Quito; peso do mapa na disputa de fronteira (Tratado de Madrid) e Marañón como fonte do Amazonas como especulação; erros de longitude citados.
- Texto em ferramentas/herois/h_fritz.py; payloads em saida/samuel-fritz-*.final.json. herois.json com "pub": true. Publicado só no espelho.
- Como desfazer: isDraft true no item nas 4 línguas (não apagar), "pub": false para samuel-fritz em v1/herois/herois.json e publicar só o espelho.

## Malinche / Doña Marina (13/12/2026)
- Item novo 6b1ef082f4971897ea73546b em Grandes exploradores (PT/EN/ES/FR, isDraft false), slug malinche; foto-principal fileId 6b1ef082f4971897ea735466 (Lienzo de Tlaxcala, domínio público, via commons-capas); ícone bússola; categorias "Heróis Invisíveis" localizada; países vazios; formas femininas ("heroína"). Nada antigo foi alterado.
- Bloco fato / dúvida / especulação: datas de nascimento e morte, escolha vs sobrevivência, episódio de Cholula como não confirmados; "traição" e "malinchismo" (Octavio Paz, 1950) como leitura posterior. Escravização dita com sobriedade, sem enquadramento romântico.
- Sem link para Cortés (não há perfil); nenhuma MultiRef alterada.
- Texto em ferramentas/herois/h_malinche.py; payloads em saida/malinche-*.final.json. herois.json com "pub": true. Publicado só no espelho.
- Como desfazer: isDraft true no item nas 4 línguas (não apagar), "pub": false para malinche em v1/herois/herois.json e publicar só o espelho.

## Lista vazia corrigida (13/12, 22h12)
Causa: 27 dos 30 heróis estavam no herois.json sem resumo e sem foto (os perfis foram publicados e marcados pub:true, mas os campos do card não foram preenchidos). O script 1.0.0 quebrava no primeiro herói sem resumo e a lista ficava vazia, sem aviso.
Correção: herois-1.0.1.js. Resumo, foto e "publicado" vêm do CMS pelo Worker (exploradores-home-1) quando faltam no herois.json; campo ausente não quebra mais a lista. Rodapé da página 6b1ed8bdc9fcd0593566d25b aponta para 1.0.1. Publicado só no espelho.
Conferido no espelho (PT): 30 de 30 perfis, 30 cards, fotos carregando (as de baixo carregam ao rolar).
Desfazer: no rodapé da página, voltar para herois-1.0.0.js.

## Lista sumia de novo (13/12, 22h45)
Causa: a 1.0.1 só desenhava depois de receber a lista do CMS pelo Worker; quando o cache do Worker expira, montar a lista leva ~15 s, e a página ficava vazia nesse tempo. 1.0.2: desenha na hora com o herois.json e completa resumo/foto quando o CMS chega. Rodapé da página aponta para herois-1.0.2.js.

## herois-1.0.3 (13/12, 23h10)
No primeiro desenho (herois.json), heroi sem foto mostra a inicial em vez de imagem quebrada (src="undefined"). Desfazer: voltar o script da pagina para herois-1.0.2.js.

## 16/12 10h55 — cartela e "Últimos publicados" (pedido do Alberto 09h19)
- Página Grandes exploradores (6b06eba4a94eb08bc36d10e3): script registrado novo "wascartelaherois" 1.0.0 (v1/herois/cartela-herois-1.0.0.js, SRI sha384) acrescenta o card "Heróis Invisíveis" depois de "Sertão e povos indígenas", 4 línguas, contagem e nomes do herois.json (pub true), link /mundo-was/herois-invisiveis.
- "Últimos publicados": voltou ao script wasultimospublicados 1.1.0 (com heróis). Os heróis entram pela data de publicação.
- Conferido no espelho: card presente (28 heróis), 27 heróis nos dados da lista; contraste claro e escuro sem alertas.
- Desfazer: remove_page_script wascartelaherois; set_page_scripts voltando wasultimospublicadossemherois 1.1.1 no lugar de wasultimospublicados 1.1.0; publicar o espelho.
