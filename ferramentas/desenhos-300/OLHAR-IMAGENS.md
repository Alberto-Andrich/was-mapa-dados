# Olhar as imagens de um lote (o texto foi escrito sem ver as imagens)
Regras das obras: `REGRAS.md`, sobretudo "A REGRA PRINCIPAL". Dúvidas de cada lote: `loteN/FONTES.md`.
1. As imagens estão em v1/leves-h/<chave>-1600.webp e -800.webp. A chave sai da função chave() de ferramentas/fotos-leves/commons.py, a partir do nome em `lista-commons.txt` (exemplo de uso em /tmp/faltam.py).
2. Olhar TODAS: converter para jpg em /tmp e abrir com Read, uma a uma ou em folhas de contato de no máximo 4.
3. Para cada obra: é mesmo a obra descrita? Está em pé? Alt, legenda e título batem com o que se vê, nas 4 línguas? Há nudez, violência, imagem sagrada, borda, régua, etiqueta, marca-d'água? É legível a 800 px?
4. Corrigir alt, legenda e título nas 4 línguas nos textos do lote (onde o montador lê) e rodar a validação do lote. Se faltar imagem, anotar e seguir.
5. O que não servir: "fora": true, com motivo.
6. Licença que diz "conferir": procurar na web a página do arquivo; se não achar prova, "fora": true.
7. Escrever `loteN/IMAGENS.md` (obra, veredito, o que mudou). Até 25 buscas na web.
Não usar git, Webflow, navegador nem conectores; não publicar, não apagar, não procurar senhas; escrever só na pasta do lote e em /tmp. Se algo parar à espera de aprovação, dizer logo. Relatório final curto: quantas PODE, quais fora, o que mudou.
