# Abertura dos guias e das expedições históricas: foto antes do texto (31/12/2026)
**APLICADA e no OFICIAL em 31/12/2026, 13h58 e 14h (Conta 2). O que segue foi escrito antes.**
**Nada foi aplicado.** Só CSS, no fim do código **head** de duas páginas-modelo. HTML, textos, scripts, v1/ e Worker não mudam. Vale nas 4 línguas.

| Página-modelo | page_id | Antes | Depois |
|---|---|---|---|
| Destinos (`/destinations`) | `6b0837c91c01a8c7356ac753` | `destinos-head-antes.html` | `destinos-head-depois.html` |
| Expedições históricas (`/historic-expeditions`) | `6b1914422cd4eee437582df8` | `expedicoes-head-antes.html` | `expedicoes-head-depois.html` |

"Depois" = "antes" inteiro + `bloco-destinos.html` ou `bloco-expedicoes.html`.

## Aplicar
1. `get_page_freeform_code` (head). Tem de ser igual ao "antes". Se não for, alguém mexeu: acrescentar só o bloco ao que estiver lá.
2. `set_page_freeform_code`, location `head`, com o "depois" inteiro. Uma página por vez. Reler e comparar.
3. Publicar SÓ no espelho. Publicar no oficial leva junto tudo o que estiver pendente.
4. Ver no espelho, 1440 e celular, claro e escuro: /destinations/abu-simbel, /venice, /dead-sea, /oymyakon, /asmara, /carstensz-pyramid, /en/destinations/aconcagua, /historic-expeditions/amundsen-south-pole. Conferir o mapa desenhado, a caixa Alerta WAS e o Compartilhar.
## Desfazer
Gravar o "antes" no head e publicar.

## Ordem nova
- **Destinos:** título > aviso de segurança (se houver) > foto > chapéu > texto > Alerta WAS médio > autoria > Compartilhar > texto e ficha > números > índice. A ficha dos guias faz par com texto, não com a foto: fica onde está.
- **Expedições:** título > foto e quadro > chapéu > texto > Compartilhar. Mesmo bloco aprovado nos perfis.

## Estruturas (guias publicados: 512; expedições: 40)
- 446 guias sem aviso no alto: a foto abre a página. Em 61 deles aparecia (30/12, 21h) a caixa automática Alerta WAS de nível médio, depois do texto: continua depois do texto, agora abaixo da foto.
- 59 com aviso editorial antes da foto (`ds-note` ou `ds-alerta`): o aviso abre, a foto vem depois.
- 6 sem aviso editorial e com Alerta WAS de nível máximo (batagaika-crater, belovezhskaya-pushcha-national-park, lut-desert, mesopotamian-marshes, oymyakon, palmyra): a caixa sobe para antes da foto. A lista muda sozinha com os alertas.
- 1 (carstensz-pyramid, dentro dos 446) já tinha o aviso depois da foto: fica depois do texto.
- 40 expedições, todas iguais. Fora: só 4 itens arquivados (3 cópias de saint-helena-island e zz-teste-import), que não estão no ar.

## Foto
- Computador (992 px ou mais): largura da coluna (1380 px de foto dentro dos 1440) e 17:9, 731 px de altura; antes 560. Nunca menos que 560.
- Os pontos de foco já escolhidos (capa-foco e estilo na foto) continuam valendo; sem foco, centro.
- Fotos até 17:9 de proporção: aparece MAIS da foto do que hoje, sem ampliar mais.
- 17 fotos entre 1,89 e 2,14: perdem até 12% da largura, somando os dois lados. Vistas uma a uma: nenhum assunto cortado. A mais justa é klondike-chilkoot-trail (placa vermelha perto da borda).
- 15 panorâmicas (2,2 ou mais) ficam com os 560 px de hoje: 17:9 cortaria 14% ou mais e ampliaria a foto. São achadas pelo nome do arquivo. Trocou a foto? A nova passa a 17:9.
- Tablet e celular: altura de hoje (420 e 300). Em 17:9 a foto do celular cairia para 185 px.
- Expedições: foto no tamanho de hoje, em par com o quadro; retrato muito alto limitado a 760 px, como nos perfis.

## Testes
Páginas montadas aqui com os corpos do Webflow, as classes lidas e os scripts de v1/. Scripts em /home/claude/guias/lab.
- Ordem, sobreposição, largura e rolagem lateral: 552 itens pt em 1440 (claro e escuro), 768 e 390 (claro); os 552 em en, es e fr em 1440 claro. 0 problemas.
- Com os scripts do site: 12 páginas por língua x 3 larguras x 2 temas = 288 comparações. 0 erros de script; alertas e seções iguais; Compartilhar abre (1440 e 390).
- Índice: mesmos destinos antes e depois em todas as páginas.
- Mapa e clima: seções com o mesmo tamanho antes e depois (4 páginas, 2 larguras). O DESENHO do mapa e as fotos do iNaturalist não carregam aqui (rede fechada): conferir no espelho.
- Impressão: guias ficam na ordem de hoje; expedições na ordem nova (Amundsen: 12 para 11 páginas).

## Limites
- Assinatura e letra Lato foram imitadas. Enquadramentos da ferramenta Reenquadrar não foram testados à parte.
- Alerta WAS chega depois da página: nos 6 guias, a foto desce quando ele aparece (hoje já desce).
- Leitor de tela e tecla Tab seguem a ordem do HTML: texto e Compartilhar antes do link de crédito da foto.
- Navegador sem `:has()`: vê a página como hoje.

## Índice dos 58 guias: alarme falso
Os ids faltam no CMS, mas a página-modelo já carrega um script que os cria (`6b0f0c9170a277be5f588020_wasancoras-1.0.0.js`). Os 18.472 links funcionam. Não trocar esse script pela cópia de v1/. Ver `ferramentas/guias-indice-2026-12-31/LEIA.md`.
