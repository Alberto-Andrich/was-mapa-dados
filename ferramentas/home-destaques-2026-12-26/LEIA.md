# Home · Plantão WAS com os dois últimos Destaques em cima (26/12/2026)
Decisão do Alberto, 22h26: em cima, SEMPRE os dois últimos Destaques; embaixo, um de cada tema. **Só ele diz o que é Destaque.**
Nada foi aplicado: v1/, Webflow e git estão como estavam.

## Como era
- `wasplantaohome` 1.0.8 (rodapé da Home `64deae254b5dc28b31804160`) lê só o `notas.json`. Os dois cartões de cima eram as duas notas mais novas com foto (fora História). **O Destaque de Saqqara nunca aparecia na home.**
- O Destaque já mora em `v1/plantao/destaques-1.json`, lido por `/news-now` (`plantao-1.0.28.js`): o primeiro ligado é o bloco grande; os outros vão para "Destaques anteriores". Página própria: `/news-features/<slug>`. Foto: `v1/leves-h`, `-800.webp` e `-1600.webp`.
- Rotina automática (`plantao.yml`, `plantao-ilustrar.yml`): grava `notas.json`, `candidatos.json`, `ilustracoes.json` e `v1/plantao/img`. **Não lê nem grava `destaques-1.json`**: não cria nem apaga Destaque. Só `ferramentas/destaque-saqqara/monta.py gerar` (à mão) mexe nele, e apenas no item de Saqqara.

## O que muda (1.0.9)
- Em cima: os dois Destaques ligados de data mais nova, lado a lado (no celular, um embaixo do outro). Um só ligado: um cartão largo. Nenhum: só a fileira. Nota automática nunca sobe.
- Embaixo: a nota mais nova de cada tema (Terra, Oceanos, Espaço, Aventura, História, Ciência), sem a notícia que virou Destaque (campo `notas`). Antes, a nota com foto passava na frente de uma mais nova sem foto; agora vale a mais nova, e sem foto (ou se a foto falhar) entra o ícone do tema.
- Mesmo arquivo de dados: ligar um Destaque não pede script novo nem publicação da home.
- Se um dos dois arquivos falhar, o outro aparece. A home espera os Destaques até 2,5 s; se demorarem mais, entram depois.
- Botões, etiquetas e cartões sem seleção de texto; no hover o botão inverte a cor e o cartão ganha contorno.
- Fotos só do Worker; no celular pede a de 800 px. Mais 1 arquivo pequeno na home (cerca de 1 KB comprimido).

## Aplicar (conversa principal)
1. `cp ferramentas/home-destaques-2026-12-26/home-plantao-1.0.9.js v1/plantao/`
2. `python3 -B ferramentas/home-destaques-2026-12-26/destaque.py novo ferramentas/home-destaques-2026-12-26/baffin-item.json`
   Põe Baffin DESLIGADO no arquivo vivo. `destaques-1.PRONTO.json` mostra o resultado; melhor rodar o comando do que copiar, para não perder mudança feita depois.
3. Subir e esperar o Worker responder com o 1.0.9.
4. Registrar `wasplantaohome` **1.0.9** e aplicar na Home, mantendo os outros scripts e a ordem:
   - `https://was-mapa-dados.albertoandrich.workers.dev/v1/plantao/home-plantao-1.0.9.js`
   - `sha384-julCBBUO+ifiAcfiaeLcua5tN0Zy376p3lXllNLmNTZa+U+LBo2NllnxxM5V1Kc6`
5. Publicar no espelho e olhar a home (pt no celular, fr no computador, claro e escuro). Deve aparecer só Saqqara, em cartão largo.

**Desfazer:** `wasplantaohome` de volta para 1.0.8. O item desligado pode ficar no arquivo.

## Ligar um Destaque novo em 1 minuto (só com o "sim" do Alberto)
A página `/news-features/<slug>` tem de estar no ar nas 4 línguas ANTES. Na raiz do repositório, `D=ferramentas/home-destaques-2026-12-26/destaque.py`:
1. Em `v1/plantao/destaques-1.json`, completar o item (foto, foco, alt, crédito) e esvaziar `pendencias`. Item inédito: copiar o modelo `baffin-item.json` e rodar `python3 -B $D novo <item.json>`.
2. `python3 -B $D confere <slug>` diz o que falta.
3. `python3 -B $D liga <slug>` põe a data de agora, em primeiro. Recusa se faltar algo.
4. Subir o arquivo. Home e `/news-now` mudam juntas, sem publicar no Webflow.

Tirar: `python3 -B $D desliga <slug>`. Ver tudo: `python3 -B $D lista`.

**Por que há dois interruptores:** `ligado` é o nome novo; `noAr` é o que o script de `/news-now` no ar (1.0.28) entende. Se só `ligado` fosse falso, Baffin abriria em `/news-now` hoje, com link para página que não existe. O programa muda os dois juntos; à mão, mudar os dois.
`"topo": false` tira do alto da home e do bloco de `/news-now`, mas deixa em "Destaques anteriores".

## /news-now: proposta
Deixar como está. Ligado Baffin, ele vira o bloco grande e Saqqara desce sozinho para "Destaques anteriores" (testado com o 1.0.28). Dois blocos grandes ali empurrariam as notícias para baixo, sobretudo no celular. Se o Alberto preferir os dois também lá, é um `plantao-1.0.29.js`.

## Falta para Baffin
- Aprovação do Alberto; página nas 4 línguas; capa (nenhuma escolhida: `foto` vazia).
- Título e resumo do cartão em pt vêm do título e da linha fina da reportagem; en, es e fr são rascunho meu, para revisão.
- `data` é provisória: o `liga` troca pela hora em que for ligado.

## Achados
- A nota de Ciência `fb2e054d8f` (chimpanzé) corta o alto da cabeça na home: `"foco": 50` → `25` em `notas.json`. Foco posto à mão não é trocado pela rotina. Não mexi.
- A home baixa o `notas.json` inteiro (294 KB, uns 91 KB comprimido) para mostrar 6 cartões; já era assim. Dá para a rotina gerar um resumo pequeno só para a home.

## Teste
`teste/testa.py` (home) e `teste/testa2.py` (nota excluída e `/news-now`). Página de ensaio local, com os arquivos do repositório; **não é a home real do Webflow**, por isso o passo 5.
48 combinações (1 e 2 destaques; 390, 820, 1440; claro e escuro; 4 línguas) sem erro de script, sem vazar na largura, sem texto cortado; contraste mínimo 5,8. Também: nenhum destaque, arquivo com falha, arquivo lento e notas com falha.
Nas telas `dois-*` e `hover-*`, a foto de Baffin é de ENSAIO (NASA, a mesma da nota do Plantão), não a capa.
