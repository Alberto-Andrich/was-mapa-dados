# Item 3: índice que leva à seção vizinha e link para rascunho (30/12/2026)
**APLICADO em parte: índices de Bartolomeu Dias, Matthew Henson e Robert Peary e o link do Vicente, no OFICIAL desde 31/12/2026, 13h23. NÃO aplicado: os cinco cartões que levam a perfis fora do ar (espera o Alberto).**
**Nada foi aplicado.** Preparado sobre a cópia dos corpos lida do Webflow em 30/12. Não foi visto em navegador.

| Fila | Itens | Trocas | Perfis |
|---|---|---|---|
| `perfis-item3-exploradores-1.json` | 11 | 77 | bartolomeu-dias (pt, en, es), matthew-henson e robert-peary (4 línguas) |
| `perfis-item3-aventureiros-1.json` | 4 | 4 | vicente-albanez (4 línguas) |

Nenhum destes itens está nas filas `fila-indice-*.json`: dá para aplicar antes ou depois delas.

## 1. Índice
- **Varredura:** a regra do `wasancoras-1.0.0.js` foi refeita nos 376 publicados, 4 línguas (1.504 páginas). O erro só aparece nesses 3 perfis, além de Humboldt e Darwin, que já estão em `fila-indice-exploradores.json`. O Dias em francês está certo.
- **Como foi julgado:** os 83 perfis em que o script adivinha alguma seção, par a par, em português (78 certos, 5 com erro); en, es e fr pela posição, igual à do português. Nos que já têm `id`, foram lidos só os 20 itens em que título e item não têm palavra em comum: todos certos.
- **Antes:** em Dias, "O cabo" cai em "Depois do cabo", "Mapa" em "Os maiores feitos" e "Legado" nos créditos. `<div class='dw-alt'>`
- **Depois:** cada item cai na sua seção. `<div class='dw-alt' id='missao'>`. Só entra o atributo; nenhum texto muda.

## 2. Link para perfil em rascunho
- **Antes:** `<a class='dw-link' href='/aventureiros-e-exploradores/alcides-falanghe-e-tatiana-zanardi'>Alcides Falanghe e Tatiana Zanardi</a>`. **Depois:** `Alcides Falanghe e Tatiana Zanardi`.
- É o único link de texto para rascunho nas duas coleções. celso-cavallini cita Allan Piccinin sem link: nada a fazer.
- **Cartões, FORA da fila** (5 cartões, 4 línguas cada):

| Página | Cartão |
|---|---|
| ruver-bandeira | Allan Piccinin; Alcides Falanghe e Tatiana Zanardi (2 dos 3 cartões do bloco) |
| vicente-albanez | Alvanir "Jornada" Oliveira |
| coronel-leite | Karina Oliani |
| waldemar-niclevicz | Karina Oliani |

- **Proposta:** se os perfis forem ao ar logo, não mexer. Se não, trocar `<a href=… class='ds-card ds-card-link'>` por `<div class='ds-card'>` e tirar o "Conhecer" / "Ver o perfil": ficam foto, nome e frase, sem clique. Tirar o cartão deixaria o Ruver com um só. Decisão do dono.
- O cartão da Karina no Waldemar, em francês, aponta para o endereço sem `/fr`: acertar quando o perfil for ao ar.

## Aplicar e desfazer
- **Aplicar:** copiar as duas filas para `ferramentas/cms/fila/`; `gravar.py` em `teste`; `ferramentas/uma-foto/confere_trava.py`; gravar só com PODE GRAVAR; publicar só o espelho e clicar no índice dos 3 perfis.
- **Desfazer:** regravar a cópia que o `gravar.py` faz em `backup-webflow/cms-gravar/`. Também serve trocar `depois` por `antes` (cada `depois` existe uma vez só).
- **Refazer e conferir:** `python3 -B gerar3.py <pasta da cópia particular>` e `python3 -B verifica3.py <pasta>` (precisa de bs4 e lxml).
