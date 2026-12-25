# Dois guias novos: K’gari e West Coast Trail (25/12/2026)
Nada foi gravado no Webflow, publicado nem enviado ao GitHub. Nenhum arquivo que já existia foi mudado. Hoje há 502 guias; com estes, 504.

| Arquivo | O que é |
|---|---|
| `kgari.json`, `west-coast-trail.json` | um guia por arquivo, 4 línguas, no formato do `ferramentas/cms/gravar.py`, com `__ID_slug__` no lugar do id |
| `categorias.json` | 28 gravações (7 categorias × 4 línguas), com a contagem |
| `kgari.py`, `west_coast_trail.py`, `comum25.py` | os textos. Corrigir aqui, nunca no JSON |
| `gerar.py` | gera, confere e aplica |
| `FONTES.md` | fontes, discordâncias, o que não foi conferido, fotos |
| `fotos.txt`, `consultas-commons.txt` | listas para as rotinas de fotos |
| `criar-itens.json`, `ids-vazio.json`, `entradas.txt` | criação dos itens, ids, linhas do ENTRADAS |

## Passos, na raiz do repositório
1. **Segunda leitura** por quem não escreveu (REGRA-QUALIDADE, item 2). Prioridade: segurança dos dois, francês e espanhol. Mudou algo? `python3 -B ferramentas/destinos-2026-12-25/gerar.py gerar`. Ele refaz os JSON e termina em "TUDO CERTO".
2. **Fotos: licença.** `cp ferramentas/destinos-2026-12-25/consultas-commons.txt ferramentas/buscar-commons/consultas.txt` (antes, ver se ninguém está usando) e subir. Isso dispara o "Buscar Commons", que grava `resultados.json` e miniaturas em `mini/`. Depois do `git pull`: `gerar.py fotos ferramentas/buscar-commons/resultados.json`. Tem de dizer "ok" nas 8. **Olhar as 8 miniaturas** e conferir alt e legenda.
3. **Fotos: arquivos.** `grep -vxFf ferramentas/fotos-leves/commons-capas-2.txt ferramentas/destinos-2026-12-25/fotos.txt >> ferramentas/fotos-leves/commons-capas-2.txt` e subir. O workflow `fotos-leves.yml` baixa do Commons e grava as versões de 800 e 1600 px em `v1/leves-h`: 16 arquivos. A foto sai do Worker; o campo de imagem do CMS fica vazio.
4. **Criar os itens** na coleção Destinos com `create_collection_items` e `criar-itens.json` (rascunho, 4 línguas). Copiar `ids-vazio.json` para `ids.json` e preencher. Não criar de novo um slug que já exista.
5. **Ids:** `gerar.py ids ferramentas/destinos-2026-12-25/ids.json`. Para se faltar foto ou id. Grava `ferramentas/cms/fila/destinos-2026-12-25-1.json` (8) e `-categorias.json` (28), e registra em `v1/alerta/destinos-paises.json`, no atlas novo e no gerador. Testado numa cópia, com ids e fotos de mentira.
6. **Gravar os guias:** subir as filas e `ferramentas/cms/dispara.sh destinos-2026-12-25-1.json fim`. Esperado: 8 vezes "conferido igual".
7. **Categorias, depois dos guias.** Esta fila substitui a lista inteira de cada categoria. Rodar o "CMS gravar" em modo teste, `git pull` e `gerar.py categorias backup-webflow/cms-gravar/destinos-2026-12-25-categorias-HHMM.json.gz`. Só gravar se disser PODE GRAVAR. A base é a soma das filas de 24/12 (lote 11, Peruaçu e Lund, Saqqara).
   - K’gari: Parques, Mares e ilhas, Desertos e dunas, Vida selvagem, Trilhas, Patrimônio Mundial. West Coast Trail: Parques, Trilhas, Rotas históricas.
8. **Publicar:** `espera-worker.sh` tem de dizer PRONTO; trocar a versão do atlas no rodapé da Home; publicar o espelho e conferir; depois o site. Seguir os passos 7 a 9 de `ferramentas/destinos/lote11/APLICAR.md`.
9. **Mapa, busca e contadores:** as rotinas "Mapa: guias", "Índice da busca", "Guias: totais" e "Quando ir" leem o CMS e se atualizam sozinhas; dá para rodar à mão. Conferir: 504 no total e os dois pontos no mapa. A ficha "West Coast Trail" do mapa (`mapa-mergulho-trekking`) já existe: ver se passa a apontar para a página, para não haver dois pontos soltos.
10. Colar `entradas.txt` no alto do `ENTRADAS-NO-SITE.md`.

## Aviso de risco
O aviso "Aventure-se com responsabilidade" não está no corpo, como nos outros guias novos: ele entra sozinho no fim de `/destinations/*`, pelo `v1/aviso/aviso-aventura-1.0.0.js`. Não confirmei se o script já está no rodapé do site. **Conferir no espelho. Se não aparecer, não publicar antes de instalá-lo** (`ferramentas/aviso-aventura/LEIA.md`).

## Olhar no espelho (claro e escuro, celular e computador)
`/destinations/kgari` em português e francês; `/destinations/west-coast-trail` em inglês e espanhol: capa, galeria de 3 fotos, minimapa, ícone, links e aviso. Não vi nenhuma página desenhada.

## Decisões para o Alberto
- **Nome:** o guia usa "K’gari (Ilha Fraser)", o oficial de hoje. A consulta pública sobre o nome duplo acaba em 21/01/2027.
- **Exploradores ligados ao guia:** o campo ficou vazio, porque não achei os ids. Sugestão: James Cook e Bungaree em K’gari. Os links no texto já existem.

## Reler com data
| Quando | O quê |
|---|---|
| No dia de publicar | alertas de K’gari (o Natal e as marés de 23 a 29/12 saem do texto depois) e boletins da West Coast Trail |
| Até 18/01/2027 | data oficial da reserva e preços de 2027 da West Coast Trail |
| 21/01/2027 | nome de K’gari |
| 26 a 31/01/2027 | fechamentos de K’gari e alerta de dingos |
| 28/02/2027 | Great Walk e dingos jovens |
| 01/07/2027 | preços de Queensland |

## Desfazer
Antes de publicar: apagar os dois rascunhos e as duas filas. Depois: despublicar os itens, gravar de volta a cópia das categorias (`backup-webflow/cms-gravar/`) e voltar a versão do atlas.
