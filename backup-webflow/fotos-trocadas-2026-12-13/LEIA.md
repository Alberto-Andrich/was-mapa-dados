# Fotos de abertura trocadas (13/12/2026)

As capas fracas apontadas na auditoria (`backup-webflow/capas-cortadas-2026-12-13.md`) foram trocadas por fotos livres de alta resolução, seguindo o padrão de fotos do Alberto.

| Destino | Item | Foto nova (Wikimedia Commons) | Autor e licença | Original |
|---|---|---|---|---|
| Floresta da Tijuca | 6b16679458273d45b9576a80 | Tijuca Mountains with Corcovado, the Highest, and Rio de Janeiro City Below.jpg | Donatas Dabravolskas, CC BY-SA 4.0 | 4131×2744 |
| Ometepe | 6b1eb5854346e4c7a4cd58e1 | Concepción (volcano). Conceptcion. Ometepe Island, Nicaragua 03.jpg | Ridiculopathy, CC0 | 4608×2128 |
| Estreito de Bering | 6b09b77c43430a9928f77a63 | Little Diomede Island 2018 Drone Photo.jpg | Walter Holt Rose, CC BY-SA 4.0 | 4000×2250 |
| Tortuguero | 6b1eb59149653eeccf2fa56d | Black sand beach - Tortuguero - Costa Rica (50900624428).jpg | Rômulo Gama Ferreira, CC BY 2.0 | 5472×3080 |

**Pico da Neblina:** a capa não foi trocada. O Commons não tem uma foto livre melhor do pico; as opções são menores ou mostram outros picos. Continua com o ajuste de foco.

## O que mudou
1. **`foto-principal`** (cartões, listas, OG): trocada nas 4 línguas, com o alt traduzido. Os fileIds novos são:
   - Tijuca: 6b1eeba36653390a431a19db
   - Ometepe: 6b1eeba36653390a431a19cb
   - Bering: 6b1eeba36653390a431a19d3
   - Tortuguero: 6b1eeba36653390a431a19d6
2. **Foto de abertura no corpo da página:** o corpo no CMS não foi regravado. O bloco inline `was-capa-foco-js` do rodapé do template Destinos (página 6b0837c91c01a8c7356ac753) foi trocado por `v1/capas/capa-foco-1.0.2.js` (a 1.0.1 ficou no ar alguns minutos; a 1.0.2 sobe o foco da Tijuca para o Cristo não ser cortado), servido pelo Worker. O script troca a foto, o alt e a legenda nas 4 línguas, mantém Bwindi e os pontos de foco anteriores e ajusta o foco das fotos novas.

## Backups
- `foto-principal-pt-antes.json`: campo `foto-principal` de PT antes da troca (fileId, url e alt). Nas outras línguas o fileId era o mesmo.
- `template-destinos-footer-antes.html`: o rodapé do template antes da mudança.

## Como desfazer
1. Cole `template-destinos-footer-antes.html` no rodapé do template Destinos.
2. Volte `foto-principal` dos 4 itens nas 4 línguas para o fileId e a url de `foto-principal-pt-antes.json`.
3. Publique só o espelho.

Nada foi apagado.
