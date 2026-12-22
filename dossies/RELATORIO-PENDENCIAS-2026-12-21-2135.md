# O que falta fazer (21/12/2026 21h35, fim do chat "WAS Inicial 70")

## Prioridade absoluta do próximo chat: destinos (pedido do Alberto, 21/12 21h31)
Fila da Europa, um destino de cada vez (próximo gerador **e83**):
1. **Ucrânia**: nível 4, modo alerta (e53.py).
2. **Vaticano**: país sem parque nacional (dica 251).
3. **Espanha** e **Suécia**: guias novos. Decisão do Alberto: já têm destinos, mas entram mesmo assim.
4. **Rússia: ENTRA.** Decisão do Alberto (21/12): é o maior país do mundo e precisa de mais destinos. A Rússia foi pulada no chat 69 porque já tinha 7 destinos (mount-elbrus, murmansk, kola-superdeep-borehole, lake-baikal, wrangel-island, cape-chelyuskin, northeast-passage). Agora fazer novos, sem repetir esses: por exemplo, os vulcões de Kamchatka, os Montes Altai, os Pilares de Lena, o planalto de Putorana e a Carélia/Kizhi.
- Cada destino novo entra no FOTOW de um **destinos-atlas-1.0.8**. O 1.0.7 já está no ar no rodapé da Home.
- **Publicar está liberado de novo, só no espelho**: o Worker voltou com o Workers Paid.

## Comigo (Claude), depois dos destinos
- Acompanhar o consumo do Webflow em 22 e 23/12. Meta: abaixo de cerca de 1,6 GB por dia até 3/1. O relatório do dia é `dossies/RELATORIO-ECONOMIA-2026-12-21.md`.
- Scripts que ainda vêm do CDN:
  - nas páginas estáticas das grandes reportagens (ex.: /mundo-was/inuit: wasmapatelacheia, wasassinatura 1.1.0, paraler 1.1.6, wasmapatoque). Fazer o levantamento por amostragem, com poucas páginas; o paraler 1.1.7 precisa de wasmos8 no Worker (já baixado em ferramentas/baixar/arquivos);
  - no modelo de galerias (wasgalidiomas 1.0.0, pequeno).
- O que ainda vem do CDN dentro dos blocos de código, e só muda pelo Designer (passo a passo para o Alberto): wasassinatura 1.0.2/1.1.0, wasidiomas e wasidiomascss, wasancoras (6b0f0c91…), wasidade 1.0.1 e wasfotossecoes 1.0.0.
- Logos e ícones do menu e do rodapé (componente, Designer). Também: limpar estilos sem uso (o CSS compartilhado tem 447 KB) e remover o menu antigo escondido.
- Conferir a 2ª rodada do Plantão (trig_01DfziCKBnMNU37YakTSShhn), item (1) dos prompts anteriores.
- Resto da FILA-TRABALHO.md. Por último, a grande reportagem do Heinz Stücke.

## Com o Alberto
- **33-B (amanhã)**: Cloudflare na frente do domínio, com Block AI bots e cache do HTML. Passo a passo em `dossies/TRAFEGO-WEBFLOW-2026-12-19.md`, item C.
- **33-A (pronto)**: colar o robots.txt (`ferramentas/robos/PASSO-A-PASSO-ROBOTS.md`). Passa a valer na próxima publicação do domínio oficial, quando ele mandar.
- **31 (senha do espelho)**: ele vai estudar; não mexer antes de consultar.
