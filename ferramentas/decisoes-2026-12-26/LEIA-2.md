# Decisões de 26/12/2026, segunda parte: ícones da Ásia, ficha do fundador, 15 fotos de abertura
**Nada foi aplicado.** `v1/`, `worker/`, Webflow e CMS estão como estavam. Substitui a parte d do `LEIA.md`: usar o CSS **1.2.0** no lugar do 1.0.0 e do 1.1.0. `W` = `https://was-mapa-dados.albertoandrich.workers.dev/v1/`

| Arquivo | Vai para | integrity |
|---|---|---|
| `icones/icones-itens-1.2.0.css` | `v1/icones-cabecalho/` | `sha384-ZPXjqURQd1V0Ql8rs3u6VAgjodTSInelMWck50sSvNjsV1dAU7l7EGjcVchZ3sVj` |
| `icones/cidade-muralha-1.svg`, `templo-1.svg`, `templo-oriental-1.svg` | `v1/icones-cabecalho/` | não se usa |
| `capas/capa-foco-1.0.4.js` | `v1/capas/` | `sha384-t/h2ZKl6/FgrHvZqp4u13P7TgTMcOPSR/d5U0+HIkkwBZCkUdWgxzL6TPfrvZvdr` |

```
cd /home/claude/was-mapa-dados; D=ferramentas/decisoes-2026-12-26
cp -n $D/icones/icones-itens-1.2.0.css $D/icones/cidade-muralha-1.svg $D/icones/templo-1.svg $D/icones/templo-oriental-1.svg v1/icones-cabecalho/
cp -n $D/capas/capa-foco-1.0.4.js v1/capas/
```
Subir, esperar `bash ferramentas/cms/espera-worker.sh` dizer PRONTO e só então mexer no Webflow.

## 1. Ícones
Imagem para o Alberto: `icones/previa-3.png`.
- **Templo oriental, 7 guias:** Angkor, Ayutthaya e Sukhothai, Vale de Katmandu, Quioto e Nara, Lhasa, Luang Prabang, Varanasi.
- **Templo grego, 9 guias:** Acrópole, Coliseu, Delfos e Olímpia, Éfeso, Pompeia, Palmira, Petra, Luxor, Abu Simbel. Petra e Palmira ficam porque as fachadas têm colunas e frontão de influência greco-romana; Luxor e Abu Simbel, porque são templos de pedra, e o telhado oriental seria errado.
- **Muralha, 18 guias:** a lista de antes. A Grande Muralha e Xi'an seguem com a muralha.
- **Sugestão, fora do CSS:** Borobudur e Lago Inle também são budistas e combinariam com o templo oriental. Não estavam na lista aprovada.

**Aplicar:** head do site, depois da linha de `icones-cabecalho`: `<link rel="stylesheet" href="W/icones-cabecalho/icones-itens-1.2.0.css">` (escrever o endereço inteiro). Valem as conferências da parte b do `LEIA.md`. Publicar o espelho e olhar 1 guia de cada ícone e a Niède Guidon, em claro e escuro.
**Desfazer:** tirar a linha e publicar.
**Conferido no Chromium local:** 65 guias (os 34 da lista e 31 de fora), pelos dois caminhos do CSS, a 1280 e 820 px: 260 casos, nenhum erro. Niède com o ícone de ciência; celular sem ícone. Desenhos vistos em 40, 66, 96 e 230 px, nos dois temas.
**Não conferido:** se o modelo de Destinos no site usa uma das classes do CSS (usei `pg-avex-head-div`, a mais comum). Se não usar, nada muda na página.

## 2. Ficha do fundador (/staff/al-andrich)
- **Coleção:** Membros do Staff, `64deae254b5dc28b318042a4`. **Campo:** `apresentacao-curta` (texto simples), o que o modelo usa como descrição para o Google. A ficha com texto, `alvanir-jornada-oliveira`, tem a descrição preenchida; a dele está vazia nas 4 línguas (índice da busca).
- **Falta o número do item:** não existe em nenhum arquivo do repositório. O `64deae264b5dc28b318046fb` é o perfil dele em Aventureiros, que já tem a frase desde 23/12; o programa recusa esse número.
- A frase nas 4 línguas é a mesma já usada nesse perfil, com ponto final. Nenhum outro campo, nenhuma foto.

