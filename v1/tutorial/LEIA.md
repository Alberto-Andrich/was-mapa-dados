# Tutorial do Mapa da aventura (geográfico e cronológico)

## O que é
- `mapa-tutorial-2.0.0.js`: o tutorial guiado do Mapa da aventura, agora com dois roteiros no mesmo motor (mesmo visual, mesma linha elástica, mesmo "Não mostrar mais"):
  - **geográfico**: o tutorial antigo do `mapa-aventura-v92.js` (9 passos), mais o passo novo "Geográfico ou cronológico", logo depois de "Globo ou mapa plano" (10 passos).
  - **cronológico** (novo): 10 passos do mapa cronológico (camadas, período, velocidade, assistir, anterior/próximo, régua do tempo, quadro do fato, globo, Linha do tempo, volta ao geográfico).
- 4 línguas (PT, EN, ES, FR).
- `fonte-tutorial-v92-extraido.js`: só referência. É o bloco do tutorial copiado do `mapa-aventura-v92.js` em 12/12/2026. O site não carrega este arquivo.

## Como funciona
- `window.wasTutorial.abrir(modo)`: `'geografico'` ou `'cronologico'`. Sem modo, escolhe pelo modo da tela.
- `window.wasTutorial.auto(modo)`: abre uma vez na primeira entrada, se a pessoa não marcou "Não mostrar mais". O globo (1.6.7 ou mais novo) chama `auto('cronologico')` ao entrar no modo cronológico.
- Escolhas guardadas no navegador:
  - geográfico: `wasMapaTut1=nunca` (a mesma chave de antes; quem já desligou continua desligado);
  - cronológico: `wasMapaTut2c=nunca`.
- O botão "?" (embaixo, no mapa geográfico) abre o roteiro geográfico. No modo cronológico, o botão "Como usar este mapa" do painel da esquerda abre o roteiro cronológico.
- Se a página abrir direto no modo cronológico (`?modo=tempo`), o tutorial geográfico não abre sozinho.

## Ordem no rodapé da página do mapa (obrigatória)
Este script tem de vir **ANTES** de `mapa-aventura-v92.js`. Ele marca `window.__wasTut=1`, e então o v92 pula o tutorial antigo dele. Exemplo:

```
<script src="https://cdn.jsdelivr.net/npm/maplibre-gl@5.24.0/dist/maplibre-gl.js"></script>
<script src="https://was-mapa-dados.albertoandrich.workers.dev/v1/tutorial/mapa-tutorial-2.0.0.js"></script>
<script src=".../mapa-aventura-v92.js"></script>
...
```

## Ao mudar os mapas, mude o tutorial junto (pedido do Alberto)
- Os dois tutoriais precisam acompanhar os mapas.
- Quando aparecer, sumir ou mudar de lugar um botão ou painel, atualize o passo e o seletor correspondente.
- Os textos ficam em `TXG` (geográfico) e `TXC` (cronológico). Os alvos ficam em `PASSOSG` e `PASSOSC`. A ordem dos textos é a mesma dos alvos.
- Seletores do cronológico (globo 1.6.7):
  - camadas: `.wt-cams`
  - período: `button.wt-perb`
  - velocidade: `label.wt-velL`
  - assistir: `button.wt-play`
  - anterior e próximo: `button.wt-pv` e `button.wt-nx`
  - régua do tempo: `.wt-bar`
  - quadro do fato: `.wt-agora`
  - link da Linha do tempo: `a.wt-irl`
  - comutador: `#wt-botao`
- Nunca edite uma versão já publicada: crie `mapa-tutorial-2.0.1.js` e troque a linha do rodapé.

## Desfazer
Tire a linha deste script do rodapé. O tutorial antigo do v92 volta sozinho.
