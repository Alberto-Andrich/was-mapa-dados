# Laços de acordo com os perfis e subtítulo centrado (26/12/2026)
**Nada foi publicado.** Gerador: `gerar.py` (usa `trocas.py` e `ajustes-155-subtitulo.js`). A 1.0.8 não existia: foi criada a partir da 1.0.7. Nenhum arquivo antigo de `v1/` foi mexido.

## Arquivos novos e onde trocar
| Novo (em `v1/`) | Entra no lugar de | Chamado por | integrity |
|---|---|---|---|
| `tema/tema-1.1.42.js` | 1.1.41 | head do site, no Webflow (única troca à mão) | `sha384-YPLZz7xb7/gaIaYalV2kMAN84sO1Sn8qRQpKXK4uUbyzLX5ltSAuZVD4ILcF/pqi` |
| `ajustes/ajustes-1.0.55.js` | 1.0.54 | tema | `sha384-J7U3L8c/+xDQouzAkShpSwhIBdMA8xEiNoBGt4ABWKei12HrD7xCOXwcSJ4mQQlt` |
| `lacos/lacos-1.0.8.js` | 1.0.7 | ajustes | `sha384-03FIiVuoy9eduGukRL3Vk0fdjRhaUky6OYvxWnV+3b8Zbp5RW6jYXq/PERq0gBE2` |

Primeiro os três no Worker; depois a linha do head. **Desfazer:** voltar o head para `tema-1.1.41.js`.

## 1. Laços: 24 textos (6 laços, 4 línguas)
Comparei os 124 laços, em português, com o texto dos perfis já com as mudanças (Gustavo Ziller, em espanhol: a cópia do lote não traz o português).
| Perfil, cartão | Dizia | Agora |
|---|---|---|
| Marcos Palhares, Gagarin e Armstrong | treinou em centros | passou por centros |
| Silvio Martins, Shackleton | cuida da segurança | cuidou da segurança |
| Alvanir, Cousteau | já levou mais de 3.500 alunos | até 2016, a escola havia formado mais de 3.500 mergulhadores |
| Alberto Andrich, Zurbriggen | fotografou do alto da mesma montanha (parece que esteve no cume) | fotografou a montanha em 2013, da porta aberta de um helicóptero |
| Alexandre Socci, Amundsen | a mesma rota da Rota Polar | a Rota Polar navegou por ela até Arctic Bay |

Os dois últimos não vêm de uma troca de hoje: contradiziam o corpo do perfil. Alberto deve confirmar o dele.
- **Ficou como está:** "primeiro brasileiro no Everest" (Waldemar), pergunta aberta. Fernando, "três dos Sete Cumes": o corpo diz "segundo ele", mas a abertura do perfil afirma igual.
- **Lote C:** `LOTE-C.md`, 12 textos, sem aplicar.
- **Fonte:** `ferramentas/lacos/dados.py` estava parado na 1.0.5. Recebeu 56 textos (32 da 1.0.6 e 24 de agora). `modelo.js` também estava velho e recebeu o código da 1.0.7; sem isso a próxima geração desfaria a correção da faixa que desistia. Prova: `gerar.py` numa cópia dá o mesmo código e os mesmos textos da 1.0.8.

## 2. Subtítulo 62 px à direita
- **Causa (medida no espelho):** a caixa do H1 tem folga desigual: a 1400 px, uns 32 px à esquerda e 158 à direita. O subtítulo é centrado nessa caixa, não nas letras: (158 − 32) / 2 = 63. A mesma conta dá 42 a 850 px e 10 a 500, como se vê na tela.
- **De quem é:** nenhum arquivo do repo põe essa folga nem leva o subtítulo para a faixa. Vem do Webflow (classe do H1 ou código do modelo Aventureiros); não abri o Webflow para ver a regra.
- **Correção:** como a causa não está em código nosso, a 1.0.55 compensa: mede as letras e desloca só o subtítulo. O H1 e a altura não mudam. Se o subtítulo não couber centrado, alinha à esquerda com o nome. Só vale nos perfis longos (`#av2`).
- **Conserto definitivo, se quiserem:** no Webflow, igualar a folga direita do H1 à esquerda. Aí o bloco da 1.0.55 não faz nada e pode sair. Conferir antes as outras páginas que usam a classe.

## Teste local
`node teste/teste.js`: página simulada, scripts reais, 3 perfis (nome maior e menor que o subtítulo), claro e escuro, 390, 500, 768, 1400 e 1920, estreitar e alargar, contraste, logo; e os textos dos cartões de 5 perfis nas 4 línguas. Nova: 0 falhas em 50. A antiga repete o desvio (63 px a 1400). O teste de `menu-logo-2026-12-26`, rodado com a 1.1.42: 0 falhas.
A primeira rodada acusou contraste 1,9 no texto dos cartões no escuro: era a página de teste, sem a cor do Webflow. No espelho o texto é cinza claro e legível; a cor foi imitada no teste.

## Não conferido
- Os arquivos novos no espelho. Ver lá Marcos e Waldemar a 1400 e a 500, claro e escuro.
- Safari e celular de verdade. O deslocamento usa `translate` (Safari 14.1 em diante); em navegador mais antigo o subtítulo fica como hoje.
- As traduções dos laços que não mudaram: comparei o sentido só em português.
- Espelho: 3 aberturas. Uma foi perdida num endereço errado (/explorers/marcos-palhares, página 404).
