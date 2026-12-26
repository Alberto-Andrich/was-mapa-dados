# Páginas escondidas que ainda abrem (26/12/2026)
Conferido no navegador da nuvem, por amostra, em português e já dentro do portal. Nada foi enviado, preenchido nem mudado. A proposta **não está aplicada**.

## O que foi visto
"Mapa do site" é o que o porteiro fará depois da abertura, lido no código (`SEM_MAPA`, `limpaSitemap`). O menu é `v1/menu/menu-3.62.js`; o rodapé é o que apareceu nas páginas. Nenhum dos endereços que abrem está em um ou outro.

| Endereço | Abre? | O que aparece | Mapa do site |
|---|---|---|---|
| /departamentos/editorial (31 iguais) | **ABRE** | Só "Página em construção..." | fora |
| /especialidades-do-staff/web-design (43 iguais) | **ABRE** | Texto de modelo do Webflow em inglês ("What's a Rich Text element?") e "Página em construção..." | fora |
| /product/handmade-steel-bike (6 produtos no mapa antigo) | **ABRE** | Produto de teste, R$ 16,15, texto em latim, "Adicionar ao Carrinho" | fora |
| /checkout | **ABRE** | Pede e-mail, **CPF** e endereço; "Pagar com Boleto"; "Finalizar compra" | fora |
| /paypal-checkout | **ABRE** | Modelo em inglês, US$ 0, "Place Order" | fora |
| /order-confirmation | **ABRE** | Pedido vazio, em inglês | fora |
| /contact/members-area/submit-photo-gallery | **ABRE** | Formulário com nome, e-mail, 8 envios de arquivo e autorização de uso | **não é retirado** |
| /contact/members-area/register-contributor | **ABRE** | Formulário com nome, e-mail, celular, biografia e fotos | **não é retirado** |
| /site-styles/rte-entrevista | **ABRE** | Folha de estilos do Webflow, com link para o UOL | fora |
| /reframe | **ABRE** | "Ferramenta interna. Esta página só funciona no espelho", com o endereço do espelho | fora |
| /em-breve-k7x27 | **ABRE** | O teaser antigo, com contagem, "Avise-me" e a chamada da reportagem Huni Kuin, que está fora do ar | fora |
| /promocoes/plano-smart-da-was-copy | não | Página 404 da WAS | não existe |
| /e-commerce/was-store | não | Página 404 da WAS | não existe |
| /photo-sheet-internal, /places-data | não | Página 404 da WAS | fora |
| /waslives/observando-baleias-parte-1 | desvia | Para o Histórico, "WAS inova com lives" | fora |
| /historias/caiaque-vs-lava | desvia | Para "Uma foto, uma história"; o cartão dela não aparece na lista | fora |
| /conteudo-geral/expedicoes-culturais-marrakech | desvia | Para a página inicial (em inglês, pela língua do visitante) | fora |
| /search?query=lava | abre, certo | A busca nova; ainda dizia "Carregando a busca…" quando foi lida | fora |

A página 404 da WAS está boa: título, busca já preenchida e seis caminhos.

**noindex:** com o link de entrada, o porteiro põe noindex em tudo, então a visita não diz como fica depois. Lido no código: após a abertura, ele **não** põe noindex em nenhuma das páginas que abrem acima. Se o Webflow põe na própria página, não deu para ver.

## Proposta: fechar no porteiro
Prioridade: 1) loja e checkout (pede CPF sem haver loja); 2) formulários da área restrita; 3) departamentos, especialidades, estilos, ferramenta e teaser antigo.

**Decisão do Alberto:** se ainda usa os formulários de /contact/members-area com colaboradores, tirar a terceira linha da lista. Dois deles (register-member e register-benefit-company) já são desviados hoje.

Em `worker/porteiro.js`, antes de `const caminho = u =>`:
```js
// 26/12/2026: páginas de modelo, de teste e formulários antigos que ainda abriam.
const FECHADAS = [
  [/^(?:product|category|checkout|paypal-checkout|order-confirmation|site-styles|reframe|em-breve-[a-z0-9]+)(?:\/|$)/, ''],
  [/^(?:departamentos|especialidades-do-staff)(?:\/|$)/, '/about/who-we-are'],
  [/^(?:contact\/members-area|contato\/area-restrita)(?:\/|$)/, '/contact/send-a-message'],
];
const semFechadas = p => rede(() => { const m = p.match(/^(\/(?:en|es|fr))?\/(.+)$/); if (!m) return null; for (const [re, para] of FECHADAS) if (re.test(m[2])) return vai((m[1] || '') + para || '/', 302, { 'cache-control': 'no-store' }); return null; }, null);
```
E três trocas no mesmo arquivo:
- nas duas listas de desvios (depois da abertura e com o link de entrada): `|| semVelhos(p)` vira `|| semFechadas(p) || semVelhos(p)`;
- em `limpaSitemap`: `!!semVelhos(p)` vira `!!semVelhos(p) || !!semFechadas(p)`.

Desfazer: apagar a linha da lista `FECHADAS`. O desvio é 302, provisório.
Alcance: o porteiro só cobre o endereço oficial. No espelho do Webflow as páginas continuam abrindo.

## Testes
Rodados numa cópia em /tmp, sem tocar em `worker/`: `MF=/tmp/mf bash ferramentas/seo-2026-12-26/testes/roda.sh`.
- **Antes da proposta, o conjunto já termina em "HOUVE FALHA"**: ele espera 1 diferença entre o porteiro no ar e a cópia, e os dois arquivos hoje são iguais.
- Com a proposta, aparecem só duas mudanças, ambas esperadas:
  - `ferramentas/robos/teste_antes_depois.mjs`: 600 diferenças, que são 75 páginas fechadas x 4 línguas x 2 modos. Passar os endereços fechados na expressão do que pode mudar.
  - `ferramentas/seo-2026-12-26/testes/seo_teste.mjs`, linha 62: usa /en/departamentos/editorial como página aberta. Tirar esse endereço da lista.
- Os demais (cópia na borda, H1, decisões, teaser, língua, fichas, segunda e terceira leitura) deram o mesmo resultado de antes.
- Ensaio direto da regra: 11 endereços a fechar desviam para o lugar certo; busca, contato, Quem somos e entrada seguem abertos; nenhum dos 7.820 endereços do índice da busca (1.955 x 4) é atingido.

## Não conferido
- As outras páginas de cada tipo, e as versões em inglês, espanhol e francês: foi uma amostra.
- /category, /videos, /planos-de-associacao, /elementos, /categorias-do-staff, /content/blog e /401. Vídeos e planos têm desvio no código; os outros só foram vistos no repositório.
- Se Quem somos ou as fichas da equipe têm link para departamentos e especialidades. Com a proposta, esses links cairiam em Quem somos.
- Se o carrinho conclui uma compra: nada foi clicado.
- O resultado da busca e o mapa do site de verdade depois da abertura.
- Limite de páginas: 25 contadas, com 5 de um lote interrompido que pode ter sido aberto ou não. /reframe e /em-breve-k7x27 estavam nele e foram abertas de novo.
