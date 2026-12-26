# Segunda leitura das sobras de 26/12/2026
Feita por quem não escreveu. Nada foi gravado no Webflow nem publicado. Os 112 arquivos novos já estão em `v1/` do repo (nenhum existia antes, nada foi sobrescrito). **Não extrair mais o `v1-sem-segunda-leitura.tar.gz`: ele tem as versões erradas e passaria por cima das certas.** Pode ser apagado.

## Veredito
| Item | Veredito |
|---|---|
| 8 scripts da tabela abaixo, com os `.json` e as 96 imagens | PODE APLICAR |
| Fila `livros-302-mil-2026-12-26` (8 itens) | PODE, só se a trava responder PODE GRAVAR |
| Fila `livros-trilhos-2-2026-12-26` (4 itens) | **NÃO APLICAR** sem o Alberto (ver abaixo) |
| `textos-webflow.json` (home e textos alternativos, 4 línguas) | PODE APLICAR |
| Instagram de 29/12 (8 telas e legenda) | PODE PUBLICAR, com o ok dele de sempre |
| `proposta-aconcagua-altitude.json` | Não li: é de outro assistente |

**Por que não a `livros-trilhos-2`:** ela tira da página de O Mundo ao Lado o aviso "Não repita: deitar ou andar em trilhos mata". O Alberto disse SIM a esse aviso em 26/12, 18h01 (DECISOES-ALBERTO), e não achei decisão posterior. O próprio LEIA diz que a foto dos trilhos está no campo `foto-do-card-livre` e aparece enquanto o mosaico não carrega ou se ele falhar. A fila está bem montada, só não deve ir sem alguém olhar a página no espelho e ele concordar.

## O que estava errado e foi corrigido
1. **sha384 do `infograficos-1.0.0.js` não batia com o arquivo.** Com o valor do LEIA, o navegador recusaria o script e nenhuma imagem trocaria.
2. **Crédito das fotos do Igor** sem "WAS": trocado por "Igor Bely / WAS / Rota Polar" em `wascredcards-13`, `wasmos49`, `wasmosaico-1.0.8` e nas imagens. Também "Alexandre Socci / WAS / Rota Polar", pela mesma regra (V7, 24/12), porque os dois aparecem na mesma imagem.
3. **"Travessia" da Rota Polar** nas sugestões (`wassugestoes05`): "atravessaram o Ártico canadense" virou "navegaram pelo Ártico canadense" (4 línguas) e "a travessia brasileira Rota Polar" virou "a viagem brasileira Rota Polar" (só existia em português).
4. **Infográficos, "4 em 300":** "fizeram a travessia / cruzaram" virou "fizeram a rota" nas 4 línguas (o Igloo está entre os quatro). "Travessia completa" ficou só para o Amundsen.
5. **Traduções nas imagens:** inglês "Stuck on land" virou "Held ashore"; espanhol "Detenidos" (parece prisão) virou "Retenidos"; espanhol "cruces del Ecuador" (o país) virou "cruces del ecuador"; francês do "dia a dia" não dizia que a espera era pelo gelo, e o de "quatro em trezentos" não dizia "só".
6. Altura da imagem "dia a dia" de celular no script: 1179 virou 1196.
`gerar.py` e `infograficos/textos.py` foram atualizados; `gerar.py` reproduz os arquivos de `v1/` byte a byte.

