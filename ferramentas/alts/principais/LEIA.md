# Alt da foto principal dos 273 destinos (25/12/2026)
**Pronto: 273 de 273, em pt, en, es e fr. Nada disto está no ar.** Conferência humana: ver DUVIDAS.md.

## O que são os 273
Lista tirada da rota pública `/v1/cms/destinos-home-1.json?l=pt` em 25/12/2026 (a rota é montada na hora pelo Worker; `v1/cms` não existe como pasta) e cruzada com a tabela `FOTOW` de `v1/home/destinos-atlas-1.0.39.js`:
- **245 estão com o campo Foto principal vazio no CMS.** A home usa a foto do Worker, pela tabela `FOTOW`. Há descrição em português nessa tabela, mas em en, es e fr sai só o nome do lugar.
- **28 têm foto no CMS, sem alt** (Banff, Etosha, Yosemite, Lençóis Maranhenses...). Em alts.json são os que têm o campo `cms`.
- Outros 11 estão na tabela `FOTOW`, mas já têm foto e alt no CMS: ficam fora (256 - 11 + 28 = 273).
- **As 273 fotos estão no repositório** (245 em `v1/leves-h`, 28 em `v1/leves`). Nenhuma só no CDN do Webflow.

## alts.json
`{slug: {pt, en, es, fr, foto, cms?}}`. `foto` = arquivo olhado. `cms` = nome da foto no CMS, com os ids.
Português: média de 106 letras, máximo 128. As outras línguas passam às vezes de 125 (máximo: en 138, es 139, fr 147).
Todas as fotos foram vistas em folhas de contato. Nomes de lugar, pico e prédio vêm da legenda, do crédito ou do nome do arquivo no Commons. 41 textos dos guias foram mantidos como estavam; os outros foram encurtados, completados com o nome do lugar ou escritos do zero.

## Como entra (o alt vazio não aceita troca por texto)
`aplicar.mjs` gera cópias prontas numa pasta, sem tocar no repositório:
`node ferramentas/alts/principais/aplicar.mjs /tmp/saida`
1. `alts-destinos.js` (novo, vai para `worker/`; cerca de 47 KB comprimido): alt **pelo slug** e id da foto -> slug.
2. `index.js`: na lista da home, a ordem passa a ser alt do CMS, depois este, depois o nome. Só vale se o CMS não tem foto ou se a foto do CMS é a mesma descrita; foto trocada volta ao nome. A chave da cópia guardada vai de `c=2` para `c=3`.
3. `porteiro.js`: nas páginas do site, as 28 fotos do CMS recebem o alt **pelo id da foto**, só se o alt estiver vazio. O segundo id do nome do arquivo cobre cópias com outro primeiro id.
4. `destinos-atlas-1.0.40.js` (vai para `v1/home/`): usa o alt da lista também nas fotos da tabela `FOTOW`. **Sem este passo, 245 destinos continuam com o nome em en, es e fr.** Pede trocar o endereço no rodapé da Home no Webflow e publicar. Se a lista não chegar, fica como na 1.0.39.

Ordem: copiar 1, 2 e 3 para `worker/`; esperar o deploy; conferir a lista em `?l=fr`; só então pôr o 4 e trocar o rodapé.
Depois de copiar, incluir `'alts-destinos.js'` na lista de módulos dos testes que carregam o porteiro (por exemplo `ferramentas/alts/teste.mjs`), senão eles param.
Se `index.js`, `porteiro.js` ou o atlas mudarem antes, `aplicar.mjs` para com erro em vez de aplicar pela metade.

## Teste
`MF=/tmp/mf node ferramentas/alts/principais/teste.mjs` (antes, em /tmp/mf: `npm i miniflare@4 jsdom`). Resultado em 25/12/2026: tudo certo (dados, lista da home, páginas e script da home, nas 4 línguas; lista a tempo, atrasada e sem resposta).

## Se a foto de um destino mudar
Trocar o texto e `foto` em alts.json e rodar `aplicar.mjs`. O teste acusa quando a foto da tabela `FOTOW` não é mais a descrita.
