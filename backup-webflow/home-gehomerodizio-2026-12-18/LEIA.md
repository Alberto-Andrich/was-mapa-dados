# Home: gehomerodizio5 2.2.0 (18/12/2026, 23h35 Brasília)

Item técnico "Home: a seção Grandes exploradores às vezes não aparece quando o carregamento falha".

- Causa: a 2.1.0 esperava só 3 s pelo Worker (`cms/exploradores-home-1.json`); passado isso, como a Home não tem mais cards fixos no HTML (2.0.1), a seção era escondida.
- 2.2.0: espera até 8 s; se falhar, tenta de novo 1 vez depois de 1,5 s; se ainda falhar, usa a última lista boa guardada no navegador (localStorage `ge-home-<língua>`, com try/catch). Só esconde a seção se não houver nada.
- Teste local (playwright, página falsa): Worker ok → 5 cards e lista guardada; Worker fora com lista guardada → 5 cards; Worker fora sem lista → seção escondida.
- Script registrado `gehomerodizio5` versão 2.2.0 (hospedado no Worker, sha384 conferido no navegador), aplicado na Home no mesmo lugar da lista de scripts (ordem original mantida).
- Desfazer: na Home, `add_page_script` de `gehomerodizio5` versão 2.1.0 (e repor a ordem com `set_page_scripts`), publicar o espelho.
