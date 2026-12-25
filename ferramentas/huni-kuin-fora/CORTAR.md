# Reportagem Huni Kuin fora do ar por enquanto (25/12/2026)

Pedido do Alberto: a reportagem precisa ser mais bem trabalhada. Nada foi apagado, publicado nem mexido no Webflow. Site `5c8fb586e1e6032286bcf1ef`.
Sai o que **leva** à reportagem. Fica toda menção ao povo Huni Kuin em outros textos, sem link.

## 1. Arquivos: antigo, novo, onde trocar

Base: `https://was-mapa-dados.albertoandrich.workers.dev/v1/`. Os novos têm de responder no Worker antes da troca.

| Antigo | Novo | Onde trocar | Desfazer |
|---|---|---|---|
| `v1/menu/menu-3.55.js` | `v1/menu/menu-3.56.js` | Webflow, rodapé do **site todo**: só o número | voltar a 3.55 |
| `v1/teaser/teaser-3.1.17.js` e `.css` | `v1/teaser/teaser-3.1.18.js` e `.css` | no código: `node ferramentas/teaser/porteiro_html.mjs 3.1.18` (regrava `worker/teaser-html.js`; ensaiado numa cópia: só muda o número da versão) | o mesmo comando com 3.1.17 |
| `ferramentas/teaser/head-3.1.17.html`, `footer-3.1.17.html` | os mesmos em 3.1.18 | o comando acima os lê. Se a página teaser do Webflow (`6b15ef3fdbe4e1135bc47fc2`) ainda carregar 3.1.17, trocar lá também | 3.1.17 |
| `v1/home/wasreportagenshome-1.1.9.js` | `v1/home/wasreportagenshome-1.1.10.js` | **nada a trocar**: saiu da home em 21/12. Fica pronta para o caso de voltar | 1.1.9 |
| `worker/porteiro.js` | parte 2 | no código | parte 2 |

Todos saem de `ferramentas/huni-kuin-fora/gerar.py`, que não sobrescreve arquivo.
**"Mais de 25 reportagens" continua verdade:** eram 27 no índice da busca; ficam **26**. O carrossel do teaser também passa de 27 para 26. Não há folga: se mais uma sair do ar, a frase tem de mudar.

## 2. Porteiro: mandar os endereços para a lista

Destino: `/world/expeditions` ("Expedições: grandes reportagens de aventura da WAS"), na mesma língua. O site não tem página só com a lista de todas as reportagens; esta é a mais próxima e era a "mãe" da matéria.
Desvio 302 (provisório), para `/world/huni-kuin` e o antigo `/mundo-was/huni-kuin`, em pt, en, es e fr. Vale depois da abertura e já hoje para quem entra pelo link secreto. Quem vê o teaser continua no teaser.

São 4 trocas em `worker/porteiro.js`. Cada "antes" aparece uma vez só.

<!-- troca 1 -->
**Troca 1**, depois do bloco de apoio. Antes:
```js
const semApoio = p => { const m = p.match(APOIO); return m ? vai((m[1] || '') + '/about/meet-the-was', 302, { 'cache-control': 'no-store' }) : null; };
```
Depois:
```js
const semApoio = p => { const m = p.match(APOIO); return m ? vai((m[1] || '') + '/about/meet-the-was', 302, { 'cache-control': 'no-store' }) : null; };

// 25/12/2026, pedido do Alberto: reportagem Huni Kuin fora do ar até ser refeita; quem chega nela vai para Expedições. Desfazer: ferramentas/huni-kuin-fora/CORTAR.md
const FORA = /^(\/(?:en|es|fr))?\/(?:world|mundo-was)\/huni-kuin\/?$/;
const semFora = p => { const m = p.match(FORA); return m ? vai((m[1] || '') + '/world/expeditions', 302, { 'cache-control': 'no-store' }) : null; };
```

<!-- troca 2 -->
**Troca 2**, mapa do site. Antes:
```js
return VAZIA.test(p) || APOIO.test(p) ? '' : b;
```
Depois:
```js
return VAZIA.test(p) || APOIO.test(p) || FORA.test(p) ? '' : b;
```

<!-- troca 3 -->
**Troca 3**, depois da abertura. Antes:
```js
return semApoio(p) || semVazia(p) || completa(
```
Depois:
```js
return semApoio(p) || semFora(p) || semVazia(p) || completa(
```

