# Dois guias novos: Cavernas do Peruaçu e Rota Lund (24/12/2026)
Segunda leitura feita em 24/12/2026: ver `SEGUNDA-LEITURA.md`. Nada foi gravado no Webflow, publicado nem enviado ao GitHub. As fotos foram escolhidas e conferidas em miniatura (autor, licença e medidas ok). **Falta o workflow fazer as versões de 800 e 1600 px e alguém vê-las grandes.** Hoje há 499 guias; com estes, 501.

| Arquivo | O que é |
|---|---|
| `peruacu.py`, `rota_lund.py`, `comum.py` | os textos, 4 línguas |
| `gerar.py` | gera tudo |
| `guias.json` | os dois guias em JSON, para ler |
| `FONTES.md` | fontes, discordâncias, o que não foi conferido |
| `fotos-propostas.json` | os 12 arquivos estudados: usados, reserva e fora, com o motivo |
| `fotos.txt` | as 7 fotos usadas (capa e galeria), já em `commons-capas-2.txt` |
| `consultas-commons.txt` | consultas para o "Buscar Commons" |
| `ferramentas/cms/fila/destinos-peruacu-lund-1.json` | 8 gravações, com `__ID_slug__` no lugar do id |
| `ferramentas/cms/fila/destinos-peruacu-lund-categorias.json` | 20 gravações (Parques, Cavernas, Desertos e cânions, Rotas, Patrimônio Mundial) |

## Segunda leitura: o que foi pedido (respostas em SEGUNDA-LEITURA.md)
1. **Segurança do Peruaçu:** Arco do André, calor, capacete, rio proibido, sem resgate, telefone (38) 3623-1038. Abrir a página do ICMBio e os dois termos.
2. **Lapa Vermelha:** confirmar que não abre ao turismo e que nenhuma frase convida a ir. O pino ficou fora do mapa de propósito.
3. **Segunda-feira, preço e idade** nas três grutas: as fontes discordam. Um telefonema resolve: (31) 99669-3886 e (31) 99564-6656.
4. **Fotos:** resolvido, ver "Fotos" abaixo.
5. **Xakriabá, Luzia e DNA:** tom e exatidão.
6. **Inglês, espanhol e francês:** nomes de bichos e tratamento ("tú" e "vous").

## Fotos (fechado em 24/12/2026)
| Guia | Capa | Galeria |
|---|---|---|
| Peruaçu | Caverna do Janelão-6 (Manu Alves) | Estalactites do Janelão-9 (Manu Alves); Inscrições rupestres (Mari Franca) |
| Rota Lund | Texturas da Gruta da Lapinha (Rafael Rodrigues Camargo) | Rei do Mato (usuário "Gruta Rei do Mato"); Sumidouro (Mayra L. Carvalho Marques); Maquiné, 2007 (Thiago Tiganá) |

- Todas CC BY-SA 4.0; a de Maquiné é 3.0. A galeria fica em `D['galeria']`, nos dois `.py`, e usa o código de `ferramentas/fotos-guias/galeria.py`.
- **Ver em 1600 px:** a capa do Peruaçu tem duas pessoas pequenas na sombra, embaixo, no chão. Uma parece de capacete; da outra não dá para saber, e o capacete é obrigatório. Se estiver sem, trocar a capa com a "Estalactites do Janelão-9", que não tem gente, tirar a outra e pôr na galeria a "Entrada do Parque Nacional Cavernas do Peruaçu" (Mauricio Boff, CC BY-SA 4.0), para continuar com 3.
- A "Travessia do rio Peruaçu" não é usada: pessoa junto ao rio. As duas versões dela em `v1/leves-h` ficaram sem uso; nada foi apagado.

## Passos (na raiz do repositório)
1. Fotos: subir `ferramentas/fotos-leves/commons-capas-2.txt` (isso dispara `fotos-leves.yml`) e esperar os 14 arquivos em `v1/leves-h`. O passo 4 para se faltar algum. `gerar.py fotos ferramentas/buscar-commons/resultados.json` já deu "ok" nas 7.
2. Mudou texto ou foto? `python3 -B ferramentas/destinos/peruacu-lund/gerar.py gerar`. Ele refaz as filas com marcador: não rodar depois do passo 4.
3. Criar os dois itens com `create_collection_items` e `criar-itens.json` (rascunho, 4 línguas). Copiar `ids-vazio.json` para `ids.json` e preencher.
4. `python3 -B ferramentas/destinos/peruacu-lund/gerar.py ids ferramentas/destinos/peruacu-lund/ids.json`. Troca os marcadores e registra em `v1/alerta/destinos-paises.json`, no atlas novo e no gerador. Testado numa cópia, com ids e fotos de mentira.
5. Gravar `destinos-peruacu-lund-1.json` (esperado: 8 vezes "conferido igual"). Depois a de categorias, primeiro em modo teste, com `gerar.py categorias CÓPIA`; só gravar se disser PODE GRAVAR.
6. Publicar os dois juntos: um tem link para o outro. Seguir os passos 7 a 9 de `ferramentas/destinos/lote11/APLICAR.md`, com `entradas.txt`.
7. Conferir no claro e no escuro: foto, ícone da caverna, mini-mapa, links e o aviso "Aventure-se com responsabilidade" no fim. Esse aviso vem do modelo da página, não do texto.

O guia da Rota Lund grava também o campo dos exploradores, com Peter Wilhelm Lund (`6b0ee826d0163682e4abc635`).

## Reler com data
- Janeiro de 2027: preços das grutas. Antes de Carnaval e julho: vagas do Peruaçu. 1º/12/2027: relatório do Brasil à Unesco.
