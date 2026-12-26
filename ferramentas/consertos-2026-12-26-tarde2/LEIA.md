# Consertos de 26/12/2026, tarde, parte 2: quadro de IA, fotos leves, galeria do Salar, Grass
**Nada foi aplicado.** `v1/`, `worker/`, Webflow e CMS estão como estavam.

| Arquivo novo | Onde | Sai | integrity |
|---|---|---|---|
| `v1/melhorar/melhorar-1.0.6.js` | carregado pelo tema 1.1.38 | 1.0.5 | `sha384-eGmgeLivU6XtO/7RFrXayAaokJRQhHWk07ZVYhywF1NxPwHdg8nnT7Kg0wVQmUI2` |
| `v1/tema/tema-1.1.38.js` | head do site | 1.1.37 | `sha384-V6RmUQPFIjg6pWK4nzO0yAaruDkQ/LK8Q0lbOK+qtJ8OenYYMQNE/5v54r9awSZt` |
| `v1/uma-foto/historia-1.0.5.js` | rodapé do modelo `64deae254b5dc28b3180422a` | 1.0.3 | `sha384-kczTU9KaQs/9KwIb8JvWGRwJJbJdABvFhqMf1ee/GaV2/gsm/GX7Ph7kwRJSuza1` |
| `v1/uma-foto/historia-1.0.6.js` | o mesmo lugar, só com Caiaque vs Lava | 1.0.4 | `sha384-v6Y+DwMHH6oIT52P41Jfi11prZdpM+s9EErfUDscXkVy0g8YHdfPB7iS1w9PoyS4` |
| `v1/uma-foto/entrada-1.1.2.js` | rodapé da página `64deae254b5dc28b31804315`, **só depois das fotos** | 1.1.0 | `sha384-3ibgCK+Zjeef8D6Fai6wvUjbqbAtZjv7qS8+OTjyP01BATTDTZYoWJLLBvxqVc8o` |
| `v1/uma-foto/entrada-1.1.3.js` | o mesmo lugar, **depois das fotos e do aceite** | 1.1.1 | `sha384-HOnWL/013akf9t+nZWi1Wfn9RWxXLiksy6LzAfGZDT9iYs4tpmOie9b+mboObBuV` |
| `v1/filmes/filmes-capa-1.0.3.js` | script registrado `wasfilmescapa`, modelo Filmes | 1.0.2 | `sha384-69ynZrqYjSPFVWElMnforp3+aX+5xbtNtWgU4BdmRlr4XIPBbtXpgcEyTGYynluL` |

## Aplicar, nesta ordem
**A. Já pode**
1. Copiar para `v1/`, com `cp -n`: `melhorar-1.0.6`, `tema-1.1.38`, `historia-1.0.5`, `filmes-capa-1.0.3`. Enviar e esperar o Worker dizer PRONTO.
2. Webflow: head do site `tema-1.1.37` para `1.1.38` (é o tema que carrega o `melhorar`; o arquivo novo do `melhorar` tem de estar no ar antes); modelo das histórias; script registrado `wasfilmescapa`. Publicar o espelho.
3. Olhar, claro e escuro, celular e computador: `/world/one-photo-one-story`, uma história, `/galerias/salar-de-uyuni`, `/galerias/valter-patrial`, `/galerias/yellowstone` (tem de continuar com o aviso de IA), `/films/grass`.

**B. Fotos leves**
1. `cat ferramentas/consertos-2026-12-26-tarde2/galerias-lista-ACRESCENTAR.txt >> ferramentas/fotos-leves/galerias-lista.txt` e enviar. Isso dispara o workflow `fotos-galerias.yml`, que aceita endereço do CDN do Webflow.
2. Ver no log se saiu "ERRO" para alguma das 7. Conferir os 21 arquivos em `v1/leves` e, no Worker, se respondem 200.
3. Só então copiar `entrada-1.1.2.js` para `v1/uma-foto/` e trocar a 1.1.0 por ela. A 1.1.3 (11 cartões) só com o aceite do Caiaque vs Lava, no lugar da 1.1.1; com ela vai a `historia-1.0.6`, no lugar da 1.0.4.

**Desfazer:** voltar cada linha à versão da coluna "Sai" e publicar. Os arquivos novos podem ficar.

## 1. O quadro "Ajude a melhorar"
O `tema` carrega o `melhorar` em todas as páginas; ele só não aparece na Home, no mapa, nos roteiros, na busca e nos formulários. A frase de IA saía em todo o resto.

