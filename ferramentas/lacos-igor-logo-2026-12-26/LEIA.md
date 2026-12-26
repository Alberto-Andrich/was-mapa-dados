# Laços, igor-bely e logo sobre o título (26/12/2026)
**Nada foi publicado.** Gerador: `gerar.py` (usa `ajustes-153-fim.js`). Nenhum arquivo antigo foi mexido.

## Arquivos novos e onde trocar
| Novo (em `v1/`) | Entra no lugar de | Onde a antiga é chamada | integrity |
|---|---|---|---|
| `tema/tema-1.1.40.js` | 1.1.39 | head do site, no Webflow | `sha384-KHstTwVLtFLf3+7L3Y7Dj9LrMfeg8X3i5Pxl6cwMzv1gAj+0NYSAa88MdW4k/5CO` |
| `ajustes/ajustes-1.0.53.js` | 1.0.52 | pelo tema (nada a trocar no Webflow) | `sha384-BdUJAzLwf1URAPCwzq4oiKtFIsAzS32BYnTdVgkyQ36933QS+D95dLldxKD5qwxO` |
| `lacos/lacos-1.0.6.js` | 1.0.5 | pelo ajustes (nada a trocar) | `sha384-SXGqBgNF4ZqRGNc5kGFm+2gXSG0CusHx3BwIme33DSNLpHHxBq6t/d7IcSAmBqXx` |
| `sugestoes/wascontinue-1.1.5.js` | 1.1.4 | script registrado `wascontinue`, modelos Aventureiros e Grandes exploradores | `sha384-0JDbG4xiMEd2cmvs6WopCqfFkomQdUvxZ/JxVq7FjhwtC4igtd2xN2a1VgKy74ux` |
| `sugestoes/wassugestoes04.json` | 03 | pelo wascontinue 1.1.5 | não usa |
| `destinos/wasdestav-1.0.3.js` | 1.0.2 | script registrado `wasdestav`, modelo Destinos (rodapé) | `sha384-32BtEXM6wv1eBpLdcYQSH6HA2Ksj6uP0BTj1oexKIONhHvqUnHx0Pf7AS+MIT7re` |
| `destinos/wasdestav-dados-3.json` | dados-2 | pelo wasdestav 1.0.3 | não usa |
| `linha-do-tempo/linha-do-tempo-1.10.1.js` | 1.10.0 | código da home (`F='linha-do-tempo-1.10.0.js'`) | `sha384-aX8XhVP4F2PwnviPg/q3XhT/EF7foNzWDJkBBXfVWY9spQUtwV9AkG7aLjQO051m` |
| `globo-tempo/globo-tempo-1.8.6.js` | 1.8.5 | rodapé da página do Mapa da aventura (linha `<script src>`) | `sha384-YVE78MqEqPzaEh6z5/fN7ASvkeQXfJvM/3oFPaBVj5XRsFwLT1m6A87DQ/iyh4uo` |

Publicar primeiro os arquivos no Worker; só depois trocar no Webflow. Na home há uma reserva (jsDelivr) presa a um commit antigo, sem a 1.10.1: se o Worker falhar, a reserva não acha o arquivo. Trocar também o commit nessa linha.
**Desfazer:** voltar cada número ao anterior.

## 1. Textos
- Laços: 32 textos (8 laços, 4 línguas). Mike: esquis e trenós de cães. Beto e Igor: navegaram até Arctic Bay. Nos laços do Alberto e do Socci, "travessia" virou "viagem": **os perfis deles ainda dizem "travessia"**, e essa pergunta ao Alberto segue aberta.
- Linha do tempo: 20 textos ("uma das maiores" no Encontro das Águas; Passagem Noroeste). O JSON de 6,8 MB não foi copiado: o script troca as frases ao carregar. Globo: 4 textos, do mesmo jeito.
- O gerador antigo (`ferramentas/lacos/dados.py`) ainda tem os textos velhos: corrigir antes de gerar outra versão.

