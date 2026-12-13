# Passada de links (13/12/2026)

Os links e as correções de texto foram feitos no navegador, por script. O corpo no CMS não foi regravado: isso evita reenviar textos de cerca de 10 KB por língua e não atropela os outros assistentes que mexem nos mesmos itens.

## O que foi feito
- **`v1/links/links-perfis-1.0.0.js`**, carregado no rodapé de dois templates: Grandes exploradores (6b0837c0a87db1ef502abea0) e Destinos (6b0837c91c01a8c7356ac753).
  - **Auguste Piccard:** "Jacques Piccard" e "Don Walsh" viram links. Em EN, ES e FR entra também o botão "conheça Jacques, o filho". No PT, isso já estava no CMS.
  - **Bellingshausen:** a primeira menção a Lazarev vira link para /explorers/mikhail-lazarev.
  - **Balboa e Orellana:** a primeira menção a Pizarro vira link para /explorers/francisco-pizarro. Em Orellana, "Gonzalo Pizarro" é ignorado.
  - **Destino torres-strait:** "Vaz de Torres" vira link para /explorers/luis-vaz-de-torres.
  - **Sacadura Cabral, EN/ES/FR:** o alt, a legenda e o crédito da foto passam a descrever o busto de bronze. É o mesmo conteúdo de `backup-webflow/sacadura-busto-2026-12-13/*-novo.json`.
- **`v1/continentes/links-exploradores-1.0.3.js`:** a 1.0.2 mais Eratóstenes, Ptolomeu, Pei Xiu, Al-Idrisi, Piri Reis, Waldseemüller, Mercator, Pizarro e Torres, sempre na primeira menção. O rodapé da página 6b1ec11f324727c95a950283 passou da 1.0.2 para a 1.0.3.
- **Destino antarctic-peninsula (6b09550ed6b092df4b98e011):** "exploradores-que-passaram-por-aqui" foi refeito como a união das listas, nas 4 línguas. São 12 itens: os 10 de `bransfield-2026-12-13/peninsula-antes.json`, com Cook, mais Bransfield (6b1ee9526653390a4318f48b) e Palmer (6b1ee96e1f29302286e64dc6).

## Como desfazer
1. **Templates Grandes exploradores e Destinos:** apagar o último bloco do rodapé, que começa em "13/12 links-perfis 1.0.0".
2. **Rodapé da reportagem dos continentes:** trocar `links-exploradores-1.0.3.js` por `1.0.2`.
3. **Península:** voltar a lista de `peninsula-antes.json`, mais Bransfield e Palmer.
4. Depois de qualquer um dos passos, publicar só o espelho.

## Pendente
- **Gravar no CMS:** os mesmos links e a legenda de Sacadura, se o Alberto quiser o texto também no HTML do CMS, por SEO.
- **Nome do 2º avião no texto de Sacadura** ("Portugal" ou "Pátria"): outro assistente está corrigindo.
