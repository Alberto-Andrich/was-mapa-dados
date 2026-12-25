# Textos alternativos (alt) das fotos da Home nas 4 línguas (25/12/2026)
Nada foi gravado no Webflow, publicado nem enviado ao git.

## Quem traduz o quê
| Língua | Script | Dicionário servido |
|---|---|---|
| en, es | `waslegendas` 1.0.25 (registrado no site) | `i18n/legendas/home.json` (chave = hash do texto em português) |
| fr | `v1/site/home-fr-1.0.0.js` (rodapé da Home) | `v1/idiomas/home-fr.json` (chave = texto em português) |

O `waslegendas` também roda em francês, mas quase todas as entradas de `home.json` só têm inglês e espanhol.
`i18n/legendas/home.json` é servido pelo Worker, por isso não foi editado. O `waslegendas` também não mudou: ele roda no site inteiro, e a falta é só da Home.

## Arquivos novos
- `v1/site/home-fr-1.1.0.js`: em /fr lê `home-fr-2.json`; em /en e /es traduz os alts que faltavam. Em português não faz nada.
- `v1/idiomas/home-fr-2.json`: igual ao `home-fr.json`, mais 4 alts.
- `v1/idiomas/home-alt-en-es-1.json`: 22 alts em inglês e espanhol.

## Imagens da Home (20 no backup de 25/12)
"ok" = já tinha tradução. "NOVA" = escrita agora.

| Id do elemento | Alt em português | en | es | fr |
|---|---|---|---|---|
| 2311896c-a8a3-8e03-6c6b-f6070e584a47 | O Land Rover Defender sobre um rio congelado na Sibéria... | ok | ok | ok |
| 58c75c46-dfca-b8a6-4499-ef4d7b3b7939 | Floresta de dragoeiros de Firmihin | ok | ok | ok |
| f1900eb4-324f-a629-28d1-260a099f4ab9 | Planisfério de Cantino... | ok | ok | ok |
| 381cb45c-383e-a6b4-9b56-b7e59f962772 | Hidroavião Latécoère 28.3... | ok | ok | ok |
| 5d990e8d-2a54-6014-045d-e5bc245a5f7c | O Castelo de Chillon... | NOVA | NOVA | ok |
| 561e464d-6e9f-45f0-db7c-6d523b30dd4a | Gorila-das-montanhas... | ok | ok | ok |
| fd8b3aed-0a01-bd47-6f03-3ceae2b7e12c | Grupo de pinguins-imperadores... | ok | ok | ok |
| 994858e3-ea39-8777-5a55-39cb62e4d77a | Trenó de cães... | ok | ok | ok |
| 6c87cf12-8ac6-e59e-5657-0c30c275b976 | O Kilimanjaro com o topo nevado... | ok | ok | ok |
| 5671c8e0-6d78-0505-1040-a864b2bcdbc9 | O cume nevado do Aconcágua... | NOVA | NOVA | ok |
| bc151404-528a-89ea-1b07-35660dd9384b | Fonte de lava vermelha... Etna | ok | ok | ok |
| 74e5d6a9-554b-f712-c729-047664711a66 | O casco do Thistlegorm... (texto antigo) | ok | ok | ok |
| o mesmo | O convés do Thistlegorm... (texto novo) | NOVA | NOVA | NOVA |
| 194cc701-3003-d21b-decf-3c260083b643 | Jardim de corais em Raja Ampat... | NOVA | NOVA | ok |
| 378de421-0253-6592-8afd-98023ada544f | Perereca-de-olhos-vermelhos... | NOVA | NOVA | ok |
| 752cfa2c-3430-af9a-69ff-dca22c98b47d | Raposa-voadora... | NOVA | NOVA | ok |
| b3825127-1200-f4a9-7f45-ad2b204c49e8 | O cânion do rio Jacaré... | ok | ok | NOVA |
| acb44a2f-7c33-716a-bdc7-8fe9b58c88e2 | Fotógrafo com uma lente Canon... (antigo e novo) | NOVA | NOVA | NOVA |
| e466b266-2cc9-351d-6ea0-491940a59916 | vazio (foto do bloco Destinos) | - | - | - |
| 1d7a0f87-56b6-510a-fcc7-c74fb6feef70 | vazio (foto do bloco Literatura recomendada) | - | - | - |
| 0aa37407-680e-4daf-a001-8b827079ea89 | vazio (foto do bloco Literatura recomendada) | - | - | - |

Também entraram em inglês e espanhol 14 retratos de exploradores que já estavam no dicionário francês da Home e não no `home.json` (Frank Wild, Joseph Banks, T. E. Lawrence, Auda abu Tayi, Faisal, Nasib al-Bakri, Vancouver, González Dávila, Vázquez de Coronado, von Frantzius, Gabb, Pittier, Beebe, Janzen).

## Aplicar, nesta ordem
1. Enviar ao git os 3 arquivos novos de `v1/` e esperar o PRONTO de `ferramentas/cms/espera-worker.sh`.
2. Home, página `64deae254b5dc28b31804160`, código do rodapé (footer). Ler e guardar o de hoje; trocar só esta linha (o `integrity` muda junto).

Antes:
```
<script id="was-home-fr-js" src="https://was-mapa-dados.albertoandrich.workers.dev/v1/site/home-fr-1.0.0.js" integrity="sha384-XFRvJhoV5Feg4r931LfXtsG3E22NivHugd6txyDYpjH5PHC4XJLtO7f7k12YeRbj" crossorigin="anonymous"></script>
```
Depois:
```
<script id="was-home-fr-js" src="https://was-mapa-dados.albertoandrich.workers.dev/v1/site/home-fr-1.1.0.js" integrity="sha384-T9LwCK308YalfdU+ekrXg3M4hf25mliM2S6nJh1owSbUI7LBDWdtrnUV599td354" crossorigin="anonymous"></script>
```
A linha "Antes" vem do backup de 21/12 (`backup-webflow/html-leve-2026-12-21/home/home-footer-depois.html`). Se a de hoje for diferente, parar e olhar.

3. Na mesma página, língua principal (português), trocar o alt de duas imagens. O texto tem de ser idêntico, porque é a chave da tradução:
   - `74e5d6a9-554b-f712-c729-047664711a66`: `O convés do Thistlegorm coberto de corais, com uma escada de ferro e peixes na água azul`
   - `acb44a2f-7c33-716a-bdc7-8fe9b58c88e2`: `Fotógrafo com uma lente Canon 200-400mm registrando pessoas em caiaques em um lago no Canadá.`
   Nas outras línguas essas duas imagens não aparecem no backup, sinal de que herdam o português. Confirmar depois da troca.
4. Publicar e conferir /en, /es e /fr: esperar uns 5 segundos e ler o alt do Aconcágua, da perereca e do Thistlegorm.

## Desfazer
Voltar a linha "Antes" no rodapé e os dois alts antigos:
- `O casco do Thistlegorm na água azul-clara, com um mergulhador ao lado`
- `Fotógrafo com uma lente Canon 200-400mm registrando pessoas em cqiaques em lago no Canadá.`

## Limite
A tradução entra na tela, por script. O HTML entregue em /en, /es e /fr continua com o alt em português, e é ele que lê quem não roda script. Para SEO, o melhor é gravar o alt traduzido em cada língua no próprio Webflow, se a API aceitar.