### Mesmos erros em outros arquivos em uso, NÃO corrigidos
| Arquivo | Erro | Quem chama |
|---|---|---|
| `mapa-expedicoes-was.json` | "cruzaram a Passagem Noroeste" | mapa-aventura-v104 |
| `mapa-rotas.json`, `rotas-indice.json` | "atravessaram a Passagem Noroeste" | mapas e páginas de rotas |
| `mapa-aventura/mapa-destaques-v5.json` | Pantanal com "a maior densidade de onças-pintadas do mundo" | mapa-aventura-v104 e mini mapas |
| `i18n/dados-v4-en/es/fr.json` | traduções dos três acima (a chave é o texto em português: mudar tudo junto) | mapa-aventura e mini mapas |
| `busca/indice.json` | descrições antigas de Beto e Igor ("cruzou a Passagem Noroeste") | busca: gerar de novo a partir do CMS |
| `home/wasreportagenshome-1.1.10.js`, `wassugestoes04.json` (cartão da Rota Polar) | "atravessaram o Ártico canadense": dúvida, não erro provado | home; wascontinue |
| `lacos-1.0.6.js`, Celso e Coronel Leite | "série Parques" (lote C: "Parques SP"); "mais de 25 anos" sem dizer a fonte | esperar o lote C ser gravado |

## 2. igor-bely
Trocado nos 7 lugares das sugestões, no wasdestav (3 destinos) e nos dados dele. Também "Igor Belly" virou "Igor Bely" no cartão da Rota Polar. `oleg-and-sophie-belly` é o endereço certo dos pais e ficou. O ajustes ainda conserta links antigos, de propósito.

## 3. Logo sobre "Nossa equipe"
- **Visto no espelho (500 e 600 px, escuro):** abaixo de 768 o logo desce para baixo da barra (80 a 147 px), mas a faixa do título começa em 90 px. O título fica sob ele. A 768 está certo. Em perfis, o `avfundo-1.1.0.js` abre o espaço; nas outras páginas ninguém abre. Na Filmoteca o logo fica na barra (10 a 76 px) e não cobre nada; não achei o que muda lá.
- **Correção:** o ajustes mede as letras do título e o logo. Se um cobre o outro, a faixa ganha só o espaço que falta. Vale em qualquer página com `.pg-avex-section` e quando a janela é estreitada (defeito já anotado nos perfis).
- O CSS que desce o logo está no Webflow, fora do repo. Não vi a regra.
- `/content/photo-galleries` tem o mesmo defeito anotado em 24/12; se o cabeçalho dela não for `.pg-avex-section`, continua.
- O espaço entra quando o script roda: pode haver um pequeno pulo ao abrir.

## 4. Frase dos cartões
Letra continua em 13 px. Só a palavra que não cabe quebra com hífen ("Espeleomergu-lhador"). A divisão é por regra simples de sílabas; em inglês e francês pode cair num ponto incomum.

## Teste
`node teste/teste.js` (antes e depois; `nova` só a nova): Quem somos e perfis do Mike (pt, en, fr) e do Igor (es), claro e escuro, 390, 500, 768, 1400, e estreitar de 1400 para 500 e voltar. Nova: 0 falhas em 40. A antiga repete o logo sobre o título, a palavra fora do cartão e a faixa sumida no Igor.
`node teste/dados.js`: 20 de 20 e 4 de 4 trocas nos dados reais.
Espelho: 4 aberturas (Quem somos 2 vezes, mike-oshea, Filmoteca).

## Não testado
Arquivos novos no espelho; linha do tempo, globo e wasdestav na tela; celular de verdade; CSS real do Webflow (a página de teste imita as medidas); versões registradas hoje no Webflow (li cópias de 26/12 de manhã e os LEIA).

## Aplicado no Webflow em 26/12, 15h57 (espelho; oficial depois da conferência)
- Head: tema 1.1.39 → 1.1.40. `wascontinue` 1.1.4 → 1.1.5 (Aventureiros `64deae254b5dc28b31804208`, Grandes exploradores `6b0837c0a87db1ef502abea0`). `wasdestav` 1.0.2 → 1.0.3 (Destinos `6b0837c91c01a8c7356ac753`).
- FALTA: linha do tempo 1.10.1 (embed `5dc554ad-87d5-9c37-ce6e-cb8e1a700152` da home, nas 4 línguas) e globo 1.8.6 (rodapé do Mapa da aventura, junto com o mapa v105). A reserva jsDelivr da home já aponta para a 1.9.4: não precisa mudar.