**Aplicar:**
1. No CMS, só leitura: pegar o id do item com slug `al-andrich` nessa coleção. Ver no modelo (página `64deae254b5dc28b31804247`) se `apresentacao-curta` aparece na tela. Se não aparecer, a frase vai só para o Google, e é preciso achar o campo visível na ficha do Alvanir.
2. `python3 -B ferramentas/decisoes-2026-12-26/filas/ficha_fundador.py ID` e copiar `filas/ficha-fundador-2026-12-26.json` para `ferramentas/cms/fila/`.
3. "CMS gravar" em modo teste e depois `python3 -B ferramentas/decisoes-2026-12-26/filas/ficha_fundador.py confere BACKUP.json.gz`. **Só gravar se disser PODE GRAVAR.** Ele barra item trocado, campo inexistente, campo já com texto, rascunho ou língua que falta.

**Desfazer:** gravar o backup do teste de volta.
**Conferido:** a trava, com 6 backups de mentira. **Não conferido:** o CMS de hoje.

## 3. As 15 fotos de abertura
Imagem para o Alberto: `fotos-15-antes-depois.png`.

| Guia | Posição | Resultado no computador |
|---|---|---|
| odzala-kokoua-national-park | 85% | elefantes inteiros |
| hegra-alula | 88% | porta visível; só o alto da fachada fica fora |
| central-african-republic | 100% | elefante inteiro |
| northeast-passage | 72% | navio inteiro |
| fimmvorduhals-eyjafjallajokull | 88% | lava visível |
| sudan | 85% | pirâmides inteiras |
| wrangel-island | 60% | urso inteiro |
| serengeti-national-park | 90% | manada no rio |
| masai-mara-national-reserve | 85% | zebras, menos a mais distante |
| darvaza-gas-crater | 88% | centro do fogo; o horizonte sai |
| knossos-minoan-crete | 24% | ajuste pequeno, base das colunas |
| mont-saint-michel | 42% | **melhora em parte:** a muralha ainda some a 1920 |
| jesuit-missions-of-the-guarani | 40% | **melhora em parte:** o pé da fachada ainda some |
| belem-lisbon-and-sagres | sem entrada | **trocar a foto** |
| ephesus | sem entrada | **trocar a foto** |

**Fotos a trocar (a decisão é do Alberto).** A faixa mostra só cerca de metade da altura destas fotos, e a torre e a biblioteca ocupam mais que isso.
- **Belém:** falta achar uma foto larga da torre, tirada de longe. As outras do guia no repositório não mostram a torre inteira.
- **Éfeso:** uma foto larga da biblioteca, ou o Grande Teatro, que já está pronto: `leves-h/Turkey-2805__2216380259_-ca605c8c-1600.webp` (Dennis G. Jarvis, CC BY-SA 2.0).
- **Mont-Saint-Michel, opcional:** `leves-h/Mont_Saint_Michel_and_sheep_-_2026-5bf34cc2-1600.webp` (Eric Kilby, CC BY-SA 4.0) mostra o monte inteiro com a muralha.

Trocou uma foto? Rever a posição do guia: ela vale para o endereço, não para a foto.

**Aplicar:** modelo Destinos `6b0837c91c01a8c7356ac753`, rodapé. Sai `W/capas/capa-foco-1.0.2.js` (ou `1.0.3`, se a rodada de `consertos-2026-12-26` já passou); entra `W/capas/capa-foco-1.0.4.js`. A 1.0.4 já traz Petra: pode ir direto, na mesma gravação. Se a linha tiver `integrity`, trocar junto.
**Desfazer:** voltar ao número de antes e publicar.
**Conferido:** o script de verdade no Chromium local, nas 15 fotos, a 1920, 1280, 820 e 390 px, antes e depois; outro guia não muda; nenhum erro de script. A foto do nº 4 foi confirmada pelo índice da busca.
**Não conferido:** o site real. Usei a medida de 13/12 (até 1380 x 560) e supus altura livre até 560 px; nesse caso, em tablet a 820 px e no celular a foto aparece inteira ou quase, e nada piora. Se o site tiver altura fixa no celular, olhar 2 guias lá.
