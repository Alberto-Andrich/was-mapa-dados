# Publicar os 12 perfis: ordem exata
Nada foi gravado no Webflow nem publicado. Na raiz, com `P=ferramentas/pessoas-das-reportagens-2026-12-29`.

## Quem está pronto
| Fila | Perfis | Situação |
|---|---|---|
| exploradores-pessoas-1.json | Morize, Price, Walcott, Brown, Janssen, Clack, Sullivan, Lambton, Ang Rita, Yeda | **prontos, menos os ids** |
| exploradores-pessoas-2.json | Kimeu, Mary Leakey | **PODE** (29/12): as 3 fotos chegaram e foram vistas; alt e legenda acertados; licença e autor batem com o Commons (buscar-commons/resultados.json) |

Price, Brown e Clack têm links entre si: subir juntos. Kimeu e Mary Leakey também.

## Os dez primeiros
1. Copiar `$P/saida/v1/leves-h/*` para `v1/leves-h/`, enviar e esperar o Worker responder 200.
2. Criar os rascunhos de `$P/fila/criar-lote.json`, nas 4 línguas.
3. Guardar os ids em `$P/ids.json`: `{"henrique-morize": {"id": "24 letras"}, ...}`. O script quer os 12 de uma vez.
4. `python3 -B $P/conferir.py` tem de dizer "sem erros". Depois `python3 -B $P/gerar_fila.py`.
5. Copiar `$P/fila/exploradores-pessoas-1.json` para `ferramentas/cms/fila/` e gravar pelo "CMS gravar", primeiro em teste.
6. Publicar no espelho e olhar no claro e no escuro, no celular e no computador.
7. Publicar.

## Kimeu e Mary Leakey
1. Somar as 3 linhas de `FOTOS-A-PEDIR.txt` a `ferramentas/fotos-leves/commons-capas-2.txt` e esperar o robô.
2. **Olhar as 3 fotos** e conferir a licença e os textos alternativos, escritos sem vê-las.
3. `python3 -B $P/cartoes.py` (faz o cartão de Kimeu), copiar `saida/` de novo, repetir o passo 4 e gravar a fila 2.

## Depois, com os perfis no ar
- Mini-mapa: por ora aparece o desenho de reserva; os pontos estão em `mapa.spec` de cada .py.
- Categorias, Mapa dos exploradores, Linha do tempo, Neste dia e índice da busca.
- Guias nos dois sentidos. Faltam os ids da Chapada dos Veadeiros, do Grand Canyon e de Banff.
- Links das reportagens e o ano do Staurikosaurus: CORRECOES.md.
