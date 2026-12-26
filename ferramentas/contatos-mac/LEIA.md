# Tirar os contatos do Mail do Mac

Escrito em 26/12/2026. Tudo acontece no seu Mac: nada é enviado, e os seus e-mails não são alterados.

> **Nunca apague uma conta antiga do Mail** (Locaweb, Hostinger) nem a desative. As mensagens que só existem nela podem sumir do Mac e não voltar. Antes de começar, confira se o backup do Mac está em dia.
>
> **Os resultados têm dados de pessoas.** Nunca ponha neste repositório, que é público, nem cole no chat. Só o RELATORIO pode ir para o chat.

## Passo a passo

**1. Junte cópias das mensagens numa pasta do Mac**
- No Mail: menu **Caixa de Correio > Nova Caixa de Correio**. Em Localização, escolha **No Meu Mac**. Dê um nome, por exemplo "Inscricoes antigas".
- Procure os avisos (pelo assunto, como "Nova inscrição"), selecione e arraste para essa pasta **com a tecla Option apertada**. Com Option, o Mail copia. Sem Option, ele move, e a mensagem sai do lugar antigo.
- Faça uma pasta para cada origem: newsletter antiga, associados, Avise-me. Assim cada pessoa fica com a origem certa.
- Inclua também os pedidos de saída (procure "cancelar", "remover", "unsubscribe").
- Use pastas comuns, não Caixas Inteligentes: há relato de o Mail fechar sozinho ao exportar uma delas.

**2. Exporte**
- Clique na pasta e escolha **Caixa de Correio > Exportar Caixa de Correio**. Salve todas numa mesma pasta nova da Mesa, por exemplo "Exportados". Cada uma vira um item .mbox.

**3. Abra o programa e escolha os arquivos**
- Baixe `contatos.html` e abra com dois cliques. Prefira o Chrome, onde foi testado.
- Clique em **Escolher uma pasta** e escolha "Exportados". O navegador pode perguntar se você quer "fazer upload" dos arquivos: é só o nome que ele dá, eles não saem do Mac.
- Diga de onde vêm as pessoas de cada arquivo. Marque a caixa só se forem inscrições de quem pediu notícias da WAS. Associados e formulário de contato ficam sem marcar.
- Clique em **Ler as mensagens**.

**4. Baixe os resultados**

| Arquivo | O que tem |
|---|---|
| TRABALHO.csv | uma linha por pessoa, para a planilha de trabalho |
| SAIRAM.csv | quem pediu para sair: não entra em lista nenhuma |
| NAO-LIDOS.csv | mensagens de que ele não tirou contato, com o motivo |
| RELATORIO.txt | só contagens. Passe os olhos e cole no chat |

Abra os CSV no Numbers ou no Google Planilhas.

## Como ler o TRABALHO
- **GRUPO**: AMARELO para quase todos. VERDE só com as três coisas: formulário, menos de 2 anos e a caixa marcada no passo 3. VERDE é sugestão: confira antes de importar na Brevo.
- **DATA_AUTORIZACAO**: a do pedido mais recente feito em formulário. As duas datas, a mais antiga e a mais recente, ficam no fim da linha.
- **CONFERIR**: o que precisa do seu olho, como "talvez peça para sair".
- PAIS e TEXTO_AUTORIZACAO saem vazios. O programa não adivinha.
- **Leia o SAIRAM e a coluna CONFERIR.** O programa reconhece os pedidos pelas palavras e pode errar para os dois lados.

## Se algo não der certo
- **Não achou nenhum .mbox:** clique no .mbox com o botão direito, escolha Mostrar Conteúdo do Pacote e arraste o arquivo chamado `mbox`.
- **Muitos em NAO-LIDOS:** conte no chat os motivos do relatório e descreva como é o aviso, sem nomes, para ajustarmos.

## A outra forma, pelo Terminal (só se a página não servir)
O macOS não traz o Python pronto. Na primeira vez, `python3` abre uma janela pedindo para instalar as ferramentas de linha de comando da Apple. Depois disso, digite `python3 ` com um espaço, arraste `extrai_contatos.py` para a janela, depois os .mbox, e aperte Enter. O resultado é o mesmo, numa pasta nova ao lado dos arquivos.

## Para quem mantém
- As regras estão nos dois programas. Mudou um, mude o outro e rode `python3 testes/testa.py --chrome`. Ele usa só pessoas inventadas e grava fora do repositório.
- Fontes, consulta em 26/12/2026: [exportar caixas de correio](https://support.apple.com/pt-br/guide/mail/mlhlp1030/mac), [copiar com Option](https://support.apple.com/fr-afri/guide/mail/move-or-copy-emails-mlhlp1000/mac), [Python no macOS](https://developer.apple.com/forums/thread/790807), [relato sobre a Caixa Inteligente](https://discussions-kr-prz.apple.com/thread/256220003).
