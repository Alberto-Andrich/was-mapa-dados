# Bastão: qual conta publica agora
Só UMA conta mexe no Webflow, em `v1/`, em `worker/` e publica. É a que está nesta linha:

**COM O BASTÃO: Conta 1 (chat WAS Inicial 85). Por ordem do Alberto em 31/12/2026, 13h40, só ela grava no Webflow, dispara fila, envia v1/ e worker/ e publica.**
**A Conta 2 (WAS Inicial 83) PAROU DE PUBLICAR em 31/12/2026, 14h05: última publicação no oficial às 14h, contagem certa nas 4 línguas às 14h01, nada gravado sem publicar. Fica com tarefas auxiliares, entregues por prompt de retorno.**
**A Conta 1 (WAS Inicial 84) ASSUMIU em 31/12/2026, 15h17, de Brasília: cópia nova clonada, retorno do 83 lido, nenhum "CMS gravar" rodando.**

**O chat WAS Inicial 85 (Conta 1) ASSUMIU em 02/01/2027, 01h20, de Brasília: cópia nova clonada, pacotes 84 e 83 lidos.**

**PASSAGEM: a Conta 1 segue com o bastão. O chat WAS Inicial 84 fechou na madrugada de 2/1/2027, com tudo enviado, nenhum "CMS gravar" rodando e nenhum assistente ativo. Quem assume é o chat WAS Inicial 85, que troca o nome na linha acima e anota a hora.**

Histórico: a Conta 2 teve o bastão de 30/12, 0h24, a 31/12, 14h05.
**A Conta 2 (WAS Inicial 83) ASSUMIU em 30/12/2026, 00h47, de Brasília: cópia nova clonada, histórico conferido, nenhum "CMS gravar" rodando.**
**Limpeza do histórico já feita? SIM, em 29/12/2026, às 8h41. Toda cópia do repositório anterior a esse horário tem de ser APAGADA e CLONADA de novo. Nunca `git pull` nem `--force` nela.**

