# Plantão WAS / Notícias de agora: projeto (20/12/2026, chat "WAS Inicial 61")

> **REGRA DO ALBERTO (28/12/2026, 10h38): "Nunca vamos deixar nada sem imagem."** Toda nota sai com foto livre (Creative Commons ou domínio público): do lugar, da região ou do assunto. Sem foto da fonte, pôr `"<id>": "File:Nome exato.jpg"` em `ilustrar-termos.json`, com alt honesto nas 4 línguas, e enviar junto com o `notas.json`. Conferir: `python3 ferramentas/plantao/sem-foto.py`.


Pedido do Alberto (20/12, 20h06): prompt completo em `dossies/PEDIDO-PLANTAO-WAS-2026-12-20.md`.
Página no espelho: https://was-mirror.webflow.io/news-now (EN /en/news-now, ES /es/news-now, FR /fr/news-now). **Fora do menu.**

## Como está montado hoje (versão 1, sem custo de IA externa)
Seguindo as regras do portal (dados e scripts novos no Worker, nada novo no CDN do Webflow, nada de foto em campo de imagem do CMS):
- **Coleta automática** (`.github/workflows/plantao.yml`, a cada 2 h): `ferramentas/plantao/coletar.py` lê os 17 feeds RSS da lista, descarta o que está fora do escopo (política, finanças, fofoca, ofertas de produto) e grava a fila `ferramentas/plantao/candidatos.json`. Se um feed cai, os candidatos dele continuam.
- **Curadoria** (Claude, no chat): escolhe as notas, escreve o resumo ORIGINAL (máx. 120 palavras, 2 parágrafos) em PT/ES/EN/FR só com o que a fonte diz, e grava `v1/plantao/notas.json` (script `ferramentas/plantao/curadoria-AAAA-MM-DD.py`). Isso é o "rascunho + revisão humana": nada entra sem passar por essa etapa.
- **Imagens**: só de fontes em domínio público (NASA) ou licença aberta (ESA/Hubble CC BY 4.0, ESA CC BY-SA 3.0 IGO), com crédito. O workflow baixa e grava cópias leves em `v1/plantao/img/<id>-480.webp` e `-960.webp` (Worker).
- **Página**: `create_page` duplicando a página do Alerta; rodapé da página chama `v1/plantao/plantao-1.0.2.js`, que lê `notas.json`.

## Entrega 1: esquema da Collection "Notícias / Wire" (para quando o Alberto quiser o CMS)
Coleção localizada (PT primária; EN, ES e FR como locales do CMS), um item por nota.

| Campo | Tipo Webflow | Slug | Obrigatório | Observação |
|---|---|---|---|---|
| Nome (título) | Plain text | `name` | sim | título da nota, por língua |
| Slug | Slug | `slug` | sim | `aaaa-mm-dd-palavra-chave` |
| Data/Hora | Date/Time | `data-hora` | sim | hora de publicação na fonte (UTC) |
| Categoria | Option: Terra, Oceanos, Espaço, Aventura | `categoria` | sim | filtros da página |
| Fonte | Plain text | `fonte` | sim | ex.: "NASA", "Mongabay" |
| URL original | Link | `url-original` | sim | botão "Fonte original" |
| Licença | Option: Domínio público, CC BY 4.0, CC BY-ND 4.0, CC BY-SA 3.0 IGO, Comercial (só resumo) | `licenca` | sim | define o texto do selo |
| Resumo | Rich text (2 parágrafos, máx. 120 palavras) | `resumo` | sim | por língua (PT/ES/EN/FR nos 4 locales) |
| Selo editorial | Plain text | `selo` | sim | "Curadoria WAS · Fonte: [Nome]" (gerado) |
| Status de revisão | Option: Novo, Em revisão, Aprovado, Recusado | `status-revisao` | sim | só "Aprovado" vai ao ar |
| Imagem (URL no Worker) | Link | `imagem-url` | não | **URL do Worker**, nunca campo de imagem do CMS (o CMS copia para o CDN do Webflow) |
| Crédito da imagem | Plain text | `credito-imagem` | se houver imagem | ex.: "NASA", "ESA/Hubble & NASA (CC BY 4.0)" |
| Texto alternativo | Plain text | `alt-imagem` | se houver imagem | por língua |
| Idioma da fonte | Option: en, pt, es, fr | `idioma-fonte` | sim | `hreflang` do link |
| Destaque | Switch | `destaque` | não | força a nota no topo |
| ID da fonte | Plain text | `id-fonte` | sim | hash do link; evita duplicata |

