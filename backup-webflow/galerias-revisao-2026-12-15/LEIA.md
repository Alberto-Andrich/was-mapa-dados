# Revisão das galerias — 15/12/2026 (20h30–20h55)

Feito (só espelho):
1. Modelo "Galerias de Fotos": título "Mais sobre este lugar" → "Mais sobre este tema" (EN More on this topic, ES Más sobre este tema, FR Plus sur ce thème). Desfazer: set_text no elemento 840112e3-08bd-baca-fb42-1891bd819859 + traduções.
2. Estilo CPG-GALERIAS-SobreOAutor-LinkSobreOAutor-TXT: removida a linha vertical (border-left 1px solid @swatch_88b9a768). Desfazer: recolocar essas 3 propriedades.
3. ajustes 1.0.38 (painel de texto sem o deslocamento de 450 px). Ver v1/ajustes/LEIA.md.
4. Tags: 68 variantes de 17 galerias (PT, EN, ES, FR) — sem ponto final, sem repetições; no PT, maiúsculas só em nomes próprios e sem tags em inglês. Antes: tags-antes.json.
5. Títulos em PT (name, nome-da-galeria, nome-curto-destaque) de 13 galerias: caixa de frase, Onça-pintada, Patagônia, Aconcágua, Extremo Oriente Russo, Adventure Sports Fair. Antes: titulos-antes.json.

Conferido por amostragem (4 galerias, larguras 1024/1288/1440): 0 buracos no mosaico, painel no lugar, linha removida, títulos novos.

Pendências anotadas:
- Huni Kuin (rascunho): faltam as versões EN e ES; a FR está em português.
- Marrakech (rascunho, sem fotos): tags em PT e FR ruins; não mexido.
- Campo "a galeria tem fotos de vários fotógrafos" está "sim" em 17 galerias de um fotógrafo só (não muda a página hoje).
- Galerias antigas carregam as fotos em tamanho cheio (lentas); falta gerar miniaturas de 960 px para elas, como na de astrofotografia.
