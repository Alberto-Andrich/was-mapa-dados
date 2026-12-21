# Reenquadrar fotos (ferramenta interna)

Pedido do Alberto (16/12/2026, 23h17): uma página escondida onde ele reenquadra qualquer foto do site, ajustando o zoom e a posição dentro do quadro real da foto, e o Claude lê esses valores e aplica.

## Como funciona

1. A página escondida `/reenquadrar` do espelho (was-mirror.webflow.io) carrega `reenquadrar-<versão>.js`. Ela não aparece no menu, tem `noindex` e fica fora do sitemap. No domínio oficial a ferramenta não faz nada (só funciona em `*.webflow.io`).
2. A página abre qualquer endereço do site num quadro (mesma origem), com o layout real. Larguras: "Este aparelho", Celular (390 px), Tablet (820 px), Computador (1440 px, reduzido para caber na tela).
3. Modo "Escolher foto": um toque numa foto (`img` ou imagem de fundo em CSS) abre o ajuste. Arrastar move a foto dentro do quadro; pinça, roda do mouse, a barra ou os botões − e + dão zoom (de 100% a 400%). A página mostra o resultado na própria foto; a parte que fica de fora aparece esmaecida em volta do quadro, com as linhas dos terços por cima.
4. Navegação (1.0.7, 20/12/2026): no modo "Escolher foto", um toque numa foto abre o ajuste; um toque num link sem foto leva à página, e botões, abas e menus do site funcionam. Botões ← e → no topo voltam e avançam. Quando a foto escolhida é também um link, o painel mostra "Abrir o link →". O modo "Navegar" continua (tudo passa direto, inclusive fotos com link).
5. "Salvar pedido" grava o pedido no formulário "Contato do Site" da própria página `/reenquadrar` (cópia da página "Reportar um erro"). O nome vem como "Reenquadrar /caminho" e a mensagem começa por `[REENQUADRAR v1]`, seguida de um JSON. Cada envio também gera o e-mail de aviso de formulário do Webflow.
6. O Claude lê os pedidos pela API do Webflow (formulário da página `/reenquadrar`) e aplica.

Página no Webflow: `6b234f508fadc3c8b11db4d3`. Formulário dela: `6b234f7f3e9fef888c324d7f` ("Contato do Site", página "Reenquadrar fotos"). Registro da criação: `backup-webflow/reenquadrar-2026-12-16/LEIA.md`.

Se o envio falhar, o pedido fica em "Pedidos" (lista guardada só no aparelho) com o botão "Copiar", para colar na conversa.

`/reenquadrar?teste=1`: não envia nada; mostra na tela o pedido que seria enviado.
`/reenquadrar?p=/mundo-was/auroras`: abre direto nesse endereço.

## O pedido (JSON)

- `pagina`, `busca`, `idioma`, `tela` (largura escolhida), `largura` (largura real da página no quadro, em px), `onde` (`aqui` = só neste lugar; `site` = em todo o site), `obs`.
- `elemento`: `tipo` (`img` ou `fundo`), `seletor` (caminho CSS até o elemento), `id`, `classes`, `alt`, `perto` (legenda ou título mais próximo, para identificar).
- `foto`: `url` (arquivo que estava na tela), `orig` (original, quando a foto é uma cópia leve), `px` (largura e altura reais do arquivo).
- `quadro`: largura e altura do quadro, em px.
- `antes`: ajuste e posição que a foto tinha (`object-fit`/`object-position` ou `background-size`/`background-position`).
- `depois`: `pos` (posição em %, como em `object-position`), `z` (zoom; 1 = a foto só cobre o quadro) e `recorte` (`[x0, y0, x1, y1]`, a parte da foto que aparece, em frações do arquivo de 0 a 1).

## Como aplicar

- Zoom 1: basta a posição. Para `img`: `object-fit: cover; object-position: <pos>`. Para fundo: `background-position: <pos>`.
- Zoom maior que 1, `img`, só com CSS: `object-fit: cover; object-position: X Y; transform-origin: X Y; transform: scale(z); clip-path: inset(Y·k  (1−X)·k  (1−Y)·k  X·k)`, com X e Y em frações e k = 1 − 1/z (inset em %). Serve em qualquer tamanho de quadro. Se a ampliação passar da resolução do arquivo, é melhor fazer um recorte novo a partir da foto original (lista de recortes avulsos) e trocar a foto.

