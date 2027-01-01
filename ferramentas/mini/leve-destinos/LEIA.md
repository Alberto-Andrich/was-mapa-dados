# Mini-mapa leve: guias de destino, aventureiros e páginas de país (01/01/2027)
Mesma divisão dos perfis (`ferramentas/mini/leve/`, v158). Nada foi enviado, gravado no Webflow nem publicado. O repositório só foi lido.

| | Antes, gzip | Depois, gzip | Menos |
|---|---|---|---|
| Guias de destino: `mini-mapa-destinos-v93` para `v94` | 931 KB | 83 KB | 91% |
| Aventureiros: `mini-mapa-aventureiros-v9` para `v10` | 875 KB | 47 KB | 95% |
| `/travel-requirements` e países: `mini-mapa-v133` para `mini-mapa-monta-v1` | 889 KB | 46 KB | 95% |

- **Dados da página:** uns 3 KB (mediana), 23 KB no maior. Só descem quando o mapa chega a 400 px da tela.
- **Guia com o mapa no `data-mm` do CMS não baixa dado nenhum.** É o caso de 1.676 das 2.048 páginas (512 guias, 4 línguas).
- **Exceção: 35 guias em francês** têm mapa com texto sem francês e baixam também `textos-fr` (264 KB): uns 347 KB no total, ainda 63% menos. A lista sai em `node prova.js destinos`. Dá para zerar pondo o `fr` que falta nesses mapas.
- Dos 83 KB dos guias, 28 KB são o dicionário de traduções DX. Ficou no motor de propósito: ele é usado na hora de desenhar.

## O que há em `saida/v1/mini/`
| Arquivo | O que é |
|---|---|
| `mini-mapa-destinos-v94.js` + `dados-destinos-1/` | 309 mapas e 3 `textos-*` |
| `mini-mapa-aventureiros-v10.js` + `dados-aventureiros-1/` | 299 mapas e 3 `textos-*` |
| `mini-mapa-monta-v1.js` | o v133 com a tabela de mapas vazia, sem pasta de dados |

Cada série tem a sua pasta. Não misturar entre si nem com `dados-1/`, dos perfis: há mapas com o mesmo nome e conteúdo diferente.

## Publicar, nesta ordem
1. Copiar `saida/v1/mini/` para `v1/mini/` (3 motores, 614 JSON). Os programas e `teste/`, sem `teste/fotos/`, para `ferramentas/mini/leve-destinos/`.
2. Em `_headers`, junto da regra de `dados-1/` que já existe:
```
/v1/mini/dados-destinos-1/*
  Cache-Control: public, max-age=31536000, immutable

/v1/mini/dados-aventureiros-1/*
  Cache-Control: public, max-age=31536000, immutable
```
3. Esperar 200 no Worker nos 3 motores e em `dados-destinos-1/antarctic-peninsula-ee6c08a0.json`, `dados-destinos-1/textos-fr-debf9356.json` e `dados-aventureiros-1/waldemar-niclevicz-db08ce34.json`. **Só depois** mexer no Webflow: sem os dados no ar, o mapa não abre.
4. Trocar uma série por vez e olhar antes da seguinte: países, aventureiros, guias.
   - Países: Nepal e `/en/travel-requirements`.
   - Aventureiros: Waldemar Niclevicz, também no celular.
   - Guias: Península Antártica, Everest em inglês no tema claro, Alasca em francês no celular.

## O que trocar no Webflow (rodapé da página ou do modelo)
Muda só o nome do arquivo. Manter `defer`, o `onerror` e a linha do `espera-1.0.1.js` antes. Guardar cópia do rodapé e ler o que está lá: esta tabela veio das cópias do repositório, não do Webflow.

| Onde | Id | Sai | Entra |
|---|---|---|---|
| Modelo dos guias de destino | `6b0837c91c01a8c7356ac753` | `mini-mapa-destinos-v93.js` | `mini-mapa-destinos-v94.js` |
| Modelo dos aventureiros | `64deae254b5dc28b31804208` | `mini-mapa-aventureiros-v9.js` | `mini-mapa-aventureiros-v10.js` |
| `/travel-requirements` | `6b2740e198044dd0f43c036a` | `mini-mapa-v133.js` | `mini-mapa-monta-v1.js` |
| Nepal | `6b27414475958e90525e474c` | igual | igual |
| Tanzânia | `6b274145b6e60066769dd91e` | igual | igual |
| Argentina | `6b274147abddd31f1a4a1e27` | igual | igual |
| Islândia | `6b2741498cc26aabb1b89a15` | igual | igual |
| Quênia | `6b274149b6e60066769ddaa8` | igual | igual |
| Austrália | `6b27414ac46ad96859eac735` | igual | igual |
| Indonésia | `6b27414b80ed56f6dc3c9d05` | igual | igual |
| Canadá | `6b27414c225a58cb2d82071e` | igual | igual |