## TURNO DA NOITE, 30 para 31/12 (pedido do Alberto, 23h36: trabalhar o máximo sem ele)
REGRAS: nada no oficial; nada apagado; nenhuma mensagem enviada; no máximo 2 assistentes; tudo com cópia e volta atrás. O que mexe em muitas páginas fica só PREPARADO, para o espelho continuar pronto para o oficial.
NO ESPELHO:
- [x] Acompanhe a WAS: criada (página 6b35c2b1673585341fa6add4) e publicada no espelho; o oficial leva junto na próxima publicação (desfazer: pôr em rascunho)
- [x] Item 3 dos perfis (publicado no espelho à 0h): índices de Bartolomeu Dias, Matthew Henson e Robert Peary; link do Vicente Albanez para perfil fora do ar
- [x] Dois textos publicados no espelho e conferidos (Saúde em francês, /when-to-go em inglês): oito guias; 400+ lugares. Desfazer: "sete" e "370"
- [x] Acompanhe a WAS vista também em inglês, no claro: certa
- [x] Página das galerias: título legível no claro e sem rolagem lateral, no espelho (vista em 1040 e 1440; bloco was-galerias-1 no head da página; guia ferramentas/galerias-2026-12-31/LEIA.md)
- [ ] Crédito da foto do Beto: PRONTO, NÃO APLICADO. O perfil dele credita o retrato a "Alberto Andrich / WAS", com data e lugar da viagem que a WAS acompanhou; a decisão de 22h08 pede "acervo pessoal". Alberto confirma em 31/12 de quem é a foto. Se for "acervo pessoal": mudar também o perfil nas 4 línguas
SÓ PREPARAR (situação conferida em 31/12, 14h41):
- [x] Guias (512) e expedições (40), foto antes do texto: APLICADO e NO OFICIAL em 31/12, 14h. Dois blocos de CSS para o fim do head das duas páginas-modelo; passos em `ferramentas/guias-abertura-2026-12-31/LEIA.md`. Avisos de segurança continuam antes da foto. Ok do Alberto às 13h21
- [x] Índice de 58 guias: ALARME FALSO, tudo funciona (`ferramentas/guias-indice-2026-12-31/LEIA.md`)
- [x] Links dos parques: 248 links de 35 páginas (30 guias, 1 explorador, 4 aventureiros, 4 línguas) caíam em "página não encontrada"; corrigidos, 140 itens conferidos iguais, no espelho. Guia e desfazer: `ferramentas/links-parques-2026-12-31/LEIA.md`
- [x] Ligações do relato do Aconcágua: as 3 filas foram GRAVADAS e estão NO OFICIAL desde 31/12, 14h; os 5 arquivos do Silvio seguem PREPARADOS, NÃO APLICADOS. Passos em `ferramentas/relatos/aconcagua/ligacoes-2026-12-31/LEIA.md`. A do Silvio mexe em `worker/corpos.js`: só com ensaio e junto com as correções dele, se vierem
- [x] Prompt curto da Conta 1 para a noite de 31/12: `ferramentas/abertura-2026-12-31/PROMPT-CONTA-1.md` (falta o ok do Alberto para a passagem às 20h e a linha da Brevo)
- [x] Política de Privacidade (com cookies), Termos de Uso (com aviso de risco), PDF para o Eduardo e proposta visual do rodapé: PREPARADOS, nada aplicado; arquivos fora do repositório. Falta: leitura do Eduardo, razão social, CNPJ, prazos, foro; ok do Alberto para as frases que são compromisso; en, es e fr depois disso. Passar com ele de manhã a pergunta dos formulários de colaboradores (antes das 14h)
CONFERIR:
- [x] Correções dos perfis no espelho: conferidas, sem defeito; busca funciona
- [x] Passada geral no espelho, cerca de 30 páginas nas 4 línguas (topo em imagem, resto pela estrutura). Pequenos, não mexidos: link "Wikipedia" em português nos exploradores Henson (en) e Peary (es); 2 créditos com texto cru em /news-now; travessão nos títulos de muitos guias; detalhes de pontuação em es e fr
- [x] Links da Wikipédia em outra língua: 162 perfis (en 77, es 77, fr 6, pt 2). PREPARADO e deixado para JANEIRO: pôr "(in Portuguese)" / "(en portugués)" no texto, como 66 perfis em francês já fazem. Ver `ferramentas/links-wikipedia-2026-12-31/LEIA.md`
- [x] Porteiro, fechar 5 formulários antigos: PREPARADO, NÃO APLICADO (1 linha). `ferramentas/formularios-fechar-2026-12-31/LEIA.md`. Só com o sim do Alberto: em 26/12 ele disse que não fecham (13h13) e vão só para quem combinou (22h10); em 29/12, travados até o jurídico. Perguntar se alguém já recebeu o endereço. Ensaio no GitHub com o remendo, 1h23: 2539, 5285 e 55 certos, 0 falhas (execução 52900482624)
- [x] 6h10, 31/12: releituras de segurança. Nenhum guia precisou mudar. Reino Unido lido na página oficial (Cuba 30/12, Jordânia 18/11, Emirados 18/11, Paquistão 23/12, Malvinas 10/8); USGS, Kilauea 30/12: pausa, nível Advisory; OVPF, Piton: vigilância (boletins de 2/12 e 13/12); Stromboli: boletim do INGV de 29/12, regras de 290 e 400 m valendo; Etna: pré-alerta e crateras fechadas em 4/12, por fonte de turismo, sem achar aviso oficial de reabertura. Reler Cuba e Kilauea às 17h
- [x] Relatório da manhã, 6h20
ESPERA O ALBERTO (31/12, 14h41; os diagramas e as correções dos perfis já estão no oficial): cartões de perfis fora do ar; Ética (Eduardo); botão de RSS do rodapé.

## Regras
1. A outra conta só assume quando o Alberto escrever, no chat dela: "A Conta 1 parou, pode assumir".
2. Quem assume: `git pull --rebase`, confere que nenhum "CMS gravar" está rodando (`gh run list -L 5`), troca a linha acima, faz push e só então começa.
3. Quem devolve: termina a tarefa, escreve o que ficou no meio em "Estado", troca a linha, faz push e avisa o Alberto.
4. Se a linha acima não for a sua, não publique, nem "só uma coisinha".
5. Se a limpeza do histórico estiver "SIM", a cópia antiga do repositório não serve: apagar e clonar de novo. Nunca `git pull` nela, nunca `--force`.

