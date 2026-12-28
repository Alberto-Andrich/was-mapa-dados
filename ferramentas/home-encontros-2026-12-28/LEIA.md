# Faixa dos Encontros na home (28/12/2026)
Sim do Alberto em 28/12. **Pronto e testado em DOM simulado. Nada foi publicado, gravado no Webflow nem enviado ao GitHub, e a faixa ainda não foi vista na tela.**

Mesmo desenho do Tribunal, dos Sobreviventes e dos Mistérios: ícone 1 no quadrado vermelho, "Encontros" com a linha "Quando dois caminhos se cruzam", 3 cartões com foto e selo, 6 só de texto e o botão "Ver todos os encontros (31)". 4 línguas, claro e escuro.

## Onde ela entra
**10º lugar: Tribunal · guia · Neste dia · reportagem · ENCONTROS · reportagem · Para onde ir.**
- É a série mais nova, por isso fica na primeira metade da home. Sobreviventes está no 14º lugar e Mistérios no 20º (passam a 16º e 22º).
- Fica longe das outras três séries de cartões: três blocos entre ela e o Tribunal, cinco entre ela e os Sobreviventes.
- Entre duas faixas há sempre uma capa (regra do Alberto de 16/12). Por isso entra junto mais uma reportagem do sorteio: a home passa de 31 para 33 blocos. Há 12 reportagens para 11 vagas.
- Nenhuma outra faixa troca de ordem. Para outro lugar: mudar o par `'#faixa-encontros', r(10)` em `monta.py`.

## As 9 histórias (`escolha.json`)
| | História | Quando | Onde | Quem | Selo |
|---|---|---|---|---|---|
| Foto | Sacagawea e Cameahwait | 1805 | América do Norte | mulher e homem shoshone | Mudou a história |
| Foto | Tupaia e os maori | 1769 | Oceania | polinésio e maori | Entre povos |
| Foto | Cambridge Bay, Pandiani e Belov | 2022 | Ártico | brasileiros, história da casa | O improvável |
| Texto | Crowther e a mãe, Afala | 1846 | África | mãe e filho | |
| Texto | Gagarin e a avó das batatas | 1961 | Rússia, volta do espaço | avó, neta e cosmonauta | |
| Texto | David-Néel e o 13º Dalai Lama | 1912 | Ásia | mulher e homem | |
| Texto | Guillaumet e Juan García | 1930 | América do Sul | menino, a mãe dele e o piloto | |
| Texto | Ibn Battuta e os irmãos al-Bushri | século 14 | China e Saara | homens | |
| Texto | Fram e Terra Nova | 1911 | Antártica | tripulações rivais | |

- **Variedade:** do século 14 a 2022, todos os continentes, mulheres em 5 das 9. Só uma é de rivais e nenhuma é das que "não terminaram bem": essas pedem o texto inteiro, não uma frase na home.
- **As 3 com foto** são as que têm imagem do próprio encontro, em cor: a pintura da chegada aos Shoshone, o desenho de Tupaia, da troca da lagosta e os dois barcos no píer. Muitas das outras mostram só paisagem, retrato de um lado ou objeto.
- **Corte:** as três foram olhadas no corte de 16 por 10. Todas as cabeças inteiras; no desenho de Tupaia, o corte sai dos pés.
- **A lista é fixa.** História nova entra no total do botão, mas só entra nos 9 se alguém mudar `escolha.json`.

## Como funciona
- `v1/series/lista-encontros-home-1.json` (7 KB, 3,4 em gzip): os 9 nas 4 línguas e o total. Sai da página de entrada que está no Worker, na versão escrita em `worker/corpos.js`. O "1" é a versão do formato; o conteúdo é refeito no mesmo arquivo, como o `listas-home-1.json`.
- Se a lista falhar, demorar 5 s ou vier incompleta: valem os 9 primeiros da entrada guardada no Worker. Se nem ela responder, só esta faixa some. **O Webflow nunca é chamado.**
- `serie-home-1.6.0.js` = 1.5.0 + a faixa (0,8 KB a mais em gzip). `rodizio-capas-2.5.0.js` = 2.4.0 + o lugar.

## Aplicar
1. Na raiz, refazer a lista (os textos podem ter mudado) e testar. Tem de terminar em "0 falhas":
```
node ferramentas/home-encontros-2026-12-28/gera_lista.mjs --saida ferramentas/home-encontros-2026-12-28/v1-novos/series/lista-encontros-home-1.json
JSDOM=/tmp/jd node ferramentas/home-encontros-2026-12-28/testes/tudo.mjs
```
   Se o teste disser que o número 1.6.0 ou 2.5.0 já está ocupado, alguém publicou antes: em `monta.py`, partir da versão nova e usar o número seguinte.
