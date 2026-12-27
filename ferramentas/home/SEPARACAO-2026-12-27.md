# Home: "Antes de sair de casa" separada da capa seguinte, e guia novo no lugar do Thistlegorm (27/12/2026)
Pedido do Alberto às 13h47. **Nada foi gravado no Webflow, publicado nem enviado ao GitHub.**

## O que mudou (rodizio-capas-2.4.0.js = 2.3.0 + 4 coisas)
1. **Faixa de serviços em grafite** (#2a323d, cartões #171c24) nos dois temas, com fio vermelho de 6 px embaixo. As outras faixas ficam com as cores de antes.
2. **Cabeçalho de seção** na capa que vier logo depois dela, seja qual for: "Novo guia de destino" (guia da lista), "Guia de destino" (outro guia) ou "Grande reportagem". Nos guias, "Ver todos os guias" leva a `/guias-de-destino`, o endereço do menu 3.64 e do índice da busca (`/destinations` sozinho não aparece em nenhum dos dois).
3. **Guia novo** lido de `v1/home/guia-destaque-1.json`: vale o primeiro da lista. Hoje: Terra de Francisco José; na fila, Oymyakon e Cratera de Batagaika. O Thistlegorm entra no sorteio (são 7 guias para 6 vagas, então ele não sai em toda visita). Bwindi continua fixo depois do Tribunal.
4. **⚠ do botão em branco.** Ele vem do Alerta WAS (`v1/alerta/alerta-was-1.1.7.js`, função `marcar`, classe `.aw-mk`), que marca links de lugares com aviso de viagem. A correção vale só na home; nas outras 6 páginas com esse script, o mesmo ajuste pede uma versão nova dele.

Se o .json falhar, vier vazio ou passar de 6 s: entra o Thistlegorm, com o título "Guia de destino".

## Trocar o guia
Em `ferramentas/home/guia-destaque.py`, mudar `ORDEM` (ou somar um guia em `G`), rodar e enviar o .json. Não precisa mexer no Webflow. Este .json é lista de dados, feito para ser atualizado no lugar, como o `alertas.json`.
O guia precisa estar publicado nas 4 línguas **antes** de entrar no topo da lista.

## Aplicar
1. Conferir que `/destinations/franz-josef-land` abre no mesmo site em que a home vai ser publicada (espelho e depois oficial).
2. Enviar ao GitHub `v1/home/rodizio-capas-2.4.0.js` e `v1/home/guia-destaque-1.json`; esperar o Worker servir os dois.
3. Webflow, Home (`64deae254b5dc28b31804160`), código do rodapé da página: ler na hora e trocar só esta linha.
   Sai:
   `<script id="was-rodizio-home-js" src="https://was-mapa-dados.albertoandrich.workers.dev/v1/home/rodizio-capas-2.3.0.js"></script>`
   Entra:
   `<script id="was-rodizio-home-js" src="https://was-mapa-dados.albertoandrich.workers.dev/v1/home/rodizio-capas-2.4.0.js" integrity="sha384-hLJKaSTLBD6ic8qtB72Q1R4Jsot4EakMakIm2SyAj39G6jg/UEVBT2TydoAfcnAD" crossorigin="anonymous"></script>`
4. Publicar o espelho e conferir a home em pt e en, claro e escuro.

## Desfazer
Voltar a linha do 2.3.0 e publicar. Para voltar só o Thistlegorm: deixar `"guias": []` no .json.

## Testado
Réplica local (os textos são os da home; o CSS das capas foi medido na captura do espelho): 1440, 820 e 390, claro e escuro, pt e en; es e fr em 1440 claro e 390 escuro. Nada vaza para os lados. Contraste mínimo 4,79 (rótulo da capa, cor da réplica). Falhas: erro 500, lista vazia, arquivo errado e demora. 30 visitas sem capa repetida nem cores vizinhas iguais. Reportagem na vaga: cabeçalho certo.
**Falta:** ver na home de verdade (respiro da capa, zoom da foto do Webflow e letra Lato).
Telas e testes: `/home/claude/w80/home-separacao/` (`roda.py`, `roda2.py`).

## Outras passagens (não aplicado)
- Tribunal → Gorilas e "Para onde ir" → capa têm o mesmo problema, mais fraco: a foto entra sem título e o rótulo só vem embaixo.
- Sugestão: cabeçalho só nas capas de guia, sem o fundo grafite. Em todas as 16 capas viraria repetição.
