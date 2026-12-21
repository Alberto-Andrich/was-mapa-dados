# Relatório do que falta, 21/12/2026, 02h01 (Brasília): fim do chat "WAS Inicial 64"

## Feito no chat 64 (tudo só no espelho, conferido em was-mirror.webflow.io, temas claro e escuro, tema de volta no escuro)
- **Acesso ao repositório:** o modo automático recusou o add_repo com escrita na 1ª tentativa; o Alberto autorizou (01h37) e a 2ª deu certo.
- **Capa v2 da home** (fila 2): `ferramentas/capa-home/capa_v2.py` com os símbolos e cores de cada camada (POL/DIMS/forma() do mini-mapa v133; 501 símbolos, 16 camadas). Imagens no Worker `v1/home/mapa-capa-v2-*`. **Aprovada pelo Alberto às 01h55.** No espelho: wascapamapaw 1.1.0 (SRI CONFERE), preload da home trocado para a v2 (antes capa-v12-rotas299 do CDN), og:image da home e de /contact/report-an-error (`6b10f6cfefc8083c5299018d`) = `mapa-capa-v2-og-1200.jpg`. Falta só a troca no Designer (PENDENTES B20). LEIA: `backup-webflow/capa-v2-2026-12-21/`.
- **Plantão, História automática** (fila 3): `ferramentas/plantao/historia_auto.py` no workflow plantao.yml (até 3 notas "Há X anos" por dia, Neste dia + Linha do tempo, foto leve do Neste dia, link interno `/#lt-<id>` ou `/on-this-day#MM-DD`, apaga as "ha-" com mais de 10 dias, não repete efeméride feita à mão). Página /news-now: plantao-1.0.21 (link interno na língua da página; destaque prefere nota que não é de História). Home: wasplantaohome 1.0.6 (destaques grandes sem História; SRI CONFERE). 1ª nota: "Há 93 anos: Morre Knud Rasmussen". LEIA: `backup-webflow/plantao-historia-2026-12-21/`.
- **Reenquadrar 1.0.11** (fila 4): alças tipo Lightroom (bordas = zoom, quinas = rotação), barras escondidas; rodapé da página /reenquadrar (`6b234f508fadc3c8b11db4d3`) trocado; testado (138%, +12,7°, Cancelar volta). `v1/reenquadrar/LEIA.md`.
- PENDENTES: B19 resolvida (capa aprovada); B20 aberta (troca no Designer).

## O que falta, por ordem da fila
1. **(rápida, depois das 8h40 de 21/12)** Conferir a 1ª rodada do Plantão das 8h40 (tarefa trig_01DfziCKBnMNU37YakTSShhn): rodou? pediu aprovação? quantas notas? Conferir também se a nota automática de História de 21/12 continua lá depois da rodada (a rodada grava notas.json; o historia_auto roda de novo a cada 2 h e é idempotente).
2. **Capa v2: depois que o Alberto fizer o passo a passo do Designer** (B20): conferir o print, publicar só o espelho, tirar o script wascapamapaw da home, conferir a capa nas 4 línguas e nos 2 temas; se o alt em EN/ES/FR ficar em português, script pequeno que troca o alt pela língua.
3. **Europa** (fila 5): Bielorrússia em **modo alerta** (`modo='guerra'`, modelo `backup-webflow/destinos-africa-2026-12-19/gerador/e48.py`; avisos já levantados no chat 64: EUA nível 4 "Do not travel", emitido em 29/12/2025, por agitação e outros riscos, detenção arbitrária, prisões baseadas em dados de celulares; Reino Unido desaconselha qualquer viagem (risco baixo de o conflito da Ucrânia chegar ao país); Canadá: página atualizada em 2/7/2026, conferir o nível). Destino sugerido: Belovezhskaya Pushcha (bisões, UNESCO compartilhado com a Polônia); alternativas: Białowieża do lado polonês, Biebrza, Lituânia. Depois Bósnia e Herzegovina, Bulgária, Dinamarca… (lista no RELATORIO-PENDENCIAS-2026-12-20-1200, item 2). Fluxo das dicas 168/177, ~10 min por destino; Andorra e Bélgica foram gravados sem conferência no espelho: conferir no próximo publish.
4. **Resto da FILA-TRABALHO.md** (Neste dia, exploradores dos Polos, Laços de aventura, Destaque do dia na home etc.).
5. **Grande reportagem do Heinz Stücke** (ferramentas/reportagens/heinz-stucke-PROMPT.md): por último.
- Sem prioridade: guia completo do Carnê ATA (link nos dois sentidos com #equipamento); widget no celular para aprovar o Plantão.

## Pendências com o Alberto (PENDENTES-ALBERTO.md)
- B20: troca da capa no Designer (Image → Code Embed), passo a passo em `backup-webflow/capa-v2-2026-12-21/PASSO-A-PASSO-DESIGNER.md`.
- B3: aprovar ou recusar as propostas do Radar.
- C18: tirar o wasreportagenshome da home (faixa oculta atrás do rodízio) ou deixar?
- Foto de Oleg e Sophie Bely: pedida ao Igor; aguardar.