2. Copiar para o lugar final e enviar ao GitHub. Os três são novos, nenhum substitui outro:
   - `v1-novos/home/serie-home-1.6.0.js` → `v1/home/`
   - `v1-novos/home/rodizio-capas-2.5.0.js` → `v1/home/`
   - `v1-novos/series/lista-encontros-home-1.json` → `v1/series/`
3. No mesmo envio, `listas-home.yml` desta pasta → `.github/workflows/listas-home.yml`. Mudam duas linhas do passo final (refazer a lista dos Encontros e incluí-la no commit) e a primeira linha de comentário. Se a lista dos Encontros falhar, as outras três séries seguem. NÃO TESTADO no GitHub.
4. `bash ferramentas/cms/espera-worker.sh` até "PRONTO", e abrir os três arquivos no Worker.
5. Webflow, `register_hosted_script`, site `5c8fb586e1e6032286bcf1ef`: `displayName` = `seriehome`, `version` = `1.6.0`,
   `hostedLocation` = `https://was-mapa-dados.albertoandrich.workers.dev/v1/home/serie-home-1.6.0.js`,
   `integrityHash` = `sha384-aZen2EyEwx1b2xY7YfSw9iPWNIRpTskKiW/8FinHRS5Lol9+5qXrZJJz9vid/oBq`
6. Home (`64deae254b5dc28b31804160`): ler os scripts na hora e regravar a mesma lista, na mesma ordem, trocando só `seriehome` de 1.5.0 para 1.6.0 (footer).
7. Home, código do rodapé da página: ler na hora e trocar só esta linha.
   Sai: `<script id="was-rodizio-home-js" src="https://was-mapa-dados.albertoandrich.workers.dev/v1/home/rodizio-capas-2.4.0.js" integrity="sha384-hLJKaSTLBD6ic8qtB72Q1R4Jsot4EakMakIm2SyAj39G6jg/UEVBT2TydoAfcnAD" crossorigin="anonymous"></script>`
   Entra: `<script id="was-rodizio-home-js" src="https://was-mapa-dados.albertoandrich.workers.dev/v1/home/rodizio-capas-2.5.0.js" integrity="sha384-d0LeB7eSgDRkTHeD2G9+FnE0WGADj89J+9HpQlEfIRj5sjj/KpijNZn63wAOOdBt" crossorigin="anonymous"></script>`
8. Publicar o espelho e **olhar na tela** (falta tudo isto): pt e fr, claro e escuro, 1440, 820 e 390. Ver o ícone, as 3 fotos, a cor de fundo diferente das vizinhas, o botão com (31) e nenhum aviso "encontros: lista pela página" no console.
9. Oficial. Depois: linha em `ENTRADAS-NO-SITE.md` e baixa no pedido 145 de `dossies/PENDENTES-ALBERTO.md`.

Os passos 6 e 7 vão na mesma publicação. Só o 6: a faixa aparece no fim da home. Só o 7: o lugar fica vazio, com duas reportagens seguidas.

## Desfazer
1. `seriehome` de volta para 1.5.0 (`sha384-x410IyqgEK1pEbseqbX4irTJRAxCViynj3ei6MV04PFHefBldBz7edXkhrbFQmmk`), como no passo 6.
2. A linha do rodapé de volta para a do 2.4.0 (a "Sai" do passo 7).
3. Publicar. Os arquivos podem ficar no Worker; o `.yml` antigo está em `ferramentas/cabecalhos-e-home-2026-12-27/listas-home.yml`.

**Tirar só por um tempo:** passos 1 a 3, sem apagar nada.

## Mudar depois
- **Trocar histórias:** `escolha.json`, `gera_lista.mjs` e enviar o .json. Não mexe no Webflow. Se mudar uma das 3 primeiras, olhar o corte: fora da lista `TP` do script, vale 50% 30%.
- **Leva nova dos Encontros (1.3.0):** nada a fazer; a rodada diária lê a versão nova em `corpos.js`. A reserva dentro do script continua na 1.2.3, que fica no ar.

## Testado
- `testes/tudo.mjs`: 282 certos, 0 falhas. As 4 línguas, 3 + 6, endereços, fotos que existem, selos, total, um pedido só e nenhum ao Webflow; Tribunal, Sobreviventes, Mistérios e Serviços idênticos aos da 1.5.0; sete falhas da lista; 25 sorteios da ordem da home. Precisa do pacote `jsdom` (hoje em `/tmp/jd`).
- `testes/alturas.py`: a altura guardada foi **calculada** pela medida das letras, não medida na tela. O mesmo cálculo chega perto das alturas já usadas nas outras três séries. No celular largo (480 a 640 px) sobram de 100 a 210 px até a lista chegar, como nas outras.
- Contraste dos selos, calculado: 6,5 ou mais com letra branca. As outras cores são as que as três séries já usam nos dois temas.
