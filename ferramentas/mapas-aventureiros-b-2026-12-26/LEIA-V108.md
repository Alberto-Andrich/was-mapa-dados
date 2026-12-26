# Mapa da aventura v108 e mini-mapas novos (26/12/2026)
Nada foi publicado. Nenhum arquivo antigo foi mexido. Gerador: `gerar-v108.py`. Teste: `node teste/teste-v108.js`.
Decisões: 17h49 (nome de filho criança sai do site; a idade também), 17h54 (hábito do Waldemar; Rota Polar). Aqui não se escreve o nome.

## 1. Arquivos novos em `v1/`
| Arquivo | Base | O que muda | sha384 |
|---|---|---|---|
| `mapa-rotas-v2.json` | `mapa-rotas.json` | rota Patagônia sem nome e idade (2 textos); Rota Polar (1) | `sha384-Eq7N3dcaVtqJ9ThCFx+d+yh/01rIRem6Qx8h4vfVNJuJrxuLPxBb2OCF0b8uE1ns` |
| `rotas-indice-v2.json` | `rotas-indice.json` | o mesmo, nas 4 línguas (12). Nenhum script do site lê | `sha384-J8sVSAcWDJjqqL1IP/NLJO0tc5sLrMLRFNvWp9fkv4itoKcVeJS76MfQG8347IzI` |
| `mapa-expedicoes-was-v2.json` | `mapa-expedicoes-was.json` | Rota Polar (1) | `sha384-8DxjNAZ9I/C7U3AZWyDyrO3Jjy/HPznCfW9fTKIp1lNsW3R3fcnZGJNkPnU54ctl` |
| `i18n/dados-v6-en.json` | `dados-v5-en` | os 4 textos acima, chave em português e tradução juntas | `sha384-WJEkKoU7cCnLEUpdTV5G8GNOBVXPA6wjeD2sn9y/wG2HG0y4IGQiEWzEmvAyj5Gn` |
| `i18n/dados-v6-es.json` | `dados-v5-es` | idem | `sha384-Gr5M+4pQr748W4B6NjpA4Yn59IR7b4GUi6QlxnQJPVg/lK8HoYPh/x6XYOZa5haS` |
| `i18n/dados-v6-fr.json` | `dados-v5-fr` | idem | `sha384-ZrRS6DYeqkIFiXTc6cffVZWSXkgNO36fJIh4NtSZ9FjmWFP5ANrKklOljGqfcHev` |
| `mapa-aventura/mapa-aventura-v108.js` | v107 | só 3 endereços: `mapa-rotas-v2`, `mapa-expedicoes-was-v2`, `dados-v6` | `sha384-dC5+01uqaoH3tRDSYxT5zykfEERZXV8xUNIKQ4yNepBnk2sBtQkKQjLyjoKyzQ60` |
| `mini/mini-mapa-aventureiros-v4.js` | v3 | ponto Marumbi (4 textos) | `sha384-TpW2ionfvPwRAItk3/Dysi2JxjuSoKPTG8jZNlq5XVkU4ra8RWE0o8XuFrxQXyiL` |
| `mini/mini-mapa-reportagens-v6.js` | v5 | nome (24 textos); `dados-v4` vira `dados-v6` | `sha384-dQQamI8hZdCKKrtdrN4AOuqLrNqhBVu4y6dMDXvdZa0RsZkANWWpCWgFlrl9WsJr` |
| `mini/mini-mapa-destinos-v88.js` | v87 | nome (48), Marumbi (4); `dados-v6` | `sha384-8XHZhuRhYneiw1sFrVw51flD5Uu5phUlh5qMCZ+eu0AdwoUs0/1QCoKAqiji99Gd` |
| `mini/mini-mapa-v144.js` | v143 | nome (48), Marumbi (4); `dados-v6` | `sha384-PtvpJTXOLhJM3tzVGJrpCeBuQvaVp6XDYGK52+42MoR4gbCfy5tNWYu1lSSyUk0R` |

O Marumbi também estava, sem aparecer, nos mapas dos destinos e dos exploradores: saiu junto.

## 2. Frase da Rota Polar
Igual à da linha do tempo 1.10.1 e à da v107, palavra por palavra: "navegaram pela Passagem Noroeste no Igloo ... e chegaram a Arctic Bay em 3 de setembro" (expedições) e "navegaram a vela pela Passagem Noroeste no catamarã Igloo ... e chegaram a Arctic Bay" (rotas). Não pus "até Arctic Bay" ao lado do verbo porque a mesma ficha já diz a chegada. Na tela, nada muda da v107 para a v108. A tabela `COR105` ficou no código, por causa do Pantanal.

## 3. O que trocar no Webflow
**Ordem: enviar os 11 arquivos e esperar 200 nos 6 `.json`. Só depois trocar as linhas.** Sem os `.json`, as rotas somem e en, es e fr ficam em português.
As linhas de hoje são `<script src="https://was-mapa-dados.albertoandrich.workers.dev/v1/..." defer></script>` (a do Mapa da aventura não tem `defer`), sem `integrity`. Trocar só o número. Se puser `integrity`, juntar `crossorigin="anonymous"`.

