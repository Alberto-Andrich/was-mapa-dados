# Grandes exploradores da home pelo Cloudflare (13/12/2026, 21h30)
Pedido do Alberto (20h47 e 21h14).

## Antes
A home tinha 136 cards fixos no HTML e o script gehomerodizio5 1.0.1 sorteava 5 entre eles. O CMS tem 194 exploradores, então 58 nunca apareciam.

## Agora
- Worker: rota nova `/v1/cms/exploradores-home-1.json?l=pt|en|es|fr`, com todos os exploradores publicados: s (slug), n (nome), k (kicker-do-card), r (resumo), f (foto-principal), cr (crédito tirado da primeira legenda do corpo). Cache de 10 min. Código em worker/index.js (backup anterior: backup-webflow/rodizio-destinos-2026-12-13/worker-index-antes-exploradores.js).
- Script de página da home gehomerodizio5 2.0.0 (hospedado no Worker, SRI). Sorteia 5 entre todos, monta os cards no mesmo formato. Foto: cópia leve WebP 480 do Worker (v1/leves); se faltar, 960; se faltar, a do CMS. Crédito: ge-creditos-1.0.0.json; se faltar, o do corpo.
- Se o Worker não responder em 3 s, volta ao sorteio antigo entre os cards do HTML.
- Fotos leves: as 55 que faltavam foram geradas pelo workflow novo .github/workflows/fotos-exploradores.yml (lista em ferramentas/fotos-leves/exploradores-lista.txt).

## Conferido no espelho
Home PT: total 194, 5 cards, Frederick Cook (um dos 58 que não apareciam) sorteado, fotos leves carregando. Créditos: os 194 têm crédito (136 do ge-creditos, os outros da legenda do corpo). A chave de cache do Worker para esta rota é "?c=2&l=" (trocada para atualizar).

## Pendente
Os 136 cards fixos continuam no HTML da home (escondidos). Tirá-los reduz o peso da página e o tráfego do Webflow, mas exige editar o bloco no Designer.

## Como desfazer
Na home, add_page_script gehomerodizio5 versão 1.0.1 e publicar só o espelho.

## Cards fixos removidos (13/12, 21h53)
O bloco .dw-cards com os 136 cards fixos (elemento b99f78a2-641e-b6d4-2107-edd7f0022b01) saiu da home. A gehomerodizio5 2.0.1 cria a caixa e monta os 5 cards pelo Worker; se o Worker falhar, a seção some. HTML da home publicado ficou com ~492 KB. Conferido no espelho: 5 cards, total 194.
Desfazer: restaurar um backup do site no Webflow (Designer > Backups) anterior a 13/12 21h50, ou remontar os cards a partir do CMS.
