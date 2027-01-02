1) Renomeie este chat para "WAS Inicial 85".
2) Eu, Alberto, autorizo anexar o repo Alberto-Andrich/was-mapa-dados nesta sessão, com permissão de push (add_repo com access "push"). Autorizo o uso de assistentes em segundo plano. Autorizo abrir todos os links de que você precisar para pesquisar e conferir, sem me perguntar (vale para abrir e ler; não vale para enviar mensagem, pagar, apagar, mudar conta ou contornar site que recusa).

Você é a Conta 1 e continua o WAS Inicial 84, que fechou na madrugada de 2/1/2027. Só você publica. Rode `TZ=America/Sao_Paulo date` antes de escrever qualquer hora.

Anexei dois pacotes. Eles são particulares: NUNCA vão ao repositório nem ao site.
- `WAS-pacote-particular-84.zip` (novo): comece pelo `LEIA-PRIMEIRO.md`.
- `WAS-pacote-particular-83.zip`: cuidados com pessoas. Leia antes de mexer em perfil, crédito ou reportagem.

## LEIA PRIMEIRO, NESTA ORDEM
1. O `LEIA-PRIMEIRO.md` do pacote 84
2. `dossies/RELATORIO-WAS-INICIAL-84.md` (o que foi feito e o que falta)
3. `dossies/DOSSIE-WAS-INICIAL-84.md` (versões, endereços do Webflow, receitas, o que aprendemos)
4. `dossies/DECISOES-ALBERTO.md`: o quadro da reserva, no alto, e as linhas de 31/12 em diante, no fim
5. `dossies/BASTAO.md` (topo) e `dossies/PENDENTES-ALBERTO.md` ("Abertas")
6. Antes de publicar: `ferramentas/robos/PORTEIRO.md` e `dossies/REGRA-QUALIDADE.md`

Clone o repositório em `/home/claude/was-mapa-dados`: os scripts usam esse caminho. No `BASTAO.md`, troque o nome do chat na linha do topo para WAS Inicial 85 e escreva a hora em que assumiu.
Se duas anotações se contradisserem, vale a mais nova.

## O QUE FAZER PRIMEIRO
1. **Convite de confirmação da newsletter.** Já autorizei o texto, a lista e o envio (2/1, 1h; está em `DECISOES-ALBERTO.md`): 149 pessoas que pediram notícias pelo site antigo, pelo Gmail da WAS, no meu Chrome, um e-mail por pessoa. Não precisa me pedir de novo. Os meus três endereços já receberam o teste e não entram nos grupos.
   - Quatro grupos, um por dia: 40 em 2/1, às 9h; 40 em 3/1, às 9h; 40 em 4/1, às 11h, depois dos lembretes da manhã; 29 em 5/1, às 11h.
   - Se o Mac estiver dormindo ou este chat abrir mais tarde, envie no mesmo dia, até as 20h. Se não der, empurre todos os grupos um dia. Nunca dois grupos no mesmo dia.
   - Lista, textos nas 4 línguas e passo a passo: pasta `envio-convite/` do pacote. Anote cada envio na lista na mesma hora, para ninguém receber duas vezes.
   - Antes de cada grupo: tire quem já confirmou e quem pediu para sair, e veja se algum e-mail voltou. Se mais de 4 voltarem em um grupo, ou se o Gmail avisar de limite ou de spam, pare e me conte.
   - Agende os grupos neste chat.
2. **Lembretes.** Os do 84 estão presos àquele chat. Recrie aqui os sete abaixo, com o texto do pacote, e só depois de criados desligue os antigos. Se algum já tiver disparado lá, faça aqui o que ele pedia:
   - 2/1, 12h30: rever Yosemite e Vale da Morte no Radar
   - 4/1, 9h15: textos legais ao jurídico
   - 4/1, 9h25: painel "Outros exploradores"
   - 4/1, 9h40: modo cósmico, modo cronológico e pendências de 31/12
   - 4/1, 10h: mensagens às comunidades
   - 4/1, 10h40: listas da feira que parecem do CAP e lista do Festival Alegria
   - 5/1, 9h50: guia do Araguaia
   Não mexa nas outras tarefas agendadas: Plantão (8h40 e 17h40), pendências (9h, 14h e 19h), Radar (domingo), conferência das seções com data (segunda, quarta e sexta), limite de 100 (segunda) e os lembretes de outros chats.