| Onde | Id | Linha antiga | Linha nova |
|---|---|---|---|
| Mapa da aventura, rodapé da página | `6b072e4ec1da4130bfc80325` | `mapa-aventura/mapa-aventura-v104.js` (cópia da manhã; hoje deve ser v107) | `mapa-aventura/mapa-aventura-v108.js` |
| Modelo Aventureiros, rodapé | `64deae254b5dc28b31804208` | `mini/mini-mapa-aventureiros-v1.js` (rodada 14) | `mini/mini-mapa-aventureiros-v4.js` |
| Reportagem World by Land, script de página | `6b079f60d5a645e8c1acc3ea` | `wasminimapa` 204.0.0 | registro novo (205.0.0, se livre) para `mini/mini-mapa-reportagens-v6.js`, com o sha384 da tabela (obrigatório) |
| Modelo Destinos, rodapé (sem pressa) | `6b0837c91c01a8c7356ac753` | `mini/mini-mapa-destinos-v86.js` ou `v87` | `mini/mini-mapa-destinos-v88.js` |
| Modelo Grandes exploradores, rodapé (sem pressa) | `6b0837c0a87db1ef502abea0` | `mini/mini-mapa-v142.js` | `mini/mini-mapa-v144.js` |

- **As outras 12 reportagens** (ids em `ferramentas/consertos-2026-12-25/APLICAR.md`, item 4) usam o mesmo registro. O nome só aparece em World by Land, mas o arquivo antigo o leva nas 12: trocar quando der.
- **Antártica** (`6b08b0ee1969eb7b674378a0`) tem a linha no rodapé: `mini-mapa-reportagens-v5.js` por `v6`. Também sem pressa. A última cópia que tenho dela é de 25/12, com a v3.
- No script de página, trocar a versão na lista inteira com `set_page_scripts`: `add_page_script` joga o script para o fim.
- Exploradores: v144 traz também o que a v143 mudou (nada na tela de lá).
- Nos mini-mapas em en, es e fr, a ficha dos Destaques WAS passa a dizer o continente na língua da página. É o que faltava com o `dados-v4`.

**Desfazer:** v107; aventureiros-v2; reportagens-v5 (204.0.0); destinos-v87; v142. As versões antigas têm o nome.

## 4. Quem chama cada arquivo antigo
| Arquivo | Quem usa |
|---|---|
| `mapa-rotas.json`, `mapa-expedicoes-was.json`, `dados-v5-*` | só o Mapa da aventura (até a v107). Os mini-mapas pedem um `mapa-rotas.json` antigo, fixo no jsDelivr (commit 387bc7d), e só se o mapa citar uma rota (`cfg.rot`); nenhum mapa da tabela cita. Baixei essa cópia: não tem o nome. Ficou como estava |
| `dados-v4-*` | mini-mapas reportagens-v5, destinos-v87, v143 |
| `dados-{en,es,fr}.json` fixos no jsDelivr | mini-mapa dos aventureiros e reserva dos outros. Baixei os três: não têm o nome. Ficou como estava: 30 frases das camadas antigas dele não existem no v6 |
| `rotas-indice.json` | nenhum script do site |
| `worker/` | não cita nenhum deles |

**Nenhum outro `.js` novo é preciso.**
**Ferramentas:** `ferramentas/rotas_derivados.py` e `ferramentas/globo_tempo.py` ainda leem `mapa-rotas.json` e `rotas-indice.json`. Antes de rodar de novo, apontar para os `-v2`: senão a frase antiga volta.

## 5. Globo e linha do tempo
Rodei a correção verdadeira do globo 1.8.6 e da linha 1.10.1 sobre os dados, nas 4 línguas: sobram **zero** frases de "cruzaram/atravessaram a Passagem Noroeste" sobre a Rota Polar. Dentro de `globo-tempo-dados.json`, `linha-do-tempo-detalhes.json` e `linha-do-tempo-fr.json` a frase antiga continua; quem corrige é o script. A reserva da home (linha do tempo 1.9.4 no jsDelivr) não corrige.

## 6. Pedidos de 18h05
- **"301 mil km" de Roy e Michelle:** não aparece em nenhum mapa, globo ou linha do tempo. Está em `v1/busca/indice.json`, 8 textos (2 por língua), copiados do CMS: corrigir o CMS e gerar a busca de novo. Ela também ainda diz que Beto e Igor "cruzaram" a Passagem Noroeste.
- **Brejões:** os mapas do Alberto e do Socci já dizem que os dois dirigiram o filme, nas 4 línguas. Nada mudou.

## 7. Conferido
`node --check` nos 5 scripts; JSON válido; mesmas fichas (301 rotas, 4 expedições; 298, 14, 308 e 398 mapas); todos os textos que mudaram listados pelo teste; carregador verdadeiro da v107 e da v108 nas 12 camadas e 4 línguas, só 2 textos diferentes; busca pelos nomes da lista: zero nos arquivos novos e nesta pasta.
**Não conferido:** a tela (claro, escuro, celular) e o que está hoje no Webflow.

## 8. Para decidir
- Os mapas dos perfis do Alberto e do Socci ainda dizem "a travessia de Beto Pandiani e Igor Bely num catamarã, de Tuktoyaktuk a Arctic Bay" e "acompanharam a travessia por terra". Não é a expressão combinada; ficou.
- As versões antigas em `v1/` e o histórico do git ainda têm o nome.
