# Página "Mestres" (29/12/2026)

**Pronta e testada aqui. Nada foi publicado**, nem mexido em `v1/`, em `worker/` ou no Webflow.
47 mestres, 18 mulheres, 4 línguas. Filtro por campo e por época, busca por nome, país ou assunto. Endereço sugerido: `/world/masters`; id `was-mestres`.

## O que há aqui
- `v1-novos/mestres/`: corpo nas 4 línguas (uns 100 KB cada), `mestres-1.0.0.css`, `mestres-1.0.0.js`.
- `seo.json`: endereço, H1, título, descrição e imagem de compartilhar.
- `FONTES.md`: cada fato com o endereço da fonte. Os endereços também saem na página, em "Fontes", dentro de cada cartão.
- `lista-commons.txt` e `consultas-commons.txt`: retratos para o robô.
- Para refazer: `python3 -B gerar.py`. Pessoas em `partes/p01.py` a `p07.py`; textos da página em `textos.py`; fotos em `retratos.py`. Não editar os gerados.

## Como publicar, nesta ordem
1. `python3 -B ferramentas/mestres-2026-12-29/gerar.py` (com o índice da busca do dia) e o teste: `python3 -B ferramentas/mestres-2026-12-29/testes/pagina_t.py <pasta das fotos>`.
2. Copiar `v1-novos/mestres/` para `v1/mestres/`. Enviar e esperar 200.
3. Em `worker/corpos.js`, na lista `CORPOS`, somar: `'/world/masters': ['was-mestres', '/v1/mestres/corpo-1.0.0-']`
4. No Webflow, criar a página `masters` na pasta `world`, nas 4 línguas, com o cabeçalho padrão (`header.pg-avex-section`). H1, título, descrição e imagem em `seo.json`. A abertura já vem no corpo. Ícone: sugiro `v1/icones-cabecalho/explorar-ciencia-1.svg`, até o Alberto escolher outro.
5. No head da página:
   `<link rel="stylesheet" href="https://was-mapa-dados.albertoandrich.workers.dev/v1/mestres/mestres-1.0.0.css">`
6. No rodapé da página:
   `<script defer src="https://was-mapa-dados.albertoandrich.workers.dev/v1/mestres/mestres-1.0.0.js"></script>`
7. Publicar e olhar nas 4 línguas, claro e escuro, celular e computador.
8. Só depois: item no menu, em Exploradores, e índice da busca refeito.

Desfazer: tirar a linha do `corpos.js` e o item do menu.
Mudou texto depois de publicado: subir a versão (`V` no `gerar.py`, e `1.0.0` no `modelo.js` e no teste).

## Retratos
- 9 já estavam em `v1/leves-h` e foram olhados; cabeças inteiras: Eratóstenes, Ptolomeu, Galileu, Newton, Einstein, Cecilia Payne, Katherine Johnson, Lynn Margulis, Rachel Carson.
- Os outros 38 saem com as iniciais num disco com marcas de astrolábio.
- 21 têm arquivo no Commons, em `lista-commons.txt`. **Antes de baixar:** pôr `consultas-commons.txt` no robô de busca e conferir a licença. Cinco pedem cuidado: Hubble, Lemaître, Lattes, Inge Lehmann e Gleiser (o motivo está em `retratos.py`).
- Depois de baixar: olhar, passar a linha de `A_PEDIR` para `PRONTOS` com o recorte e a legenda, e rodar `gerar.py`.
- Kepler: a foto mais usada, "1610", é de outro homem, segundo o próprio Commons.
- 17 não têm retrato livre certo; o motivo de cada um está em `SEM`.

## Links
- Só entra link que está em `v1/busca/indice.json`. Seis duelos prontos e ainda não publicados estão à espera; `gerar.py` diz quais. Quando o índice tiver a página, basta rodar de novo.
- O link do guia diz a ligação com o texto ("Cânion do Colca, a partir de Arequipa"). Ajustar em `CURTO`, no `gerar.py`.

## Mestres da WAS: não estão aqui
O grupo dos embaixadores e exploradores da WAS ficou de fora, como pedido. Duas saídas para o Alberto:
1. **Página própria**, por exemplo `/world/was-masters`, com link no fim desta. É a que sugiro: são pessoas vivas e próximas, e o critério é outro (ensinou e formou gente).
2. **Nesta página**, em seção própria depois de "Depois de 1945", fora do filtro. O ponto está marcado no `gerar.py`.
O nome no menu precisa separar os dois: "Mestres da ciência" e "Mestres da WAS". Antes de pôr nomes juntos, conferir com a Conta 1.

## Para o Alberto decidir
1. O nome: só "Mestres", ou "Mestres da ciência".
2. Entraram 5 além dos 42 da proposta: Wang Zhenyi, Inge Lehmann, Rachel Carson, Johanna Döbereiner e Milton Santos.
3. Quatro pessoas vivas: Jocelyn Bell Burnell, Marcelo Gleiser, Brian Cox e Thebe Medupe. Só trabalho público.

## Cuidados
- As fontes foram lidas na resposta da busca (WebSearch), sem abrir a página inteira. Algumas são a Wikipédia. Vale uma segunda leitura por quem não escreveu, com atenção a datas aproximadas.
- História contada com dúvida está escrita com dúvida: o Nilo de Ibn al-Haytham, o último dia de Copérnico, o catálogo de Hiparco, Hipátia e Santa Catarina.
- Os testes rodam fora do site, com uma página de mentira. Falta olhar na página real do Webflow.
- Sem fonte própria em FONTES.md, por serem geografia ou saber comum: Rota 66 em Pasadena, Trieste ao lado do Carso, Tuva vizinha do Altai, Patna rio abaixo de Varanasi, 12 km do poço de Kola, a estátua de Al-Khwarizmi em Khiva, a grande represa de Assuã no século 20.
