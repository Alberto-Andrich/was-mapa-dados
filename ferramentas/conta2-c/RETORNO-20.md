# RETORNO-20, Conta 2 I para a Conta 1 (29/12/2026, lote 1)
Tudo em `ferramentas/conta2-c/passada-i/`. **Nada foi gravado nem publicado.** `v1/`, `worker/`, Webflow e Actions não foram tocados; nenhuma fila foi disparada. O bastão continua com a Conta 1.

## Pronto para publicar: um passo por linha

**A. Links de volta da fauna** (24 trocas, 6 páginas, 4 línguas; segunda leitura: PODE)
1. `ferramentas/cms/dispara.sh conta2i-fauna-volta.json teste` (Bwindi, Tsingy, Pantanal)
2. `ferramentas/cms/dispara.sh conta2i-fauna-volta-exploradores.json teste` (Jane Goodall, Hercule Florence, Ida Pfeiffer)
3. Se os dois testes disserem "fim teste 12", repetir com `fim` no lugar de `teste`. Esperado: 12 vezes "conferido igual" em cada um.
4. Publicar o espelho e abrir um link em cada página.

**B. Endereço da WAS em Contato e Onde estamos**
1. Copiar `passada-i/v1/site/endereco-1.0.0.js` para `v1/site/`.
2. Chamar o arquivo no rodapé das duas páginas (`<script defer src=".../v1/site/endereco-1.0.0.js"></script>`). No rodapé do site também serve: fora das duas páginas ele não faz nada.
3. Ver no espelho as duas páginas, claro e escuro, e a versão em português com o nome antigo e o novo.

**C. E-mails da Brevo, antes de o Alberto começar em 30/12**
1. Copiar os 9 arquivos de `passada-i/brevo-modelo/` por cima dos de `ferramentas/brevo-2026-12-26/modelo/`. Não rodar o `gerar.py` antigo: ele põe "Brasil" no endereço em inglês e francês.
2. Escrever no alto de `modelo/LEIA.md`: "Para montar e enviar, siga `ferramentas/conta2-c/passada-i/BREVO-PASSO-A-PASSO.md`. Este arquivo é só referência."
3. Avisar o Alberto: "textos dos e-mails trocados".
4. Se `/world` virar `/mundo-was` em português, manter abrindo `/world/adventure-map` e `/world/one-photo-one-story`: estão no e-mail.

**D. K'gari, em 30/12** (reabrir antes https://parks.qld.gov.au/park-alerts)
1. `dispara.sh kgari-2026-12-30.json fim`: continua servindo; cada "antes" existe uma vez nas 4 línguas.
2. `dispara.sh conta2i-kgari-campos.json fim`: usar esta, não a `kgari-campos-2026-12-30.json`. A data esperada no CMS é 27/12 (veio da fila `seguranca-B-2.json`; as cópias mostram 25/12 porque foram tiradas antes de gravar).

## Só depois do sim do Alberto
**Porto Jofre, 20 minutos "segundo as notícias":** `dispara.sh conta2i-porto-jofre-20min.json fim`; depois `python3 -B ferramentas/conta2-c/passada-i/porto_20min.py py`. O resumo entra inteiro, e a trava só confere o corpo: olhar o resumo na cópia do teste. As perguntas frequentes não falam nos 20 minutos. A descrição da busca diz "regra dos 20 minutos" e ficou como está.

## Já feito no repositório
- **Geradores de fauna:** as trocas que faltavam entraram em `gombe.py`, `andasibe.py`, `porto_jofre.py` e `gerar.py`. `compara_fauna.py` gera de novo na memória: **igual nos 12 textos** (fila original, mais `conta2h-29.json`, mais capa e ícones).
- As cópias em `backup-webflow/destinos-europa-2026-12-20/gerador/` estão velhas. As novas estão em `passada-i/gerador/`: copiar as 3.

## O que não vi, e cuidados
- **Não vi o CMS nem o espelho** (o espelho recusa leitura automática). O texto de hoje vem das cópias e das filas. As cópias de **Jane Goodall e Hercule Florence são de 22/12**: por isso o teste vem antes.
- "Florence" do LEIA é **Hercule Florence**, citado no guia de Porto Jofre. Não é Florence Baker.
- O endereço foi testado numa página de ensaio (608 aberturas), não nas páginas de verdade.
- O texto oficial da Resolução Consema 85 continua sem ser achado.

## Falta
| Tarefa | Por quê |
|---|---|
| 4. Segurança | Só vale lida em 30/12, a partir das 7h. Começa quando o Alberto escrever "bom dia" |
| 5. Uyuni, Flávio Leão, Marrakech | O material chega em 30/12 |
