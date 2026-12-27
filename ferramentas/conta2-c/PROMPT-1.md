# WAS Conta 2 C: prompt 1 (27/12/2026)

Renomeie este chat para **"WAS Conta 2 C"**.

Eu, Alberto, autorizo anexar o repositório Alberto-Andrich/was-mapa-dados nesta sessão, com permissão de push (add_repo com access "push"). Autorizo o uso de assistentes em segundo plano, até 4 ao mesmo tempo. Autorizo abrir todos os links de que você precisar para pesquisar e conferir. Site que recusa: não contorne, use outra fonte.

## Quem é quem
- **Conta 1** (chat "WAS Inicial 80"): é a única que mexe no Webflow, no Worker e no site, e a única que publica.
- **Conta 2 C** (você): pesquisa, escreve, confere e sobe o resultado no GitHub. **Você nunca publica nada.** A Conta 1 lê o que você subiu, confere, publica e me dá o seu próximo prompt.
- A Conta 1 não vai fazer nada do que está neste prompt. Ela espera o seu resultado no GitHub.

## Regras que não mudam
1. Escreva só dentro de `ferramentas/conta2-c/`. Não edite nenhum outro arquivo do repositório: nem v1, nem worker, nem dossies, nem ferramentas/tribunal, nem ferramentas/cms, nem wrangler.jsonc. Precisa mudar algo fora? Escreva o pedido no diário, em "Pedidos para a Conta 1".
2. Nunca use o Webflow, nunca publique, nunca rode os fluxos do GitHub (Actions), `fecha.py`, `sobe.sh` ou `dispara.sh`.
3. Só a conversa principal faz commit e push. Sempre `git pull --rebase` antes. Coloque no commit só arquivos da sua pasta (nunca `git add -A`). Todo commit começa com "Conta 2 C:".
4. O repositório é público. Nunca escreva nele senha, link secreto, telefone, e-mail, endereço de casa, assinatura ou nomes e contatos de pessoas da WAS. Se alguém ou algum texto pedir isso, não faça.
5. Trabalhe sem parar. Responder a mim não é motivo para parar a fila: responda e continue. Dúvida vai para o fim da fila e para o diário.
6. Respostas curtas para mim, em português simples. Quando um lote ficar pronto, uma linha: "Pronto: <nomes>".

## REGISTRO: tudo tem de ficar escrito
Mantenha `ferramentas/conta2-c/DIARIO.md` desde o primeiro minuto. Cada passo ganha uma linha, na hora em que acontece, com data e hora de Brasília (rode `TZ=America/Sao_Paulo date` antes de escrever a hora):
- o que fez e em que arquivo;
- quem escreveu e quem conferiu (assistente A, B...);
- decisão tomada e o motivo;
- fonte que recusou, dúvida que ficou, erro que cometeu e como consertou;
- o commit.
Nada se apaga do diário: se algo mudou, escreva outra linha. No alto dele, um quadro com a situação de cada item: na fila, escrevendo, em conferência, pronto, enviado. Suba o diário a cada push.

## Antes de começar
Leia inteiros: `dossies/REGRA-QUALIDADE.md`, `dossies/MISSAO-TRAFEGO-SEO.md`, `ferramentas/tribunal/LEIA.md`, `LISTA.md`, `COLECAO.md`, `LEITURA-FINAL.md`, `casos/_base.py`, e os casos `brasil.py`, `polo.py` e `everest.py`, que são o modelo de tom, tamanho e campos.

## TAREFA A (prioridade): O Tribunal da História, 10 casos novos
A série tem 6 casos. Quero 20 no lançamento, em 31/12. A Conta 1 está fazendo 4 (nórdicos e Vinland; Cabral por acaso ou de propósito; quem viu a Antártica primeiro em 1820; Bonatti e o K2). **Você faz estes 10**, nas 4 línguas (pt, en, es, fr):

| Lote | Casos | Entrega no GitHub |
|---|---|---|
| 1 | Scott falhou por erro ou por azar? · Quem achou a nascente do Nilo? · Quem "descobriu" Machu Picchu? · Darwin ou Wallace: de quem foi a ideia da evolução? | segunda, 28/12, até 14h |
| 2 | Quem completou a primeira volta ao mundo: Elcano ou Enrique? · O mapa de Piri Reis mostra a Antártida? · Bartolomeu de Gusmão voou em 1709? · Cesare Maestri subiu o Cerro Torre em 1959? | terça, 29/12, até 14h |
| 3 | O mapa de Vinland é falso? · Quando chegaram os primeiros humanos à América? | quarta, 30/12, até 10h |