Itens entram como **rascunho** (`isDraft: true`) e são publicados pelo fluxo normal do espelho (`publish_site`), nunca por `publish_collection_items`.
Cuidado antes de criar: uma coleção nova cria uma página-modelo (/wire/<slug>) que também vai ao domínio oficial na próxima publicação. Por isso a versão 1 usa o JSON do Worker; a coleção só deve ser criada com ordem do Alberto.

## Entrega 2: layout da página (feito)
- Cabeçalho do portal (ícone, H1 "Plantão WAS / WAS Newswire / Plantão WAS / Fil WAS", abertura e nota de curadoria).
- Faixa "Ao vivo" pulsando, hora da última atualização e número de notas nas últimas 24 h.
- Barra de filtros fixa (abaixo do menu do portal): chips por tema com ícone e contador (Tudo, Terra, Oceanos, Espaço, Aventura) e seletor de idioma das notas (PT/EN/ES/FR, lembrado no navegador; endereço com `?cat=` para compartilhar um tema).
- "Destaque do plantão": a nota mais recente com imagem livre (últimos 4 dias), em cartão grande.
- Linha do tempo por dia (Hoje, Ontem, data): hora à esquerda, ponto e borda na cor do tema, título, 2 parágrafos, imagem quando houver, selo "Curadoria WAS · Fonte: X", licença, botão de copiar link da nota (`#n-<id>`) e "Fonte original ↗".
- Lateral (computador): "Como funciona", fontes acompanhadas por tema e "Viu um erro? Avise a WAS". No celular a lateral vai para o fim e a linha do tempo fica em uma coluna.
- Cores por tema e por modo (claro/escuro) com regras de 3 IDs, como no Alerta. Movimento reduzido respeitado.

## Entrega 3: fluxo de automação (Make.com ou n8n), para quando houver chave de IA
1. **Gatilho**: agendador a cada 2 h.
2. **RSS**: 17 módulos "RSS > Watch items" (um por feed, máx. 10 itens, só novos) → agregador.
3. **Deduplicação**: Data store "plantao_vistos" com chave = SHA-1 do link; descarta o que já existe.
4. **Pré-filtro barato** (sem IA): regex de escopo (mesmas listas DENTRO/FORA do `coletar.py`); data até 48 h.
5. **IA de triagem** (HTTP para a API da Anthropic, modelo claude-sonnet-5-5, temperatura 0): entrada = fonte, licença, título, chamada do feed e link; saída = JSON do prompt abaixo. Se `relevante=false` ou `confianca<0.7`, para.
6. **Validação** (módulo de código): 4 línguas presentes; cada resumo ≤120 palavras e 2 parágrafos; nenhum trecho de 8+ palavras igual à chamada original (anticópia); categoria válida.
7. **Imagem**: só se a licença for domínio público ou CC compatível; baixar, converter para WebP e enviar ao repositório (GitHub "Create or update file" em `v1/plantao/img/`); guardar a URL do Worker.
8. **Webflow**: "Create item" na coleção Notícias / Wire com `isDraft: true`, `status-revisao = Novo`, PT no item primário; depois "Update item" com `cmsLocaleId` de EN, ES e FR.
9. **Aviso**: mensagem curta (e-mail ou Slack) com o link de revisão. O revisor muda para "Aprovado" e publica o espelho.
10. **Erros**: rota de erro grava no data store "plantao_erros" e segue para o próximo item.
No n8n o fluxo é igual: Cron → RSS Read (×17) → Merge → Code (dedupe/filtro) → HTTP Request (IA) → IF → Code (validação) → Webflow (Create Item, draft) → Webflow (Update Item por locale).

