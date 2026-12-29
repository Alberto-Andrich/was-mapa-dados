# Filmes, séries e vídeos 1.0.0 (28/12/2026)
Ainda não publicada. Nada aqui escreve em `v1/` nem em `worker/`. Menu "Filmes e vídeos" e página "Filmes, séries e vídeos": confirmados pelo Alberto. O endereço `/content/film-library` não muda.

- 215 títulos: 59 séries, 105 filmes, 51 vídeos; 79 com áudio em português; 12 tocam no portal, só depois do clique.
- Vêm do `catalogo.json` (77 sem pendência e 5 liberados à noite) e do `catalogo-2.json` (135 novos; 2 ficam fora, por conferir).
- A Filmoteca 1.4.1 continua igual. `filmes-1.0.0.js` só a leva para o fim da página.
- **Nenhum vídeo foi tocado.** O ambiente não chega a esses sites. Antes ou logo depois de publicar, abrir uma amostra no Brasil: primeiro os 15 de "Para começar", os 12 que tocam aqui e alguns da RTP Play, que pode limitar por país.

## Gerar e conferir
`python3 -B gera.py` refaz `catalogo-2.json`, os 4 corpos, as 4 cabeças e `relatorio.txt`. `python3 -B testa.py` confere com o Chrome local (4 línguas, claro e escuro, 390 e 1280, espelho e sem script; telas em `/tmp/filmes/`; leva 3 a 4 minutos, rodar com prazo folgado).
- Título novo ou texto da noite: `dados/novos-*.txt`. Tradução do catálogo da tarde: `dados/existentes-*.txt`. Idioma, legenda, player, fonte e títulos liberados: `dados/ajustes.py`. Rótulos: `textos.py`.
- Tirar um título com link quebrado: pôr `conferir=motivo` no fim da linha `@` (novos) ou `"conferir": true` no `catalogo.json`, e gerar de novo.

## Publicar
1. Copiar para `v1/filmes/catalogo/` (pasta nova): `corpo-1.0.0-pt.html`, `-en`, `-es`, `-fr`, `filmes-1.0.0.css`, `filmes-1.0.0.js`.
2. `worker/corpos.js`, dentro de `CORPOS`, acrescentar: `'/content/film-library': ['was-filmes', '/v1/filmes/catalogo/corpo-1.0.0-']`.
   Antes, conferir que o cabeçalho desta página é `<header class="... pg-avex-section">`: o repositório não prova. Se não for, o Worker não insere o corpo e só o script o põe (sem ganho de busca); aí é preciso dar essa classe ao cabeçalho.
3. Webflow, página film-library, head, depois da linha da `filmoteca-1.4.0.css`:
   `<link rel="stylesheet" href="https://was-mapa-dados.albertoandrich.workers.dev/v1/filmes/catalogo/filmes-1.0.0.css">`
4. Rodapé da página, depois da linha da `filmoteca-1.4.1.js` (que fica):
   `<script src="https://was-mapa-dados.albertoandrich.workers.dev/v1/filmes/catalogo/filmes-1.0.0.js" defer></script>`
5. Título grande (H1) da página, nas 4 línguas: Filmes, séries e vídeos / Films, series and videos / Películas, series y videos / Films, séries et vidéos. Trocar também o subtítulo, se falar só de filmes históricos.
6. Título, descrição e og de `cabeca-XX.html`, em cada língua.
7. Menu: "Filmes e vídeos" / "Films and videos" / "Películas y videos" / "Films et vidéos" no lugar de "Filmes"; tirar "Vídeos, em breve". Atualizar a busca do site (`v1/busca/indice.json`).
8. Publicar 1 e 2 antes de 3 a 7.

**Desfazer:** tirar a entrada do `CORPOS` e as linhas dos passos 3 e 4. A Filmoteca volta ao lugar de antes.
Mudança depois de publicada: gerar com outro número de versão (`V` no `gera.py`, nomes do css e do js, e `corpo-1.0.0-` dentro do js), por causa do cache.

## Endereços
`?t=` tipo, `m=` tema, `i=` idioma, `d=` duração, `a=` idade, `o=` onde toca, `f=` fonte, `q=` busca. `#tipo-serie`, `#colecao-historica`, `#id-do-título`. Exemplo: `?t=serie&i=pt`.

## Direitos
Player só onde a página de origem mostra licença livre, domínio público ou código de incorporação (ESO, USGS, NPS), com crédito embaixo. O vídeo vem do servidor de origem, sem pesar no nosso. O resto é link. Sem foto de terceiros: o cartão usa ícones nossos.

## O que não entrou
- NFB do Canadá: a página aberta só vendia cópia. PBS/NOVA: vários vídeos vencidos ou com limite por país.
- ARTE, DW e RTVE: a busca do ambiente recusou. UNESCO, Museu Goeldi, British Antarctic Survey e Cinemateca Brasileira: nada com endereço seguro. ICMBio não foi pesquisado nesta rodada.
- Vídeo nas Aldeias: não achamos endereço oficial aberto. Montado (RTP Play): só para Portugal.
- Cavernas e voo ainda têm só 6 títulos cada.
