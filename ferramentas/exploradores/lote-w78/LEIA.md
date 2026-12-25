# Lote W78: Niède Guidon e Keish (Skookum Jim)

Rascunho de 25/12/2026. **Não publicar antes da segunda leitura.** Com os dois, a coleção vai de 301 a 303 perfis.

## Quem e por quê
- **Niède Guidon** (`niede-guidon`): já tem dois livros sobre ela na biblioteca do site e é citada no mapa das cavernas e no perfil de Annette Laming-Emperaire. Mulher, brasileira, caatinga, séculos 20 e 21; ligada ao guia da Serra da Capivara.
- **Keish, o Skookum Jim** (`keish-skookum-jim`): citado no guia do Klondike e, como Skookum Jim, na Linha do tempo e no Neste dia de 16/8/1896. Indígena tagish, subártico, guia que ficou fora do mapa.
- Não existiam: conferido no índice de busca (301 perfis), na base de categorias (306 registros, com as duplas), nos perfis em preparo da Conta 2 e com as grafias Niéde, Niede, Skookum Jim, James Mason e Keish.
- Heinrich Barth, Ibn Fadlan, Faxian, Dorugu e outros já estão escritos em `ferramentas/destinos/conta2/exploradores/`: por isso não foram escolhidos.

## Arquivos
- `guidon.py`, `keish.py`: os perfis, 4 línguas, mesmos campos do W75c. `comum.py`: peças comuns e fotos. `lote.json`: configuração.
- `montar.py`: igual ao do W75c, mas o `--rascunho` só grava aqui dentro (`saida/` e `mapas/`).
- `eventos.py` e `eventos.json`: 5 fatos da Linha do tempo e do Neste dia, com lugar, título e descrição de busca, alt e links; mais o link de Keish no fato `n460`.
- `FONTES.md`: fato, fonte, link, data. `ANDAMENTO.md`: tabela que o programa lê.

## Como aplicar
1. Segunda leitura por outra pessoa. Escrever `SEGUNDA-LEITURA.md` e trocar PENDENTE na tabela do `ANDAMENTO.md`.
2. Fotos: baixar em `v1/leves-h` (1600 e 800) os 3 arquivos de `fotos-falta-baixar.txt`, somando-os a `ferramentas/fotos-leves/commons-capas-2.txt` (ver antes se termina em quebra de linha). Reler a licença no Commons. `ChilkootPass steps.jpg` só tem 621 pontos na cópia do site: serve apenas para a segunda foto.
3. `python3 -B ferramentas/exploradores/lote-w78/montar.py` (sem `--rascunho`): grava mapas em `v1/exploradores/mapas` e a fila com marcadores.
4. Criar os 2 itens de `criar-lote-w78.json` em rascunho, nas 4 línguas; montar `ids.json`; `montar.py ids ferramentas/exploradores/lote-w78/ids.json`. Cria também `v1/exploradores/cat-5`: os scripts `categorias-exploradores` e `catgaleria` precisam de versão nova que leia `cat-5`.
   **Conferir antes** se a base mais nova de categorias ainda é a `base-2026-12-24-w75c.json` (306). A `base-2026-12-25-lote2.json` tem só 275 e não serve.
5. Destinos (mão dupla): fila `-lugares-ler` em modo teste, `montar.py lugares`, gravar. São Serra da Capivara e Klondike.
6. Linha do tempo: os campos `lugar`, `seo_t`, `seo_d` e `alt` são extras; o `aplicar.py` do W75c os ignora. Para usar, copiar aquele programa para cá apontando para este `eventos.json`. As 5 datas estavam livres em 25/12.
7. `v1/links/grupos.json`: somar as `variantes` de `lote.json`. Mini mapa: gerar versão nova.
8. Livros: ligar os dois livros sobre Guidon e "First Peoples in a New World" ao perfil. Os ids deles no CMS não estão no repositório; ler pela API.
9. Publicar no espelho, olhar 1 página de cada nos temas claro e escuro e no celular, e somar em `ENTRADAS-NO-SITE.md`.

## Ícone do cabeçalho
- **Keish:** `perereca-travessia` (categoria Desertos e grandes travessias, a mesma de Thanadelthur e Matonabbee). Já está no CMS.
- **Guidon:** o programa põe `perereca-expedicao`, porque Ciência não tem ícone próprio no CMS. O desenho certo existe: `v1/icones-cabecalho/explorar-ciencia-1.svg`. Usar esse pede guardar o arquivo no CMS; é decisão da conversa principal. O quadrado não fica vazio em nenhum caso.

## O que falta
Segunda leitura; 3 fotos; retratos (o Commons não abriu daqui); ids; versão nova dos scripts de categoria; ver as páginas no navegador (nada foi visto montado em tela, só os mapas).
