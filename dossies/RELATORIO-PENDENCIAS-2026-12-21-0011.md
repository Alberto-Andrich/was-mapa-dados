# Relatório do que falta, 21/12/2026, 00h11 (Brasília): fim do chat "WAS Inicial 62"

## Feito no chat 62 (tudo só no espelho, conferido em was-mirror.webflow.io, temas claro e escuro)
- **Plantão WAS** /news-now: versões 1.0.3 a 1.0.20 (a 1.0.18 foi feita pela outra sessão). Seletor de língua interno e caixa de erro removidos. Categorias História e Ciência. Cabeçalho com ícone de plantão e título à esquerda e as 7 categorias numa linha abaixo; no celular elas rolam para o lado. Coluna de 1440 px. Selo vermelho "Ao vivo" com ponto piscando. Botão Compartilhar em cada nota, sem barra colorida. Coluna lateral (Como funciona, Fontes acompanhadas, Notícias anteriores): rola com a página, fica presa no pé da tela e sobe junto no fim. O nome "Saíram do destaque" virou "Notícias anteriores".
- **Painel do Plantão na home**: script registrado wasplantaohome 1.0.5, abaixo do Mapa, com a largura do mapa. 2 cards grandes e 6 pequenos (um por categoria), sem faixas coloridas.
- **Plantão no menu Serviços**: menu 3.36 e 3.37. No celular, a descrição fica embaixo do nome, alinhada à esquerda.
- **Rotina de notas do Plantão** às 8h40 e 17h40 (tarefa trig_01DfziCKBnMNU37YakTSShhn, notificação no celular): até 5 notas por rodada para aprovar. 4 notas de História entraram (aniversários: Apollo 8, HMS Challenger, irmãos Wright, Amundsen).
- **Mini mapa v133 / destinos-v81**: a vista Plano para em 83° N/S, sem faixas. Aplicado em exploradores, destinos e Burocracia; é o modelo do site, segundo o Alberto.
- **Burocracia de viagem** 1.0.8 a 1.0.14:
  - sem os 4 botões rápidos de passaporte; o passaporte escolhido fica guardado no navegador;
  - "Fichas por país (199)", numeradas, 5 por linha, coluna de 1440 px;
  - filtro A–Z, com a letra guardada no navegador;
  - silhueta leve do país em cada card (v1/burocracia/silhuetas.json, Natural Earth 1:50m);
  - países pintados também no Globo;
  - bloco "Viajando com equipamento: Carnê ATA" (#equipamento) com foto e fontes oficiais, e resumo com link em cada ficha.
- **Outros serviços** 1.0.3 a 1.0.6, em Radar, Alerta, Plantão, Burocracia e nas 8 fichas: todos os serviços, incluindo o Plantão; entra depois do conteúdo da página; até 4 cards por linha, centralizados; botão no canto inferior direito; foto no card da Burocracia, com crédito.
- Prompt da grande reportagem do Heinz Stücke salvo (ferramentas/reportagens/heinz-stucke-PROMPT.md).
- Ferramenta nova `ferramentas/buscar-commons` (workflow buscar-commons.yml): busca fotos livres no Commons e salva miniaturas para escolher.

## O que falta, por prioridade
1. **(A) Grande reportagem do Heinz Stücke**: 1ª prioridade. Começa quando o Alberto disser que vai dormir. Prompt em ferramentas/reportagens/heinz-stucke-PROMPT.md.
2. **(A, rápido) Beto Bandiani e Igor Belli** na galeria de Grandes exploradores: perfis nas 4 línguas, com fatos conferidos.
3. **Home**: o script wasreportagenshome-1.1.7.js é recusado por SRI (o hash não confere). Investigar e fazer uma versão nova registrada com o hash certo.
4. **Capa v2 da home** (Mapa da aventura com os símbolos das camadas: vulcões, naufrágios, cavernas): tarefa do Claude. Mostrar ao Alberto antes da troca no Designer.
5. **Plantão**:
   - primeira rodada agendada em 21/12 às 8h40: conferir se rodou e se pediu aprovação;
   - História automática a partir do Neste dia e da Linha do tempo ("Há X anos", com link interno);
   - foto para a nota de Ciência 3cf2c54f13 (sem imagem);
   - widget no celular para aprovar as rodadas, depois que a primeira rodar.
6. **Burocracia**:
   - status do Carnê ATA por país nas fichas (lista oficial da ICC/WCO);
   - guia completo do Carnê ATA (sem prioridade), com links nos dois sentidos com o bloco #equipamento.
7. Reenquadrar 1.0.11 com alças tipo Lightroom.
8. Revisão das categorias dos exploradores no CMS e regerar v1/exploradores/cat.
9. Europa: Bielorrússia em modo alerta, Bósnia etc.
10. Resto da FILA-TRABALHO.md: Neste dia, exploradores dos Polos, Laços de aventura etc.

## Pendências com o Alberto (PENDENTES-ALBERTO.md)
- A16: avisar quando for dormir (Stücke).
- B3: aprovar ou recusar as propostas do Radar.
- Foto de Oleg e Sophie Bely: o Alberto pediu ao Igor em 20/12 às 23h57; aguardar.
