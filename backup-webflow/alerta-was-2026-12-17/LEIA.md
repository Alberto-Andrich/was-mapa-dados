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
