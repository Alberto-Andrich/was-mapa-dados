# Caiaque vs Lava: volta ao site (26/12/2026). PRONTO, NÃO APLICADO
Falta o aceite do Alberto no texto (`TEXTO-PT.md`). Nada foi gravado, publicado nem mudado em `worker/` ou `v1/`.

## Para o Alberto decidir antes
1. **Segurança.** Há um artigo do USGS, de 16/5/2013, sobre risco nesse ponto da costa. O detalhe e a decisão foram tratados na conversa com o Alberto, não aqui.
2. **Hora.** As versões dizem "5h da manhã" e caiaque na água "no instante" da chegada. Em 2013, o autor contou ao [My Modern Met](https://mymodernmet.com/alexandre-socci-pedro-oliva-kayaking-kilauea) que chegaram às 5h45 e ficaram uns 20 minutos olhando antes. Escrevi "ainda de madrugada" e tirei "no instante" e "sem pensar duas vezes". Fica a "decisão espontânea", como ele explicou.

## O que foi conferido
| Ponto | Resultado | Fonte |
|---|---|---|
| Lava volta ao mar em nov/2012 | Certo: 24/11/2012. Antes, chegou por pouco tempo em dez/2011 | [USGS](https://www.usgs.gov/center-news/hvos-centennial-year-ends-a-new-year-volcanic-milestones-begins), [USGS, 35 anos](https://www.usgs.gov/volcanoes/kilauea/science/puuoo-eruption-lasted-35-years) |
| Deixa de chegar em ago/2013 | Certo. Em 16/8 ainda entrava, fraca | [USGS, 35 anos](https://www.usgs.gov/volcanoes/kilauea/science/puuoo-eruption-lasted-35-years), [USGS, 16/8](https://www.usgs.gov/news/photo-and-video-chronology-kilauea-august-16-2013) |
| Novo fluxo em 26/7/2016 | Certo | [USGS, 28/7/2016](https://www.usgs.gov/news/volcano-watch-beware-perilous-beauty-lava-entering-ocean) |
| Erupção de jan/1983 a abr/2018, 35 anos | Certo: 3/1/1983 a 30/4/2018 | USGS, 35 anos |
| "A mais longa na zona de rifte em mais de 500 anos" | Certo com um ajuste: a página diz zona de rifte **leste** e "conhecida". Assim ficou no texto | USGS, 35 anos; [USGS FS 2012-3127](https://pubs.usgs.gov/fs/2012/3127/), que confirma os 500 anos mas não fala de nov/2012 |
| "A lava parou por causa de terremotos" (texto antigo) | Saiu: o fim veio com o colapso do Puʻu ʻŌʻō, em 30/4/2018 | USGS, 35 anos |
| Lava no mar depois de abr/2018 | Houve, de outra erupção, de maio a agosto de 2018. Por isso o texto não diz que nunca mais aconteceu | [USGS, 2018](https://www.usgs.gov/volcanoes/kilauea/2018-lower-east-rift-zone-eruption-and-summit-collapse) |
| Ano 2013 | Imprensa de 4 a 10/4/2013 e National Geographic Polônia. Nenhuma dá o dia da foto | [ABC](https://abcnews.com/blogs/headlines/2013/04/playing-with-fire-kayak-lava), [PetaPixel](https://petapixel.com/2013/04/08/photog-and-kayakers-risk-life-limb-and-3rd-degree-burns-kayaking-across-an-active-volcano/), [NatGeo Polônia](https://www.national-geographic.pl/traveler/adventure/xtreme/) |
| Pedro Oliva, Ben Stookesberry, Chris Korbulic | Grafia certa; os três remaram, e Pedro entrou primeiro. O relato só cita o Pedro, e deixei assim. Se o autor quiser, cabe citar os três | ABC, PetaPixel |
| "A dez metros de nós" | É a lembrança do autor, da versão antiga. A imprensa diz "a poucos pés", sem medida | My Modern Met |
| "Kilauea National Park" | Não existe com esse nome; é Hawaiʻi Volcanoes National Park. Em 24/11/2012 a lava entrava no mar fora do parque. O local virou "Vulcão Kīlauea, Havaí, EUA" | USGS |
| Aviso | Vapor ácido, explosão, desabamento sem aviso, mortes e 400 m: tudo na página citada. "Nem de barco" vem de [outra página](https://www.usgs.gov/observatories/hvo/lava-entering-ocean), que fala em 300 m; fiquei com a distância maior | USGS, 28/7/2016 |

**Não conferi:** a foto (a rede não abre o servidor de imagens; o texto alternativo é o que já está no ar no porteiro); o vídeo do Canal OFF (limite do serviço de leitura) e o Globoplay (bloqueado); a página, o espelho e o CMS de hoje.

## O que mudou no texto
Entrou: a frase do autor sobre o Kīlauea, o passeio de barco, os dez metros, a decisão espontânea, a geologia e o aviso da WAS. Saiu: "único lugar do planeta", 2012, os terremotos e "foi um feito único" (os três remaram ali, e a frase convida a repetir). A palavra-chave "Surf na Lava" também saiu. A ficha já tem 2013: a fila não mexe no ano.
A descrição para o Google é a que já estava pronta em `ferramentas/seo-2026-12-26/descricoes/`, de 145 a 154 letras.

## Aplicar, nesta ordem
**A. Git.**
- `entrada-1.0.3.js`, `entrada-1.0.3.json` e `historia-1.0.4.js` para `v1/uma-foto/`.
- `busca/gerar_indice.py` por cima de `ferramentas/busca/gerar_indice.py`.
- `testes/decisoes_teste.mjs` por cima de `ferramentas/decisoes-2026-12-25/testes/decisoes_teste.mjs`, e `testes/seo_teste.mjs` por cima de `ferramentas/seo-2026-12-26/testes/seo_teste.mjs`. Os antigos esperam a história fora.
- **O porteiro fica para o passo D.**

**B. CMS.** Fila `ferramentas/cms/fila/caiaque-vs-lava-2026-12-26.json` (4 itens).
1. `gravar.py` em modo teste.
2. `python3 ferramentas/uma-foto/confere_trava.py ferramentas/cms/fila/caiaque-vs-lava-2026-12-26.json <backup .json.gz>`
3. Só com **PODE GRAVAR**, modo gravar. Ele tira do rascunho nas 4 línguas.

O texto antigo foi provado pelo SHA-256 em 6 campos; `historia` e `subtitulo` têm só o SHA. O destaque antigo é suposto vazio: se não for, a trava recusa.

**C. Webflow, trocar números, e publicar.**
| Onde | De | Para | integrity, se houver |
|---|---|---|---|
| rodapé da página 64deae254b5dc28b31804315 | `entrada-1.0.2.js` | `entrada-1.0.3.js` | `sha384-/k5H+BLgw8T3xQgsDqsPcvacXXUSAle5M/Apo54GJjgtbeNMXIp5kq/34VMAz9b7` |
| rodapé do modelo 64deae254b5dc28b3180422a | `historia-1.0.3.js` | `historia-1.0.4.js` | `sha384-yFRrNpqIG1xJWJXxLVkBOeIFxjh4MsuHgpkd4PUZ1tpds57s131lXaMHiWML0PEc` |

**D. Porteiro, por último**, para ninguém ver o texto antigo. É uma linha só: tirar `caiaque-vs-lava|` de `RETIDAS`. Se `worker/porteiro.js` mudou desde hoje, rodar `monta.py` de novo (parte do atual) e os testes; depois copiar `porteiro/porteiro.js`.

**E. Busca.** Rodar "Índice da busca".

**F. Ver na tela, pelo link secreto,** claro e escuro, celular e computador: a história nas 4 línguas (a foto e o link do aviso), /world/one-photo-one-story com 11 cartões e /autores/alexandre-socci.

**Desfazer:** `RETIDAS` e `EXCL` como antes, os dois números de volta e o backup do passo B.

## Testes (26/12/2026, sem rede)
| Teste | Resultado |
|---|---|
| `testes/roda.sh`: antes e depois | só os 4 endereços da história mudaram |
| `testes/roda.sh`: decisões, SEO, busca | 173 de 173; 2.550 de 2.550; certo |
| `testes/tela_teste.py`: 11 cartões em 4 larguras, 2 temas e 4 línguas; a história em 4 línguas, 2 larguras e 2 temas | tudo certo; contraste mínimo 5,65 |
| trava, simulada com os campos provados | aceita o texto certo e recusa um alterado |

## Achado ao lado (não mexi)
"Upside Down", do mesmo autor, ainda diz "Kilauea National Park". Sugestão: "na volta do vulcão Kīlauea".
