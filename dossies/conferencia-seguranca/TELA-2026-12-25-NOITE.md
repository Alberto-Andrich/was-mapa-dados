# Conferência na tela e altitude do Larkya La (25/12/2026, noite)

Só leitura, no espelho was-mirror.webflow.io, com o navegador da nuvem. Seis páginas; Petra foi carregada duas vezes (7 carregamentos, limite 9). O tema claro foi visto no modo "Auto", que ficou claro. Nada foi gravado, publicado nem mudado em `worker/` ou `v1/`.

## Defeitos, por importância

1. **História retida ainda aparece no espelho.** Em `/autores/alexandre-socci` (pt), "Caiaque vs Lava" é o primeiro cartão, com o texto antigo e o link `/historias/caiaque-vs-lava`. `PENDENTES-ALBERTO.md` registra as três histórias fora desde 20h02 e 20h04.
   - Hipótese, não conferida: o passo C de `ferramentas/decisoes-2026-12-25/LEIA.md` (rascunho no CMS) não foi feito, ou não foi publicado. Não achei registro dele no repositório.
   - Conferir no CMS o estado dos itens de `historias/fora-itens.json` nas 4 línguas e publicar de novo. No domínio oficial o porteiro deve tirar o cartão, mas isso não foi visto.
2. **Petra, foto principal cortada no computador (1280).** Some a metade de baixo do Mosteiro, com a porta de que o texto fala. No celular (500) a foto aparece inteira. Sugestão a testar: `object-position` mais para baixo nessa foto.
3. **Link errado em Cueva de las Manos** (atlas de /es, resumo em destaque): "la ciudad de Perito Moreno" leva a `/es/destinations/los-glaciares-national-park`. A cidade não é a geleira. Parece vir do criador automático de links; ver se acontece em outros textos e línguas.
4. **"Ver todas las galerías" em /es aponta para `#`**, sem destino. Conferir nas outras línguas.
5. **Texto alternativo do cartão Langtang** (guia do Sagarmatha, pt): fala em "sol da manhã" e "vale verde". No recorte visível há cristas escuras sob céu alaranjado, sem vale verde.
6. **Menores, em /es:** dois créditos da galeria dizem "Domínio público", em português; "Ver el plantão completo" mistura línguas (se "Plantão" é nome próprio, pode ficar); o ⚠ fica colado no nome do destino ("Capadocia⚠").
7. **Hunza (en):** "All six nationalities need a visa" aparece sem dizer antes quais são as seis. A frase seguinte as cita.

## O que foi visto e está certo

| Página | Como | Resultado |
|---|---|---|
| /es, atlas | escuro e claro, 1280 e 500 | Dois sorteios, 10 destinos. Fotos carregam, sem corte ruim; textos e alts em espanhol; contraste bom |
| /en/destinations/hunza-valley | claro, 1280 | Hassanabad, neve no alto Hunza, aviso do PMD até 27/12, avalanche e as 3 fontes novas presentes. O texto é a versão da segunda leitura |
| /destinations/sagarmatha-national-park | claro, 500 | Dhunche ou Thulo Syafru, ponte em obras em 24/12, pedido de cautela e "não viaje" dos EUA presentes e legíveis |
| /autores/alexandre-socci | claro, 1280 | Sem espaço vazio, porque a história não saiu. Fotos dos outros autores carregam |
| /destinations/petra | claro, 1280 e 500 | Alerta e avisos de 25/12 legíveis; as 4 fotos da galeria carregam (uma ou outra demora) |
| /destinations/grytviken | claro, 500 | Aviso de gripe aviária legível, foto principal inteira |

Nenhuma sobra de código nos textos lidos. Não são defeito: cabeçalho sem ícone no celular e em Autores (`dossies/ICONES-CABECALHO-2026-12-24.md`, linha 11 e seção 4).

## O que não foi visto