<!-- troca 4 -->
**Troca 4**, link secreto. Antes:
```js
const d = semApoio(p) || semVazia(p); if (d) return d;
```
Depois:
```js
const d = semApoio(p) || semFora(p) || semVazia(p); if (d) return d;
```

**Teste:** `node ferramentas/huni-kuin-fora/teste_porteiro.mjs` (serve antes e depois de aplicar; lê as trocas deste arquivo e não precisa da chave real).
**Desfazer:** voltar cada "depois" ao "antes".

## 3. O que mudar no Webflow e no CMS

**a) Reportagem**, página `6b089d97bf3aaccfd8d4bc4a`: rascunho (feito pela conversa principal). O corpo não muda.

**b) Expedições**, página `64deae254b5dc28b3180425e` (/world/expeditions).
- Cartão da reportagem: **ocultar** (visibilidade desligada, sem apagar). Achar pelo link `/mundo-was/huni-kuin` ou `/world/huni-kuin`, ou pela foto do barco comprido de madeira no rio Jordão. O corpo da página não está no repositório: ver se sobra vão na grade e se algum texto diz quantas expedições há ou apresenta esta.
- Descrição para buscadores:

| Língua | Hoje | Trocar por |
|---|---|---|
| pt | Expedições que a World Adventure Society fez, apoiou ou registrou: O Salto em Svalbard, Brejões na Bahia e Huni Kuin no Acre, com mapas, fotos e linha do tempo. | Expedições que a World Adventure Society fez, apoiou ou registrou: O Salto em Svalbard e Brejões na Bahia, com mapas, fotos e linha do tempo. |
| en | Expeditions the World Adventure Society carried out, supported or recorded: O Salto in Svalbard, Brejões in Bahia and Huni Kuin in Acre, with maps and photos. | Expeditions the World Adventure Society carried out, supported or recorded: O Salto in Svalbard and Brejões in Bahia, with maps and photos. |
| es | Las expediciones que la World Adventure Society realizó, apoyó o registró: O Salto en Svalbard, Brejões en Bahía y Huni Kuin en Acre, con mapas y fotos. | Las expediciones que la World Adventure Society realizó, apoyó o registró: O Salto en Svalbard y Brejões en Bahía, con mapas y fotos. |
| fr | Les expéditions menées, soutenues ou filmées par la World Adventure Society : O Salto au Svalbard, Brejões à Bahia et Huni Kuin en Acre, cartes et photos. | Les expéditions menées, soutenues ou filmées par la World Adventure Society : O Salto au Svalbard et Brejões à Bahia, cartes et photos. |

  A descrição de compartilhamento em português não cita a reportagem (cópia de 22/12). Conferir en, es e fr.
- Se a página tiver dados estruturados com a lista das reportagens, tirar só o item desta.

**c) Livro Una Isi Kayawa** (/indicacoes-de-literatura/una-isi-kayawa, coleção `64deae254b5dc28b318043cb`): título, resumo e texto **ficam**. Só se houver link para a reportagem, nas 4 línguas: `<a href=".../huni-kuin">texto</a>` vira `texto`. Uma frase que só convida ("Leia a reportagem...") sai inteira.

**d) Procurar `huni-kuin` no CMS**, 4 línguas, para achar links que o repositório não mostra: Livros (`64deae254b5dc28b318043cb`), Aventureiros (`64deae254b5dc28b3180428d`, começar por Max Fercondini), Grandes exploradores (`6b0837c0a87db1ef502abe95`), Destinos (`6b0837c81c01a8c7356ac72e`), Galerias (`64deae254b5dc28b318043cd`) e Conteúdo Geral. Regra: fica o texto, sai o link. No perfil do Alberto, a cópia de 23/12 não tem link para ela.

**e) Galeria `huni-kuin-rio-jordao`**: já é rascunho. Deixar.

**f) Depois de publicar o espelho, a busca.** `v1/busca/indice.json` é refeito por robô; não editar. Com a página em rascunho ela sai sozinha, mas só quando for relida, em até 7 dias. Para sair na hora: Actions > "Índice da busca" > `forcar` = `/world/huni-kuin,/world/expeditions`. Se rodar antes da publicação, a página fica.

