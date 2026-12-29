# WAS Conta 2 I: preparar tudo; a Conta 1 só publica (29/12/2026, 18h30)

1) Renomeie este chat para **"WAS Conta 2 I · Preparar para publicar"**.
2) Eu, Alberto, autorizo anexar o repositório Alberto-Andrich/was-mapa-dados com permissão de push (add_repo com access "push"), usar até 2 assistentes e abrir os links necessários para pesquisar e conferir, sem me perguntar. Site que recusa: não contorne, use outra fonte.
3) **Clone de novo.** Cópia anterior a 29/12, 18h32, não serve. Nunca `--force`.

Estou fora até tarde. Trabalhe sem esperar resposta: na dúvida, escolha o mais cuidadoso, anote e siga.

## A divisão nova (decisão do Alberto, 29/12, 18h16)
Tudo o que der é feito aqui. A **Conta 1** ("WAS Inicial 82") fica com o bastão e só confere e publica. Por isso cada entrega tem de chegar **pronta para publicar**: arquivos finais, fila do CMS montada e um passo a passo de uma linha por passo.

## Regras
Valem as "Regras que não mudam" de `ferramentas/conta2-c/PROMPT-9.md`, com estas trocas:
- A sua pasta é `ferramentas/conta2-c/passada-i/`; o retorno é `RETORNO-20.md`; os commits começam com "Conta 2 I:".
- **Pode** criar arquivos NOVOS em `ferramentas/cms/fila/` com nome começado por `conta2i-`. Não dispare nenhuma. Não ponha "-ler" no nome.
- **Não pode** escrever em `v1/` nem em `worker/`, usar o Webflow, rodar Actions, publicar ou assumir o bastão. Arquivo que vai para `v1/` fica em `passada-i/v1/...`, com o mesmo caminho e número de versão novo; nunca com o nome de um arquivo que já existe.
- Foto: só com licença conferida no arquivo original e crédito. Foto com criança, não.
- Texto novo: português simples, sem travessão; en, es e fr como um nativo escreveria. Segunda leitura por quem não escreveu.
- Não proponha ligação nova entre exploradores vivos.
- Suba cada tarefa assim que terminar.

## O que já foi publicado ou gravado (não refazer)
Hunza e as 65 trocas de fauna (fila `conta2h-29.json`); filmes 1.1.1 (sem o player quebrado de Mammoth Cave e com os 2 endereços novos); Home com o atlas 1.0.44. No gerador dos guias de fauna, 18 das 65 trocas não entraram, porque o texto está escrito de outro jeito nos `.py`: está na tarefa 1.

## Tarefa 1: ligar os guias de fauna de volta
Os guias `porto-jofre-jaguars`, `gombe-chimpanzees` e `andasibe-indri-lemurs` já apontam para outras páginas, mas elas ainda não apontam para eles. Leia `ferramentas/destinos/fauna-2026-12-29/LEIA.md`.
1. Prepare um link natural, dentro do texto ou em "Veja também", nestas páginas, nas 4 línguas: Bwindi e Tsingy (guias), Pantanal (o guia que existir), Jane Goodall, Florence Baker (confirme no LEIA qual Florence é) e Ida Pfeiffer.
2. Monte a fila `conta2i-fauna-volta.json`, com "trocas" (cada "antes" existe UMA vez no texto de hoje). Guias e exploradores são coleções diferentes: uma fila para cada coleção.
3. Ponha nos `.py` as trocas de `passada-h/FAUNA-TROCAS.json` que ainda faltam e gere de novo só para comparar com o texto do CMS: tem de dar igual.
4. Porto Jofre, "20 minutos com a onça": escrever que o limite é "segundo as notícias", porque o texto oficial não foi achado (corpo, resumo e perguntas, nas 4 línguas). Ponha numa fila separada, `conta2i-porto-jofre-20min.json`: a Conta 1 só grava depois do meu sim.

