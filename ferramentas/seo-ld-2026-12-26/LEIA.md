# Dados estruturados (JSON-LD) das páginas fixas: conserto no porteiro (26/12/2026)
**Proposta pronta e testada. Nada foi aplicado em `worker/`.**

## O que está errado
Levantamento de 26/12 (74 páginas fixas, língua principal; a Rota Polar não está nele e já foi corrigida no Webflow):

| | Páginas |
|---|---|
| Sem JSON-LD na página | 36 |
| Com JSON-LD | 38 |
| com endereço antigo do site (`/mundo-was/`, `/sobre-a-was/`) | 32 |
| com o endereço do espelho (`was-mirror.webflow.io/conteudo/mapas`, em /content/maps) | 1 |
| com o domínio sem www | 13 |
| marcadas só como pt-BR, com texto em português | 38 (todas) |

"Sem JSON-LD" vale para o campo próprio do Webflow; um bloco escrito num código embutido da página não aparece no levantamento.
As 38 em en, es e fr repetem o português (114 endereços). Havia também 29 links para páginas de parques que não existem mais, e 12 páginas com o passo "Mundo WAS" na trilha, um endereço sem página.

## O que o porteiro já fazia
Só tirava o Facebook antigo do JSON-LD (`limpaLd`) e punha o `canonical` quando faltava. Endereço antigo e língua não eram tratados.

## O que passa a fazer, só em /world/*, /about/*, /content/* e /radar
1. **Nas 4 línguas:** endereço antigo vira o atual, no destino final (regras 301 do Webflow e a lista dos parques), sempre com www. Endereço que não está na tabela fica como veio. Sai o passo "Mundo WAS".
2. **Em en, es e fr**, só se o bloco ainda estiver marcado como português: título, descrição e língua da própria página; links com /en, /es ou /fr; nomes soltos traduzidos (`LD_NOMES`); saem as palavras-chave e os nomes em português dentro de listas (fica o endereço). Em /content/maps sai a lista dos 14 mapas, que só tinha nomes em português.
3. **World by Land:** 301 mil vira 302 mil km no JSON-LD, nas 4 línguas.

Bloco já certo, como o da Rota Polar, não muda. JSON inválido sai como veio. Páginas do CMS não passam por aqui.

## Aplicar
O `worker/porteiro.js` mudou enquanto isto era feito. Por isso, **não copiar o `porteiro.js` desta pasta sem montar de novo**:
1. `node ferramentas/seo-ld-2026-12-26/monta.mjs` (parte do porteiro de hoje; para se um trecho tiver mudado)
2. `MF=/tmp/mf node ferramentas/seo-ld-2026-12-26/testes/ld_teste.mjs` tem de terminar em "falhou 0" (cerca de 1 minuto e meio)
3. `cp ferramentas/seo-ld-2026-12-26/porteiro.js worker/porteiro.js` e subir
4. Pelo link secreto, ver o código de /en/world/bats: `"inLanguage":"en"` e o título em inglês. Se ainda disser `pt-BR`, o Webflow escreve o JSON-LD antes do `<title>`: os endereços ficam certos, mas o texto não é trocado.

### A troca exata (o que o `monta.mjs` faz)
- Antes de `const limpaLd = () =>`: entra o `bloco.js` inteiro.
- `const limpaLd = () =>` vira `const limpaLd = ld =>`
- `const n = b; b = ''; c.replace(new RegExp(FQ, 'i').test(n) ? ldSemFace(n) : n, { html: true });` vira
  `const n = b, s = new RegExp(FQ, 'i').test(n) ? ldSemFace(n) : n; b = ''; c.replace(ld ? ld.arruma(s) : s, { html: true });`
- Em `completa`, `return new HTMLRewriter()` antes de `.on('link[rel="canonical"]'` vira `const ld = ldDaPagina(url);` e `return comLd(new HTMLRewriter(), ld)`
- `limpaLd())` vira `limpaLd(ld))`

## Desfazer
Rápido: `const LD_FIXAS = null;` em `worker/porteiro.js` e subir. Completo: voltar o porteiro anterior pelo git.

## Limites
- O título e a descrição **visíveis no Google** de World by Land vêm do Webflow, não daqui. No índice da busca ainda dizem 301 mil km nas 4 línguas: trocar lá.
- O texto em português do JSON-LD não foi reescrito (fora o 302 mil). O do Mapa da aventura diz "mais de 6 mil" parques, como a descrição da página.
- Quando o Webflow ganhar JSON-LD próprio por língua, este conserto deixa de agir sozinho naquela página.
- `testes/ld-de-hoje.json` é a cópia dos 38 blocos de hoje (serve também de backup).
