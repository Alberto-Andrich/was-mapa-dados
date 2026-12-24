# Trabalhos parados no fim do WAS Inicial 74 (24/12/2026, 17h47)
Pararam junto com uma interrupção. Os arquivos têm aqui o mesmo caminho que terão na raiz. Nada disto está no ar.

## Mapa v99 (cards novos, lugares da vida, teses, foto ampliada)
- Voltar: copiar `v1/` e `ferramentas/` para a raiz e aplicar `git apply dossies/w74-parado/geradores-v99.patch` (geradores e rotinas diárias).
- Teste: `testes-mapa99/` (t2.py, roda.sh). Último resultado: 1 falha por língua e tamanho, sempre a mesma: ao tocar na tese, o mapa não vai até ela nos casos de Charles Francis Hall e Vicente Yáñez Pinzón (o ponto fica fora da tela). Falta rodar em francês e no computador.
- Falta: consertar isso, conferir as telas nos dois temas, enviar, trocar v98 por v99 no rodapé do mapa (6b072e4ec1da4130bfc80325), publicar duas vezes.
- Aprovado pelo Alberto às 16h52, 16h55 e 17h06.

## Burocracia, blocos 2 e 3
- Bloco 2 (213 no total): Aruba, Curaçao, Sint Maarten, Caribe Neerlandês, Bermudas, Cayman, Ilhas Virgens Britânicas, Turcas e Caicos, Gibraltar, Malvinas/Falkland. ATENÇÃO: `territorios-2.json` leva o texto ANTIGO do bloco 1. Rodar `territorios.py 2 <pasta Natural Earth>` de novo antes de tudo. Os geojson do Natural Earth não estão no repo: baixar outra vez.
- Falta segunda leitura por quem não escreveu. No bloco 1 ela achou um erro de segurança (licença para navegar na Groenlândia).
- Bloco 3 em rascunho: Santa Helena e Tristão, Geórgia do Sul, Svalbard, Pitcairn, Anguilla, Montserrat, Åland, Jersey, Guernsey, Ilha de Man. Não foi gerado nem lido.
