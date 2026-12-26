# Sobras de 26/12/2026 (noite)
**ESTADO (26/12, 20h20): falta a SEGUNDA LEITURA (quem não escreveu). Por isso os arquivos novos de `v1/` estão em `v1-sem-segunda-leitura.tar.gz`, fora do site.** Para usar: `tar xzf` na raiz do repo, conferir (e corrigir ainda sem mudar a versão), e só então enviar `v1/`.
**Aconcágua, resposta dele (26/12, 19h44):** ele fotografou do helicóptero de resgate, que ATINGIU 7.000 metros durante o voo; o cume tem 6.961 m. Refazer `proposta-aconcagua-altitude.json` dizendo isso.
Nada foi gravado nem publicado. Arquivos de `v1/`: `gerar.py`. Filas: `monta_filas.py`. Imagens: `infograficos/faz.py`. Teste da troca de imagens: `teste-infograficos.py`.
**Ordem:** enviar tudo o que é novo em `v1/`, esperar 200 nos `.json` e `.webp`, e só então trocar as linhas no Webflow.

## Trocas de script
| Novo em `v1/` | Sai | Onde | O que muda | sha384 |
|---|---|---|---|---|
| `legendas/waslegendas-1.0.26.js` | 1.0.25 | script registrado `waslegendas` (site) | wascredcards-13: "Igor Bely" | `sha384-rRzj+fv5NYMOgwoe7HVKQS7FP3ZECxhzHS4mtZ/uNALr9QuSuifhnemzBXGj3u6I` |
| `livros/wasmosaicolivros-1.2.50.js` | 1.2.49 | script registrado (Biblioteca e Rota Polar) | wasmos49: "Igor Bely" | `sha384-JyLSg7+lLtjtxWFiin6mjYi51VPZY8EL+lG+QtyjCGsA00kSa6Jl7LtH0GMS2MzQ` |
| `site/wasmosaico-1.0.8.js` | 1.0.7 | home, elemento `33052793-ae7c-236c-2a26-1f9da0f724f6` | "Igor Bely" | `sha384-9awpDqu9EPof//QlyhjSQH6QWvjBDHPlKBQh2Js3BrSUjq91EMcbBXpTzW77uinf` |
| `sugestoes/wascontinue-1.1.6.js` | 1.1.5 | script registrado `wascontinue`, modelos Aventureiros e Grandes exploradores | wassugestoes05: 11 Exploradores WAS; 9 cartões traduzidos em en e es | `sha384-1xZpStlmTb4kyVPnIf3u01lF2lWPD7jj/p5hUQP53Vyzyp45GzJT7kt6Qkxeuk7/` |
| `destinos/wasdestav-1.0.4.js` | 1.0.3 | script registrado `wasdestav`, modelo Destinos | dados-4: 8 Exploradores WAS | `sha384-1/XqUp/uLYpyd+0XHqRDJQUvFe0fz6LrlQHbUlDVbO8dYn8M2oVGIkhXhsUF3tAG` |
| `mapa-aventura/mapa-aventura-v109.js` | v108 | Mapa da aventura, rodapé (`6b072e4ec1da4130bfc80325`) | expedicoes-v3 e dados-v7 (Salar de Uyuni) | `sha384-sKJBqjpfTVhlmd5qi2J18UjBy10xPwPdUoLGqCyr2XrYHwtm/ugpBf5Ei+zsXhIj` |
| `uma-foto/entrada-1.1.6.js` | 1.1.5 | página Uma foto, uma história | aviso no cartão dos trilhos | `sha384-oueklqnFsN+wPdd6mCH6AdaVLpgdoqlG/HgAAKtc3BHCwO40Gix+s73TQr5RAj5z` |
| `infograficos/infograficos-1.0.0.js` | novo | rodapé da Rota Polar (`6b08111f9e65b4d1cf73b288`) e de World by Land (`6b079f60d5a645e8c1acc3ea`), depois dos outros scripts | troca 6 infográficos | `sha384-ImYB9DW0FLpqiLtxOWIAL6eo+kNxr+txnZOMDFx7q/OPoAaB/EEy7UA/If5SF+G4` |
- As versões "Sai" são as mais novas do repositório. Ele não prova o que está no ar: conferir antes.
- Se a v108 do mapa ainda não foi ao ar, ir direto para a v109.
- Os mini-mapas (`v1/mini/`) continuam com dados-v6. O Salar de Uyuni não aparece neles com essa frase.