**g) Página de revisão do Alberto** (`ferramentas/revisao-pagina/paginas.json`, linha 84): cita a reportagem. Não é pública no site; tirar a linha quando ela for refeita.

## 4. Olhado e deixado como está

| Onde | O que tem | Por que fica |
|---|---|---|
| `mini-mapa-v138`, `mini-mapa-destinos-v83` | o mapa da reportagem | só aparece em página com o final `huni-kuin`; serve para quando ela voltar |
| os mesmos | ponto "Jordão (Acre)" em outro mapa: o episódio do Sobre as Asas | menção legítima, sem link |
| `mini-mapa-reportagens-v2.js` | um comentário de código | não aparece |
| `v1/literatura/busca-assunto-indice.json` | "huni kuin" como palavra do assunto povos indígenas, e o livro | faz achar livros, não a reportagem |
| `v1/livros/wasmos47.json` | 2 fotos da matéria (`hk-t492`, `hk-t556`) no mosaico do livro | não leva à reportagem. **Decisão do Alberto:** são imagens do Sobre as Asas, com o direito ainda a confirmar |
| `waslegendas`, `wascredcards-12`, `i18n/legendas` | créditos e legendas das fotos | só servem à própria página e às fotos |
| `lacos-1.0.5.js` | Max Fercondini e o Sobre as Asas | menção legítima, sem link |
| `v1/tema/tema-1.0.2.js` | o endereço numa lista antiga | fora de uso (hoje 1.1.37) |
| `v1/leves/*hk-*` | fotos leves da matéria | nada aponta para elas além do que está aqui |

Sem nenhuma referência: `worker/teaser-html.js`, rodízio das capas 2.3.0, `destaques`, contagens, mapa da aventura v100 e seus JSON, linha do tempo, Neste dia, wascontinue e suas sugestões, listas. Na home e em Territórios (cópias de 24/12), também nada.

## 5. Testado

Resultado em 25/12/2026:
- Porteiro: 75 de 75. Os 8 endereços (com e sem barra ou parâmetro) vão para Expedições; 24.540 pedidos iguais antes e depois, cobrindo todas as páginas do índice nas 4 línguas; o ensaio antigo segue 44 de 44.
- Teaser 3.1.18, 4 línguas, 390 e 1440: 26 cartões, contagem regressiva com números, nenhum erro de script, nenhuma referência nem foto da reportagem pedida.
- Menu 3.56, 390 e 1440: pt claro e escuro; en, es e fr só no claro. Histórias com 10, 11 e 7 itens, sem vão, sem rolagem lateral, sem erro. Capturas olhadas.
- Repetir: `python3 -B ferramentas/huni-kuin-fora/teste_tela.py <pasta das capturas>`.

## 6. NÃO testado

- Nada foi visto no site nem no espelho, e nenhuma página do Webflow ou item do CMS foi lido. "Versão em uso" é a mais alta de cada família no repositório: confirmar no rodapé antes de trocar.
- No teste, a barra do menu no tema claro sai clara com letras brancas, igual no 3.55: a página de teste não tem o cabeçalho escuro do Webflow. O contraste da barra tem de ser visto no espelho.
- O robô da busca não foi rodado; o que está em 3f vem da leitura do código.
- `wassugestao` ("Sugestão para você" no menu) guarda no navegador do visitante o que ele leu. Quem já testou o site pode ainda ver o cartão da reportagem por alguns dias; o clique cai em Expedições no domínio oficial e em página não encontrada no espelho. Visitante novo não vê.
- O espelho não passa pelo porteiro: lá o endereço dá página não encontrada.

## 7. Ordem

1. Enviar ao git os arquivos novos, o porteiro com as 4 trocas e o `worker/teaser-html.js` regravado.
2. Esperar o Worker responder os arquivos novos.
3. Webflow: rascunho (3a), Expedições (3b), CMS (3c e 3d), menu 3.56. Publicar o espelho uma vez.
4. Busca (3f). Olhar no espelho: menu, Expedições e o livro, claro e escuro.

**Para a reportagem voltar:** publicar a página, reexibir o cartão, voltar as descrições, desfazer o porteiro e fazer versões novas de menu e teaser a partir das que estiverem em uso, com a linha de volta (voltar o número só serve se nada mais tiver mudado). Antes, confirmar o direito das imagens.
