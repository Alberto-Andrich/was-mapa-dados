# Relatório do que falta, 21/12/2026, 01h05 (Brasília): fim do chat "WAS Inicial 63"

## Feito no chat 63 (tudo só no espelho, conferido em was-mirror.webflow.io, temas claro e escuro)
- **Pandiani e Bely na galeria** (pedido de 20/12 21h15): os perfis já existiam desde 13/12. Faltavam no bloco "Explore por categoria" da página Grandes exploradores (6b06eba4a94eb08bc36d10e3), parado desde ~13/12. Script registrado novo `wascatgaleria` 1.0.0 (v1/exploradores/catgaleria-1.0.0.js, Worker, SRI): o bloco lê v1/exploradores/cat. Oceanos 41 → 69, Montanhas 14 → 33, Polos 34 → 48 etc. LEIA: backup-webflow/catgaleria-2026-12-21/.
- **Home, SRI do wasreportagenshome**: a 1.1.7 foi editada depois de registrada (07/12). Nova 1.1.8 registrada com o hash certo, mesma ordem dos scripts da home. Achado: a faixa dela fica oculta em #rodizio-reserva porque o rodízio das capas 2.x já põe a Grande reportagem do topo. Pergunta 18 (C) no PENDENTES. LEIA: backup-webflow/reportagenshome-sri-2026-12-21/.
- **Plantão, foto da nota de Ciência** (id real 3cc2202b04; o "3cf2c54f13" do relatório anterior era nome de miniatura): mãos da Cueva de las Manos (Mariano, domínio público) pelo ilustrar-termos.json. Aparece no filtro Ciência.
- **Burocracia 1.0.15**: status do Carnê ATA em cada ficha (diretório da ICC de 29/10/2026 + GOV.UK): 90 dos 199 com algum status; Brasil suspenso desde 1º/1/2022 (a CNI deixou de ser garantidora); Rússia, Belarus e Ucrânia restritos desde 2022; Taiwan com carnê CPD; Liechtenstein e os 4 países da SACU pelo território vizinho; Mônaco, San Marino e Vaticano: confirmar na alfândega. **Corrigido o bloco #equipamento, que dizia que o Brasil aceita desde 2016.** Rodapé das 9 páginas trocado para 1.0.15. LEIA: backup-webflow/burocracia-ata-2026-12-21/.
- **Revisão das categorias dos exploradores**: todas coerentes. 11 kickers padronizados para "<categoria completa> · <anos>" nas 4 línguas (workflow CMS gravar, com teste e backup); Flávio Leão mantido ("Estrada Real", aprovado por ele). v1/exploradores/cat regerado (v 2026-12-21). LEIA: backup-webflow/exploradores-kickers-2026-12-21/.
- PENDENTES: A16 respondida (00h22: o Alberto foi dormir e pediu a reportagem do Stücke DEPOIS das outras tarefas).

## O que falta, por ordem da fila
1. **(rápida, só depois das 8h40 de 21/12)** Conferir a 1ª rodada do Plantão das 8h40 (tarefa trig_01DfziCKBnMNU37YakTSShhn): rodou? pediu aprovação? quantas notas?
2. **Capa v2 da home** (Mapa da aventura com os símbolos das camadas: vulcões, naufrágios, cavernas): mostrar ao Alberto antes da troca no Designer.
3. **Plantão: História automática** pelo Neste dia e pela Linha do tempo ("Há X anos", link interno).
4. **Reenquadrar 1.0.11** com alças tipo Lightroom.
5. **Europa**: Bielorrússia em modo alerta, Bósnia etc.
6. **Resto da FILA-TRABALHO.md** (Neste dia, exploradores dos Polos, Laços de aventura, Destaque do dia na home etc.).
7. **Grande reportagem do Heinz Stücke** (ferramentas/reportagens/heinz-stucke-PROMPT.md): depois das outras tarefas, como o Alberto pediu às 00h22.
- Sem prioridade: guia completo do Carnê ATA (link nos dois sentidos com #equipamento); widget no celular para aprovar o Plantão.

## Pendências com o Alberto (PENDENTES-ALBERTO.md)
- B3: aprovar ou recusar as propostas do Radar.
- C18: tirar o wasreportagenshome da home (a faixa dele fica oculta atrás do rodízio) ou deixar?
- Foto de Oleg e Sophie Bely: pedida ao Igor; aguardar.
