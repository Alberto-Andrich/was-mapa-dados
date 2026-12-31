# Índice dos guias de destino: alarme falso (31/12/2026)
**Os links funcionam. Não há conserto a aplicar para a abertura.** Nada foi gravado no Webflow nem em v1/.

## Causa do alarme
- No CMS, 58 guias têm mesmo seções sem id: 28 nas 4 línguas e 30 só em en e es (`guias-sem-id-no-cms.json`, com o número de links por língua).
- A página-modelo Destinos carrega um script que cria esses ids ao abrir: `6b0f0c9170a277be5f588020_wasancoras-1.0.0.js`, no CDN do Webflow, de 01/12. O comentário dele cita "58 destinos".
- O teste anterior usou `v1/site/wasancoras-1.0.0.js`. Mesmo nome e versão, código diferente, feito para exploradores.

## Contagem (512 guias x 4 línguas, 18.472 links #; `teste.py`, saída em `resultado.txt`)
| | certo | sem alvo | seção errada |
|---|---|---|---|
| Só o CMS | 16.302 | 2.170 | 0 |
| Com o arquivo de v1/ (teste antigo) | 16.302 | 1.386 | 784 |
| **Com o arquivo que a página carrega** | **18.472** | **0** | **0** |

Os links que já tinham id continuam no mesmo elemento. Pares incertos: nenhum.
Rodar: `python3 teste.py /home/claude/backup-particular/destinos-itens-4-linguas-2026-12-31.json.gz`

## Saídas comparadas
- **Script novo:** desnecessário, repetiria o que já existe.
- **Fila no CMS:** regravaria 172 corpos (28 x 4 + 30 x 2) na véspera da abertura, sem ganho visível. Só vale depois, com calma, para não depender do script.
- **Recomendado: não mexer.**

## Cuidado
**Não trocar o wasancoras da página-modelo Destinos pela cópia de v1/ (`wasancorasw`):** 2.170 links quebrariam nesses 58 guias (1.386 sem alvo, 784 na seção errada).

## Opcional, só acabamento
Em 844 dos 2.170 links, o salto para com o título embaixo do menu fixo (70 px). O id fica no bloco de dentro da seção. O link chega à seção certa.
- `bloco-opcional-destinos-head.html`: uma linha de CSS que deixa esses links na mesma altura dos outros guias. Testado só aqui, em 1440 e 390 px.
- Aplicar: acrescentar ao fim do head da página-modelo Destinos (`6b0837c91c01a8c7356ac753`), sem trocar o que estiver lá; reler; publicar no espelho; abrir /destinations/banff-national-park e clicar em "O que fazer". Pode ir junto com `guias-abertura-2026-12-31`.
- Desfazer: apagar o bloco `was-dest-indice-1-0-0` e publicar.

## Conferido e deduzido
- **Conferido no espelho:** /en/destinations/aconcagua#historia parou em History; /destinations/banff-national-park#o-que-fazer parou em "O que fazer", com o título sob o menu. Os href do índice são os esperados. O código do script foi lido no endereço do CDN.
- **Conferido aqui, no Chrome:** a tabela acima. O gabarito é a ordem dos títulos; bateu em 16.166 de 16.166 links do índice que têm id próprio.
- **Deduzido:** os outros 56 guias no espelho (não abertos). `wasancoras-do-webflow.js` é transcrição do texto lido no navegador, com quebras de linha e acentos refeitos, não o arquivo baixado.
- **Visto e não resolvido:** abrir direto /destinations/banff-national-park#historia parou um pouco antes, no bloco "O que você pode ver aqui". Provável causa: esse bloco entra depois do salto e empurra a página. Não medi em outros guias.
