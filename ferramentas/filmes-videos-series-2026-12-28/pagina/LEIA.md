# Filmes, séries e vídeos 1.1.0 (28/12/2026)
A 1.0.0 já está em `v1/filmes/catalogo/` e no `CORPOS` do Worker. A 1.1.0 está pronta e **não publicada**. Novidade: imagem em cada cartão, pedido do Alberto.

- 215 títulos: 59 séries, 105 filmes, 51 vídeos; 79 com áudio em português; 12 tocam no portal, só depois do clique.
- **Imagens:** 164 cartões já saem com foto (os arquivos leves já existem). 16 têm foto escolhida e esperam o robô (`../lista-leves-2.txt`); até lá mostram o cartão colorido. 35 seguem com o cartão colorido, porque não achamos foto livre que combine.
- **Época** (pedido do Alberto): a imagem segue a época do filme. Filme antigo em preto e branco pede foto da época, também em preto e branco; filme de hoje, foto atual. Nunca tirar a cor de foto nova. Filme sobre o passado pode usar imagem do passado. Em `imagens.json`: `ano_filme`, `ano_foto` e `epoca`; as que saíram estão em `retiradas_por_epoca`. Muitas fotos ainda estão sem ano: ler na página do Commons. Totais sempre em `relatorio.txt`.
- **Nenhum vídeo foi tocado.** O ambiente não chega a esses sites. Abrir uma amostra no Brasil: os 15 de "Para começar", os 12 que tocam aqui e alguns da RTP Play.

## Arquivos
- `../imagens.json`: a escolha. Por título: tipo (A = o próprio filme, missão, lugar, bicho ou pessoa; B = mesmo assunto, com a etiqueta "Imagem ilustrativa"), arquivo, crédito, licença, página, alt nas 4 línguas, posição do corte, anos, `visto`.
- `../lista-leves.txt`: 34 nomes do Commons; o robô já entregou todos.
- `../lista-leves-2.txt`: 16 nomes novos, ainda por pedir ao robô.
- `../consultas-commons.txt`: buscas prontas para os sem foto, com as de época no fim.
- `../PEDIDOS-DE-IMAGEM.md`: um texto pronto por emissora, com os títulos dela. Sai de `python3 -B ../pedidos.py`. Nada foi enviado.

## Gerar e conferir
`python3 -B gera.py` refaz `catalogo-2.json`, os 4 corpos, as 4 cabeças e `relatorio.txt`. `python3 -B testa.py` confere com o Chrome local (4 línguas, claro e escuro, 390 e 1280, foto que falha, espelho e sem script; telas em `/tmp/filmes/`; leva uns 5 minutos, rodar com prazo de 10).
- A foto só entra se o arquivo leve existir em `v1/` **e** se `visto` for `true`. O gerador lista o que falta.
- Título novo ou texto da noite: `dados/novos-*.txt`. Tradução do catálogo da tarde: `dados/existentes-*.txt`. Idioma, legenda, player, fonte e títulos liberados: `dados/ajustes.py`. Rótulos e tradução dos créditos: `textos.py`.
- Tirar um título com link quebrado: pôr `conferir=motivo` no fim da linha `@` (novos) ou `"conferir": true` no `catalogo.json`, e gerar de novo.

## Publicar a 1.1.0
1. (Pode ficar para depois.) Somar as linhas de `../lista-leves-2.txt` ao fim de `ferramentas/fotos-leves/commons-capas-2.txt` e esperar o robô `fotos-leves.yml`, que cria `v1/leves-h/...-1600.webp` e `-800.webp`.
2. Quando chegarem, `gera.py` já as põe: foram vistas em miniatura e estão com `"visto": true`. **Olhar os 16 cartões** nas telas e acertar `posicao` se o corte ficar ruim. Uma versão já publicada não se refaz: usar o número seguinte.
3. `python3 -B gera.py` e `python3 -B testa.py`, os dois sem erro.
4. Copiar para `v1/filmes/catalogo/`: `corpo-1.1.0-pt.html`, `-en`, `-es`, `-fr`, `filmes-1.1.0.css`, `filmes-1.1.0.js`. Os da 1.0.0 ficam.
5. `worker/corpos.js`: em `'/content/film-library'`, trocar `corpo-1.0.0-` por `corpo-1.1.0-`.
6. Webflow, página film-library: no head, `filmes-1.0.0.css` vira `filmes-1.1.0.css`; no rodapé, `filmes-1.0.0.js` vira `filmes-1.1.0.js`. Fazer logo depois do passo 5: corpo novo com css velho mostra as fotos sem quadro.
7. Conferir no ar em pt e em mais uma língua, claro e escuro, no celular.

**Desfazer:** voltar os três nomes para 1.0.0.
Mudança depois de publicada: outro número (`V` no `gera.py`, nomes do css e do js, `corpo-1.1.0-` dentro do js e do `testa.py`), por causa do cache.

## Achar foto para os 35 que faltam
1. Pôr um terço das linhas de `../consultas-commons.txt` em `ferramentas/buscar-commons/consultas.txt` (o robô tem 15 minutos), esperar, olhar as miniaturas e repetir com o resto.
2. Pôr a escolhida em `../imagens.json`, com os mesmos campos, e o nome em `../lista-leves-2.txt`. Não repetir foto: o gerador acusa.

## Endereços
`?t=` tipo, `m=` tema, `i=` idioma, `d=` duração, `a=` idade, `o=` onde toca, `f=` fonte, `q=` busca. `#tipo-serie`, `#colecao-historica`, `#id-do-título`. Exemplo: `?t=serie&i=pt`.

## Direitos
Player só onde a página de origem mostra licença livre, domínio público ou código de incorporação (ESO, USGS, NPS), com crédito embaixo. O resto é link. Nenhum cartaz, tela ou miniatura de emissora foi copiado.
Fotos: só Wikimedia Commons, com autor, licença e link no cartão. **As páginas do Commons não foram abertas**: autor e licença vêm do que o repositório já guardava e, nas 16 novas, da resposta do robô de busca.

## O que não entrou
- NFB do Canadá: a página aberta só vendia cópia. PBS/NOVA: vários vídeos vencidos ou com limite por país.
- ARTE, DW e RTVE: a busca do ambiente recusou. UNESCO, Museu Goeldi, British Antarctic Survey e Cinemateca Brasileira: nada com endereço seguro. ICMBio não foi pesquisado nesta rodada.
- Vídeo nas Aldeias: não achamos endereço oficial aberto. Montado (RTP Play): só para Portugal.
- Cavernas e voo ainda têm só 6 títulos cada.
