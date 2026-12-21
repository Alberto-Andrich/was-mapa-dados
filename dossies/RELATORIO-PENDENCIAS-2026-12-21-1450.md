# Relatório do que falta, 21/12/2026, 14h50 (Brasília): fim do chat "WAS Inicial 68"

## Feito no chat 68 (nada publicado: o Worker está parado; o Alberto pediu às 13h44 para seguir a fila SEM publicar até assinar a Cloudflare)
- **Worker da Cloudflare parado desde 21/12 10h15.** Todos os builds falham. Causas: (1) o repo passou de 20 mil arquivos publicáveis (20.061); corrigido 13h12 com autorização: `backup-webflow` e `hemeroteca` no `.assetsignore` (16.922 arquivos; CLOUDFLARE.md atualizado). (2) Mesmo assim continua falhando em 0 s: muito provavelmente **acabaram os 3.000 minutos de build do mês** do plano gratuito (2.985 commits desde 1/12, ~2 min por build). Pendência **A25**: o Alberto vai assinar o **Workers Paid (US$ 5/mês: 6.000 min, 100 mil arquivos, 6 builds simultâneos)** quando estiver no computador, e ligar "Build watch paths" (v1/*, i18n/*, worker/*, wrangler.jsonc, _headers, .assetsignore).
- Efeito no espelho: as fotos de Galičica, Dwejra e Orheiul Vechi (chat 67) dão 404 até o Worker voltar.
- **Tema 1.1.36** pronto no repo (`v1/tema/tema-1.1.36.js`, sha384 base64 `jN/l4GsVP0raZcU7tCXS+9XXBTVJv4OZbwtDU2J7L5s0/y04YJ/+qMSosRSq2KLz`): (a) contraste do `.dw-small` no claro (#4f5761; 4,46 → ~5,5 sobre #e9e4d8); (b) traz o conteúdo dos 5 scripts pequenos do head (waslinkazul 1.0.5, wascards2e5col 1.1.7 — que também carrega livros-1.3.0 —, wasrolagemmelhorar 1.0.59 — que carrega fundo 1.0.1, melhorar 1.0.4, manter-posicao 1.0.0 e ajustes 1.0.50 —, wasradarabas 1.0.0, wasinuitcapa 1.0.0), com os mesmos ids de `<style>`. **Ainda não ativado.** Medição "antes" da home (2ª visita, cache): TTFB 1.871 ms, DCL 2.298 ms, load 2.782 ms, FCP 2.276 ms.
- **reCAPTCHA (C24) resolvida:** manter. Desligar só nas páginas sem formulário não é possível no Webflow (é tudo ou nada).
- **Europa, 7 destinos no CMS, gravados e conferidos iguais nas 4 línguas, SEM publicar e SEM Foto principal** (foto só no corpo e na home via FOTOW de `v1/home/destinos-atlas-1.0.6.js`): Larvotto/Mônaco (e71), Durmitor/Montenegro (e72), Jotunheimen/Noruega (e73), Schiermonnikoog/Países Baixos (e74), Białowieża/Polônia (e75), Lake District/Reino Unido (e76), Suíça Boêmia/República Tcheca (e77). Ids e fontes no `backup-webflow/destinos-europa-2026-12-20/LEIA.md`. `v1/alerta/destinos-paises.json` com mc, me, no, nl, pl, gb, cz.

## O que falta, por ordem da fila
1. **(rápida)** Depois das 17h40 de 21/12: conferir a 2ª rodada do Plantão (tarefa trig_01DfziCKBnMNU37YakTSShhn): rodou? gravou `ferramentas/plantao/propostas-2026-12-21-17h40*.json`? pediu aprovação? (dica 256: só conferir.)
2. **Quando o Worker voltar (depois da assinatura do Alberto):**
   a. Confirmar build `success` (`gh api .../commits/<sha>/check-runs`) e as fotos 200 (3 do chat 67 + 7 do chat 68).
   b. Tema 1.1.36: conferir no navegador o hash do arquivo do Worker (`8cdfe5e06b153f4ada65…` em hex); trocar no head do site `tema-1.1.35.js` → `tema-1.1.36.js` (set_site_freeform_code com o texto inteiro, backup antes); `remove_site_script` waslinkazul, wascards2e5col, wasrolagemmelhorar; `remove_page_script` na home wasradarabas e wasinuitcapa; publicar o espelho 2× (dica 163); medir a home "depois" (dica 262); conferir contraste em 2–3 destinos (claro e escuro, botão e localStorage). Desfazer: head de volta para 1.1.35 e reaplicar os 5 registros (versões acima).
   c. Rodapé da Home: `destinos-atlas-1.0.5.js` → `1.0.6.js`.
   d. Publicar só o espelho e conferir os 7 destinos novos (claro/escuro, EN/ES/FR 200). Atenção: estão sem Foto principal; ver se o topo da página de destino fica bem sem ela.
3. Quando o Alberto avisar que está no computador: **A25** (assinatura), **B20** (capa), **B23** (301 leva 5), **C18** (wasreportagenshome).
4. **Europa, seguir a fila** (próximo gerador **e78**): Romênia, Rússia (nível 4: modo alerta, e53.py), San Marino, Sérvia, Eslovênia, Espanha, Suécia, Suíça, Ucrânia (nível 4: modo alerta), Vaticano… Níveis dos EUA já levantados no fim do LEIA. Opcional: card de Białowieża nas Alternativas da página da Bielorrússia (versão nova do e53).
5. Resto da FILA-TRABALHO.md (Neste dia, exploradores dos Polos, Laços de aventura, Destaque do dia na home etc.).
6. Grande reportagem do Heinz Stücke (`ferramentas/reportagens/heinz-stucke-PROMPT.md`): por último.
- Sem prioridade: guia do Carnê ATA; widget no celular para aprovar o Plantão.

## Pendências com o Alberto (PENDENTES-ALBERTO.md)
- A25: assinar o Workers Paid (e ligar Build watch paths) quando estiver no computador. Ele já disse que vai assinar.
- B20, B23, C18: quando estiver no computador; ele avisa.
- Foto de Oleg e Sophie Bely: aguardar o Igor.