## Filas do CMS
| Fila | Itens | O que faz |
|---|---|---|
| `livros-trilhos-2-2026-12-26` | 4 | Tira o parágrafo "Numa das fotos..." da Análise de O Mundo ao Lado. O crédito fica. Trava simulada: PODE GRAVAR |
| `livros-302-mil-2026-12-26` | 8 | 301 vira 302 mil km na Análise de `mundo-por-terra-cada-canto-do-mundo` e `mundo-por-terra-onde-terminam-as-estradas`. Partida: cópia de 22/12 com a troca de endereço feita depois; se alguém mexeu desde então, a trava recusa |

## Textos no Webflow (`textos-webflow.json`, 4 línguas)
- **Home, 301 mil:** é texto fixo da página, não vem de `v1/`: elemento `187e9813-a57e-9f17-3567-72562efa703e`, página `64deae254b5dc28b31804160`.
- **Texto alternativo** das imagens "em números" e "dia a dia" da Rota Polar e da "Seis anos de estrada" de World by Land. O script já troca na tela; mudar no elemento serve ao Google e a quem está sem JavaScript.

## Foto nos trilhos: onde aparece
| Lugar | Aviso |
|---|---|
| História Nos Trilhos da Vida | Tem |
| Uma foto, uma história, cartão da entrada | Não tinha: entra na `entrada-1.1.6` |
| Biblioteca e "Livros" do perfil dele e das reportagens (`foto-do-card-livre`): o mosaico troca por capa e outras fotos; a dos trilhos só fica à vista antes disso ou se o mosaico falhar | Está no crédito do cartão |
| Galerias Pedal pelo Mundo I e II, perfil, mosaico | A foto não está lá, pelos nomes dos arquivos |

## Infográficos
O original só existe no Webflow; a cópia do repositório é a portuguesa, de 960 px. **"Igor Belly" estava em 5 imagens da Rota Polar, não em uma**: números, dia a dia, o Igloo por dentro, três barcos e quatro em trezentos. "301 mil km" está escrito na imagem de Mundo por Terra. Os 6 foram refeitos em pt, en, es e fr, 1920 e 960 px (o de Mundo por Terra também em pé, para celular), em `v1/infograficos/`.
- **Dia a dia saiu sem o mapa desenhado**, pela regra de 26/12, 19h06. Ficaram a linha do tempo, as fotos e as datas; a rota está no mapa da WAS da mesma página. As marcas de 1º de agosto e 1º de setembro estavam um dia adiantadas e foram acertadas.
- Os textos em en, es e fr foram escritos de novo, com o vocabulário da reportagem: não vi os originais dessas línguas. Precisam de segunda leitura.
- "Para atravessar o Ártico" virou "No Ártico" no desenho do Igloo. "Fim da travessia" virou "Fim da viagem".
- Os desenhos dos barcos vêm da cópia de 960 px ampliada: o texto é nítido, o traço um pouco mais macio que o original.
- As imagens têm fundo próprio, escuro, nos dois temas, como as de hoje.

## Cartões na língua errada (FitzRoy)
Vêm de `v1/sugestoes/wassugestoes04.json`, não do CMS. **São 9 exploradores em português no inglês e no espanhol**, em 27 perfis: Banks, Beebe, Frantzius, Janzen, Vancouver, Gil González Dávila, Pittier, Vázquez de Coronado e Gabb. O francês está certo. Resolvido na `wassugestoes05`, sem fila.

## Aconcágua (espera o Alberto)
"A cerca de 7 mil metros" fala do helicóptero, não do cume, e a altura do voo não está provada. Por isso não usei "perto dos 7 mil metros do cume". `proposta-aconcagua-altitude.json` (4 línguas, 8 trocas) diz: "O cume do Aconcágua, a 6.961 metros, visto de um helicóptero de resgate" e, no cartão, só tira a altura.

## Título da aba
O campo `titulo-seo` existe e está preenchido, mas não é usado: o modelo Aventureiros (`64deae254b5dc28b31804208`) tem o título fixo "Nome | Aventureiros WAS". Conserto: no título de busca do modelo, pôr só o campo `titulo-seo`, nas 4 línguas (as traduções podem ter texto próprio). Ex.: "Marco Brotto: o caçador de auroras boreais | WAS". Serve para explorador e aventureiro. Antes, conferir no CMS se Gustavo Ziller (pt) e Liz Parkinson (en) têm o campo cheio: não há cópia deles aqui. Dez títulos têm de 66 a 70 letras; o Google pode cortar o fim.

## Falta
- Refazer o índice da busca depois de publicar (301 mil e títulos).
- "Oleg e Sophie Belly", pais do Igor, aparece com dois L nos mini-mapas e no endereço do perfil; a reportagem escreve "Oleg Bely". Perguntar a grafia. Não mexi.
- Antonio Fonseca: rótulo não decidido. No mapa ficou "Antonio Fonseca, da WAS". A mesma frase antiga está no histórico do CMS.
- Nada foi visto no site nem no espelho.
