# Backup antes do tema claro (13/12/2026)

Copia do que estava no Webflow (site 5c8fb586e1e6032286bcf1ef) antes de ligar o tema claro.
Nada aqui foi alterado pelo assistente: so leitura. Quem liga o tema e o coordenador, pondo UMA linha no HEAD do site.

## Como desfazer
Tirar a linha do tema do custom code do site (Site settings > Custom code > Head code):

    <script src="https://was-mapa-dados.albertoandrich.workers.dev/v1/tema/tema-1.0.0.js"></script>

e publicar. Mais nada muda: o tema nao mexe em classes, variaveis nem CMS do Webflow.
(O pedido original dizia "rodape"; a linha foi pensada para o HEAD, para nao piscar. Se tiver sido posta no rodape, tirar de la.)
Quem tiver escolhido um tema fica com a chave `wasTema` no localStorage; sem o script ela nao faz nada.

## Arquivos
- `site-head.html` / `site-footer.html`: custom code livre do site (head 18 015 car., footer 46 569 car.) em 13/12/2026 ~12h.
- `site-scripts.json`: scripts registrados aplicados ao site (15).
- `paginas-custom-code.md`: custom code das paginas-modelo inspecionadas (nao e alterado pelo tema).
- `estilos-cores.md`: inventario das cores fixas das classes dw-/ds-/eq- e das variaveis.

## 13/12 ~12h15 — aplicado no espelho
- Head do site (freeform): 2 linhas no topo (comentário + script tema-1.0.0.js). Resto do head conferido byte a byte igual ao backup (sha256 3910b314…).
- Tentativa de script registrado falhou (limite de 15 scripts). Ficou registrado sem uso o script "wastemaclaro" (não aplicado).
- Publicado só no espelho (was-mirror.webflow.io).
- Como desfazer: apagar as 2 primeiras linhas do head do site e publicar no espelho.

## 13/12 ~12h45 — tema 1.0.1 no espelho
- Backup do head antes da troca: `site-head-antes-1.0.1.html` (head com a linha 1.0.0).
- Head do site: as 2 primeiras linhas agora carregam `tema-1.0.1.js` pelo jsDelivr fixo no commit e7466313 (o resto do head igual).
- Publicado só no espelho.
- Como desfazer: trocar as 2 primeiras linhas do head pelas 2 primeiras de `site-head-antes-1.0.1.html` e publicar no espelho.
- Observação: /destinations, /explorers, /historic-expeditions, /aventureiros-e-exploradores, /sobre-a-was e /mundo-was não têm página índice (dão 404); as listagens reais são /guias-de-destino (já no tema claro) e as páginas /mundo-was/... de exploradores.

## 13/12/2026 ~12h45: tema 1.0.1 -> 1.0.2
- Backup do HEAD antes da troca: site-head-antes-1.0.2.html (2 primeiras linhas = estado com a 1.0.1; resto igual).
- Como desfazer: recolocar essas 2 linhas no topo do HEAD do site e publicar só o espelho.

## 13/12/2026 ~13h25: tema 1.0.2 -> 1.1.0 (fase 2)
- Backup: site-head-antes-1.1.0.html = as 2 primeiras linhas do HEAD antes da troca (o resto do HEAD não muda: bloco do menu Territórios, JSON-LD, foco das fotos v1/v2, fotos sem filete, mapa só ícone, fotos leves).
- Head do site: as 2 primeiras linhas agora carregam tema-1.1.0.js pelo Worker (jsDelivr recusa o repositório, > 50 MB).
- Como desfazer: trocar as 2 primeiras linhas do HEAD pelas de site-head-antes-1.1.0.html e publicar só o espelho.

## 13/12/2026 ~13h40: tema 1.1.0 -> 1.1.1
- Única mudança no HEAD: na linha 2, `tema-1.1.0.js` virou `tema-1.1.1.js` (comentário da linha 1 também diz 1.1.1).
- Como desfazer: voltar para `tema-1.1.0.js` (ou para as 2 linhas de site-head-antes-1.1.0.html, que voltam à 1.0.2) e publicar só o espelho.

## 13/12/2026 ~13h50: tema 1.1.1 -> 1.1.2
- Backup: site-head-antes-1.1.2.html (2 primeiras linhas do HEAD com a 1.1.1; o resto do HEAD não muda).
- Única mudança: `tema-1.1.1.js` -> `tema-1.1.2.js` (e o comentário da linha 1).
- Como desfazer: recolocar as 2 linhas de site-head-antes-1.1.2.html e publicar só o espelho.

## 13/12/2026 ~14h10: tema 1.1.2 -> 1.1.3
- Única mudança no HEAD: `tema-1.1.2.js` -> `tema-1.1.3.js` (e o comentário da linha 1). Backup das 2 linhas anteriores: site-head-antes-1.1.3.html.
- Como desfazer: recolocar as 2 linhas de site-head-antes-1.1.3.html e publicar só o espelho.

## 13/12/2026 ~14h10: tema 1.1.3 -> 1.1.4
- O que mudou: a janela "Ajude a melhorar" foi redesenhada, nos dois temas, e o botão sol/lua passou para a esquerda da barra.
- HEAD do site: só as 2 primeiras linhas mudaram (`tema-1.1.3.js` virou `tema-1.1.4.js`, e o comentário junto). Backup das 2 linhas de antes: `site-head-antes-1.1.4.html`.
- Como desfazer: recolocar no HEAD as 2 linhas de `site-head-antes-1.1.4.html` e publicar só o espelho.

## 13/12/2026 ~14h20: tema 1.1.4 -> 1.1.5
- Única mudança no HEAD: `tema-1.1.4.js` -> `tema-1.1.5.js` (e o comentário da linha 1).
- Backup das 2 linhas anteriores: `site-head-antes-1.1.5.html`.
- Como desfazer: recolocar essas 2 linhas no HEAD e publicar só o espelho.

## 13/12/2026 ~14h35: tema 1.1.5 -> 1.1.6 (teste)
- Única mudança no HEAD: `tema-1.1.5.js` -> `tema-1.1.6.js` (e o comentário da linha 1).
- Backup das 2 linhas anteriores: `site-head-antes-1.1.6.html`.
- Como desfazer: recolocar essas 2 linhas no HEAD e publicar só o espelho.

## 1.1.13 (13/12/2026, ~15h20)
- **O que mudou:** a 1.1.13 é igual à 1.1.12 e só acrescenta um carregador que injeta `v1/cards/cards-1.0.0.js` (Worker) em todas as páginas.
- **O que o cards faz:** se a cópia leve `/v1/leves/` de uma foto de card não existir, tenta o outro tamanho e depois volta ao original. Também mostra o crédito da foto como uma faixa de uma linha sobre a base da imagem.
- **Carga dupla:** fica impedida pelas travas `__wasCardsLoader` e `WASCARDS`.
- **HEAD:** só as 2 primeiras linhas foram trocadas, de 1.1.12 para 1.1.13. O resto ficou idêntico, conferido depois de gravar.
- **Publicação:** só no espelho, na tarefa 5b4345ab.
- **Conferido no espelho:** sem fotos quebradas na home, em /mundo-was/grandes-exploradores-polos (30 créditos em faixa), em /guias-de-destino e em /destinations/tikal.
- **Como desfazer:** trocar as 2 primeiras linhas do HEAD pelas de `site-head-antes-1.1.13.html` (volta à 1.1.12) e publicar só o espelho.
