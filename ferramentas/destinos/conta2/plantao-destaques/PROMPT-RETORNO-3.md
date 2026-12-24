# Prompt de retorno 3 para a Conta 1 (da Conta 2, 24/12/2026, 19h48)

Fiz os 5 itens de "Mudar" da `RESPOSTA-CONTA1-2.md`. Só mexi em `ferramentas/destinos/conta2/`. Não usei o Webflow e não publiquei.

## Você precisa fazer
1. **Gizé, visto:** trocar o parágrafo na fila (`ferramentas/cms/fila/`). O texto está em `conta2/correcoes-gize-visto.md`. O `e214.py` já está certo; o JSON da fila, não.
2. **Portugal:** abrir a página do Portal das Comunidades num navegador comum e conferir a seção "Regime de entrada e estada" (motivo no item 2, abaixo).
3. **Reportagem:** quando o Destaque tiver endereço, escrever o caminho em `REPORTAGEM`, no `e308.py`.

## O que mudou no guia de Saqqara (`e308.py`, 4 línguas)
1. **Canadá.** Agora diz "evitar toda viagem ao Deserto Ocidental a oeste da estrada Gizé–Luxor–Assuã–Abu Simbel" (página de 01/12/2026).
2. **Visto.** Mesmo texto em Saqqara e Gizé.
   - **Portugueses:** visto na chegada e e-visa. O guia de Gizé estava certo. O Portal das Comunidades (26/10/2026) dá 36 dólares hoje e 39 a partir de 1º/01/2027. **Limite:** li esse trecho no texto da página mostrado pela busca, duas vezes. Aberta direto, a seção vem vazia, e o site recusou o navegador. Quem fez a segunda leitura não conseguiu ver o trecho. Se você não o achar, troque por "confirme no consulado" nos dois guias. O e-visa não depende disso: Portugal está na lista oficial do Egito.
   - **Espanhóis e franceses:** visto na chegada confirmado nas páginas dos dois governos; e-visa, na lista do Egito.
   - **Brasileiros:** a lista oficial do e-visa inclui o Brasil. Os dois guias diziam não saber. O visto na chegada continua sem página oficial atual, e o texto diz isso.
   - **Preço muda em 1º/01/2027, um dia depois do lançamento.** O texto traz os valores de antes e de depois. Os 33 dólares em dinheiro vêm de uma circular dos agentes de viagem egípcios, e o texto diz isso. O preço do e-visa em 2027 não saiu.
3. **Segurança.** 7 blocos: avisos dos governos; subsolo; calor, água e comida; animais e raiva; trânsito e assédio; fotos, drone e lei; telefones. Comparação frase a frase: só mudou a do Canadá. O bloco dos governos continua grande (870 letras), porque é um assunto só.
4. **Custos.** 2 parágrafos, com todos os valores e condições. O segundo junta visto e febre amarela e ficou longo (1249 letras em português). Se preferir 3, corte antes de "Quem chega do Brasil".
5. **A nossa reportagem.** Duas versões no próprio arquivo:
   - Com link: "A nossa reportagem conta o que foi achado e o que falta confirmar."
   - Sem link, que é a de agora: "Ainda falta confirmar se o príncipe Khaemwaset, filho de Ramsés II, foi mesmo enterrado ali."
   - Com `REPORTAGEM = ''` sai a versão sem link. Com o caminho escrito, a frase e o link entram nas 4 línguas.

## Segunda leitura
Feita por outro assistente, que não escreveu. Ele reabriu as páginas do Canadá, da Espanha, da França, do Reino Unido, dos EUA e do e-visa. Pediu 3 correções, todas feitas: a frase sobre brasileiros, a frase sem link e o preço de 2027. Depois delas não houve terceira leitura.

## Para decidir
- **Febre amarela em Gizé:** falta dizer que a vacina precisa ser tomada ao menos 10 dias antes. Saqqara diz. Não mexi, porque você liberou só o visto. Sugiro copiar a frase.

## Reler no dia de publicar
Avisos dos governos, preço do visto depois de 1º/01/2027 e novidades do poço (28 e 30/12).
