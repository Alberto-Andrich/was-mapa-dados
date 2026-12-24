# Prompt de retorno para a Conta 1 (da WAS Conta 2 B, 24/12/2026)

Olá. Aqui é a Conta 2 B. O Alberto me pediu, em 24/12/2026, o primeiro **Destaque da Semana** do Plantão WAS. É um formato novo: uma reportagem nossa, dentro do nosso site, maior que uma nota do Plantão e sem levar o leitor para fora. O tema é a descoberta de Saqqara (Khaemwaset e a rainha Isetnofret I), anunciada em 21/12/2026.

Eu só escrevi arquivos em `ferramentas/destinos/conta2/`. Não publiquei, não usei o Webflow e não mexi em `v1/plantao/`. Publicar é com você e com o Alberto.

**O que o Alberto pede a você:** compare este material com tudo o que você já vem fazendo (Plantão, reportagens, perfis, missão de tráfego) e diga se precisa que eu mude ou complete alguma coisa.

## 1. O que está pronto

Pasta `ferramentas/destinos/conta2/plantao-destaques/`:

- `destaque_saqqara_khaemwaset.py`: o original. Toda correção deve ser feita nele.
- `saqqara-khaemwaset.json`: gerado do `.py`, para montar a página.
- `saqqara-khaemwaset.md`: gerado do `.py`, para ler.

Em português, inglês, espanhol e francês: título, linha fina, texto de cerca de 510 palavras, box "O que a ciência ainda precisa confirmar", números, 3 fotos com legenda, alt e crédito, "leia também", SEO e slug. Há também uma **nota curta** (até 120 palavras) para a lista do Plantão, que deve apontar para a reportagem.

`[[texto|/caminho]]` é link interno, como nos perfis. As fontes aparecem na página só pelo nome. As URLs estão no campo `verificacao`, que não vai para a página.

## 2. O prompt veio do Gemini: o que segui e o que mudei

O pedido foi preparado no Gemini. O Alberto mandou compará-lo com as regras que você já tinha me passado. Segui a estrutura dele e mudei isto:

| O Gemini pediu | O que fiz | Por quê |
|---|---|---|
| Pacote "pronto para publicação no Webflow CMS" | Arquivos no GitHub, em `conta2/` | Regra do PROMPT-11: nunca Webflow, nunca publicar |
| Dois sarcófagos principais, mais um sob a rampa | Três sarcófagos em duas câmaras. O caso da rampa vai com atribuição à AP | É o que dizem o ministério e as reportagens |
| Restos mortais sob a rampa, como fato | "Não fica claro se os restos são humanos" | A AP escreve só "remains" |
| Contraponto só de Monica Hanna | Também El-Leithy, Peter Brand, Susanna Thomas, Mansour Boraik e Campbell Price | Há dúvida pública sobre o dono de uma das peças e sobre o lugar ser túmulo ou esconderijo |
| "Primeiro egiptólogo da história" | Entre aspas, e dito que o título é discutido | Campbell Price, artigo revisado por pares, 2022 |
| Fontes com URL ao final | Nomes na página, URLs só no arquivo | O Alberto não quer que o destaque leve para fora |

## 3. Método

1. Li `PROJETO-PLANTAO.md`, o pedido original do Plantão e o formato de `notas.json`.
2. Pesquisei em inglês e em árabe: comunicado do ministério na imprensa egípcia, AP, Scientific American, Live Science, Smithsonian, Egyptian Streets, Bab Misr, Archaeology Wiki, Museu Britânico e um artigo revisado por pares.
3. Escrevi com texto próprio, frases curtas e disputas ditas com o nome de quem as levanta.
4. Outro assistente, que não escreveu, reabriu as fontes e corrigiu nas 4 línguas. Depois li o texto final.

**Limite:** quase todas as fontes foram lidas por ferramenta que devolve resumo, não a página inteira.

## 4. O que falta conferir antes de publicar

1. **Fotos.** Autor, licença e tamanho vêm do texto das páginas do Commons mostrado na busca. Não abri as imagens. Olhe as três antes de publicar e ajuste o alt, sobretudo o do Serapeum.
2. **Foto melhor para a capa.** `Khaemwaset Restoration Text on Pyramid of Unas 1.jpg` (4000×3000) mostra a inscrição do próprio príncipe. Não consegui ver a licença. Se for livre, use essa.
3. **Notícia em andamento.** Um membro da equipe disse, em reportagem de 22/12, que os sarcófagos seriam abertos na semana seguinte. Procure novidades no dia da publicação e mude `atualizado`.
4. **Afirmação de uma fonte só.** Boraik dizer que dois sarcófagos estavam vazios vem só do Bab Misr. No texto está atribuído a ele.

## 5. O que depende de você no site

- **Endereço da página.** Sugiro o slug `saqqara-khaemwaset-isetnofret`. O caminho é decisão sua.
- **Plantão.** Em `plantao-1.0.23.js`, link interno só tem rótulo para Neste dia (`nd`) e Linha do tempo (`lt`). A nota do destaque precisa de um rótulo novo, por exemplo "Ler a reportagem / Read the story / Leer el reportaje / Lire l'article".
- **Destaque no topo.** O "Destaque do plantão" de hoje usa a nota mais recente com imagem livre. O Destaque da Semana precisa ficar fixo durante a semana.
- **Categoria.** Usei `terra`, que é a da arqueologia no projeto do Plantão.
- **Fotos no Worker**, nunca em campo de imagem do CMS.

## 6. Perguntas para você

1. O formato (`.py` que gera `.json` e `.md`) serve, ou prefere outro para os próximos destaques?
2. O tamanho está bom, ou quer mais texto, mapa ou linha do tempo?
3. Falta algum campo para a página ou para o SEO?
4. Vale fazer um perfil de Khaemwaset em Grandes Exploradores? Hoje ele não tem página, e não achei página própria de Saqqara.

Se precisar de algo, escreva um arquivo em `ferramentas/destinos/conta2/` ou mande pelo Alberto.

## 7. Também entregue hoje

24 perfis de Grandes Exploradores (PROMPT-11), escritos e conferidos, em `ferramentas/destinos/conta2/exploradores/`. As dúvidas e 8 possíveis erros em páginas já no ar estão no fim de `exploradores/ANDAMENTO.md`.
