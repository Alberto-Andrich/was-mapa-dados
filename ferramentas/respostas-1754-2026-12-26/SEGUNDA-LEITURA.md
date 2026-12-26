# Segunda leitura das filas de 26/12/2026 (17h49 e 17h54)
Nada foi gravado nem publicado. Este arquivo não repete nenhum dado retirado.

| Fila | Veredito | O que corrigi |
|---|---|---|
| Privada (16 itens, 40 trocas) | APROVADA, vai pela `respostas-1754-reservada.json` | Waldemar, 4 línguas: sem a frase sobre a casa, "a serra perto de Curitiba" ficava solta. Agora "uma serra", "a range", "una sierra", "une chaîne de montagnes" |
| `respostas-1754-aventureiros.json` (12 itens, 24 trocas) | APROVADA, só depois da reservada | Nenhum texto. A soma do corpo do Waldemar mudou nas 4 línguas por causa da correção acima |
| `respostas-1754-livros.json` (8 itens) | APROVADA, com conferência na tela | Nada |
| `respostas-1754-aventureiros-campos-antigos.json` (4 itens) | APROVADA, opcional | Nada |
| `nomes-de-filhos-2026-12-26.json` (4 itens, 8 campos) | Texto APROVADO; do jeito que estava, NÃO podia ser gravada | O `gravar.py` guardaria o texto anterior, com os nomes, no repositório público. Refeita no modo reservado, com o mesmo texto final |

## O que conferi
- As 4 línguas, troca por troca, dentro do parágrafo: sentido, gramática e igualdade entre as línguas.
- Etiquetas HTML e ids iguais, `ld+json` e `data-mm` válidos. `birthDate` só com o ano é data ISO 8601 aceita.
- Só mudam `corpo`, `texto-de-apresentacao`, `texto-de-apresentacao-rtf` e `telefone-para-informacoes`.
- Procurei os dados retirados nos outros campos dos mesmos perfis: nada.
- Procurei telefone no resto do texto dos dois livros: nada. O e-mail não é tocado.
- Everest: abri a página inteira da [Himalayan Database, EVER92308](https://himalayan-database.climbing-history.org/expedition/EVER92308/1992) em 26/12/2026. Michel Vincent, cidadania França, cume em 7/10/1992. Nenhum membro aparece como brasileiro. A frase e a fonte nos créditos estão certas.

## O modo reservado
Regras em `../cms/RESERVADA.md`. **Diferença em relação ao pedido:** não usei a soma do campo inteiro nem o tamanho do trecho. Testei: com o resto do texto público, a soma do campo inteiro entrega uma data em no máximo 365 tentativas. A fila leva a soma do texto já mascarado, que confere tudo em volta.
Com CMS de mentira e as filas reais, na ordem do `LEIA.md`: todas PODE GRAVAR, todas "igual", nenhum trecho retirado em fila, cópia ou registro. O resultado da reservada é idêntico ao da privada, em todos os campos. Fora de ordem, a trava recusa. As filas normais dão o mesmo registro, cópia e envio que na versão anterior do `gravar.py`.

## Não conferido
- O CMS de hoje: usei a última cópia mais as trocas já gravadas. O teste real e a trava dizem se bate.
- Que o Webflow esvazia um campo com `null`: não achei isso escrito na documentação. O `gravar.py` responde "igual" sem olhar campo `null`. Ler um item depois.
- A tela, nos dois temas.

## Fica em aberto
- Cópias, filas e notas antigas do repositório público ainda têm os dados retirados. Precisam entrar na limpeza de 27/12, arquivos de hoje e histórico.
- O mapa do perfil do Waldemar ainda conta o hábito dele (ver `LEIA.md`).
- O dia e o mês de nascimento do Waldemar continuam no perfil: a decisão não falou deles. Perguntar se vale o mesmo critério.
- A frase do Everest não diz por que Michel Vincent aparece ali. É o que foi decidido, mas quem não conhece a história pode estranhar.
