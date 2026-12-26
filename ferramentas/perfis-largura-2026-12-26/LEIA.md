# Perfis de aventureiros: largura e cartões sem frase (26/12/2026)
**Nada foi aplicado.** Espelho visto pelo navegador da nuvem (3 perfis, 5 aberturas), a 500, 768 e 1400 px. O navegador não aceita menos de 500, então 390 não foi visto no espelho.

## Arquivos novos
| Arquivo | Sai | integrity |
|---|---|---|
| `v1/ajustes/ajustes-1.0.51.js` | 1.0.50 | `sha384-KMVgmCa9p4QZAJwWlAB3EJTddNw3VslypxEEP2HTmxBygWOudOvq7BBA/oWDAR2W` |
| `v1/sugestoes/wascontinue-1.1.4.js` | 1.1.3 | `sha384-C0mZs/j8xaIPQivhxh0xV23iJLfaWr7KMt2BaMjNsfDJ6dzHvmh0XWy9KI4pyWzn` |
| `teste/teste.js` e imagens | página simulada | |

## (a) 500 px: confirmado em parte, em "Outros exploradores e aventureiros"
- **Prova:** com barra de rolagem fixa sobram 485 px úteis. Os cartões vão de 10 a 490 e o botão "Ver todos" fica centrado em 250 (metade de 500), enquanto o bloco "Gostou? Compartilhe" fica centrado em 242 (metade de 485). O terceiro cartão sai cortado 5 px à direita. Visto em Alcides (escuro) e Allan (claro); em Fernando fr, a mesma posição, mas numa imagem tirada logo depois de outra que muda a janela.
- **Causa:** a seção mede a janela inteira, com a barra, em tela estreita. A medida é provada. A regra que faz isso (provavelmente `width:100vw` na classe `cpg-explorers-section` ou na caixa de dentro) está no CSS do Webflow, que não está no repo: é dedução. Nenhum arquivo nosso põe essa largura.
- Em 768 a seção está centrada e cabe. Em celular a barra não ocupa espaço, então ali não deve haver corte (não conferido).
- Não vi barra de rolagem lateral a 500, nem o corpo do texto encostado: margem de 20 px dos dois lados. Só o subtítulo de Fernando em francês fica justo, a 9 px da borda direita, porque ocupa quase a linha toda.
- À parte: ao **estreitar** a janela com a página já aberta, o logo cobre o título. `v1/site/avfundo-1.1.0.js` calcula o espaço uma vez só, no carregamento. Abrindo já a 500, está certo. Não mexi.

## (b) 1400 px: só passageira
- **Alcides:** a barra lateral aparece logo que a página abre e some em até 4 segundos. Uns 35 px a mais, medidos pelo tamanho da barra.
- **Allan:** não se repetiu em duas aberturas (na segunda os arquivos já deviam estar guardados).
- **"Outros aventureiros" não é a causa na página pronta:** a 1400 está centrada na largura útil e cabe.
- **Suspeita, sem prova:** o rodapé do Webflow. Quando a barra apareceu, "Continue a aventura" ainda estava dentro dele, e `v1/ajustes/ajustes-1.0.50.js` linha 64 já corrige a largura do rodapé para 100%, mas só depois de carregar. **A versão 1.0.51 não resolve isto.** Conferir no Webflow se `footer-section` tem `100vw`; se tiver, trocar por `100%`, como já se fez em /galerias (`dossies/PENDENTES-ALBERTO.md` linha 563).

## (c) Cartões sem frase: causa provada
- Em `v1/sugestoes/wassugestoes03.json` a frase dos quatro está vazia nas 4 línguas (e a de outros 8 aventureiros). `v1/sugestoes/wascontinue-1.1.3.js`, função `card`, não cria o parágrafo quando ela falta.
- Em 8 perfis (os quatro citados menos Ruver, mais Allan, Kodja, Lisa, Dupont e Schrappe) o defeito dura poucos segundos: `lacos-1.0.5.js` troca o bloco por "Laços de aventura". Pelos dados, fica à vista em 4: bruno-vargas, sabrina-marmirolli-paschoal, thiago-salles, tiago-santa-ritta. Não abri esses quatro.
- **Correção:** a 1.1.4 busca o resumo do perfil em `/v1/cms/aventureiros-frases-1.json`, a fonte que "Outros exploradores" já usa. Nenhum texto novo. No espelho, essa fonte já mostrou frase para Alcides, Alvanir e Ruver; para Fernando, conferir.

## Teste local
`node teste/teste.js`: página simulada, com os scripts reais e um CSS que imita as medidas do espelho. As duas hipóteses de causa (seção ou caixa de dentro), claro e escuro, 390, 500, 768 e 1400, e mudança de largura com a página aberta. Versão antiga: corte de 5 px e cartão sem frase. Nova: 0 falhas, sem mudar 768 e 1400. A frase usada no teste é inventada, só para o teste. Não prova o resultado no CSS verdadeiro.

## Aplicar
1. **Ajustes:** quem carrega a 1.0.50 é `v1/tema/tema-1.1.38.js`, linha 647 (e a 1.1.37, linha 646). Criar a próxima versão do tema só com essa troca e trocar o registro do tema no head do site, no Webflow. Não criei o tema novo para não bater com o número de outro assistente.
2. **Continue:** publicar o arquivo e trocar o script registrado `wascontinue` 1.1.3 por 1.1.4, com o integrity acima, nos modelos Aventureiros **e** Grandes exploradores. O backup de 21/12 mostra a 1.1.1; conferir no Webflow qual está no ar.
3. Publicar só no espelho. Ver Allan a 500 (claro e escuro) e tiago-santa-ritta a 1400.

Alternativa ao passo 1, melhor se der: no Webflow, trocar `100vw` por `100%` na classe da seção. Aí a 1.0.51 é dispensável.

## Desfazer
Voltar o tema a 1.1.38 (ajustes 1.0.50) e o `wascontinue` a 1.1.3. Publicar.

## 26/12, aplicado no Webflow (falta conferir no espelho antes do oficial)
- `wascontinue` 1.1.4 nos modelos Aventureiros (antes 1.1.2) e Grandes exploradores (antes 1.1.3). Desfazer: voltar a essas versoes.
- Classe `FOOTER-Section`, computador: largura de `100vw` para `100%` (causa da sobra lateral: a largura da barra de rolagem). Desfazer: `100vw`.
- `ajustes-1.0.51.js` NAO aplicado: 5 px num cartao a 500 px; esperar o proximo tema.