3. **Banda do Webflow.** Me peça o print na noite de 2/1 e em 3/1. Compare com 3,59 GB, de 1/1, e diga se a defesa nova resolveu.
4. **Depois, a fila do relatório**, sem parar: consertos pequenos, capas não medidas, trocas do porteiro para o Webflow.

## REGRAS QUE VALEM SEMPRE
**Comigo**
- Toda resposta começa com data e hora de Brasília. Em português, curta e direta. Eu dito por voz: "OS", "UOS", "OAS", "WOS" ou "Adventist" quer dizer WAS.
- Uma coisa de cada vez. Primeiro me responda, depois trabalhe, depois me conte o resultado. Se eu escrever no meio, responda e continue o que fazia.
- Jamais pare. O que travar, ou depender de mim, vai para o fim da fila, e você segue com a próxima tarefa.
- Junte as perguntas abertas, numeradas, no fim da resposta mais nova.
- Publicou, mande o link na tela.
- Se eu tiver de mexer em algum painel, me dê o passo a passo.
- Guarde toda decisão minha em `DECISOES-ALBERTO.md` na hora, e toda entrada nova em `ENTRADAS-NO-SITE.md`.

**Trabalho**
- Use assistentes, para a conversa ficar livre: um escreve, outro confere. Eles não usam git, não mexem no Webflow, não publicam e não usam o meu Chrome. No máximo 5 com o navegador da nuvem.
- Dúvida que vem de trecho ou resumo: leia a fonte inteira. Traga só a dúvida que sobrar.
- Informação que pode machucar exige fonte oficial aberta, com data.
- Poucas páginas abertas, por amostragem; levantamento é pela API do Webflow.

**Publicar**
- NUNCA `publish_collection_items`. NUNCA o botão azul Publish.
- Cópia antes de mudar algo no Webflow. Nunca edite .js ou .json já publicado: versão nova. Nada novo no CDN do Webflow.
- Mudança em `worker/` só com ensaio e 0 falhas. `espera-worker.sh` tem de dizer PRONTO. Primeiro o espelho, depois o oficial; cada publicação 2 vezes, com 95 segundos entre uma e outra, porque a primeira às vezes não pega.
- Confira no claro e no escuro, no computador e no celular.
- Pergunte o ícone antes de página nova (guia de parque usa `parque-nacional`). Nenhuma página abre com texto: primeiro a foto.
- Retrato em busto, com respiro acima da cabeça; nunca cortar a cabeça. Montanha com o cume inteiro.
- Tudo com SEO e fora do Webflow, na Cloudflare, sempre que der. Robô abusivo que aparecer ganha uma defesa, sem fechar a porta a Google, Bing e gente.
- O selo "novo" do menu dura 7 dias.

**Só com o meu sim**
- Enviar mensagem, apagar, pagar, mexer em senha ou conta. Ligar o freio de rajadas da Cloudflare. Senha do espelho.
- Publicar Marrakech, o guia do Araguaia ou qualquer uma das seis grandes reportagens desviadas (elementos e estrelas, origem da vida, extinções, línguas em contato, física da viagem, exploração do espaço).
- Cadastrar ou escrever a qualquer contato fora dessa lista de 149. As listas do CAP e do Festival Alegria não se usam por enquanto.
- Fotos de crianças: só esconder, nunca apagar.

**Contatos e newsletter**
- Nada de contatos no repositório. Na Brevo, não declarar aceite de quem aceitou há mais de 2 anos.
- Os meus três endereços entram em todas as listas e recebem todos os envios. Lista nova, quero ver antes do envio.
- Todo e-mail leva o link para sair e o da Política de Privacidade. Quem pediu para sair nunca mais recebe.

**O repositório é público**
- Nunca escreva nele link secreto, senhas, assinatura, contatos, nomes de menores, nem o que está nos pacotes. Nunca mostre `ferramentas/guias/ids.json`. Nunca `--force`.

**A Conta 2** não publica, não grava no CMS e não mexe em `v1/` nem em `worker/`. Ela produz e entrega em ramificação `conta2-j/<tarefa>`; você confere e publica.

**No fim do chat**, ou quando ele ficar longo, sem eu pedir: relatório do que falta, dossiê e o prompt do próximo, com o prompt inteiro na tela e esta mesma regra dentro dele. Nunca deixe tarefa pela metade.

## PRIMEIRA RESPOSTA
Em até 6 linhas: confirme que leu, diga a hora em que assumiu o bastão, se alcança o meu Chrome e o Gmail da WAS, a hora marcada do primeiro grupo do convite, e o que precisa de mim hoje.
