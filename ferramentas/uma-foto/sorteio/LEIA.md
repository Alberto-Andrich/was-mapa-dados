# Sorteio da ordem em "Uma foto, uma história" (26/12/2026). PRONTO, NÃO APLICADO
Pedido do Alberto (26/12, 08h53): a cada visita, um destaque diferente em cima e o resto em ordem sorteada. Nada foi publicado nem mudado em `v1/` ou `worker/`.

| Arquivo | Cartões | integrity |
|---|---|---|
| `entrada-1.1.0.js` | os 10 de hoje | `sha384-5xzlCBgOLmdz9UqoxWVoVgTjf0hnGDdXkkaRLq6JIKiX9X1/QTChheGVbI6Fwi3f` |
| `entrada-1.1.1.js` | 11, com Caiaque vs Lava | `sha384-6zXlFw6A6lIRo3tGA1B+/QoS+4mfS16h2Tc87QharaNhgXQvjhhgMJ6ZK/0oYzGD` |

O código é o mesmo; mudam o número no comentário e um cartão. **Não há .json**: os cartões vão dentro do .js, para montar sem esperar outro arquivo.

## Aplicar
1. Copiar o arquivo escolhido para `v1/uma-foto/`.
2. Webflow, rodapé da página 64deae254b5dc28b31804315: trocar `entrada-1.0.2.js` pelo novo, com o integrity da tabela, se a linha usar integrity. Publicar.
3. **1.1.1 só depois do aceite do Caiaque vs Lava.** Ela substitui a `entrada-1.0.3.js` no passo C de `../caiaque-vs-lava/LEIA.md`; os outros passos de lá continuam iguais.

**Desfazer:** voltar o número para `entrada-1.0.2.js`. Se a 1.1.1 estava no ar, voltar para a 1.1.0 tira só o cartão do caiaque.

## Como funciona
- **Destaque:** sai de quem ainda não apareceu para a pessoa; depois de todos, começa outra volta sem repetir o último. Fica em `localStorage` (`wasUfVistas`), sem dado pessoal. Sem armazenamento, sorteio simples: aí pode repetir.
- **Resto:** Fisher-Yates. **Voltar do navegador:** a mesma ordem (`sessionStorage`, `wasUfOrdem`). Recarregar conta como visita nova.
- **Buscadores:** a lista dos dados estruturados fica em ordem fixa. **Teclado e leitor de tela:** a ordem é a do próprio HTML.
- **Fotos:** só a do destaque tem prioridade; as outras são lazy.

## Mudou no desenho
Antes, com 10 cartões, o tablet não tinha destaque, e no computador largo a foto do primeiro era cortada nos lados. Isso servia para uma foto fixa, não para qualquer uma. Agora o destaque ocupa a primeira linha inteira a partir de 600 px, com a foto sempre 3:2. Os outros se dividem em linhas sem vão (9 = 3+3+3; 10 = 4+3+3). No tablet, com 10 histórias, o último cartão também fica deitado.

## Enquadramento
| Foto | Como foi vista | Resultado |
|---|---|---|
| Uma Manhã Especial, Pedalando na Água, Onça-pintada | foto real | inteira |
| Porta Aberta nas Alturas | foto real, 16:9 | perde 16% nos lados; o cume aparece inteiro |
| Vestidos e Tubarões, Nos Trilhos da Vida, O Arco de Pedras Secas, De Volta às Origens da Terra, Upside Down, Paepalanthus, Caiaque vs Lava | **não vista**: só existe no CDN do Webflow, que a rede daqui não abre | testada com um quadro 3:2, que aparece inteiro. Se a foto não for 3:2, o código a mostra inteira, com faixa preta |

Nas sete, a página não corta nada, mas o recorte já feito na própria miniatura não foi conferido. **Olhar as sete na tela depois de publicar.** Para forçar uma, no console da página, e recarregar:
`localStorage.setItem('wasUfVistas', JSON.stringify([...document.querySelectorAll('.uf-h2 a')].map(a=>a.pathname.split('/').pop()).filter(s=>s!=='vestidos-e-tubaroes')))`

Pelo nome, ao menos duas dessas miniaturas têm 720 px; no destaque do computador ocupam até 736 px e podem parecer pouco nítidas em telas de alta definição. Sugestão: fazer as versões leves das sete na Cloudflare, como as outras quatro. Também tira esse tráfego do Webflow.

## Testes (Chromium local, sem rede)
`python3 -B ferramentas/uma-foto/sorteio/teste_sorteio.py [pasta das telas] [visitas] [partes 1 a 7] [versão]`. Demora perto de 20 minutos; dá para rodar por partes.

| Teste | 1.1.0 | 1.1.1 |
|---|---|---|
| Cada história no destaque: 390, 768, 1040 e 1440 px, claro e escuro, 4 línguas | 320 de 320 | 352 de 352 |
| Contraste mínimo; salto de tela | 5,65; 0 | 5,65; 0 |
| Grade em 10 larguras, de 320 a 2560, 4 línguas | sem vão nem texto cortado | igual |
| 1.100 visitas da mesma pessoa | 110 vezes cada, nunca seguidas | 100 vezes cada, nunca seguidas |
| 1.100 pessoas novas | de 96 a 123 cada | de 80 a 111 cada |
| 1.100 visitas sem armazenamento | de 91 a 130 cada | de 89 a 116 cada |
| Voltar: mesma ordem e mesmo lugar; recarregar: outro destaque | certo | certo |
| Cada foto baixada uma vez, a do destaque primeiro | certo | certo |
| Teclado na ordem da tela; armazenamento estragado; falha mantém a página antiga | certo | certo |

**Não conferi:** a página no ar, Safari e Firefox, leitor de tela de verdade. Como hoje, a lista antiga do Webflow pode aparecer por um instante antes de o script montar a nova; aqui a seção antiga é imitada.
