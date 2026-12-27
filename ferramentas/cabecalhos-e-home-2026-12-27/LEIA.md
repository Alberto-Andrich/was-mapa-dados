# Cabeçalho padrão em duas páginas, home sem as 3 páginas do Webflow, e testes (27/12/2026)
Pronto e testado em páginas simuladas. **Nada foi publicado, gravado no Webflow nem enviado ao GitHub.** As três partes são independentes.

## 1. Cabeçalho de "O que fazemos" e "WAS Lives"
Só CSS, um arquivo de 4 KB por página, sem script. Serve às 4 línguas e aos dois temas.
Medidas tiradas da tela real de Mistérios a 1280 px (`v1/teaser/telas-6/misterios-pt.webp`): quadrado de 96 px a 171 px do alto, título Montserrat 700 de 52 px, frase Lato 300. Tablet: quadrado de 66 px. Celular: barra vermelha de 6 px sem ícone, como no resto do portal, com o título abaixo do logo.

1. Subir `v1/site/cabecalho-o-que-fazemos-1.0.0.css` e `v1/site/cabecalho-was-lives-1.0.0.css`. Ver se os dois abrem no Worker (essa pasta fica guardada um ano no navegador: não regravar).
2. Página `/about/what-we-do` (`64deae254b5dc28b318042a2`), código do **head**, depois da linha do `o-que-fazemos-1.0.0.css`:
   `<link rel="stylesheet" href="https://was-mapa-dados.albertoandrich.workers.dev/v1/site/cabecalho-o-que-fazemos-1.0.0.css">`
3. Página `/lives`, código do **head**, depois da linha do `lives-1.x.0.css`:
   `<link rel="stylesheet" href="https://was-mapa-dados.albertoandrich.workers.dev/v1/site/cabecalho-was-lives-1.0.0.css">`
4. Publicar o espelho. Olhar pt e fr, claro e escuro, 1440 e 390. **Conferir em especial** o que não dava para ver daqui, porque o CSS do Webflow não está no repositório: quadrado encostado na esquerda, distância até o menu, e a linha de ligações do fim da página (no celular ela ganhou 20 px de cada lado).
5. Oficial.

**Sobretítulo (decidir):** Tribunal e Mistérios não têm linha pequena no cabeçalho; só a reportagem do fim do mundo tem, entre o título e a frase. Por isso ela ficou num arquivo à parte. Para ligar, uma terceira linha, depois da do cabeçalho, nas duas páginas:
`<link rel="stylesheet" href="https://was-mapa-dados.albertoandrich.workers.dev/v1/site/cabecalho-sobretitulo-1.0.0.css">`
Textos (ainda sem o sim do Alberto): "A WAS · Programas" e "Acervo · Conversas de 2020", nas 4 línguas.

**Desfazer:** tirar as linhas do head e publicar. **Mudar:** `gera_cabecalho.py`, com `VER` novo.

## 2. Home
Hoje (`serie-home-1.4.0.js`) cada visitante que rola até as faixas pede 3 páginas ao Webflow. A 1.5.0 pede um arquivo só, ao Worker: `v1/series/listas-home-1.json`, com os 9 de cada série nas 4 línguas e os totais dos botões.

| Por visitante que vê as três faixas | 1.4.0 | 1.5.0 |
|---|---|---|
| Pedidos ao Webflow | 3 | 0 |
| Listas, em gzip | 12,4 KB só de cartões; a página inteira (menu, cabeça, rodapé) vem junto e não foi medida | 7,7 KB |
| Script, em gzip | 15,3 KB | 15,7 KB |

- `gera_listas.mjs` não lê o Webflow. O índice da busca diz o que está publicado. As filas do CMS, na ordem dos commits "CMS gravar (gravar)", dizem título, frase, selo, foto e data. Ordem: "Atualizado em", do mais novo para o mais velho, e depois o nome.
- O "1" do nome é a versão do formato. O conteúdo é refeito todo dia no mesmo arquivo, como o `indice.json`.
- Se o arquivo falhar, demorar 5 s ou vier incompleto, a home faz como hoje (a página de entrada e, depois, a reserva).
- O gerador para sem gravar se faltar o histórico do git, se uma série tiver menos de 9 itens ou se encolher mais de 20%.

**Muda na rotina:** história nova não entra mais na hora. Entra na rodada diária, depois de estar no índice da busca. Para adiantar: Actions > "Índice da busca" e, quando acabar, "Listas da home".
**Limite:** o que for mudado à mão no painel do Webflow (título, data, foto) não passa pelas filas e não chega à home. História criada à mão entra no fim da lista, com o título da busca; o gerador avisa.

