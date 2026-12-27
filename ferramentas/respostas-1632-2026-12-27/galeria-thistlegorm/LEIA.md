# Galeria do Thistlegorm: 7 fotos reais, sem nada novo no Webflow (27/12/2026)
**Nada foi aplicado.** `folha.jpg` mostra cada foto que sai e a que entra.

**Como funciona:** é o caminho da galeria do Léo Papini. As fotos ficam no Worker e entram pelo texto da galeria. A do Léo traz as 30 assim; aqui só as 7 novas, porque as 18 boas já estão no CMS com título, legenda e crédito. O script `galeria-corpo-1.2.0.js` põe cada uma no lugar da que saiu, antes de o modelo montar o mosaico. **Continuam 25, na mesma ordem.** Não é preciso criar item na coleção Fotos.

## Aplicar, nesta ordem
1. Copiar e subir:
```
G=ferramentas/respostas-1632-2026-12-27/galeria-thistlegorm
cp -n $G/v1/leves-h/*.webp v1/leves-h/
cp -n $G/v1/site/*.js v1/site/
bash ferramentas/cms/espera-worker.sh
```
2. **Porteiro**, imagem de compartilhamento: em `worker/porteiro.js`, na lista `CAPA_GALERIA`, acrescentar
   `'thistlegorm': 'https://was-mapa-dados.albertoandrich.workers.dev/v1/leves-h/Descendiendo_al_Thistlegorm-cor-was-1600.webp'`
3. Esperar 200 em `v1/site/galeria-corpo-1.2.0.js` e nos `thistlegorm-mer-rouge-1-` e `-5-recorte-was-800/1600.webp`. **Sem isso, não gravar:** a galeria ficaria com 18 fotos.
4. **Conferir no CMS os 7 itens que saem da lista.** Deduzi a posição pela ordem dos arquivos; os nomes dentro dos itens eu não vi.

| Sai | Item | Foto que deve estar nele |
|---|---|---|
| 1 | `6b10d9ab793e3b4291367084` | `gal-01`, mergulhadores sobre o casco (capa de hoje) |
| 9 | `...70ac` | `gal-09`, peça com roda na areia |
| 14 | `...70c5` | `gal-14`, cardume vermelho |
| 17 | `...70d4` | `gal-17`, moto e mergulhador com lanterna |
| 18 | `...70d9` | `gal-18`, motos empilhadas |
| 22 | `...70ed` | `gal-22`, caminhão entre peixes |
| 23 | `...70f2` | `gal-23`, caminhão de lado e peça vermelha |

5. "CMS gravar" com `ferramentas/cms/fila/galeria-thistlegorm-1.json`: teste, depois gravar. Nas 4 línguas muda: a lista de fotos (18), o texto, o copyright e as 3 capas, que ficam **vazias**, como na do Léo.
6. **Capa no índice e na Home** (as duas versões novas já existiam no git, de hoje cedo):

| Página | Sai | Entra | integrity |
|---|---|---|---|
| Galerias de fotos, cabeçalho | `galerias-indice-cedo-1.1.0.js` | `1.2.0` | `sha384-Jt5gVAhapprUw1/H0uQaDTMhi+ESE2/yaxLkYkncv7S8S7GBIU6UUt8/FY2namqm` |
| Home, rodapé | `home-galerias-1.0.3.js` | `1.0.4` | `sha384-9GwGLToqAFfwlogrSFHxdjdfM7ysatv87Hy3b+uHRc+6YaPNQuB7sZMups1IZzjF` |

   Os passos 5 e 6 vão na **mesma publicação**: com a capa vazia e o script velho, o cartão ficaria sem foto.
7. Espelho. Olhar em pt e en, claro e escuro, celular e computador: 25 fotos sem buraco; tocar na 1 e na 9 (zoom, legenda, crédito, seta para a 2 e a 10); "Créditos e licenças" com 25 linhas; o cartão da galeria no índice, na Home e no guia do Thistlegorm.
8. Oficial. Depois, índice da busca com `forcar` = `/galerias/thistlegorm`.

## Desfazer
Gravar de volta a cópia do passo 5 (repõe as 25, o texto e as capas), voltar os dois números do passo 6 e tirar a linha do porteiro. As 7 antigas continuam no CMS, só fora da lista.

## Mudanças de texto
- "Peças de locomotiva espalhadas pelo convés e pela areia" virou "um tênder de locomotiva": a foto da areia saiu.
- Texto e copyright dizem "licenças livres", sem listar quais: as CC0 que conheço saíram, e não sei se há outra entre as 18.

## Testado
`teste.js`, em página de mentira com a fila de verdade: 25 fotos nos lugares certos nas 4 línguas, zoom, crédito e licença nas 7, e a galeria do Léo igual com o script novo. Se o CMS não tiver as 18 esperadas, as 7 vão para o fim, sem sumir nada.
**Não testado:** o modelo real da página, o mosaico e o visor. São os mesmos que já funcionam com a do Léo.

Refazer: `python3 -B monta.py` e `NODE_PATH=<pasta com jsdom> node teste.js`.