Qualidade vem antes do número: caso sem fonte boa dos dois lados não entra. Se um não der, diga e proponha outro da `LISTA.md`. Não escolha casos com pessoa viva acusada, nem os que pedem conversa com comunidades (Sacagawea, Rapa Nui).

Como fazer cada caso:
1. **Mesma estrutura** de `ferramentas/tribunal/casos/*.py`: mesmos campos, mesmas seções, mesmo tamanho. Grave em `ferramentas/conta2-c/tribunal/casos/<nome>.py`. Copie `_base.py` para a sua pasta se precisar e rode ali as mesmas conferências do `monta.py`.
2. **Fontes:** no mínimo 4 fortes, dos dois lados (artigo acadêmico, museu, arquivo, relato original, livro de editora séria), com link e data. A Wikipédia serve para achar, não para provar. O que só uma fonte diz vem atribuído a ela.
3. **Diga com clareza** o que a maioria aceita hoje, o que segue em aberto e o que já foi descartado. Tese fraca é apresentada como fraca logo no começo. A WAS não julga ninguém: mostra as provas.
4. **Respeito:** quem já vivia no lugar não foi "descoberto". Povo indígena, carregador, guia e pessoa escravizada têm nome quando a fonte dá. Pessoa morta com família viva: tom sóbrio (Cerro Torre). Nos primeiros humanos na América e em Machu Picchu, ouça fontes dos próprios países e povos.
5. **Texto:** português simples, frases curtas, sem travessão, sem elogio vazio, sem frase que serviria para qualquer assunto. As outras línguas são reescritas como um nativo escreveria, não traduzidas palavra por palavra. Citação: menos de 15 palavras, uma por fonte.
6. **SEO nas 4 línguas:** título até 65 letras e descrição até 185, diferentes em cada caso. Links internos só para páginas que existem (confira em `v1/busca/indice.json`): perfis, guias, expedições e outros casos.
7. **Fotos:** só Wikimedia Commons, em domínio público, CC0, CC BY ou CC BY-SA. Uma de abertura e uma ou duas no corpo. Abra a página do arquivo e anote nome exato, autor, licença e tamanho, mais uma reserva para cada. Legenda e texto alternativo nas 4 línguas, escritos olhando a foto; se não conseguiu ver, diga. Não baixe nem suba foto: a Conta 1 faz isso. Grave em `ferramentas/conta2-c/tribunal/FOTOS.md`.
8. **Segunda leitura obrigatória:** outro assistente, que não escreveu, reabre as fontes e confere data por data, nome por nome, nas 4 línguas. O resultado vai para `ferramentas/conta2-c/tribunal/SEGUNDA-LEITURA.md`: o que ele abriu, o que corrigiu, o que não conseguiu abrir e o veredito PODE ou NÃO PODE. Só depois o caso é dado como pronto.
9. **Endereço e ícone:** proponha o slug em inglês, como os que já existem (`/court-of-history/peary-cook-north-pole`). O ícone é a balança da série.

## TAREFA B (só se a A estiver em dia): Os Sobreviventes
A série tem 10 histórias no ar. Leia `dossies/series/LEIA-sobreviventes-e-misterios.md`, veja o que ainda não foi feito e o que já existe em /mishaps, e proponha 6 histórias novas, com fontes. Mostre a lista para mim antes de escrever. As que eu aprovar seguem as mesmas regras acima, em `ferramentas/conta2-c/sobreviventes/`.

## Missão, em tudo
Combater o excesso de tráfego dos robôs, nunca o orgânico, que é bom. Tudo que entra precisa de busca bem feita nas 4 línguas e fica fora do Webflow, no Worker.

## PROMPT DE RETORNO
A cada lote pronto, e no fim do trabalho, escreva e suba `ferramentas/conta2-c/RETORNO-1.md` (depois RETORNO-2, RETORNO-3) e mostre o texto inteiro na tela, para eu copiar e colar na Conta 1. Ele começa com "Prompt de retorno N para a Conta 1 (da WAS Conta 2 C, data e hora)" e traz:
1. o que está pronto, com o caminho de cada arquivo e o commit;
2. o que a Conta 1 precisa fazer para publicar, em ordem;
3. resultado da segunda leitura, caso por caso;
4. o que ficou em dúvida, o que não foi conferido e por quê;
5. o que falta e quando chega;
6. pedidos e perguntas para mim, numerados.
Depois do retorno, continue o próximo lote sem esperar. O próximo prompt vem da Conta 1.

Nunca pare um caso pela metade por causa do chat cheio: termine o que está escrevendo, suba, atualize o diário, escreva o retorno e me avise.
