# Dois guias novos: Cavernas do Peruaçu e Rota Lund (24/12/2026)
Segunda leitura feita em 24/12/2026: ver `SEGUNDA-LEITURA.md`. Nada foi gravado no Webflow, publicado nem enviado ao GitHub. **Não gravar antes de conferir as fotos.** Hoje há 499 guias; com estes, 501.

| Arquivo | O que é |
|---|---|
| `peruacu.py`, `rota_lund.py`, `comum.py` | os textos, 4 línguas |
| `gerar.py` | gera tudo |
| `guias.json` | os dois guias em JSON, para ler |
| `FONTES.md` | fontes, discordâncias, o que não foi conferido |
| `fotos-propostas.json` | 6 arquivos do Commons por guia, nenhum visto |
| `consultas-commons.txt` | consultas para o "Buscar Commons" |
| `ferramentas/cms/fila/destinos-peruacu-lund-1.json` | 8 gravações, com `__ID_slug__` no lugar do id |
| `ferramentas/cms/fila/destinos-peruacu-lund-categorias.json` | 20 gravações (Parques, Cavernas, Desertos e cânions, Rotas, Patrimônio Mundial) |

## Segunda leitura: o que foi pedido (respostas em SEGUNDA-LEITURA.md)
1. **Segurança do Peruaçu:** Arco do André, calor, capacete, rio proibido, sem resgate, telefone (38) 3623-1038. Abrir a página do ICMBio e os dois termos.
2. **Lapa Vermelha:** confirmar que não abre ao turismo e que nenhuma frase convida a ir. O pino ficou fora do mapa de propósito.
3. **Segunda-feira, preço e idade** nas três grutas: as fontes discordam. Um telefonema resolve: (31) 99669-3886 e (31) 99564-6656.
4. **Fotos:** ver as duas principais. Se a do Janelão mostrar gente no rio, trocar: o contato com o rio é proibido hoje. Corrigir `alt` e `cap` nas 4 línguas pelo que a foto mostra.
5. **Xakriabá, Luzia e DNA:** tom e exatidão.
6. **Inglês, espanhol e francês:** nomes de bichos e tratamento ("tú" e "vous").

## Passos (na raiz do repositório)
1. Fotos: copiar `consultas-commons.txt` para `ferramentas/buscar-commons/consultas.txt`, juntar `fotos.txt` a `ferramentas/fotos-leves/commons-capas-2.txt` sem repetir, e rodar "Buscar Commons" e `fotos-leves.yml`. Depois `python3 -B ferramentas/destinos/peruacu-lund/gerar.py fotos ferramentas/buscar-commons/resultados.json`: tem de dizer "ok" nas duas.
2. Mudou texto ou foto? `python3 -B ferramentas/destinos/peruacu-lund/gerar.py gerar`. Ele refaz as filas com marcador: não rodar depois do passo 4.
3. Criar os dois itens com `create_collection_items` e `criar-itens.json` (rascunho, 4 línguas). Copiar `ids-vazio.json` para `ids.json` e preencher.
4. `python3 -B ferramentas/destinos/peruacu-lund/gerar.py ids ferramentas/destinos/peruacu-lund/ids.json`. Troca os marcadores e registra em `v1/alerta/destinos-paises.json`, no atlas novo e no gerador. Testado numa cópia, com ids e fotos de mentira.
5. Gravar `destinos-peruacu-lund-1.json` (esperado: 8 vezes "conferido igual"). Depois a de categorias, primeiro em modo teste, com `gerar.py categorias CÓPIA`; só gravar se disser PODE GRAVAR.
6. Publicar os dois juntos: um tem link para o outro. Seguir os passos 7 a 9 de `ferramentas/destinos/lote11/APLICAR.md`, com `entradas.txt`.
7. Conferir no claro e no escuro: foto, ícone da caverna, mini-mapa, links e o aviso "Aventure-se com responsabilidade" no fim. Esse aviso vem do modelo da página, não do texto.

O guia da Rota Lund grava também o campo dos exploradores, com Peter Wilhelm Lund (`6b0ee826d0163682e4abc635`).

## Reler com data
- Janeiro de 2027: preços das grutas. Antes de Carnaval e julho: vagas do Peruaçu. 1º/12/2027: relatório do Brasil à Unesco.