## Versões

- 1.0.0 (16/12/2026): primeira versão.
- 1.0.1 (17/12/2026): a ferramenta e as camadas de ajuste levam a classe `tema-escuro`, que o script do tema deixa de lado (no tema claro ele repintava os botões e o painel); a dica "Toque na foto" fica embaixo, longe do menu do site.

Desfazer: deixar a página `/reenquadrar` como rascunho (sai do espelho na próxima publicação) ou tirar o script do rodapé dela. Nenhum arquivo do site depende desta ferramenta.
- 1.0.2 (20/12/2026): botão "Copiar todos" na lista de Pedidos (copia de uma vez os pedidos não enviados, para colar na conversa). O envio pelo formulário falha porque o formulário "Contato do Site" agora tem reCAPTCHA; enquanto isso, o caminho é "Copiar todos".
- 1.0.3 (20/12/2026): "Salvar pedido" abre uma confirmação dentro do painel, com "Só neste lugar / Em todo o site" e o reCAPTCHA do formulário ("Não sou um robô") para marcar; "Enviar pedido" manda. O aviso de salvo diz onde aplicar. Sem reCAPTCHA na página (ou em ?teste=1), envia direto.
- 1.0.4 (20/12/2026): a caixa "Não sou um robô" passa a aparecer por cima do painel (faltava z-index).
- 1.0.5 (20/12/2026): botão "Limpar lista" nos Pedidos (pede confirmação e avisa quantos ainda não foram enviados nem copiados). Os pedidos recebidos ficam registrados em backup-webflow/reenquadrar-pedidos/LOG.md.
- 1.0.6 (20/12/2026): tocar fora da foto que está em ajuste cancela o ajuste (pedido do Alberto 16h12).


## 1.0.8 (20/12/2026, 17h30)
No Chrome do Alberto a caixa "Não sou um robô" não aparecia. Agora a caixa acompanha o painel enquanto a confirmação está aberta, e há o botão "A caixa não apareceu? Guardar e copiar o pedido". Se a caixa não carregar visível em 5 s, isso acontece sozinho: o pedido vai para Pedidos (marcado como não enviado) e é copiado; o Alberto cola na conversa e o Claude registra em backup-webflow/reenquadrar-pedidos/LOG.md e aplica.


## 1.0.9 (20/12/2026, 17h45; pedidos do Alberto 17h29)
- Sem reCAPTCHA: "Salvar pedido" guarda o pedido em Pedidos e copia; o Alberto cola na conversa. O formulário deixa de ser usado (só em `?teste=1` a confirmação antiga aparece).
- Cada pedido tem × para apagar (para tirar os já mandados e copiar só os novos).
- Rotação de −15° a +15° (barra e botões ↺ ↻ de 0,5°), com zoom mínimo automático para não aparecer canto vazio. Só em fotos `<img>`. O pedido leva `depois.rot` (graus; + = sentido horário). Para aplicar: `transform: rotate(<rot>deg) scale(<z>)` com `transform-origin` = `depois.pos`, e o recorte com `overflow:hidden` no quadro (ou `clip-path`).

## 1.0.11 (21/12/2026, chat "WAS Inicial 64")
Alças tipo Lightroom na moldura da foto em ajuste, no lugar das duas barras (que ficam escondidas):
- **Bordas** (barrinha branca no meio de cada lado): arrastar para fora dá mais zoom, para dentro dá menos, sempre a partir do centro do quadro.
- **Quinas** (círculo azul com seta curva, por fora de cada canto): arrastar em volta da foto gira de −15° a +15°, com zoom mínimo automático. Só em fotos `<img>`; em fundo CSS as quinas não aparecem.
- Continuam: arrastar o miolo move; pinça e roda dão zoom; botões − + ↺ ↻ para ajuste fino; números no painel. O pedido (JSON) não mudou.
- Conferido no espelho (02h03): alças das bordas dão zoom (138%), quinas giram (+12,7°); Cancelar volta ao original. Ferramenta só no tema escuro (classe tema-escuro).
