# Logo sobre o menu aberto, logo sobre a "Galeria de Fotos" e Laços que desistiam (26/12/2026)
**Nada foi publicado.** Gerador: `gerar.py` (usa `ajustes-154-logo.js`). Nenhum arquivo antigo foi mexido.

## Arquivos novos e onde trocar
| Novo (em `v1/`) | Entra no lugar de | Onde a antiga é chamada | integrity |
|---|---|---|---|
| `tema/tema-1.1.41.js` | 1.1.40 | head do site, no Webflow (única troca à mão) | `sha384-gPHuYmQYrQXDhoFNadRsqcvEeo50IGPSTDQChZ9Cckymg8n+vHnBgukdWz92mFO4` |
| `ajustes/ajustes-1.0.54.js` | 1.0.53 | pelo tema | `sha384-E4w+9bZ8vYBrprLEiw9rtULevcy6gaPdIIOeRnGSO8QJXH9hSDQZtoR7pFv6AbVX` |
| `lacos/lacos-1.0.7.js` | 1.0.6 | pelo ajustes | `sha384-TFExOJyd+/OKrEKyFLwiZbfauaJKUMeMHdTDr94/+HCqq8q998EMkaJcj2fFN+AO` |

Primeiro os três arquivos no Worker; só depois a linha do head (número e integrity).
**Desfazer:** voltar o head para `tema-1.1.40.js`. Ajustes e Laços voltam junto.

## 1. Menu aberto
- **Causa:** abaixo de 768 px o logo fica de 80 a 147 px. A gaveta do menu começa em 70 px e o botão "Abrir o Mapa da aventura", em 105 px. O logo passa por cima. Em `/explorers/` ele fica na barra (10 a 76 px), por isso não cobre.
- **Correção:** com a gaveta aberta, o logo sobe para 10 px do alto. Ao fechar (botão ou Esc), volta. Se não houver lugar entre os botões da barra, some só enquanto a gaveta está aberta; a 320 px ainda coube.

## 2. Galeria de Fotos
- **Causa:** o título são duas caixas de texto comuns, sem H1, e a 1.0.53 só media o H1 de `.pg-avex-section`.
- **Correção:** a mesma medida vale para as 11 caixas de título listadas em `dossies/ICONES-CABECALHO-2026-12-24.md` (todas menos `section-home-head`, que é título de seção). Só ganha espaço a que estiver sob o logo.
- Continua sem H1 na página (ruim para SEO): isso se corrige no Webflow. Também continua a rolagem de lado anotada em 24/12.

## 3. Laços
- **Causa, diferente da suposta:** não eram os 15 s. Se os dados chegavam antes de a faixa "Continue a aventura" nascer, a função respondia "pronto" sem ter feito nada e o relógio parava na hora. Com a faixa 3 s atrasada, a 1.0.6 já falha.
- **Correção:** espera a faixa nascer, sem prazo, olhando só a própria página. Um pedido de dados, como antes. Só se ele falhar há uma segunda e última tentativa, 10 s depois; falhando de novo, fica a faixa simples (a 1.0.6 mostrava cartões sem foto).
- **Junto, não pedido:** em perfis de mulheres sobrava o subtítulo "Outras exploradoras e aventureiras" sem nenhum cartão (visto no espelho, na Karina). A 1.0.7 tira.

## Teste
`node teste/teste.js` (antes e depois; `nova` só a nova). Usa os scripts reais: tema, ajustes, menu 3.62, wascontinue 1.1.5, Laços.
- Quem somos, Galeria, Karina e um explorador; claro e escuro; 320, 390, 500, 768 e 1400; abrir, redimensionar e fechar o menu; estreitar de 1400 para 500 e voltar. Nova: 0 falhas em 40. A antiga repete os dois defeitos.
- Laços: faixa rápida, 3 s e 20 s atrasada, dados que falham uma vez e sempre. Nova: 5 de 5.
- O contraste do título da Galeria no claro usa uma cor copiada do que se viu no espelho.

## Não testado
- Os arquivos novos no espelho. Conferir lá: Quem somos com o menu aberto a 500, a Galeria a 500, um perfil com Laços.
- Celular de verdade (Safari). O logo sobe com a propriedade CSS `translate`, que existe desde o Safari 14.1; em navegador mais antigo ele continua onde está hoje.
- O CSS real do Webflow: a página de teste imita as medidas. A classe `.pg-galeria-titlediv` vem do dossiê de 24/12, não a li na página.
- As outras caixas de título da lista (histórico, vídeos, uma foto, expedições, equipe, entrevistas, blog, sobre).
