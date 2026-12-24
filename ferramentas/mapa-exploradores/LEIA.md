# Mapa da aventura: base dos Grandes exploradores (24/12/2026)

Pedido do Alberto: exploradores no mapa, na cidade natal; o card diz onde a pessoa nasceu; gente nova entra sozinha. Aqui estão os dados e a rotina. A camada está em `mapa-aventura-v98.js` (ver `ferramentas/mapa/LEIA.md`).

## Arquivos
| Arquivo | O que é |
|---|---|
| `nascimentos.json` | Um registro por perfil: 246 publicados e 24 novos, 270 ao todo |
| `gerar_exploradores.py` | Junta o CMS com `nascimentos.json` e grava os 4 arquivos do mapa |
| `.github/workflows/mapa-exploradores.yml` | Roda todo dia às 6h20 de Brasília e à mão |
| `cores.json`, `cores.md`, `icone-pessoa.svg` | Cores das categorias, regras de uso e ícone |
| `divergencias.md` | Onde a ficha no ar e a fonte não batem |
| `sem-confirmacao.md` | O que falta confirmar |
| `teste/` | Saída do teste com cópia do CMS de 24/12. Pode apagar |

## Quantos por precisão
| Precisão | Todos (270) | Publicados (246) | Ponto no mapa |
|---|---|---|---|
| cidade | 214 | 199 | sim |
| regiao | 28 | 21 | sim, aproximado, com nota |
| disputado | 15 | 15 | sim em 13; sem ponto em 2 (Cabrillo e Dejnev) |
| pais | 11 | 10 | não |
| desconhecido | 2 | 1 | não |

Nos arquivos de produção (24/12): 255 pessoas no mapa e 15 sem ponto. Essas 15 vão numa lista à parte (`sem`), para a página de Exploradores poder mostrar o nome e a frase.

## Quanto está confirmado
| `confirmacao` | Quantos | O que quer dizer |
|---|---|---|
| `forte` | 68 | Li numa fonte forte: dicionário biográfico, enciclopédia assinada, universidade, NASA |
| `segunda` | 119 | Só a Wikipédia confirma a ficha |
| `sem_confirmacao` | 83 | Só a ficha do site diz (64 publicados e 19 novos) |

Cada registro guarda em `fonte` o título, o endereço e o que a fonte diz.

## Formato de um registro
`slug`, `precisao`, `pais` (código de 2 letras), `lon`, `lat`, `lugar`, `frase` e `nota` (pt, en, es, fr), `fonte`, `consulta`, `confirmacao` e:
- `ponto`: `geonames` (185, coordenada conferida com o GeoNames), `aproximado` (40, lugar pequeno demais para a base; posto à mão e comparado com as localidades vizinhas) ou `regiao` (30).
- `revisar`: aparece quando o mapa segue a fonte e a ficha ainda diz outra coisa.

O ponto é sempre o centro da cidade ou da vila, nunca a casa. Pessoa viva: só a cidade já pública; sem ela, só o país, sem ponto.

## Formato do arquivo do mapa (`exploradores-1-{língua}.json`, cerca de 37 KB comprimido)
- `cats`: `[código, nome, cor]`. São 12: as 11 do CMS e Heróis Invisíveis, que no CMS estão sem categoria principal.
- `e` (no mapa): `s` endereço, `n` nome, `c` categoria (posição em `cats`), `k` anos, **`fr` frase “Nasceu em…”**, `l` lugar, `x`, `y`, `t` resumo, `f` foto leve (em `v1/`), `fc` crédito, `p` (`r` região, `d` disputado, `a` ponto aproximado de lugar certo), `nt` nota.
- `sem`: os mesmos campos, sem ponto, resumo e foto.

A foto é a primeira da ficha. Nem sempre é um retrato (a de Susi, por exemplo, é uma cabana).

## Explorador novo
1. Publicar o perfil no CMS, com a categoria principal.
2. Acrescentar uma linha em `nascimentos.json`, nas 4 línguas, com a fonte.
3. Rodar `python3 ferramentas/mapa-exploradores/gerar_exploradores.py --conferir`: acusa país errado, língua faltando e repetido.
4. Rodar “Mapa: exploradores” ou esperar o dia seguinte.

**Entrar sozinho depende do passo 2.** Nome, foto, resumo e categoria vêm do CMS, mas o lugar de nascimento precisa de pesquisa. Sem a linha, a pessoa fica fora do mapa e aparece como “SEM REGISTRO” no topo de `exploradores-log.txt` e em aviso amarelo na rodada. O mesmo assistente que escreve o perfil deve deixar a linha pronta. Os 24 novos já têm.

## Como ligar
1. Enviar ao GitHub esta pasta e o `mapa-exploradores.yml`.
2. Os arquivos já estão em `v1/mapa-aventura/exploradores/`, feitos com cópia do CMS de 24/12 e as filas dos lotes 1 e 2. Rodar “Mapa: exploradores” troca pelos textos do CMS no ar.
3. A camada visual lê esses arquivos.

**Desfazer:** apagar o workflow.

## Dúvidas
1. Heróis Invisíveis ganha cor e filtro próprios, como fiz, ou cada pessoa vai para uma das 11 categorias?
2. Muita gente no mesmo ponto (7 em Londres): resolvido, o círculo abre a flor.
3. Duplas: Villas-Bôas está em Botucatu (Orlando nasceu em Santa Cruz do Rio Pardo). Oleg e Sophie está em Toulon, cidade de Sophie.
4. O lugar exato da antiga Osogun, de Samuel Ajayi Crowther, não foi achado. O ponto está perto de Iseyin.
5. Os textos em inglês, espanhol e francês foram escritos por mim e não passaram por segunda leitura.