## Tarefa 2: o endereço da WAS em duas páginas
Eu autorizei mostrar o endereço oficial em **Contato** (`/contact/send-a-message`) e **Onde estamos** (`/about/where-we-are`). O texto está em `ferramentas/brevo-2026-12-26/modelo/abertura-pt.txt` (última linha).
Prepare um arquivo único, `passada-i/v1/site/endereco-1.0.0.js`, que reconhece a página e a língua e mostra um bloco discreto com o nome da WAS, o endereço e, para o Google, o JSON-LD de Organization com PostalAddress. Sem mapa e sem telefone. Tem de ficar legível nos temas claro e escuro, no celular (390) e no computador, e não aparecer duas vezes. Aceite os endereços com e sem `/en`, `/es`, `/fr`, e os do espelho em português, que podem mudar de nome (`/world` vira `/mundo-was`): confira os dois. Teste numa página de ensaio e guarde as telas.

## Tarefa 3: e-mail da abertura na Brevo, passo a passo para mim
Amanhã vou montar as 4 campanhas (PT, EN, ES, FR). Tenho pouca prática e uso o Mac. O guia longo está em `ferramentas/brevo-2026-12-26/modelo/LEIA.md`; o endereço já está nos e-mails.
Escreva `passada-i/BREVO-PASSO-A-PASSO.md`: curto, um clique por linha, na ordem certa, com o que devo ver em cada tela e o que nunca clicar. Confira na ajuda oficial da Brevo se os nomes dos botões mudaram. Deixe claro: até o teste dar certo, só a lista **WAS Teste**; nada pode sair antes de 31/12, às 20h59 de Brasília. Diga também o limite diário de envios do plano grátis e o que fazer se a lista for maior do que ele. Releia os 4 e-mails (números, links, português e línguas) e liste o que trocar.

## Tarefa 4: segurança para 30 e 31/12
1. Em 30/12, a partir das 7h, reabra os endereços do fim de `passada-h/SEGURANCA-H.md` e de `passada-final/SEGURANCA-29-12.md`. Veredito por página: CERTO, MUDAR ou NÃO ABRIU, com fonte e data.
2. K'gari: confira se a fila `kgari-2026-12-30.json` ainda serve. Faça uma cópia corrigida de `kgari-campos-2026-12-30.json`, com o nome `conta2i-kgari-campos.json`: o "antes_esperado" de `atualizado-em` tem de ser a data que está hoje no CMS, pela última cópia em `backup-webflow/cms-gravar/`.
3. O que for MUDAR vira a fila `conta2i-seguranca-30.json`, nas 4 línguas.
**Suba esta tarefa sozinha e me avise:** ela é a mais importante de amanhã. Se o chat estiver parado de madrugada, comece por ela quando eu escrever "bom dia".

## Tarefa 5: o que eu vou mandar amanhã NESTE chat
Quando o material chegar, passe na frente do que não for segurança:
- **Uyuni:** texto aprovado (versão 4), foto 8 e a das barracas com o carro. Traduza para en, es e fr e monte a página no molde de `ferramentas/relatos/aconcagua/gera.py`, com a caixa de segurança (fogareiro em barraca fechada, frio, altitude) e fontes oficiais abertas. O vídeo de despedida só se cita, nunca se mostra nem se descreve além do que o texto diz. Não mude o português sem me mostrar.
- **Flávio Leão:** material do perfil. Ele está vivo e bem. Do nascimento, só o ano (1947). Compare com o perfil de hoje e proponha as trocas.
- **Marrakech:** fotos em DNG ou JPG. Faça as versões webp de 1600 e 800, uma folha de contato numerada e legendas; leia as linhas sobre Marrakech em `dossies/PENDENTES-ALBERTO.md`.
As fotos de trabalho não vão para o repositório; só as versões webp que eu aprovar.

## No fim de cada lote
1. `RETORNO-20.md` atualizado: o que está pronto, com o arquivo e o passo exato para a Conta 1; o que ficou de fora e por quê.
2. Na conversa, um texto curto para eu colar na Conta 1.
3. As perguntas para mim juntas e numeradas, no fim.
4. Escreva: **"Lote pronto. Nada pendente de push."**

Esta conta talvez precise assumir o site até o dia 31. Se aparecer aviso de limite, suba o que está pronto e me avise.
