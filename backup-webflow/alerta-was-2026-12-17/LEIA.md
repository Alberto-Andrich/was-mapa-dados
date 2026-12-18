# Alerta WAS (17/12/2026, 21h00–22h00)
Pedido do Alberto: 12h34 (prioridade), 13h44 (epidemias), 17h45 (faixa na Home + página própria; automático + revisão; ⚠ nos cards). 21h04: "termina o que está fazendo e vai para o Alerta WAS".

## O que existe
1. Coleta automática: `.github/workflows/alerta-was.yml` roda `ferramentas/alerta/gerar_alertas.py` a cada 3 horas (min. 41), e também quando o gerador, o workflow ou `v1/alerta/conflitos.json` mudam. Grava `v1/alerta/alertas.json` (lido pelo site) e `v1/alerta/revisao.json` (fila da WAS).
   - Fontes: GDACS (ONU/Comissão Europeia; alerta laranja e vermelho), USGS (magnitude 6+ na semana), NOAA/NHC (furacões e tempestades ativos), Smithsonian GVP (relatório semanal de vulcões), OMS (Disease Outbreak News, 45 dias), avisos de viagem dos EUA (níveis 3 e 4) e do Reino Unido (FCDO, país a país).
   - Se uma fonte falha, os itens dela da rodada anterior continuam (nunca some tudo por erro de rede).
   - Países: `v1/alerta/paises.json` (nomes em PT/EN/ES/FR do CLDR, gerado por `ferramentas/alerta/gerar_paises.py`).
   - Conflitos: o texto é automático e neutro ("o governo dos EUA pede que não se viaje ao país (nível 4 de 4)..."), com link da fonte e a marca "Texto automático". Quando a WAS revisar um país, o texto vai para `v1/alerta/conflitos.json` (pt/en/es/fr) e substitui o automático, com a marca "Texto revisado pela WAS". Os países no nível máximo sem texto revisado ficam em `revisao.json`.
2. Página /alerta-was (página 6b247dc9699b26eac907a3bb, duplicada da de Recordes às 21h27). Rodapé da página: `v1/alerta/alerta-was-1.0.1.js`. SEO e Open Graph em PT/EN/ES/FR.
   - O JS troca, no navegador, o título e os dois textos herdados da página de Recordes. **No Designer (Alberto)**: trocar o H1 e os dois parágrafos da página Alerta WAS pelos textos certos, nas 4 línguas, para os buscadores verem os textos certos. Textos: título "Alerta WAS" / "WAS Alert" / "Alerta WAS" / "Alerte WAS"; os dois parágrafos estão no início de alerta-was-1.0.1.js (intro e aviso).
   - Filtros por tipo, busca por país e lista com gravidade (máximo, alerta, atenção), fontes e data.
3. Home: faixa curta no alto do painel do Radar (o JS cria a faixa sozinho): número de países no nível máximo, até 3 alertas graves de desastres ou epidemias e o link para a página. Rodapé da Home ganhou 1 linha às 21h55 (backup: rodape-home-antes.html / rodape-home-depois.html nesta pasta).

4. ⚠ nos destinos (22h35): `v1/alerta/alerta-was-1.0.2.js` registrado no Webflow como script "AlertaWAS" (id alertawas, versão 1.0.2, SRI sha384-OXw/BS6EdjK58eUQT+1TD6TUkUF326pOHGfX/KXiL4DzwsdiozygZGwoIqpafdfu) e aplicado nas páginas: Destinos Template, Home, Guias de destino, Temas Template, Territórios Template, Buscar no Site e Recordes. (O site inteiro não deu: o Webflow aceita no máximo 15 scripts registrados no site, e já são 15.)
   - Marca ⚠ ao lado do nome do destino nos links /destinations/<slug> quando o país tem aviso de viagem (nível 3 ou 4) ou alerta vermelho. Tabela destino → país: `v1/alerta/destinos-paises.json` (182 destinos, do addressCountry do JSON-LD; refazer quando entrarem destinos novos).
   - Na página do destino, se ela ainda não tem a caixa .ds-alerta, entra uma caixa "⚠ Alerta WAS" logo depois do parágrafo de abertura, com o link /alerta-was?p=<país> (a página filtra por país).
   - Conferido em /en/destinations/bwindi-mountain-gorillas (Uganda, nível 4): caixa certa.
   - Ajuste pendente (1.0.3): o texto da caixa diz "o país"; pôr o nome do país antes.
   - Desfazer: remove_page_script "alertawas" em cada página (ou set_page_scripts vazio nas que só tinham esse).

