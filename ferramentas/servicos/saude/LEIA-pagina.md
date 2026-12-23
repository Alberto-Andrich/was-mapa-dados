# Saúde do viajante: página /travel-health (1.0.0, 23/12/2026)

**No ar desde 23/12/2026, 12h32 (Brasília)**, no portal ainda fechado: página `6b2be745aa1d90d85a1958fa` (duplicada da Burocracia), menu 3.44, outros-servicos 1.0.7. Versões: 1.0.1 usa o H1 e a abertura da página; 1.0.2 esconde a linha de conexão sem dado e acerta o fundo das seções. Quadro de vacinas: nunca mostra a lista por país como completa; aponta para a lista oficial da CDC.

## Arquivos
- `guias.json`: 7 guias nas 4 línguas, com fontes. Cada fonte tem a sua data de leitura; a data do guia é a da fonte lida há mais tempo.
- `saude-1.0.2.js`: a página inteira, dentro de `#was-saude`.
- `teste.html` e `exemplo/`: teste local, com países inventados. **Não publicar.**
- `capturas/`: telas em 360 e 1280 px, pt e fr, claro e escuro.
- `paises.json` e `vacinas.json`: feitos por outro assistente.

## Testar
Nesta pasta: `python3 -m http.server 8099` e abrir `http://localhost:8099/teste.html?l=fr&tema=claro&pais=xa`. Com `real=1`, usa os `paises.json` e `vacinas.json` desta pasta.

## Publicar
1. Copiar `paises.json`, `vacinas.json`, `guias.json` e `saude-1.0.2.js` para `v1/saude/` e publicar o Worker. O JSON precisa responder com CORS liberado para o site.
2. No Webflow, criar a página `travel-health` nas 4 línguas, com um elemento `<div id="was-saude"></div>` entre o cabeçalho e o rodapé.
3. No rodapé da página: `<script src="https://was-mapa-dados.albertoandrich.workers.dev/v1/saude/saude-1.0.2.js" defer></script>`.
4. H1: se o cabeçalho já tiver um H1, o título daqui vira H2. O melhor é não ter outro H1. Se tiver, ele precisa dizer "Saúde do viajante" na língua da página.
5. Preencher título e descrição (tabela abaixo). Endereço canônico: `/travel-health` da própria língua, sem `?pais=`.
6. Conferir nos dois temas, em celular e computador, com 2 ou 3 países.
7. Pôr a página no menu Serviços e em `outros-servicos` (versão nova do arquivo).

Desfazer: tirar a linha do script do rodapé.

## SEO
| Língua | Título | Tam. | Descrição | Tam. |
|---|---|---|---|---|
| pt | Saúde do viajante: vacinas e malária por país \| WAS | 51 | Febre amarela, malária e vacinas por país, com fontes oficiais e data, e 7 guias curtos: altitude, água, frio, calor, mergulho, kit e seguro. | 141 |
| en | Travel health: vaccines and malaria by country \| WAS | 52 | Yellow fever, malaria and vaccines by country, with official sources and dates, plus 7 short guides: altitude, water, cold, heat, diving, kit and insurance. | 156 |
| es | Salud del viajero: vacunas y malaria por país \| WAS | 51 | Fiebre amarilla, malaria y vacunas por país, con fuentes oficiales y fecha, y 7 guías cortas: altitud, agua, frío, calor, buceo, botiquín y seguro. | 147 |
| fr | Santé du voyageur : vaccins et paludisme par pays \| WAS | 55 | Fièvre jaune, paludisme et vaccins par pays, avec sources officielles et dates, et 7 guides courts : altitude, eau, froid, chaleur, plongée, trousse, assurance. | 160 |

O script escreve os dados schema.org (WebPage, caminho da página e fontes). Não há FAQ.

## Como os dados aparecem
- `null` aparece como "Sem dado confirmado: consulte a fonte oficial". Lista de vacinas vazia também.
- `obs` nula: o bloco Observação não aparece.
- `fa_idade` e `fa_transito_h` só aparecem quando há exigência; o trânsito, só com `de_risco`. Valor 0 quer dizer "todas as idades" e "qualquer duração".
- Código sem nome em `vacinas.json` aparece como está: conferir antes de publicar.

## Pendências
- Testar com os `paises.json` e `vacinas.json` verdadeiros e com as bandeiras do Worker (a rede daqui bloqueia esse endereço).
- Reler as fontes no original antes de publicar: a leitura foi feita por resumo automático de cópias guardadas entre 05/12 e 23/12/2026.
- CIVP: a página do Ministério da Saúde manda aos Centros de Orientação ao Viajante; a do gov.br (atualizada em 24/04/2026) diz Meu SUS Digital e depois gov.br. O guia segue a do gov.br.
- Revisão por um profissional de saúde e por leitores nativos de es e fr.
- As fichas com `?pais=` dividem o mesmo canônico; páginas próprias por país ficam para outra versão.
- Revisão anual dos guias.