- Domínio oficial e o efeito do porteiro nas páginas de autor.
- As outras duas histórias retidas, os outros autores e o endereço direto das histórias.
- Jebel Jais e Bwindi.
- Hunza no celular, Sagarmatha no computador e Grytviken no computador. Todas as páginas, menos /es, só no tema claro.
- Hunza e Sagarmatha nas outras línguas.
- Mapas interativos (o navegador não desenha). O navegador acusou avisos no console, mas não mostra o conteúdo.
- Parte final do guia do Sagarmatha (fim dos parecidos, galeria e fontes).
- Fotos dos exploradores em Grytviken: em branco na captura, provavelmente por carga tardia.

## Larkya La: 5.106 m ou 5.160 m

### De onde vem cada número
- **5.106 m:** corpo do guia no CMS (cópia em `ferramentas/seo-2026-12-26/nepal/corpos/manaslu-*.html`) e mini-mapa (`v1/mini/mini-mapa-v142.js`).
- **5.160 m:** `ferramentas/destinos/conta2/altitudes.json`, que alimenta `v1/saude/altitudes-1.json` e `altitudes-2.json`. A caixa é desenhada por `v1/destinos/servicos-destino-1.0.3.js`; `v1/saude/saude-1.0.7.js` lê o mesmo arquivo. A fonte anotada em 23/12 é a página da agência Magical Nepal.

### O que dizem as fontes
| Fonte | Altitude | Como li |
|---|---|---|
| [Magical Nepal](https://www.magicalnepal.com/travel-guide/manaslu/manaslu-circuit-trek-altitude/), a fonte da caixa | 5.106 m, "a altura da placa no passo"; diz que mapas e agências ainda usam 5.135 ou 5.160 m | abri. O resultado da busca ainda mostra 5.160 m: a página parece ter mudado |
| [Himalayan Hero](https://himalayanhero.com/blog/manaslu-circuit-trek-route-and-map/), agência | 5.106 m, que atribui a órgãos oficiais do Nepal; 5.160 m seria medição antiga ou erro copiado | abri |
| [Wikipedia em inglês](https://en.wikipedia.org/wiki/Larkya_La) | 5.106 m na ficha; 5.160 m em outra frase, citando uma agência | abri (cópia de 23/11/2026) |
| [Komoot](https://www.komoot.com/highlight/5690218) | 5.136 m em uma ficha, 5.106 m em outra | busca |
| [DBpedia](https://dbpedia.org/page/Larkya_La), resumo em polonês | 5.213 m | busca |

**Não achei documento oficial do Nepal com a altitude.** A frase da Himalayan Hero sobre órgãos oficiais não foi confirmada.

### Proposta (não aplicada)
Usar 5.106 m como número principal, igual ao texto, e mostrar a divergência na caixa. No item `manaslu`: `"m": 5106`, `"d": 4460` sem mudança, e a nota `n`:

- **pt:** Passo Larkya La, no circuito do Manaslu: 5.106 m na maioria das fontes; alguns mapas e agências dão 5.135 ou 5.160 m. Noite em Dharamsala (cume: 8.163 m).
- **en:** Larkya La pass, on the Manaslu Circuit: 5,106 m in most sources; some maps and agencies give 5,135 or 5,160 m. Night in Dharamsala (summit: 8,163 m).
- **es:** Paso Larkya La, en el circuito del Manaslu: 5.106 m en la mayoría de las fuentes; algunos mapas y agencias dan 5.135 o 5.160 m. Noche en Dharamsala (cumbre: 8.163 m).
- **fr:** Col du Larkya La, sur le tour du Manaslu : 5 106 m selon la plupart des sources ; certaines cartes et agences donnent 5 135 ou 5 160 m. Nuit à Dharamsala (sommet : 8 163 m).

O corpo do guia não precisa mudar. A diferença de 54 m não muda o cuidado com a altitude.

### Como aplicar
1. Corrigir `ferramentas/destinos/conta2/altitudes.json` (`max_m`, `nota`, `fontes`, `conferido`).
2. Criar `v1/saude/altitudes-3.json`, cópia da 2 com o item trocado. Não editar a 2.
3. Criar `servicos-destino-1.0.4.js` e `saude-1.0.8.js` lendo a 3, e trocar a versão (e o `integrity`, se houver) no modelo de Destinos e em /travel-health. Conferir antes qual versão está no ar.
4. Publicar e olhar o Manaslu em claro e escuro.
