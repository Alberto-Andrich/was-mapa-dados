# Decisões do Alberto de 26/12/2026, 07h16: peças prontas
**Nada foi aplicado.** `worker/`, `v1/`, Webflow e CMS estão como estavam. O porteiro (língua por país e fichas da equipe) está em `ferramentas/seo-2026-12-26/`, LEIA, partes 4 e 7.

| Decisão | Peça | Estado |
|---|---|---|
| Igor Bely é francês | `filas/igor-bely-pais-2026-12-26.json` | parece já feito em 14/12; a fila serve para conferir |
| Niède Guidon com o ícone de ciência | `icones/icones-itens-1.0.0.css` | pronto |
| Cabo Norte também em Polos e geleiras | `filas/cabo-norte-polos-2026-12-26.json` | pronto, com conferência antes |
| Ícones de muralha e templo | `icones/previa.html`, os 2 SVG e `icones-itens-1.1.0.css` | **espera o sim do Alberto aos desenhos e às listas** |

## a) Igor Bely
A lista "Explore por país" lê o campo `paises` do perfil em Grandes exploradores (item `6b1ef28b324727c95a9bd9ca`).

| Onde | O que diz | O que fazer |
|---|---|---|
| CMS, `paises` e `pais-principal` | criado em 13/12 como "br fr" e "br". O registro de 14/12, 14h45, diz que virou "fr" nas 4 línguas, e a cópia da coleção em `ferramentas/teaser/dados/` confirma: "fr" nas 4, fora dos 19 brasileiros | confirmar pela fila, em modo teste |
| Texto dos 2 perfis e dados para o Google | "Francesa" / "Francês" | nada |
| Categoria (Oceanos e navegação), mapa, busca, cartões | "navegador francês", nascido na ilha da Reunião | nada |
| Perfil, 2 frases por língua | "parceiro das grandes travessias brasileiras" | fala das viagens, não dele. Deixei |
| `ferramentas/exploradores/lote-b1/igor_bely.py`, `BASE` | ainda `paises='br fr', pais='br'` | trocar por `paises='fr', pais='fr'`: quem gerar o perfil de novo traria o erro de volta |

**Aplicar:** copiar a fila para `ferramentas/cms/fila/`, rodar o "CMS gravar" em modo teste e depois `python3 -B ferramentas/decisoes-2026-12-26/filas/monta.py confere BACKUP`. Se disser "já está certo", acabou. Se não, gravar.
**Desfazer:** gravar o backup de volta.

## b) Niède Guidon
Hoje usa o ícone de expedição. O CSS põe `explorar-ciencia-1.svg`, que já está no Worker, sem guardar nada no CDN do Webflow.
1. Copiar `icones-itens-1.0.0.css` para `v1/icones-cabecalho/`, subir e esperar responder 200.
2. **Antes de publicar,** no código de `/explorers/niede-guidon`, ver que a etiqueta `<html>` traz `data-wf-page="6b0837c0a87db1ef502abea0"` e `data-wf-item-slug="niede-guidon"`. O segundo é o padrão do Webflow, mas não achei prova dele no repositório. Se faltar, a regra ainda funciona pelo `canonical`; se faltarem os dois, o ícone fica como está, nunca vazio.
3. No head do site, depois da linha de `icones-cabecalho`: `<link rel="stylesheet" href="https://was-mapa-dados.albertoandrich.workers.dev/v1/icones-cabecalho/icones-itens-1.0.0.css">`. Publicar só o espelho e olhar em claro e escuro, no computador.

**Desfazer:** tirar a linha e publicar.

## c) Cabo Norte
A fila troca a lista inteira da categoria: os 23 guias de hoje mais o Cabo Norte, e a contagem vira 24. A base é a fila de 24/12, igual à lista do mapa, que é refeita do CMS todo dia.
1. Copiar para `ferramentas/cms/fila/` e rodar em modo teste.
2. `python3 -B ferramentas/decisoes-2026-12-26/filas/monta.py confere backup-webflow/cms-gravar/cabo-norte-polos-2026-12-26-HHMM.json.gz`. **Só gravar se disser PODE GRAVAR.**
3. Gravar, publicar o espelho e ver `/guias-de-destino/polos-e-geleiras`. As rotinas "Mapa: guias" e "Guias: totais" se atualizam sozinhas.

**Desfazer:** gravar o backup de volta.

## d) Muralha e templo
**Para o Alberto:** abrir `icones/previa.html` (claro e escuro, computador e tablet, ao lado dos que já existem). Ele responde: os desenhos servem? As listas estão certas? Quer a pirâmide nos 8 guias sugeridos?
- **Muralha, 18 guias:** cidades muradas, fortalezas e centros históricos (Dubrovnik, Fez, Cartagena, Grande Muralha...).
- **Templo, 16 guias:** cidades antigas e lugares de templos (Éfeso, Petra, Angkor, Varanasi...). O desenho é um templo grego; nos lugares da Ásia pode parecer estranho. É a principal dúvida.
- **Pirâmide, que já existe, 8 guias:** só sugestão, fora do CSS.
- **22 guias sem ícone certo:** Machu Picchu, Veneza, Ouro Preto, Lalibela e outros continuam como estão.

As listas vêm do texto dos guias no repositório (quanto cada um fala de muralha, forte ou templo) e de julgamento meu.

**Depois do sim:** copiar os 2 SVG e `icones-itens-1.1.0.css` para `v1/icones-cabecalho/`, subir, esperar 200 e usar a 1.1.0 no lugar da 1.0.0 (ela já traz a Niède). Olhar 1 guia de cada ícone, nos dois temas. Mudou uma lista? Editar `icones/gerar.py` e rodar.
**Desfazer:** voltar à 1.0.0.

## Conferido
- Desenhos vistos em 96 e 66 px, no quadrado vermelho, ao lado de 4 que já existem.
- CSS sem erro de escrita. Contra todos os endereços de guias e exploradores do índice, pega exatamente 1 perfil (1.0.0) e mais os 34 guias (1.1.0), pelos dois caminhos.
- `monta.py confere`: libera a lista igual e barra a lista alterada (com backups de mentira).

## Não conferido
A prévia e o CSS num navegador; o CMS, o site e o espelho de hoje; se o bloco do título desses 2 modelos usa uma das classes do CSS (se não usar, nada muda na página).