## Estado (quem está com o bastão mantém em dia)
Ver `dossies/DOSSIE-2026-12-30-0030.md`, parte 3. Nada ficou no meio: nenhuma fila rodando, nenhuma publicação pela metade.
A Conta 1 só volta a mexer se o Alberto pedir lá; antes, a Conta 2 termina o que estiver fazendo e troca a linha acima.
**30/12, 9h24 (Conta 2):** gravado no Webflow e AINDA NÃO PUBLICADO: Hunza (`seguranca-30-12.json`), K'gari (`kgari-2026-12-30.json` e `conta2i-kgari-campos.json`) e o francês do formulário de Contato (cópia de antes em `backup-webflow/contato-rodape-2026-12-30/`). Falta: publicar espelho, conferir pelo Chrome, oficial 2 vezes. Espera a ligação com o computador do Alberto.
Ensaio da abertura: não rodou nesta conta, porque o miniflare não está instalado e a rede daqui não permite instalar. Nada mudou em `worker/` desde o último, 29/12, 23h10.
**30/12, 11h16 (Conta 2):** NO OFICIAL (2 publicações): relato do Aconcágua com a foto da conversa em Horcones, Hunza, K'gari e o francês do Contato. Ensaio pelo robô "Ensaio da abertura" (GitHub): 0 falhas. SUBSTITUI a nota das 9h24. Falta do Aconcágua: ligações no perfil dele, no do Celso, no guia `/destinations/aconcagua`, na galeria `/galerias/monte-aconcagua-aereo` e no "Veja também" do Silvio.
- 31/12, 13h40 (Conta 2): oficial publicado 2x às 13h23/13h25 com tudo o que estava no espelho; foto antes do texto aplicada nas páginas-modelo Destinos e Expedições (espelho, conferida em 5 páginas; falta oficial); ligações do Aconcágua gravadas (8+4+4, conferido igual; falta publicar); Fish River, Skeleton Coast, Sossusvlei e Cabo Polonio em gravação; Fish River com 2 itens à espera do PDF da NWR (o endereço leva à página inicial): saídas de emergência e idade mínima. Telefones da Namíbia e do Uruguai na página de emergência: em preparo. Marrakech: legendas com o Alberto.
- 31/12, 14h05 (Conta 2, fim): NO OFICIAL às 13h58 e 14h: foto antes do texto (512 guias, 40 expedições), ligações do Aconcágua, Fish River, Skeleton Coast, Sossusvlei, Cabo Polonio, Colonia del Sacramento, emergencia 1.0.5, plano 1.0.3, frase de Segurança e Código de Conduta escondido em Conhecendo a WAS. FALTA dos programas: ligar WAS Bases em O que fazemos. Conferido no espelho: Namíbia em /emergency-numbers (en), Cabo Polonio (fr), Fish River (es), /trip-plan carregando os países.
- 31/12, 14h41 (Conta 2): prompt de retorno conferido contra as fontes: `dossies/RETORNO-WAS-INICIAL-83.md`. ELE VALE no lugar de qualquer nota mais antiga deste arquivo.

## Plantão WAS (tarefa agendada, 8h40 e 17h40)
- 01/01/2027, 09h31–09h55: a tarefa agendada do Plantão acrescentou 4 notas aprovadas pelo Alberto em `v1/plantao/notas.json` (h-ceres-1801, h-bouvet-1739, k0bu5c4mp2, 4811db8ae0) e as fotos em `v1/plantao/img/` pelos workflows plantao-ilustrar. Nada no Webflow. A página /news-now (espelho e oficial) lê esse arquivo direto do Worker.
- **EXCEÇÃO AO BASTÃO (decisão do Alberto, 01/01/2027, ~10h20):** a tarefa do Plantão publica direto. Ela grava SÓ `v1/plantao/notas.json`, `ferramentas/plantao/*` e `ferramentas/buscar-commons/consultas.txt` (as fotos vêm pelos workflows). Nunca mexe no Webflow, no Worker nem em outros arquivos de `v1/`. A conta do bastão não precisa publicar as notas, e não deve reescrever `v1/plantao/notas.json` sem antes fazer `git pull`. Cada rodada deixa uma linha aqui.
- 01/01/2027, 18h16: 5 notas (319b595261, 8bf2ff9713, dec64bda7d, 74183ce891, 67a1fd49f8), só notas.json e imagens; nada no Webflow.
