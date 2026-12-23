# Resgate e emergência: página /emergency-numbers (1.0.0, 23/12/2026)

Nada foi publicado. O `paises.json` desta pasta é parcial: 75 países da Ásia e da Oceania, os que a outra conta (lote 3) já tinha entregado em 23/12. Rodar `junta.py` de novo quando chegarem África, Europa e Américas.

## Arquivos
- `emergencia-1.0.1.js`: a página inteira, dentro de `#was-emergencia`.
- `guias.json`: 5 guias nas 4 línguas, com fontes e data de leitura de cada uma. A data do guia é a da fonte lida há mais tempo.
- `junta.py`: junta e valida `ferramentas/destinos/conta2/emergencia/*.json` e grava `paises.json`.
- `teste.html` e `exemplo/`: teste local, com 3 países e números inventados. **Não publicar.**
- `capturas/`: telas em 360 e 1280 px, pt e en, claro e escuro, e a ficha sem internet.

## Juntar os telefones
`python3 -B junta.py`, nesta pasta. Entrada com erro fica de fora e aparece como RECUSADO; o script termina com código 1. Corrigir na origem e rodar de novo.
- Recusa: sem fonte, código ISO desconhecido, número com outro caractere, `obs` sem uma das 4 línguas, sem data ou com data futura, país repetido.
- Dois números no mesmo campo: `"193 / 911"`, com espaços, ou lista. Viram dois botões, na mesma ordem. `"193/911"`, sem espaços, é recusado.
- Campo que não veio vira `null`, com aviso.
- Os nomes nas 4 línguas vêm de `v1/alerta/paises.json`. O `v1/burocracia` só tem o nome em inglês.
- O script confere a forma, não se o número está certo.

## Testar
Nesta pasta: `python3 -m http.server 8099` e abrir `http://localhost:8099/teste.html?l=en&tema=claro&pais=xa` (`xa` completo, `xb` só número geral, `xc` quase tudo null). `real=1` usa o `paises.json` desta pasta. `falha=1` simula a falta de internet, depois de abrir uma ficha.

## Publicar
1. Rodar `junta.py` e conferir por amostragem os números na fonte.
2. Copiar `paises.json`, `guias.json` e `emergencia-1.0.1.js` para `v1/emergencia/` e publicar o Worker, com CORS liberado para o site.
3. No Webflow, criar a página `emergency-numbers` nas 4 línguas, com `<div id="was-emergencia"></div>` entre o cabeçalho e o rodapé.
4. No rodapé da página: `<script src="https://was-mapa-dados.albertoandrich.workers.dev/v1/emergencia/emergencia-1.0.1.js" defer></script>`.
5. H1: o melhor é não ter outro. Se o cabeçalho tiver um, o título daqui vira H2.
6. Título e descrição da tabela abaixo. Canônico: `/emergency-numbers` da própria língua, sem `?pais=`.
7. Só publicar depois que `/travel-health` estiver no ar: a ficha tem link para ela.
8. Conferir nos dois temas, em celular e computador, e testar um telefonema e a impressão num celular de verdade.
9. Pôr a página no menu Serviços e em `outros-servicos`.

Desfazer: tirar a linha do script do rodapé.

## SEO
| Língua | Título | Tam. | Descrição | Tam. |
|---|---|---|---|---|
| pt | Telefones de emergência e resgate por país \| WAS | 48 | Polícia, ambulância, bombeiros e resgate por país, com fonte e data, e 5 guias curtos: o que dizer, sinais, satélite, seguro e consulado. | 137 |
| en | Emergency and rescue numbers by country \| WAS | 45 | Police, ambulance, fire and rescue numbers by country, with source and date, plus 5 short guides: what to say, signals, satellite, insurance and consulates. | 156 |
| es | Teléfonos de emergencia y rescate por país \| WAS | 48 | Policía, ambulancia, bomberos y rescate por país, con fuente y fecha, y 5 guías cortas: qué decir, señales, satélite, seguro y consulado. | 137 |
| fr | Numéros d’urgence et de secours par pays \| WAS | 46 | Police, ambulance, pompiers et secours par pays, avec source et date, et 5 guides courts : que dire, signaux, satellite, assurance et consulat. | 143 |

O script escreve os dados schema.org (WebPage, caminho da página e fontes).

## Como os dados aparecem
- `null`: "Sem número confirmado: pergunte à polícia local ou à sua embaixada". Nunca some.
- Número geral, quando existe, vem primeiro. Se polícia, ambulância e bombeiros forem `null`, ele ganha destaque.
- A última ficha aberta fica no aparelho (`localStorage`, chave `was-emergencia-ficha`) e aparece com a data se os dados não carregarem.

## Limites e pendências
- **Telefones:** Coreia do Norte (`kp`) e Tokelau (`tk`) estão sem nenhum número confirmado; Coreia do Norte e Wallis e Futuna (`wf`) têm só uma fonte.
- **Sem internet:** a ficha guardada só aparece se o navegador ainda tiver a página e o script. Abrir o site do zero sem sinal não funciona; para isso seria preciso um service worker no domínio do site. Por isso a página sugere imprimir ou salvar em PDF.
- **Números com `*`:** alguns celulares não ligam por link com asterisco. Se houver algum, testar em iPhone e Android.
- **Guias:** a leitura das fontes foi feita por resumo automático de cópias guardadas. Reler no original antes de publicar.
  - Itamaraty: a página de emergências não abriu (pede verificação humana). O texto usa só os nomes de menu vistos na busca, sem telefone. Conferir o caminho e, se houver, pôr o plantão geral.
  - Posição dos braços no Y e no N: a da letra Y vem de um trecho de busca da revista The Great Outdoors; a do N, de uma cópia da Wikipédia. O PDF do Alpenverein confirma o significado, mas o desenho não foi visto.
  - Letras no chão (V, X, Y, N): o PDF do governo britânico saiu embaralhado; conferir no desenho.
  - Lista da OSAC sobre telefone por satélite: sem data e com partes antigas. O guia avisa.
  - Comissão Europeia (consular): cópia de 30/10/2026; houve mudança na diretiva em 14/12/2026.
  - Lidas só em trecho de busca: EENA, folheto do Safe Boating Council, GOV.UK (esportes de inverno, assistência consular, hospital no exterior), NaTHNaC (seguro) e a página de ajuda do Departamento de Estado dos EUA.
- Bandeiras: a rede daqui bloqueia o Worker, então não apareceram nas capturas.
- Revisão por leitores nativos de es e fr, e por alguém de resgate.
- Revisar os telefones a cada 6 meses e os guias uma vez por ano (sugestão).
