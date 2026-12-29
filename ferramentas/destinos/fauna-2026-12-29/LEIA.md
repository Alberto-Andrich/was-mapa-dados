# Três guias de observação de fauna (29/12/2026)
Onças de Porto Jofre, chimpanzés de Gombe, lêmures de Andasibe. **Nada foi gravado no Webflow, publicado nem enviado ao GitHub.** Nenhum arquivo que já existia mudou.

| Arquivo | O que é |
|---|---|
| `porto-jofre-jaguars.json`, `gombe-chimpanzees.json`, `andasibe-indri-lemurs.json` | dados prontos, 4 línguas, com `__ID_slug__` no lugar do id |
| `categorias.json` | 16 gravações (4 categorias x 4 línguas) |
| `porto_jofre.py`, `gombe.py`, `andasibe.py`, `comum29.py` | os textos. Corrigir aqui, nunca no JSON |
| `textos/` | os 12 textos para ler (`ler.py` refaz) |
| `gerar.py` | gera, confere e aplica |
| `FONTES.md` | fontes, discordâncias, o que falta abrir, fotos |
| `lista-commons.txt`, `consultas-commons.txt`, `consultas-extra.txt` | fotos para o robô |

O molde é o de K'gari e dos guias de 27/12. Há seis seções a mais: Regras, O que levar, Povos, Exploradores (com links), Por perto e Perguntas. Usam só classes que o site já tem.

## Passos, na raiz do repositório
Feitos: segunda leitura, licença das fotos, download das fotos, criação dos itens (`ids.json`), filas e página local.

**Caminho curto:** `python3 -B ferramentas/destinos/fauna-2026-12-29/gerar.py ids ferramentas/destinos/fauna-2026-12-29/ids.json` faz sozinho os itens 1 a 4 da tabela. Não rodei. Quem preferir à mão copia de `filas/` e de `filas/registros.json`.

| | De | Para |
|---|---|---|
| 1 | `filas/destinos-fauna-2026-12-29-1.json` (12) e `filas/destinos-fauna-2026-12-29-categorias.json` (16) | `ferramentas/cms/fila/` |
| 2 | alerta: `porto-jofre-jaguars: ["br"]`, `gombe-chimpanzees: ["tz"]`, `andasibe-indri-lemurs: ["mg"]` | `v1/alerta/destinos-paises.json`, em `d` |
| 3 | atlas: três entradas em `FOTOW` | `ferramentas/destinos/atlas-rascunho.js` e cópia na próxima versão de `v1/home/destinos-atlas-1.0.N.js` (hoje a última é a 43). A página que chama o atlas precisa apontar para a versão nova |
| 4 | gerador: `filas/gerador/porto_jofre.py`, `gombe.py`, `andasibe.py` | `backup-webflow/destinos-europa-2026-12-20/gerador/` |
| 5 | os três ids | `ferramentas/guias/ids.json` (id: slug). O comando `ids` **não** faz este. Fazer por último: depois disso o `gerar.py gerar` recusa rodar, porque os endereços já constam |
| 6 | `entradas.txt` | alto da seção do dia em `ENTRADAS-NO-SITE.md` |

Depois:
1. **Gravar os guias:** `ferramentas/cms/dispara.sh destinos-fauna-2026-12-29-1.json fim`. Esperado: 12 vezes "conferido igual".
2. **Categorias, depois dos guias.** A fila substitui a lista inteira. Rodar "CMS gravar" em teste e `gerar.py categorias <cópia>`. Só gravar com "PODE GRAVAR".
3. **Espelho:** ver as três páginas em claro e escuro, no celular e no computador. Olhar a altura da capa, o menu de 14 links e os cartões. Depois, publicar.
4. **"Quando ir": nada a copiar.** A rotina lê o CMS publicado todo dia e faz a miniatura. Os três têm os 12 meses. Rodar também mapa, índice da busca e totais.
5. **Ligar de volta:** pôr link para os novos em Bwindi, Pantanal, Tsingy e nos perfis de Jane Goodall, Florence e Ida Pfeiffer.

Mudou um texto? Corrigir no `.py`, rodar `gerar.py gerar`, `gerar.py filas ids.json` e `ler.py`, e copiar as filas de novo.

## Validação rodada em 29/12
- `gerar`: 3 guias, 12 textos, "TUDO CERTO". `fotos fichas-commons.json`: "tudo certo" nas 12. `filas ids.json`: 12 e 16, sem marcador, sem foto faltando.
- `teste/tela.py`: 48 telas, ver `LEITURA.md`.
- **Não rodado:** `ids` (mexe fora desta pasta) e `categorias` (precisa da cópia do CMS).

## Reler com data
| Quando | O quê |
|---|---|
| No dia de publicar | ebola (ECDC, próxima atualização em 07/01/2027), entrada em Madagascar para quem passa por Nairóbi, avisos dos três países |
| 01/01/2027 | visto de Madagascar: ver se o visto eletrônico e o da chegada subiram |
| janeiro de 2027 | entrada dos parques de Madagascar: o aumento está suspenso desde 10/11/2026 |
| janeiro de 2027 | novas regras do Parque Estadual Encontro das Águas, em preparo pela Sema |
| 05/01/2027 | ruas de Antananarivo |
| março de 2027 | hospedagem de Gombe |
| 01/07/2027 | tarifa da Tanapa |

## Quarto guia
Orangotangos do Kinabatangan: não escrito. Pesquisa feita: EUA nível 1 para a Malásia (22/02/2026) e nível 2 nas ilhas e no mar do leste de Sabah; o Reino Unido desaconselha as ilhas de Sandakan a Tawau, mas não o continente. Um hotel de Sukau suspendeu parte dos serviços em 23/04/2026: conferir. Faltam número de orangotangos no rio, regra oficial de distância e fotos. Links possíveis: Alfred Russel Wallace, Ali, Ida Pfeiffer.

## Desfazer
Antes de publicar: apagar os rascunhos e as duas filas. Depois: despublicar, gravar de volta a cópia das categorias e voltar a versão do atlas.
