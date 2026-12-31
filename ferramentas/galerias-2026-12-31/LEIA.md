# Galerias de Fotos: título no claro e grade larga demais (31/12/2026)
**APLICADA e no OFICIAL desde 31/12/2026, 13h23 (Conta 2). O que segue foi escrito antes.**

Página 64deae254b5dc28b31804266: /content/photo-galleries (pt, en, es, fr). PREPARADO, nada aplicado.

## Causa
- **Título branco no claro.** O tema (`v1/tema/tema-1.1.47.js`, função `info`) trata como foto toda caixa com imagem em `::before` e não mexe no texto dela. O ícone vermelho da `.pg-galeria-titlediv` é um `::before` com imagem, posto por `icones-cabecalho-1.0.0.css` a partir de 768 px. Por isso o título fica branco em página aberta com 768 px ou mais, e escuro no celular.
- **Rolagem para o lado.** A partir de 992 px a grade passa cerca de 8 px de cada lado. Acontece também em 1440 e 1920, não só em 1040. Em 500, 768 e 991 não acontece. A regra exata está no CSS do Webflow, que não foi lido.

## Conserto
`galerias.css`: bloco `<style>` pronto, com as tags. O título fica #1a1d21 só no claro; a partir de 992 px, a caixa da grade ganha 8 px de cada lado e corta a sobra invisível.

## Onde colar
Webflow, configurações da página Galerias de Fotos, código do **head da própria página**, DEPOIS da linha de `galerias-indice-cedo` que já está lá (manter essa linha). Não pôr no head do site. Publicar só o espelho.

## Desfazer
Apagar o bloco `was-galerias-1` do head da página e publicar o espelho.

## Conferido
- No espelho, sem o conserto, tema claro: 500, 768, 991, 992, 1040, 1100, 1440 e 1920 px (pt ou en).
- Numa réplica local (não é cópia da página), com o tema 1.1.47 e o CSS dos ícones verdadeiros, em 390, 500, 768, 1040 e 1440 px, claro e escuro: a réplica repete os dois defeitos; com o bloco, o título fica escuro no claro e branco no escuro, e em 1040 e 1440 não há rolagem nem cartão cortado.

## Só dedução
- O CSS da grade na réplica foi suposto, em duas montagens, para bater com as medidas do espelho. O efeito na página real só se confirma depois de colar.
- Em 1440 cada cartão deve ficar uns 3 px mais estreito e deixa de ser cortado nas bordas. O resto não muda.

## Conferir depois de colar
Espelho em 1040 e 1440 (claro e escuro), 768 e 500; pt e en: título legível, sem barra de rolagem embaixo, cartões das pontas inteiros.

## Aplicado (31/12)
A 1.0.0 consertou o título, mas a rolagem ficou: a caixa da lista também passava da tela. A 1.0.1 limita a caixa a 100%. Cópia do código anterior: `backup-webflow/galerias-2026-12-31/head-antes.html`.
