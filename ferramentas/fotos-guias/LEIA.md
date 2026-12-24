# Fotos dos guias para o carrossel do Mapa da aventura (24/12/2026)

Meta: de 3 fotos por destino para cima. 364 dos 499 guias só têm 1 foto.

| Peça | O que é |
|---|---|
| `prioridade.json` | Os 364 guias em ordem, em 7 lotes de 60 (o último tem 4), com a foto atual, que nunca volta como candidata. Os 37 com alerta “não viaje” ficam no fim |
| `consultas/lote-NN.txt` | Categorias e buscas de cada guia. Mudar as linhas de um guia refaz só esse guia |
| `buscar_guias.py` | Busca no Commons. Não escolhe, só junta até 36 por guia |
| `.github/workflows/fotos-guias-buscar.yml` | Roda quando algo em `consultas/` muda, ou à mão |
| `resultados/lote-NN.json` | Título, autor, licença, tamanho, descrição, categorias, coordenada e distância até o guia. **Não apagar**: é de onde saem os créditos |
| `tmp/lote-NN/<slug>-1.jpg` | Folhas com 12 miniaturas de 400 px, numeradas como o campo `n` do resultado. **Apagar depois da escolha** |
| `APLICAR.md` | **Passo a passo para levar as escolhidas às páginas e ao mapa, e como desfazer** |
| `gerar_fotos.py`, `aprovar.py`, `galeria.py`, `base.py` | Baixar e reduzir; aprovar depois de olhar; pôr a galeria no corpo dos guias; partes comuns |
| `autores.json`, `fora.txt` | Nome certo do autor quando o do Commons vem com recado; fotos reprovadas (criar quando houver) |

- `selo`: FP = Featured picture, QI = Quality image, VI = Valued image. `c45` = tamanho do recorte em pé 4:5.
- Limite: 60 MB somando tudo o que está em `tmp/`. Apagar as folhas de um lote antes de rodar o seguinte.
- Parou no meio (tempo, espaço ou recusa do Commons)? Rodar de novo continua daí.
- `COMMONS_UA` (variável de ambiente) troca a identificação enviada ao Commons.
- Nada daqui vai para o site: `.assetsignore` já deixa `ferramentas/` fora do Worker.

**Desfazer:** apagar esta pasta e o workflow `fotos-guias-buscar.yml`.