## Falta
- Textos de conflito revisados pela WAS (fila em revisao.json).

## Desfazer
- Home: apagar o bloco "Alerta WAS 1.0.1" do rodapé (ou colar rodape-home-antes.html).
- Página: pôr em rascunho (draft) ou apagar o script do rodapé dela.
- Coleta: apagar `.github/workflows/alerta-was.yml`.

## 5. Seção da Home e cards novos (17/12, 22h00, pedido do Alberto 21h45)
- Pedido: seção visual na Home com 6 cards e título "Alerta WAS", mais embaixo, antes da Linha do tempo; cada card com um minimapa do país e 3 barrinhas crescentes de gravidade (mínimo, médio, máximo), como as do Radar; na página, minimapa e bandeira também.
- `v1/alerta/alerta-was-1.0.5.js` (1.0.3 = seção e cards; 1.0.4 e 1.0.5 = correções das cores do minimapa no tema claro, que saíam escuras nos primeiros cards).
  - Home: seção própria logo depois de #materias-home (antes da Linha do tempo), criada na hora em que a página abre, para o rodízio pintar a cor do ciclo (regra do painel). 6 cards: até 3 desastres ou epidemias recentes (tipos diferentes) e o resto avisos de nível máximo, sorteados a cada visita. Botão "Ver todos os alertas (N)". No celular os cards rolam na horizontal. A faixa curta no alto do Radar (1.0.1) sumiu: a 1.0.5 tira a faixa se a 1.0.1 ainda carregar pelo rodapé da Home.
  - Cards (Home e página): minimapa do país em destaque na cor da gravidade (anel quando o país é muito pequeno; sem país, mapa-múndi com ponto pulsando), bandeira (até 3), tipo e data, título, texto, 3 barrinhas e "Nível mínimo / médio / máximo"; na página, fontes e se o texto é automático ou revisado. Cada card da Home leva ao card certo na página (/alerta-was#a-<id>).
  - Minimapas: `v1/alerta/mapas/<iso>.svg` (237 países, 1,9 MB no total) e `mapas/mundo.svg`, gerados por `ferramentas/alerta/gerar_mapas.py` no GitHub Actions (`.github/workflows/alerta-base.yml`) a partir do Natural Earth 1:50m (domínio público). Bandeiras: `v1/alerta/bandeiras/<iso>.png` (250, Flagpedia/flagcdn.com, PNG 160 px).
  - Scripts registrados: AlertaWAS5 (id alertawas5, 1.0.5) nas mesmas 7 páginas (Destinos Template, Home, Guias de destino, Temas, Territórios, Busca, Recordes); os registros antigos (alertawas, alertawas3, alertawas4) ficaram sem uso. Página /alerta-was: rodapé com alerta-was-1.0.5.js.
  - Conferido às 21h58 (página, celular e computador) e 22h01 (Home, computador): cores certas no tema claro.
- Pendente pequeno (próxima versão): o texto "Nível médio" sai avermelhado (o passe automático do tema pinta textos vermelhos); pôr a cor da gravidade com contraste (laranja escuro #b45309 no claro). Tirar do rodapé da Home a linha da 1.0.1 quando o rodapé for mexido de novo.
- Desfazer: nas 7 páginas, trocar alertawas5 por alertawas (1.0.2) ou remover; na página, voltar o rodapé para alerta-was-1.0.1.js.

## 6. Minimapa escuro no tema claro (17/12, 22h18 pedido do Alberto; corrigido 22h28)
- Causa: o passe automático do tema claro (tema-1.1.29.js) marca com `data-tcf` todo SVG de preenchimento claro e pinta de #1a1d21 com regra de 2 IDs (`:not(#tc_a):not(#tc_b)`), mais forte que a do Alerta. O mar e a terra do minimapa ficavam escuros (e o texto "Nível médio" ficava vermelho, por `data-tct="v"`).
- 1.0.6 (descartada): pôs a classe `was-tema-solto` no minimapa, mas essa classe é do botão do tema e desmontou o card. Ficou no ar no espelho por ~5 min.
- 1.0.7 (atual): regras do minimapa e do nível com 3 IDs (`html[data-tema="claro"]:not(#aw_a):not(#aw_b):not(#aw_c)`), que vencem o passe do tema. Nível médio em laranja escuro #b45309, mínimo em #7a6200.
- Script registrado AlertaWAS7 (alertawas7, 1.0.7) nas 7 páginas; rodapé da página /alerta-was com alerta-was-1.0.7.js. Conferido às 22h28 no computador, tema claro: todos os minimapas claros.
- Desfazer: voltar as 7 páginas para alertawas5 (1.0.5) e o rodapé da página para alerta-was-1.0.5.js.

## 7. Texto herdado dos Recordes no alto da página (17/12 23h05–23h22, pedido do Alberto 23h13)
- Problema: no celular, /alerta-was mostrava o texto de abertura dos Recordes ("O ponto mais alto da Terra…") e a nota "Os números foram conferidos…". A 1.0.7 só trocava esses textos se achasse o botão Compartilhar na hora; o botão é criado depois pelo livros-1.3.0.js, então ela desistia (e a página mostrava a introdução própria mais abaixo, repetida).
- 1.0.8 (descartada, ficou no ar ~5 min, sem efeito): mesma busca pelo botão, tentativa única.
- 1.0.9 (atual): acha o bloco logo abaixo do cabeçalho (ou, se não achar, o bloco do botão Compartilhar) e tenta de novo a cada 0,4 s por até 10 s; quando troca, esconde a introdução repetida do app. Só no rodapé da página /alerta-was; as 7 páginas com script registrado continuam em alertawas7 (1.0.7), que não mexe nesse texto fora de /alerta-was.
- Conferido 23h22 no celular (500 px) em PT e EN: abertura e nota do Alerta, sem repetição.
- Obs.: o cabeçalho dos arquivos 1.0.8 e 1.0.9 diz "18/12 00h20/00h40" por engano de fuso; a hora certa é 17/12 23h05/23h15 (Brasília). Os arquivos publicados não foram editados.
- Desfazer: rodapé da página /alerta-was de volta para alerta-was-1.0.7.js.

## 8. Textos fixos da página trocados pela API (06h47, 18/12)
- O H1 e os 2 parágrafos fixos herdados dos Recordes foram trocados pelos do Alerta, sem Designer:
  - PT pela data_element_tool (set_text): H1 029b97b6-…9b14f9, lead f69bc8ee-…5c7b, nota f69bc8ee-…5c8a;
  - EN/ES/FR pela data_localization_tool (update_static_content).
- IDs de idioma das PÁGINAS (servem também para títulos e SEO): EN 6b084c5316d65d07bf2c66d0, ES 6b084c5316d65d07bf2c66d1, FR 6b0db0cbbd280a2da6c9d11a; primário 6b084c5316d65d07bf2c66d2.
- A 1.0.9 continua no rodapé, mas agora não precisa trocar nada. Pendência 4 do dossiê de retorno resolvida.
- Desfazer: voltar os textos dos Recordes (estão no LEIA dos Recordes) pelas mesmas ferramentas.