1. Atualizar a lista: `node ferramentas/cabecalhos-e-home-2026-12-27/gera_listas.mjs`
2. Subir `v1/series/listas-home-1.json` e `v1/home/serie-home-1.5.0.js`; ver se abrem no Worker.
3. Copiar `listas-home.yml` para `.github/workflows/` e rodar uma vez à mão. Tem de terminar em "sem mudança" ou num commit "Listas da home". NÃO TESTADO no GitHub.
4. `register_hosted_script`, site `5c8fb586e1e6032286bcf1ef`: `displayName` = `seriehome`, `version` = `1.5.0`, `hostedLocation` = `https://was-mapa-dados.albertoandrich.workers.dev/v1/home/serie-home-1.5.0.js`, `integrityHash` = `sha384-x410IyqgEK1pEbseqbX4irTJRAxCViynj3ei6MV04PFHefBldBz7edXkhrbFQmmk`
5. Home (`64deae254b5dc28b31804160`): ler os scripts na hora e regravar a mesma lista, na mesma ordem, trocando só `seriehome` por 1.5.0 (footer).
6. Espelho: pt e fr, 3 + 6 nas três séries, total nos botões, e no console nenhum aviso "lista pela página". Depois, oficial.

**Desfazer:** `seriehome` de volta para 1.4.0 (`sha384-1aZt5EFRKsZfOuPziqrZnlLIwfWpRrOQMmWUxBWjD99cxHWZK98SrVzVpfrcrffY`) e publicar. Apagar o `.yml`.

## 3. Testes do porteiro
Rodar na raiz, com o porteiro que está no ar: `MF=/tmp/mf node <teste> worker/porteiro.js`.
- `decisoes-2026-12-25/testes/decisoes_teste.mjs`: a história do Iêmen agora tem de abrir, nas 4 línguas, na série, na página do Arthur e no mapa do site. "Um amigo na fronteira" segue retida. **174 certos, 0 falhas.**
- `seo-2026-12-26/testes/seo_teste.mjs`: o mesmo; aceita também os endereços antigos de `/waslives`, que desde hoje levam a `/lives#conversa` (e confere se a âncora existe). Sem argumento, testa o porteiro no ar, e não mais a cópia de 26/12. **2.584 certos, 2 falhas**, as duas pela mesma causa: o edital de 2022 saiu do site em 26/12, mas ainda está no índice da busca.

Outros que falham, sem defeito no porteiro (não mexi):
| Teste | Falhas | Por quê |
|---|---|---|
| `teaser/porteiro_teste.mjs` | 3 | usa chave de ensaio; com o HASH trocado, como faz o `roda.sh`, 44 de 44 |
| `uma-foto/caiaque-vs-lava/testes/decisoes_teste.mjs` e `seo_teste.mjs` | 33 e 60 | cópias antigas dos dois acima |
| `perfis-lancamento-2026-12-26/testes/porteiro_teste.mjs` | 516 | compara com uma proposta de 26/12 mais velha que o porteiro no ar |
| `huni-kuin-fora/teste_porteiro.mjs` | não roda | procura um trecho do porteiro que já mudou |
| `seo-ld-2026-12-26/testes/ld_teste.mjs` | não roda | falta a cópia do porteiro na pasta |
| `sobras-conteudo-2026-12-26/rss/teste_icone.mjs` | não roda | o remendo não encaixa mais no porteiro |
| `alts/principais/teste.mjs` | não roda | falta o pacote `jsdom` |
| `rss-2026-12-26/testes/gerador_teste.mjs` | não roda | só aceita rodar numa cópia em `/tmp` |

Os dois `roda.sh` (25 e 26/12) ainda usam cópias antigas do porteiro, com a história retida: não servem mais.

## Conferido
Chromium, com o `tema-1.1.45.js` de verdade.
- `testes/cabecalho.py`: 30 casos com o cabeçalho novo, 4 línguas por amostra, 390 a 1440, claro e escuro. Título sem salto na carga, logo sem cobrir o título, sem rolagem lateral, contraste mínimo 14,3.
- `testes/home.py`: 1.4.0 e 1.5.0 iguais nas 4 línguas (endereço, texto, selo, foto e corte) e imagem idêntica em 1440, 820 e 390. Lista fora do ar, quebrada e sem resposta: volta ao jeito de hoje. A ordem bate com as telas reais de hoje (16h26): 9 de Sobreviventes, 9 de Mistérios e os 6 do Tribunal que aparecem na tela.
**Não conferido:** as páginas reais, Safari e Firefox, leitor de tela.
