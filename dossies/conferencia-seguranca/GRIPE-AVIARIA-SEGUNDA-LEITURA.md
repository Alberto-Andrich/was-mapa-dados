# Gripe aviária: segunda leitura (25/12/2026)

**Nada foi gravado, publicado nem copiado para v1.** O texto do primeiro autor (`GRIPE-AVIARIA-2026-12-25.md` e `.json`) ficou intocado. As correções estão em `ferramentas/radar-gripe-2026-12-25/montar-fila.py`, que gera as filas.

## Vereditos
| Página | Veredito |
|---|---|
| Radar `bird-flu-subantarctic-wildlife` | aprovado com correções, 10 trocas por língua |
| Guia `volunteer-point` | aprovado com correções, 6 trocas por língua |
| Guia `grytviken` | **entra**, 2 trocas por língua |

**Por que Grytviken entra:** as regras de 5 metros, de não tocar e de não sentar valem em todo o território, inclusive ali, e são obrigatórias. O guia só falava de botas contra sementes. Tudo vem de dois documentos do governo que abri.

## Fatos conferidos
"Aberta" = página lida hoje por ferramenta que resume, às vezes em cópia guardada (data entre parênteses). Não vi os originais na tela.

| Fato | Fonte aberta | Resultado |
|---|---|---|
| Volunteer Point fecha terça e quarta, menos cruzeiros; aberto das 10h às 15h nos outros dias | falklandislands.com, duas páginas (cópias de 24 e 25/12) | certo |
| Temporada de 1/11 a 31/3 | as mesmas | **as páginas divergem**: "o que fazer" diz 31/3/2027; "hospedagem" diz 30/4/2027. O texto dá as duas e manda confirmar |
| Telefone para pedir permissão, +500 32000 | falklandislands.com | certo, acrescentado |
| Lista das Malvinas de 4/12: Volunteer Point levantada em 2/11; Sea Lion Island em 1/12; Bertha's Beach em 2/12; Beaver Island e Fox Point com revisão em 30/12 | gov.fk (cópia de 25/12) | certo |
| Cape Dolphin: nível 3, fechado ao público, levantado em 1/12 | a mesma lista | faltava, entrou |
| Caso do gavião, nível 1 | gov.fk, nota de 20/10 | certo; a nota diz teste em 14/10 e a lista diz 20/9, por isso o texto só fala em outubro |
| Volunteer Lagoon, acesso restrito em novembro de 2025 | gov.fk: nota de 2/12/2025 e revogação de 1/12/2025 | certo |
| 5 a 6 m; 10 m com animal vulnerável, suspeita ou caso; botas; mochila; não tocar; 27366 e 55366; sintomas respiratórios | guia das Malvinas 2026-27 | certo |
| Geórgia do Sul: 5 m de animal vivo ou morto, senão aborta; não sentar, ajoelhar nem deitar; botas antes e na volta | gov.gs, regras para visitantes | certo; os 10 m são "recomendados, até 10", e o Radar agora diz assim |
| H5N1 endêmico na Geórgia do Sul | gov.gs, mortalidade anormal | certo |
| IAATO 2026-27: não sentar nem deitar, nada no chão, áreas com o vírus só depois | cópia na G Adventures | certo; não traz metros nem cancelamento |
| Macquarie: elefante-marinho e gaivota, 15/10 | governo da Tasmânia; Ministério da Agricultura da Austrália, 16/10 | certo; os dois dizem só "H5", e o texto também |
| Campbell: um petrel-gigante, H5N1, sem sintomas, sem mortes anormais | comunicado do MPI, 18/12 | certo; troquei o link das fontes para este comunicado |
| OMS, 24/11: risco baixo; sintomas respiratórios ou conjuntivite | DON629 | certo |
| Nova Zelândia: 50 m, 200 m, 3 ou mais | folheto do DOC, 9/2026 | certo, sem mudança |

