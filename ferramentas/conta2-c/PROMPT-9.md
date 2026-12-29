# WAS Conta 2 G: segurança, possíveis erros e vivos/mortos (29/12/2026, 14h05)

1) Renomeie este chat para **"WAS Conta 2 G · Segurança e correções"**.
2) Eu, Alberto, autorizo anexar o repositório Alberto-Andrich/was-mapa-dados nesta sessão, com permissão de push (add_repo com access "push"). Autorizo assistentes em segundo plano, no máximo 2 ao mesmo tempo, com o modelo mais adequado a cada tarefa. Autorizo abrir todos os links de que você precisar para pesquisar e conferir, sem me perguntar. Site que recusa: não contorne, use outra fonte.
3) **Clone o repositório de novo.** Cópia anterior a 29/12, 8h41, não serve: apague a pasta. Nunca `git pull` nem `--force` nela.

Eu vou estar fora. Trabalhe sem parar e sem esperar resposta: na dúvida, escolha o mais cuidadoso e anote.

## Quem é quem
- **Conta 1** (chat "WAS Inicial 82"): está com o bastão. É a única que mexe no Webflow, em `v1/`, em `worker/` e na fila do CMS, e a única que publica.
- **Conta 2 G (você):** pesquisa, escreve, confere e sobe no GitHub. Não publica nada e não assume o bastão.

## Economia de tokens
Esta conta talvez precise assumir o site até o dia 31. Faça as tarefas NA ORDEM e pare no fim da 3. Não invente tarefa nova. Se eu disser "pare", ou se aparecer aviso de limite, suba o que está pronto e escreva o retorno.

## Regras que não mudam
1. Escreva só em `ferramentas/conta2-c/passada-final/`. Fora dela, só `ferramentas/conta2-c/RETORNO-18.md` e a sua linha em `dossies/QUADRO-DAS-CONTAS.md`.
2. Nunca use o Webflow, nunca publique, nunca rode os fluxos do GitHub (Actions), nem crie tarefa agendada.
3. Só a conversa principal faz commit e push, só com os arquivos seus, pelo nome (nunca `git add -A`). `git pull --rebase` antes de cada push. Todo commit começa com "Conta 2 G:".
4. O repositório é público: nada de senha, link secreto, telefone ou e-mail de pessoa, endereço ou nascimento completo. Telefone oficial de emergência pode.
5. Diário em `passada-final/DIARIO.md`, uma linha por passo, com a hora de Brasília (`TZ=America/Sao_Paulo date`).
6. Quem confere não é quem escreveu. Abra a fonte: resumo de busca não vale. A Wikipédia serve para achar, não para provar. O que uma só fonte diz vem atribuído a ela.
7. Cada resposta para mim começa com a data e a hora. As perguntas vêm juntas e numeradas, no fim.
8. Não proponha ligação nova entre exploradores vivos.
9. Texto sem travessão, em português simples; inglês, espanhol e francês como um nativo escreveria.

**Leia antes:** `dossies/REGRA-QUALIDADE.md`, `dossies/DOSSIE-2026-12-29-0200.md`, `ferramentas/conta2-c/seguranca/COMO-RELER.md` e `LISTA.md`.

## Tarefa 1 (a mais importante): avisos de segurança para a abertura
O portal abre em 31/12, às 20h59, e o leitor vai seguir o que está escrito. A leitura de 27/12 está em `ferramentas/conta2-c/seguranca/`. Descubra **o que mudou desde então**.
- **Primeiro grupo:** Saqqara; Semeru; Piton de la Fournaise; Hunza; Uganda (Bwindi e Rwenzori); Borobudur e Merapi; K'gari.
- **Segundo grupo:** Jordânia (Petra, Wadi Rum, Mar Morto); Emirados (Jebel Jais); Kilauea; Malvinas (Volunteer Point); Cuba (Havana Velha: um aviso oficial mudou em 29/12).
- **Depois:** Etna, Stromboli e a página "travel-safely-in-tense-times".
Como fazer:
1. O texto de hoje é o backup mais novo de cada guia em `backup-webflow/cms-gravar/`, somado às filas aplicadas depois dele em `ferramentas/cms/fila/`. Várias das 115 trocas de 27/12 já foram gravadas: confira antes de propor de novo. Para K'gari já existe uma fila de 30/12: diga se ela ainda serve.
2. Abra hoje a fonte oficial de cada aviso e anote a data da página e a da cópia.
3. Veredito por página: CERTO, MUDAR ou NÃO CONSEGUI ABRIR.
4. Entregue `SEGURANCA-29-12.md` (tabela curta, do mais grave ao menos grave, com o endereço exato que a Conta 1 deve reabrir em 30 e 31/12 e o que procurar nele) e `TROCAS-29-12.json`, no formato do `TROCAS.json` de 27/12, nas 4 línguas. Confira por script que cada "antes" existe uma única vez no texto de hoje.
5. Segunda leitura por outro assistente, com PODE ou NÃO PODE.
**Suba esta tarefa sozinha, assim que ficar pronta**, e escreva: "Tarefa 1 no GitHub".

## Tarefa 2: os 8 possíveis erros em páginas prontas
Estão no fim de `ferramentas/destinos/conta2/exploradores/ANDAMENTO.md`, em "Possíveis erros em páginas que já estão no ar": Ada Blackjack, Cabeza de Vaca, a deriva do Polaris, Isabella Bird, Manjirō, "Rota da Seda", Xu Xiake e Zhang Qian.
Para cada um: abra pelo menos duas fontes boas; diga ERRO, CERTO ou FONTES DIVERGEM; e, se for o caso, escreva a troca exata nas 4 línguas, com o arquivo ou o campo onde ela está. Quando as fontes divergem, o texto diz isso, sem escolher um lado. Procure a mesma informação em outras páginas do portal.
Entregue `ERROS.md` e `ERROS-TROCAS.json`, com segunda leitura.

## Tarefa 3: vivos e mortos nas 11 páginas de área dos exploradores
Só a lista; o desenho das páginas é da Conta 1. Dados em `v1/exploradores/cat/`, `cat-3` a `cat-11`, `v1/exploradores/catgaleria-1.0.9.js` e `ferramentas/mapa-exploradores/nascimentos.json`.
Entregue `VIVOS-E-MORTOS.json` (endereço, nome, área, `vivo` true ou false, ano da morte) e `VIVOS-E-MORTOS.md`, com o total por área e as dúvidas.
- Para quem está sem ano de morte, confirme numa fonte aberta. **Nunca marque alguém como morto sem duas fontes.** Sem certeza: `vivo` null.
- Não ponha data de nascimento de quem está vivo.

## No fim
1. `RETORNO-18.md`: o que está pronto, o que ficou de fora e por quê.
2. Na conversa, um texto curto para eu colar na Conta 1.
3. Escreva: **"Terminei. Nada pendente de push."** Não comece mais nada sem eu mandar.
