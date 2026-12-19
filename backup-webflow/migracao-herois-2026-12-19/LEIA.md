# Migração de nain-singh-and-kintup e susi-and-chuma (19/12/2026, 00h06–00h13, chat WAS Inicial 26)

Aprovada pelo Alberto (pergunta 18, chat 23). Perfis antigos DESPUBLICADOS nas 4 línguas com `unpublish_collection_items` (voltam a rascunho; nada apagado): nain-singh-and-kintup (6b1eeed777f1448270b173c3) e susi-and-chuma (6b1eee7777f1448270b15515). O Webflow aceitou de primeira: nenhum item publicado referenciava os dois.
Perfis novos (já existiam desde 18/12): nain-singh 6b25b3bb72636522a6d5c9ca, kintup 6b25b3bb72636522a6d5c9cc, james-chuma 6b25b9a63abb966013ec3404, abdullah-susi 6b25b9a63abb966013ec3406.
Fotos de seção: os itens antigos não tinham o campo `fotos-das-secoes` (conferido pela API); nada a copiar.

## O que mudou (Worker, commit e697d42)
1. `v1/herois/herois.json`: cada perfil conjunto virou 2 entradas (James Chuma 1861–1882, Abdullah Susi 1858–1891, Nain Singh 1830–1882, Kintup 1880–1884; anos do kicker de cada perfil).
2. `v1/home/destaques-1.0.0.json`: os slugs antigos viraram os dois novos.
3. `v1/busca/indice.json`: tiradas as 2 entradas antigas (as 4 novas já estavam).
4. `v1/links/grupos.json` (ligador): "Susi e Chuma" (e variações, 4 línguas) -> /explorers/james-chuma; "Nain Singh e Kintup" -> /explorers/nain-singh.
5. `ferramentas/migrar_duplas/migrar.py`: os 2 pares somados (rodado: nada mais nos dados do Worker usava os slugs antigos).
6. `v1/ajustes/ajustes-1.0.48.js` = 1.0.47 + troca no navegador dos links para os 2 slugs antigos (o texto do link decide). Carregador `wasrolagemmelhorar` 1.0.56 -> 1.0.57 (00h12).
7. Espelho publicado às 00h12 (publishTaskId 5a9171e2-6926-406f-bbae-02eb795a196e).

## Falta (Alberto)
Somar ao Tutorial 301 (dossiê, seção 6): /explorers/nain-singh-and-kintup -> /explorers/nain-singh e /explorers/susi-and-chuma -> /explorers/james-chuma, com /en, /es e /fr (8 linhas).

## Desfazer
- Itens antigos: isDraft false nas 4 línguas e publicar o espelho.
- Carregador: voltar `wasrolagemmelhorar` para 1.0.56.
- Worker: git revert e697d42.

## Conferência (00h14)
- /explorers/susi-and-chuma e /explorers/nain-singh-and-kintup dão 404; james-chuma e kintup dão 200.
- Heróis Invisíveis: "Guias, intérpretes e navegadores nativos (10)" com James Chuma, Abdullah Susi, Nain Singh e Kintup (foto, resumo, link); conferido no tema escuro e no claro escolhido no botão.
- Perfil de Abdullah Susi: "Susi e Chuma" liga a /explorers/james-chuma; nenhum link antigo; ajustes 1.0.48 ativo; carregador 1.0.57 no HTML.