## O que mudei
1. **Beauchene saiu.** O texto dizia "fechada na lista de setembro, sem aviso de reabertura". Não achei essa lista para abrir, e a regra oficial de 2026 já não permite turismo na ilha. A frase dava a ideia errada de que ela um dia abre ao visitante.
2. **"Restrição em vigor" virou "áreas infectadas, com limpeza reforçada".** Beaver Island e Fox Point estão no nível 1; a lista não fala em fechamento.
3. **Os dias de visita foram para "Quando ir"**, onde a pessoa planeja. A página dizia "de outubro a março"; o turismo oficial diz a partir de 1/11. A Segurança mantém o aviso curto.
4. **O que fazer com sintomas** entrou no Radar e em Grytviken, que não diziam nada. "Procure o médico do navio" é conselho nosso, apoiado na OMS; o governo da Geórgia do Sul não traz essa frase.
5. **Beaver Island e Fox Point saíram do guia** de Volunteer Point, que agora leva ao Radar. Assim só uma página precisa mudar em 31/12.

## Línguas
Li os trechos novos nas 4 línguas: mesmo conteúdo, frases curtas, sem travessão longo. Nomes como nas páginas: Malvinas (Falkland), Falkland Islands (Malvinas), Malouines (Falkland), Geórgia do Sul, Georgia del Sur, Géorgie du Sud. Espanhol: "tú" no Radar e "usted" nos guias, como já era.

## Conferido por programa
Cada "antes" existe uma única vez, na base e em sequência: cópia de 22/12 (as três páginas) e, em Volunteer Point, também o texto lido em 24/12 e a fila `dados-2026-3`. Etiquetas HTML fechadas. Números iguais nas 4 línguas, fora o formato de data e hora.

## Passo a passo
O `gravar.py` aceita uma coleção por arquivo; por isso são duas filas de texto e duas de campos.
1. `gripe-aviaria-2026-12-25.json` (Radar) em modo teste, depois gravar.
2. `gripe-aviaria-guias-2026-12-25.json` (Volunteer Point e Grytviken) em modo teste, depois gravar. Se um "antes" não bater, o script para sem gravar.
3. No backup do teste, comparar os campos com `antes_esperado`: o `gravar.py` **não** confere isso sozinho. Atenção ao Radar: a cópia que tenho dos campos é de 12/12.
4. `gripe-aviaria-campos-2026-12-25.json` e `gripe-aviaria-guias-campos-2026-12-25.json`. O resumo não muda: continua verdadeiro.
5. Copiar `ferramentas/radar-gripe-2026-12-25/radar-dados-novo.json` por cima de `v1/radar/radar-dados.json`. Só muda `atu` deste assunto, de 6/12 para 25/12. Se alguém mexeu em v1 depois, rodar `montar-fila.py` de novo antes.
6. `radar-fr-novo.json` é **igual** ao atual, porque título e resumo não mudaram. Não precisa copiar.
7. Publicar e abrir as páginas em claro e escuro, no celular e no computador.

Desfazer: cópia que o `gravar.py` guarda em `backup-webflow/cms-gravar`.

## Reler em 31/12/2026
1. Abrir https://www.gov.fk/agriculture/avian-influenza/ e ver a data da lista.
2. Radar: corrigir a linha "Malvinas" do quadro e o parágrafo "Malvinas (Falkland)". Se Beaver Island e Fox Point foram levantadas, dizer a data; se há área nova, incluir.
3. Volunteer Point: trocar "lista do governo de 4 de dezembro" e "até 25 de dezembro". Se houver restrição ali, ela vai para o começo da Segurança.
4. Mudar as datas de "Atualizado em", das fontes e dos campos.
5. Se a lista ainda for a de 4/12, dizer isso com a data nova. Os escritórios do governo podem estar parados no fim do ano: repetir na semana de 4/1.

## Não conferido
- Situação nas Malvinas depois de 4/12: não achei lista mais nova.
- Pontos fechados na Geórgia do Sul nesta temporada: sem lista pública.
- Desembarque em Macquarie: a página do parque não diz. A imprensa de turismo afirma que os guardas podem proibir; não achei isso em fonte oficial, e por isso não entrou.
- As páginas na tela, nos dois temas. O CMS de hoje.
- Não reabri as fontes que já estavam no Radar e não mudaram: ilha Heard e OPAS.