## Trocas para o Webflow (sha384 recalculados)
| Novo em `v1/` | Sai | Onde | sha384 |
|---|---|---|---|
| `legendas/waslegendas-1.0.26.js` | 1.0.25 | script registrado `waslegendas` (site) | `sha384-Ia6J0bVmqUangLgkIhVZn7nCLZZVx9kEEHlQJ1IjkAY9j0sc4xgNKUAH/7V5w4x4` |
| `livros/wasmosaicolivros-1.2.50.js` | 1.2.49 | script registrado (Biblioteca e Rota Polar) | `sha384-GqUvy86GU4/HGTHIG9MigE+dLOaJaumCvPFB0dghJSmN74VafykDofZ6nL5bLSZ3` |
| `site/wasmosaico-1.0.8.js` | 1.0.7 | home, elemento `33052793-ae7c-236c-2a26-1f9da0f724f6` | `sha384-nITPshX8eBf16g2NkSyxd99zX/Y4HxrY/q77epPw3mSuwWoBW7meDY7W8LceqOz3` |
| `sugestoes/wascontinue-1.1.6.js` | 1.1.5 | script registrado `wascontinue`, modelos Aventureiros e Grandes exploradores | `sha384-ilpckH+uPxp4+CVoiczGwYO0M3JPB8y3t+xwK0BXFQ1c5sAlKMNCqojiQ69Ck2Un` |
| `destinos/wasdestav-1.0.4.js` | 1.0.3 | script registrado `wasdestav`, modelo Destinos | `sha384-1/XqUp/uLYpyd+0XHqRDJQUvFe0fz6LrlQHbUlDVbO8dYn8M2oVGIkhXhsUF3tAG` |
| `mapa-aventura/mapa-aventura-v109.js` | v108 | Mapa da aventura, rodapé (`6b072e4ec1da4130bfc80325`) | `sha384-sKJBqjpfTVhlmd5qi2J18UjBy10xPwPdUoLGqCyr2XrYHwtm/ugpBf5Ei+zsXhIj` |
| `uma-foto/entrada-1.1.6.js` | 1.1.5 | página Uma foto, uma história | `sha384-oueklqnFsN+wPdd6mCH6AdaVLpgdoqlG/HgAAKtc3BHCwO40Gix+s73TQr5RAj5z` |
| `infograficos/infograficos-1.0.0.js` | novo | rodapé da Rota Polar (`6b08111f9e65b4d1cf73b288`) e de World by Land (`6b079f60d5a645e8c1acc3ea`), depois dos outros scripts | `sha384-+I+Q5KCOhqf2lbMUg9ElTrEuYby44aGQLo1V/7sW3Lrnq2NVU/fGK1iUYlbakrEw` |

## Ordem
1. Enviar `v1/` e esperar 200 nos `.json`, `.js` e `.webp` novos.
2. Conferir no Webflow se a versão que está no ar é mesmo a da coluna "Sai".
3. Trocar as 7 linhas de script; por último, pôr a do `infograficos-1.0.0.js`.
4. Aplicar `textos-webflow.json`, relendo o "antes" de cada elemento.
5. Fila `livros-302-mil`: `gravar.py` em teste, `confere_trava.py`, e só com PODE GRAVAR.
6. Publicar o espelho; olhar home, Rota Polar, World by Land, um explorador e um destino, no claro e no escuro, no celular e no computador. Depois o oficial.
7. Refazer o índice da busca (`v1/busca/indice.json` ainda diz 301 mil km, nas 4 línguas).

## Como foi conferido
- **Scripts:** comparação palavra a palavra com a versão que sai: só muda o previsto. `node --check` nos 8. Os `.json` apontados existem. As 96 imagens existem com a medida que o script declara.
- **Troca das imagens:** `teste-infograficos.py` passou (4 línguas, celular e computador, imagem que falha, giro da tela), com as imagens novas.
- **Imagens:** abri as 24 de computador e as 24 de celular (estas de duas em duas). Nada cortado nem sobreposto. As de 960 e 540 px são reduções das mesmas; não abri uma a uma.
- **9 cartões:** en, es e fr contra o português: nomes, anos e números iguais. Rótulo dos Exploradores: "Explorador WAS", "WAS Explorer", "Explorador WAS", "Explorateur WAS", como já está no resto do site.
- **Fila 302 mil:** 8 textos sem "301", sem telefone, links na língua certa. Só há a cópia de 22/12 para comparar; por isso a trava decide.
- **Home:** o "antes" bate com a cópia de 25/12 nas 4 línguas e só muda 301 para 302.
- **Instagram:** gerei as 8 telas fora do repo e olhei todas; a 07 é igual à do repo. 302 mil km, "Mais de 500 livros", nomes, créditos e hora certos. Etapas, anos, distâncias e "mais de mil fotografias" batem com o perfil do Flávio Leão. "156 imagens" e "103 países" são dados do livro e da viagem, não contagem da WAS. As outras 7 telas não estão no repo: gerar com `python3 faz.py <pasta>`.

## Não conferido
- Nada foi visto no site nem no espelho. A versão que está no ar não foi conferida.
- Se os fatos dos cartões (anos, metros) batem com fontes externas: conferi só contra o português.

## Sobrou
- As legendas da própria página Rota Polar (texto fixo no Webflow) ainda dizem "Igor Bely / Rota Polar" na cópia de 26/12: pôr "/ WAS /".
- Roy e Michelle: no infográfico e na Biblioteca o crédito é "Roy Rudnick e Michelle Weiss / Mundo por Terra", sem "WAS". Pela regra de 24/12 seria "/ WAS / Mundo por Terra". Não mudei: perguntar.
