# Juntar o lote 3 aos mini-mapas
Para fazer **depois** que `mini-mapa-destinos-v89` e `mini-mapa-v145` estiverem prontos em `v1/mini/`. Quem publica é a conversa principal.

## O que muda
| Arquivo novo | Base | Mapas trocados | Onde entra |
|---|---|---|---|
| `mini-mapa-destinos-v90.js` | `mini-mapa-destinos-v89` | 32 destinos | Modelo Destinos, rodapé |
| `mini-mapa-v146.js` | `mini-mapa-v145` | `john-rae`, `jules-dumont-durville` | Modelo Grandes exploradores, rodapé |

`mini-mapa-aventureiros`, `reportagens` e `expedicoes` não mudam.

## Passos
1. **Conferir os dados:**
   `cd ferramentas/mapas-desenhados-2026-12-26/lote-3 && python3 -B conferir_lote3.py`
   Tem de terminar em `TUDO CERTO`.
2. **Juntar numa pasta de teste** (o programa não escreve por cima de nada):
   `python3 -B juntar_lote3.py ../../../v1/mini /tmp/lote3-saida`
   Tem de dizer `32 mapas trocados` e `2 mapas trocados`, com o SHA-384 de cada um.
   Se os números de versão forem outros, acrescentar os 4 nomes: `base-destinos novo-destinos base-geral novo-geral`.
3. **Se ele parar com "já mudou":** alguma das 34 páginas mudou na base nova. Trocar `mini-mapa-destinos-v88.js` e `mini-mapa-v144.js` pelo nome da base nova em `gera_lote3.py` e `conferir_lote3.py`, e a `origem` em `juntar_lote3.py`; rodar `gera_lote3.py`, `conferir_lote3.py` e voltar ao passo 2. Não trocar a mão.
4. **Olhar no navegador local** com `../teste/teste-v145.py` (classe `Nav`, `js='mini-mapa-destinos-v90'`, `tipo='dest'`): Sơn Đoòng, K2, Everest, Annapurna, Kosciuszko, Banff; e John Rae com `mini-mapa-v146`, `tipo='exp'`. Claro e escuro, 1.400 e 390 px.
5. **Copiar** os dois arquivos para `v1/mini/`.
6. **Rodapés:** trocar só o número na linha do mini-mapa (`v89` por `v90`, `v145` por `v146`), mantendo `espera.html` e o `onerror` do `APLICAR.md`. Salvar antes a cópia do rodapé.
7. **Publicar no espelho, olhar, e só então no oficial.** No espelho o satélite abre: ver as linhas sobre a imagem em Dhaulagiri, Makalu, Kangchenjunga e Manaslu, que têm os pontos mais fracos.

## O que o programa faz, para conferir
- **`data-mm` do CMS vence o script.** 26 dos destinos têm o mapa também no atributo `data-mm` da figura, no CMS, e hoje é ele que aparece. Sem o conserto abaixo, essas páginas **não mudam**.
- **`px:1`:** cada um dos 32 mapas de destino leva esta marca, que diz "a tabela do script vale mais".
- **`tabela_vale`:** é o código que lê o `px`. A v145 já tem; a destinos-v89 não. O programa põe na v90, uma vez só:
  - de `cfg=fig.hasAttribute('data-mm')?JSON.parse(fig.getAttribute('data-mm')):cfgDe(fig.__mmi)`
  - para `const ct=cfgDe(fig.__mmi);cfg=fig.hasAttribute('data-mm')&&!(ct&&ct.px)?JSON.parse(fig.getAttribute('data-mm')):ct`
- **Os dois exploradores não levam `px`:** as páginas deles não têm `data-mm`.
- **`cru:1`:** nas linhas de montanha, faz a curva passar pelos pontos exatos. Sem ele, a suavização feita para rotas longas entorta a linha em até alguns quilômetros. Não tirar. As linhas longas levam `al`, que congela os pontos de hoje.
- **`cap`:** troca a legenda da figura nas 4 línguas e já traz o aviso de traçado aproximado.
- **`alt`:** texto para leitor de tela em 6 páginas. A destinos-v89 não lê `cfg.alt`; o programa põe na v90 a mesma linha que a v145 usa.
- **Sơn Đoòng:** `so:1` e sem `p`, para o alfinete da camada Cavernas não aparecer. Não devolver o `p`. O botão "Ver no Mapa da aventura" passa a abrir o mapa geral, sem ir direto à caverna.
- **Prova embutida:** o programa para se qualquer página fora do lote mudar um byte.

## No CMS, à parte (pedir o sim do Alberto; Webflow)
A frase acima do mapa promete a rota que não se mostra:

| Página | Língua | De | Para |
|---|---|---|---|
| K2 | pt | com o trekking ao campo-base, os acampamentos do Baltoro e os outros picos de 8 mil metros da região | com as expedições históricas, o campo-base e os outros picos de 8 mil metros da região |
| K2 | en | with the trek to base camp, the Baltoro camps and the other 8,000-metre peaks in the area | with the historic expeditions, base camp and the other 8,000-metre peaks in the area |
| K2 | es | con el trekking al campo base, los campamentos del Baltoro y los otros picos de 8.000 metros de la zona | con las expediciones históricas, el campo base y los otros picos de 8.000 metros de la zona |
| K2 | fr | avec le trek du camp de base, les campements du Baltoro et les autres sommets de 8 000 mètres de la région | avec les expéditions historiques, le camp de base et les autres sommets de 8 000 mètres de la région |
| Nanga Parbat | pt | com as três faces, os campos-base e os caminhos de acesso ao Nanga Parbat | com as três faces, os campos-base e as expedições históricas ao Nanga Parbat |
| Nanga Parbat | en | showing the three faces, the base camps and the access routes to Nanga Parbat | showing the three faces, the base camps and the historic expeditions to Nanga Parbat |
| Nanga Parbat | es | con las tres caras, los campos base y los caminos de acceso al Nanga Parbat | con las tres caras, los campos base y las expediciones históricas al Nanga Parbat |
| Nanga Parbat | fr | avec les trois faces, les camps de base et les chemins d’accès au Nanga Parbat | avec les trois faces, les camps de base et les expéditions historiques au Nanga Parbat |
| Carstensz | pt | com o campo-base, os picos vizinhos e o caminho do helicóptero desde Timika | com o campo-base, os picos vizinhos e a mina de Grasberg |
| Carstensz | en | with base camp, the neighbouring peaks and the helicopter route from Timika | with base camp, the neighbouring peaks and the Grasberg mine |
| Carstensz | es | con el campo base, los picos vecinos y el recorrido del helicóptero desde Timika | con el campo base, los picos vecinos y la mina de Grasberg |
| Carstensz | fr | avec le camp de base, les sommets voisins et le trajet de l’hélicoptère depuis Timika | avec le camp de base, les sommets voisins et la mine de Grasberg |

**Sơn Đoòng, entrada exata (coordenada retirada):** o `px:1` tira do que se vê, mas ela continua no código do `data-mm`, no `geo` do JSON-LD da página e na camada `mapa-cavernas`. Tirar dali é outra tarefa. Sugestão: usar a vila de Phong Nha, 106.3053, 17.6119.

## Desfazer
Voltar `v90` para `v89` e `v146` para `v145` nos dois rodapés e publicar. Os textos do CMS voltam pela cópia salva.