Hoje as linhas não têm `integrity`. Se quiser pôr, com `crossorigin="anonymous"`:
- destinos-v94: `sha384-wpCQRJPFHuCzHnoTb0YXDQFgpHmvO53U15A6OpAyT6+lQAabUBTMY/zji4b1bxZu`
- aventureiros-v10: `sha384-hOLg4+7WLhmG5W4erZDfoVyOlFSgYIVqSw/z9gh0NXtJ+V2CILPtv6c3S6bdMwm7`
- monta-v1: `sha384-4RIMgq7AXBIlArEEols+jBcXh6GqB8GvwDeZgRHjPjpBXfjljFGQdgNbJrx32u7+`

**`mini-mapa-monta-v1` não serve para página com figura de mapa própria** (perfil, guia, reportagem): ele só atende quem chama `WASmini.monta`.

## Desfazer
Voltar o nome antigo no rodapé e publicar. Os três arquivos velhos ficam no lugar, completos. Não apagar as pastas de dados: páginas guardadas em cache ainda as usam.

## Lotes de guias: o que muda
**O `gerar.py` dos 30 parques não precisa de remendo.** Ele não lê nem escreve mini-mapa: o mapa de cada guia vai no `data-mm` da figura, dentro do `corpo`, e vence o motor. Conferido numa cópia: `gerar` termina em "TUDO CERTO", e as 120 páginas saem iguais no v93 e no v94 sem baixar dado nenhum. Pode entrar antes ou depois desta troca. O mesmo vale para os lotes `lote11`, `peruacu-lund` e `fauna-2026-12-29`.

O motor dos guias só recebeu mapa quando havia rota ou texto longo: 32 no v90 (`mapas-desenhados-2026-12-26/lote-3`) e 1 no v91 (`mapa-tegetthoff-2026-12-27`). Esses programas não servem mais para o v94. No lugar deles:
```
python3 -B somar.py novos.json --serie destinos --mini v1/mini --saida $P/saida/v1/mini --guia $P
```
- `novos.json` = `{"slug": config}`. Se a figura do guia tiver `data-mm`, a config precisa de `"px":1`; sem isso o mapa novo não aparece (o programa avisa).
- `--dx dic.json` soma textos ao dicionário: `{"texto em português": ["en", "es", "fr"]}`.
- `--trocar` muda mapa que já existe. `--serie aventureiros` para os aventureiros, que não leem `px`.
- Sai motor com o número seguinte. Nenhum arquivo publicado muda.

Programas que trocam texto ou camada em todos os mini-mapas (`ferramentas/mapa/versao_10x.py`, `tribunal/perfis-antartica/gerar_minis.py`) procuram `const CFG=` ou o texto no arquivo inteiro. Para estas séries: texto de mapa, `somar.py --trocar`; camada, trocar no motor e subir o número.

## Provas
| Prova | Resultado |
|---|---|
| `node prova.js destinos` | 309 arquivos iguais à tabela; 1.236 páginas da tabela; 2.048 páginas com as figuras do CMS; 120 dos 30 parques: configuração e textos iguais |
| `node prova.js aventureiros` | 299 arquivos iguais; 1.196 páginas iguais |
| `node prova.js monta` | código igual ao do v133, menos a tabela; 80 montagens das páginas de país e 1.456 com outros mapas, iguais |
| Nas duas divididas | tabela de textos igual; `data-mm` sem a língua ou quebrado: igual; sem dados, a caixa de aviso aparece depois de 2 tentativas |
| `python3 -B teste/teste_somar.py` | tirar 6 mapas, dividir e somar de volta dá o mesmo que dividir tudo |
| `python3 -B medir.py` | tamanhos |
| `PLAYWRIGHT_BROWSERS_PATH=/opt/pw-browsers python3 -B teste/fotos.py` | 7 casos: 3 guias, 1 aventureiro (2 combinações), Nepal e a página principal. 0 pixel diferente; câmera, camadas, ficha e legenda iguais. Fotos em `teste/fotos/` |

`prova.js` roda os motores sem navegador: troca só o desenho do mapa por uma anotação. As figuras dos 512 guias vêm das cópias do CMS no repositório, a mais nova de cada um (`teste/figuras.py`).

**Não testado:** site no ar e Webflow de hoje (sem acesso daqui); satélite de verdade (nas fotos ele é um quadro vazio, igual nos dois); iPhone e Safari; toque e arraste. A página do aventureiro nas fotos é de mentira, com uma figura simples; a dos guias tem o corpo do CMS, sem o modelo do Webflow. Nas fotos dos aventureiros, as camadas antigas do Webflow foram trocadas pelas do repositório.

## Não feito: quanto ainda se ganharia
| Arquivo | Hoje | Ficaria | Dificuldade |
|---|---|---|---|
| `mini-mapa-expedicoes-v2` (37 mapas) | 150 KB | uns 51 KB | simples: começo igual ao dos perfis |
| `mini-mapa-reportagens-v9` (16 mapas) | 134 KB | uns 52 KB; 68 KB na maior | simples, mas a v8 vira v9 no `worker/porteiro.js`, com `integrity` |
| `mini-mapa-reportagens-v8` (Encontros e Duelos) | 135 KB | uns 48 KB se o mapa vier sempre no `data-mm` | conferir antes página por página |