## Entrega 4: system prompt da IA de triagem (copiar inteiro para o nó de IA)
```
Você é o editor de plantão da World Adventure Society (WAS), um portal de exploração e aventura publicado em português, espanhol, inglês e francês. Você recebe UMA notícia de um feed RSS (fonte, licença, título, chamada e link) e decide se ela entra no "Plantão WAS".

ESCOPO (só isto entra):
- terra: exploração, descobertas e ciência de campo (cavernas, arqueologia, paleontologia, geologia, biologia, conservação, florestas, polos, vulcões);
- oceanos: expedições marinhas, vida marinha, naufrágios, mergulho técnico, livre e recreativo;
- espaco: missões espaciais, astronomia observacional, observação da Terra por satélite;
- aventura: montanhismo, escalada, travessias, expedições extremas, off-road, segurança em montanha.
FORA: política partidária, eleições, finanças e mercado, fofoca e celebridades, produtos e ofertas, tecnologia de consumo sem relação com exploração, crimes sem relação com conservação.

REGRAS DE TEXTO:
1. Use SÓ os fatos que estão no título e na chamada recebidos. Não acrescente números, nomes, datas, lugares ou causas que não estejam lá. Se um fato for incerto na fonte ("pode", "sugere"), mantenha a incerteza.
2. Escreva um resumo ORIGINAL, com suas palavras: nunca copie frases nem sequências de 8 ou mais palavras da fonte.
3. Cada resumo: 2 parágrafos curtos, no máximo 120 palavras no total. 1º parágrafo: o fato principal (quem, o quê, onde). 2º parágrafo: por que importa para quem explora, mergulha, escala ou observa o céu — sem inventar fatos; se não houver contexto seguro, repita o essencial de outro ângulo.
4. Tom de jornalismo de expedição: preciso, sóbrio, concreto, sem adjetivos de propaganda, sem pontos de exclamação, sem clickbait.
5. Unidades métricas (com o valor original entre parênteses só se a fonte usar outra unidade). Nomes próprios como na fonte.
6. Traduções fiéis entre si: o mesmo conteúdo nas 4 línguas, com a ortografia de cada uma (pt-BR, es, en-GB, fr).
7. Se a chamada não trouxer informação suficiente para um resumo honesto, marque relevante=false com motivo "pouca informação".

RESPONDA SÓ com este JSON, sem texto antes ou depois:
{"relevante": true|false, "motivo": "frase curta", "categoria": "terra|oceanos|espaco|aventura", "confianca": 0.0-1.0,
 "pt": {"titulo": "...", "resumo": ["parágrafo 1", "parágrafo 2"], "alt": "descrição da imagem ou vazio"},
 "es": {...}, "en": {...}, "fr": {...},
 "fatos_usados": ["cada fato do resumo, copiado da chamada recebida"]}
```
O campo `fatos_usados` serve para o revisor conferir em segundos que nada foi inventado.

## Selo e licença (regras 1 e 4 do Alberto)
- Toda nota: "Curadoria WAS · Fonte: [Nome]" + "Fonte original ↗".
- Comercial (ScienceDaily, InDEPTH, DeeperBlue, DIVE, Scuba Diving, ExplorersWeb, Gripped, GearJunkie): só resumo original da WAS + link.
- Mongabay e The Conversation (CC BY-ND 4.0): também resumo original (a licença ND não permite texto adaptado), com a licença indicada.
- NASA: domínio público (texto e imagem, salvo crédito diferente na imagem). ESA/Hubble: CC BY 4.0. ESA: CC BY-SA 3.0 IGO.