| Páginas | Texto novo | Prova |
|---|---|---|
| `/historias/...` | relato do autor, revisado com IA; em en, es e fr, também traduzido com IA | `ferramentas/uma-foto/`: revisão e tradução de 25/12 |
| `/world/one-photo-one-story` | relatos e fotos dos autores, idem | a mesma |
| 9 galerias em primeira pessoa: Salar, Campanha 2013, Aconcágua, Jalapão, Pedal I e II, Rússia, Afeganistão, Manguistau | texto e fotos de quem assina; em português, revisado com IA | texto e campo `copyright` do CMS; fila `galerias-revisao-2026-12-26.json` |
| outras 9 galerias antigas, autores (18), histórico (31), equipe, parceiros, países, O Salto, 6 páginas de /about, lista de aventureiros, índice de galerias, logo, 2 livros antigos, Silvio Martins e Fernando Barros | convite neutro, sem falar de IA nem de autoria | `QUADRO.md` diz "sem prova" |

- **A revisão por IA ficou dita** nas histórias e nas 9 galerias. O exemplo do pedido não falava dela, mas ela aconteceu, e a caixa das histórias já dizia isso.
- **Tradução das galerias:** não achei prova de como foi feita. O texto não afirma nada.
- **Aventureiros:** os outros 28 perfis guardados em 20/12 seguem o modelo novo e têm lista de fontes; o `QUADRO.md` diz que foram reescritos entre novembro e dezembro. O aviso de IA ficou. Roy e Michelle e Valter Patrial não estão nesse backup: também ficaram como hoje, **a conferir**.
- **As 12 galerias novas** (Yellowstone, morcegos etc.) continuam com o aviso de IA.
- **WASLives:** as páginas são desviadas pelo porteiro para um item do histórico, que recebe o texto neutro.
- **Assinatura "Redigido com IA, com fontes citadas":** quem a escreve é o `wasassinatura` (CDN do Webflow), e o menu 3.62 só troca a frase onde ela já existe. Não a achei nos textos guardados de histórias, galerias, autores, histórico e aventureiros. Não li os scripts ligados a esses modelos no Webflow.
- **Cuidado para o futuro:** o tema mostra aos scripts o endereço antigo em português enquanto a página carrega. Por isso o arquivo lê `__wasPonte.novo`. O teste pegou isso.

## 2. Fotos leves
Os 7 endereços vêm do campo `foto-principal` de cada história (backups de `cms-gravar` e `historias-2026-12-25-alt.json`). O workflow faz 480, 960 e 1600, não 800 e 1600: usei essas medidas, as mesmas dos outros 4 cartões. Não foi preciso workflow novo.
- **Não vi as fotos nem o tamanho delas:** a rede daqui não abre o CDN. O workflow não amplia; foto original pequena continuará pouco nítida.
- A foto grande pode ter outro recorte. Se não for 3:2, aparece inteira, com faixa preta. Pelo nome, **Paepalanthus é 16:9**: olhar essa primeiro.
- Se uma cópia faltar, o cartão volta sozinho para a miniatura de hoje.

## 3. Rolagem horizontal em /galerias/salar-de-uyuni: causa NÃO achada
O HTML e o CSS do modelo de galerias não estão no repositório. No que está, nada explica: o texto do Salar não tem palavra comprida nem largura fixa, e os scripts são os mesmos das outras galerias. Não preparei conserto: esconder a sobra sem saber a causa pode cortar conteúdo. Para achar, abrir a página a 1280 px e rodar no console:
`[...document.querySelectorAll('body *')].filter(e=>e.getBoundingClientRect().right>document.documentElement.clientWidth+1).map(e=>[e.tagName,e.className,Math.round(e.getBoundingClientRect().right)])`

## 4. /films/grass
A posição já estava no alto: **o chapéu encosta na borda no próprio quadro do filme**. De 768 px para cima a capa agora aparece inteira, menor, com preto dos lados, nos dois temas. O chapéu continua no limite do quadro, mas deixa de parecer um corte. Para sobrar espaço acima da cabeça, só com outro quadro do filme. As outras 13 capas não mudam.

## Testes (Chromium local, sem rede, um por vez)
- `node ferramentas/consertos-2026-12-26-tarde2/testes/lista.mjs`: as 1.955 páginas do índice, 4 línguas. Só mudam as da tabela; as outras têm o texto idêntico.
- `python3 -B ferramentas/consertos-2026-12-26-tarde2/testes/teste.py [pasta] [a, b, 2 ou 3]`, uma parte por vez (até 10 minutos cada).
  - Quadro (a, b): 10 páginas, 4 línguas, 2 temas, 1280 e 390; 484 certos; contraste mínimo 5,65.
  - Fotos (2): as 2 versões, cada história no destaque, 1440 e 390, com e sem as cópias; 142 certos. Tema e língua se alternam entre as histórias. As fotos eram quadros de teste.
  - Filmes (3): 14 capas em 5 telas; 72 certos; Grass nos 2 temas.

**Não conferido:** o site no ar, Safari, Firefox, as fotos de verdade. As páginas do teste são imitações com os scripts reais.

Refazer: `python3 -B ferramentas/consertos-2026-12-26-tarde2/monta.py`.
