# Capas cortadas dos destinos (13/12/2026)

Pedido do Alberto (15h00): a capa de Bwindi aparecia cortada, só com a testa e os olhos do gorila. Era pedido também auditar todas as capas.

## Feito
1. **Bwindi, foto nova:** "Gorila de montaña … DD 05.jpg", de Diego Delso, CC BY-SA 4.0. A cópia de 1600 px fica em `v1/leves-h/Gorila_de_monta_a__Gorilla_beringei_beringei___parque_nacion-f51e6237-1600.webp`, servida pelo Worker.
   - **CMS:** o campo `foto-principal` do item 6b0855176a23d1a0bcf7e118 foi trocado nas 4 línguas, com fileId 6b1ee61d737641af0304e4a4 e o alt em cada língua. Esse campo vale para cartões, listas e OG.
   - **Corpo:** o HTML do corpo no CMS não foi regravado. Ele ainda tem a foto antiga e o JSON-LD antigo. A página mostra a foto nova, o alt e a legenda nas 4 línguas por meio do script `was-capa-foco-js`, no rodapé do template Destinos (página 6b0837c91c01a8c7356ac753). Os corpos novos, prontos para gravar numa passada futura, estão em `bwindi-<locale>-corpo-novo.html`.
2. **Ponto de foco em 7 capas:** o mesmo script corrige a posição em que o assunto ficava fora do recorte largo. São tijuca, pico-da-neblina, ojos-del-salado, santorini, ometepe, bering-strait e kilimanjaro.
3. **Auditoria completa:** está em `backup-webflow/capas-cortadas-2026-12-13.md`.

## Backups
- `bwindi-<cmsLocaleId>.json`: os 4 itens antes da troca.
- `template-destinos-footer-antes.html`: o rodapé antes da primeira mudança.
- `template-destinos-footer-antes-v2.html`: o rodapé antes da segunda mudança, já com o mini-mapa v68 de outro fork.

## Como desfazer
1. No rodapé do template Destinos, apague o bloco `<!-- 13/12 capas … -->` e o `<script id="was-capa-foco-js">`.
2. Em Bwindi, volte o `foto-principal` das 4 línguas para fileId 6b0855176a23d1a0bcf7e113 (url e alt estão nos JSON de backup).
3. Publique só o espelho.
