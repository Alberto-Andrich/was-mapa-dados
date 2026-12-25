# Gnus no Mapa da aventura: trocas exatas (25/12/2026)
Nada foi criado em `v1/mapa-aventura` nem em `ferramentas/mapa`. Cada "antes" foi achado UMA vez no arquivo, por programa.
Lidos hoje pela v99 (e pela v100 do repositório): `mapa-destaques-v2.json`, `mapa-fauna-ativ-v2.json`, `v1/i18n/dados-v2-{en,es,fr}.json` e `guias/guias-1-{pt,en,es,fr}.json`.
Atenção: a tabela do DADOS-VELHOS diz `i18n/dados-v2-*`; o caminho certo é `v1/i18n/dados-v2-*`. Os `dados-{en,es,fr}.json` sem v2 são da v98: não mexer.

## 1. Português (arquivos novos, por exemplo `-v3`)
| Arquivo | Lugar | Antes | Depois |
|---|---|---|---|
| `v1/mapa-aventura/mapa-destaques-v2.json` | `[23].fauna` (Parque Nacional do Serengeti) | A grande migração de mais de 1,5 milhão de gnus e zebras, leões, guepardos, leopardos, elefantes e crocodilos do Mara. | A grande migração de centenas de milhares de gnus e zebras, leões, guepardos, leopardos, elefantes e crocodilos do Mara. |
| `v1/mapa-aventura/mapa-fauna-ativ-v2.json` | `FA.pontos[16].hist` (Grande Migração no Masai Mara) | Cerca de 1,3 milhão de gnus fazem todo ano o circuito entre o Serengeti, na Tanzânia, e o Masai Mara. | Centenas de milhares de gnus fazem todo ano o circuito entre o Serengeti, na Tanzânia, e o Masai Mara. |

## 2. Dicionários (arquivos novos `v1/i18n/dados-v3-{en,es,fr}.json`)
A frase em português é a CHAVE. Trocar chave e valor juntos com a tabela 1; se só um lado mudar, o texto aparece em português nas outras línguas. A chave nova é igual, letra por letra, ao "Depois" da tabela 1.

**Chave A**, antes: `A grande migração de mais de 1,5 milhão de gnus e zebras, leões, guepardos, leopardos, elefantes e crocodilos do Mara.`
Chave A, depois: `A grande migração de centenas de milhares de gnus e zebras, leões, guepardos, leopardos, elefantes e crocodilos do Mara.`
| Língua | Valor antes | Valor depois |
|---|---|---|
| en | The Great Migration of more than 1.5 million wildebeest and zebras, lions, cheetahs, leopards, elephants and Mara crocodiles. | The Great Migration of hundreds of thousands of wildebeest and zebras, lions, cheetahs, leopards, elephants and Mara crocodiles. |
| es | La gran migración de más de 1,5 millones de ñus y cebras, leones, guepardos, leopardos, elefantes y cocodrilos del Mara. | La gran migración de cientos de miles de ñus y cebras, leones, guepardos, leopardos, elefantes y cocodrilos del Mara. |
| fr | La grande migration de plus de 1,5 million de gnous et de zèbres, lions, guépards, léopards, éléphants et crocodiles de la Mara. | La grande migration de centaines de milliers de gnous et de zèbres, lions, guépards, léopards, éléphants et crocodiles de la Mara. |

**Chave B**, antes: `Cerca de 1,3 milhão de gnus fazem todo ano o circuito entre o Serengeti, na Tanzânia, e o Masai Mara.`
Chave B, depois: `Centenas de milhares de gnus fazem todo ano o circuito entre o Serengeti, na Tanzânia, e o Masai Mara.`
| Língua | Valor antes | Valor depois |
|---|---|---|
| en | About 1.3 million wildebeest make the circuit between the Serengeti, in Tanzania, and the Masai Mara every year. | Hundreds of thousands of wildebeest make the circuit between the Serengeti, in Tanzania, and the Masai Mara every year. |
| es | Cerca de 1,3 millones de ñus hacen cada año el circuito entre el Serengeti, en Tanzania, y el Masái Mara. | Cientos de miles de ñus hacen cada año el circuito entre el Serengeti, en Tanzania, y el Masái Mara. |
| fr | Environ 1,3 million de gnous font chaque année le circuit entre le Serengeti, en Tanzanie, et le Masai Mara. | Des centaines de milliers de gnous font chaque année le circuit entre le Serengeti, en Tanzanie, et le Masai Mara. |

## 3. Guias: não editar à mão
`guias/guias-1-{pt,en,es,fr}.json`, item `masai-mara-national-reserve` (hoje `g[276]`), campo `t`: vem do `resumo` do CMS. Depois da fila 4, rodar `ferramentas/mapa/gerar_guias.py` (rotina `mapa-guias.yml`).
| Língua | Antes | Depois |
|---|---|---|
| pt | mais de um milhão de gnus e zebras | centenas de milhares de gnus e zebras |
| en | more than a million wildebeest and zebras | hundreds of thousands of wildebeest and zebras |
| es | más de un millón de ñus y cebras | cientos de miles de ñus y cebras |
| fr | plus d’un million de gnous et de zèbres | des centaines de milliers de gnous et de zèbres |

## 4. No script do mapa (próxima versão, por quem cuida dele)
Trocar três nomes: `mapa-destaques-v2.json`, `mapa-fauna-ativ-v2.json` e `i18n/dados-v2-` pelos novos. Publicar os JSON antes do script. Se já existir algum `-v3`, usar o número seguinte.
