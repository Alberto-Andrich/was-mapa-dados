# Pedidos do Alberto de 31/12/2026, 19h21 a 19h26

1. **Mapa da aventura:** o comutador Geográfico | Cronológico fica escondido; o Mapa abre só no geográfico, com globo e plano. Scripts: globo-tempo-1.8.9, mapa-tutorial-2.0.2 e linha-do-tempo-1.10.5 (sem os links para o modo cronológico). Tarefa: o modo cronológico precisa de muito trabalho a partir de agora.
2. **Fotos em reserva (18, e mais 8 às 19h45):** só escondidas. Nada foi apagado do Webflow, e o Alberto vai precisar delas. Quem tira é o porteiro (`FOTOS_FORA`, `FOTO_ITEM`, `FOTO_CARTAO`, `FOTOS_TROCA`), além de wasmosaico-1.0.11, wasmos51.json e `v1/busca/indice.json`. A lista com o motivo de cada uma fica fora do repositório.
3. **Perfis dos exploradores da WAS:** o painel "Outros exploradores e aventureiros" fica desligado; "Laços de aventura" continua. Lembrar o Alberto em 4/1/2027.

Voltar: no porteiro, tirar o número da foto da lista; para os scripts, apagar as linhas de `SCRIPTS_NOVOS` com o comentário "19h21 e 19h22"; para o painel, apagar a linha `.cpg-explorers-outros-title`.
O espelho continua mostrando tudo.
Ao gerar de novo o índice da busca, conferir as imagens de `/world/adventure-in-education` e do treinamento no Nepal.
4. **Radar (19h38):** radar-home-1.0.15 põe "Atualizado há X dias" no fim de cada assunto; a data é o campo `atu` de radar-dados.json.
5. **Menu 3.89 (19h50):** Programas só com os nomes; foto do Fitz Roy em "Para onde ir em cada mês" (Masa Sakano, CC BY-SA 2.0). Entra pelo porteiro; no Webflow o rodapé continua em 3.88: trocar lá depois da abertura.
6. **Filme "Lisboa, Outras Formas de Vida" (19h52):** fora do corpo da página de filmes (corpo novo, apontado em `worker/corpos.js`). **Porto Jofre:** 20 minutos "segundo as notícias", no CMS.
7. **Home (20h40):** rodizio-capas-2.7.0 troca o painel do Thistlegorm pelo do Tavurvur. **Radar:** 1.0.17 = 1.0.15 do chat do Radar + "há X dias". A 1.0.15 saiu em dobro de dois chats e quebrou o Radar entre 20h e 20h40: antes de criar versão nova, `git pull` e ver se o número já existe.
8. **Calendário da home no celular (21h30):** neste-dia-1.1.9 (colunas minmax) pelo home-registrados-1.0.3.
9. **Destinos da home em telas de 320 a 390 px (21h32):** destinos-atlas-1.0.45.
10. **Recordes (21h41):** recordes-1.0.4 enquadra a Artemis II com as quatro cabeças. **Exploradores na home (21h43 a 21h46):** gehomerodizio5-2.3.0 + ge-cortes-1.0.0.json.
    REGRA DO ALBERTO PARA RETRATOS: busto até a altura do peito, nunca só o rosto, sempre com um pequeno respiro acima da cabeça. Gerador: ferramentas/cortes/exploradores-home.py.
