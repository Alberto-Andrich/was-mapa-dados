# Publicar um lote de destinos da conta 2 (receita usada nos lotes 8 e 9)
1. Fotos: pôr o `photo_file` de cada e*.py em ferramentas/fotos-leves/commons-capas-2.txt e rodar `bash ferramentas/cms/roda.sh "msg" fotos-leves.yml`.
2. CMS: criar os itens da coleção Destinos (6b0837c81c01a8c7356ac72e) com create_collection_items, allCmsLocales true, isDraft true, name + slug (até 25 por chamada = 100 línguas). O slug tem de ser igual ao do e*.py. Guardar {slug: id} em um ids.json.
3. `python3 -B ferramentas/destinos/lote/publica.py ids.json 263 264 ...` (põe a foto, roda fecha.py, gera ferramentas/cms/fila/e*.json, atualiza ferramentas/destinos/atlas-rascunho.js e v1/alerta/destinos-paises.json).
4. Países múltiplos em v1/alerta/destinos-paises.json (o e*.py só aceita um).
5. Juntar as filas em arquivos de até 36 itens: {"colecao": ..., "itens": [...]}.
6. Copiar o rascunho do atlas para v1/home/destinos-atlas-1.0.NN.js (nome novo).
7. `ferramentas/cms/sobe.sh "msg"`, `git push -q origin HEAD:main`, depois `ferramentas/cms/dispara.sh <arquivo.json> fim` para cada fila e conferir "conferido igual".
8. `ferramentas/cms/espera-worker.sh` tem de dizer PRONTO. Se o último commit não tiver verificação (NAO PRONTO), abrir no navegador o arquivo novo do Worker; se carregar, pode seguir.
9. Trocar a versão do atlas no rodapé da Home (página 64deae254b5dc28b31804160, location footer): ler e regravar inteiro.
10. Conferir que www.worldadventuresociety.org mostra "A aventura vai ganhar um novo mundo". Publicar 2 vezes, 95 s entre uma e outra. Conferir 3 guias, claro e escuro.
