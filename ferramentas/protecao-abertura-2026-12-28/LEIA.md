# Proteção da abertura (28/12/2026)
Abertura: 31/12/2026, 20h59 de Brasília (23h59 UTC). **Nada foi aplicado:** são 3 remendos para `worker/`, no lugar dos remendos 1, 2 e 3 de `ferramentas/ensaio-abertura-2026-12-27/`. Não usar os antigos.

## O que faz
| Remendo | Muda | Efeito |
|---|---|---|
| `1-espera-e-chave` | `porteiro.js`, `index.js` | Página de espera da WAS no lugar do erro cru. Chave `WAS_SEGURAR`. Link secreto depois da hora leva à home |
| `2-copia-enquanto-refaz` | `porteiro.js` | Cópia vencida há menos de 1 hora sai na hora e é refeita por trás. Webflow mudo por 10 s conta como fora do ar; se a página chegar atrasada, fica guardada para a tentativa seguinte |
| `3-listas-api-cdn` | `index.js` | Listas da home e dos perfis pelo endereço com cópia do Webflow; se falhar, o de sempre |

O antigo remendo 4 (edital na busca) saiu: o edital já não está no índice.

## O que o visitante lê
Título: **Que bom que você veio!**
- Até 1º/1/2027: "Muita gente está chegando ao mesmo tempo para a inauguração do portal, e esta página não conseguiu abrir agora. Pode deixá-la aqui: ela tenta de novo sozinha."
- De 2/1/2027, 0h de Brasília, em diante: "Esta página não conseguiu abrir agora. Às vezes, muita gente chega ao mesmo tempo. Pode deixá-la aqui: ela tenta de novo sozinha."
- Com a chave ligada: "Estamos nos últimos ajustes. O portal da World Adventure Society abre assim que tudo estiver pronto…"

Inglês, português, espanhol e francês, conforme o endereço. Claro ou escuro conforme o aparelho, ou a escolha já feita no portal. Botão "Tentar agora".
Tenta de novo em 10 a 20 s, depois 20 a 40, 40 a 80, 80 a 160 e daí em diante 90 a 180, num segundo sorteado para cada pessoa.
Resposta 503, `Retry-After: 60`, `no-store`. **Sem `noindex`, de propósito:** são os endereços de verdade do portal. O Google [ignora o conteúdo de respostas 5xx](https://developers.google.com/search/docs/crawling-indexing/http-network-errors), e um `noindex` só traria risco.

## O que dispara
Só depois da abertura, e só quando a página **não tem cópia guardada** naquele ponto da Cloudflare:
1. o Webflow responde 429 ou qualquer erro 5xx;
2. o Webflow não responde, ou passa de 10 s (o prazo não vale para a busca e endereços com `?algo=`);
3. a chave `WAS_SEGURAR` está ligada (aqui, com cópia ou sem).

Não dispara com 404, com desvio, antes da hora nem pelo número de visitas: ninguém é barrado por lotação. O Worker não sabe se o Webflow falhou por excesso de gente ou por defeito dele; nos dois casos, até 1º/1, o texto fala da inauguração.
Não cobre: Cloudflare fora do ar, erro do próprio Worker, fotos que não carregam.

## Aplicar (na raiz do repositório)
```
P=ferramentas/protecao-abertura-2026-12-28/patches
for p in $P/*.patch; do git apply --check $p && git apply $p || break; done
git diff --stat -- worker     # só index.js e porteiro.js
```
Se algum não encaixar, `worker/` mudou: não forçar, refazer. Antes de publicar: `bash ferramentas/protecao-abertura-2026-12-28/testes/roda.sh` (rodar **antes** de aplicar; ele aplica numa cópia).
Melhor subir até 29/12, para sobrar tempo de prova.

## Conferir depois de publicar
1. As 4 entradas: teaser igual, código 200.
2. Pelo link secreto: a home e uma página de dentro abrem o portal.
3. `/v1/cms/destinos-home-1.json?l=en` responde 200, com itens (o endereço novo das listas não foi provado com o Webflow real).
4. A página de espera **não dá para ver no site antes da abertura**. Para olhar: `WORKER=<worker remendado> node testes/telas.mjs <pasta>`.
5. Depois da abertura: `curl -sI` numa página dá 200; `x-was-copia` diz `nova`, `guardada`, `refazendo` ou `socorro`.

**Chave `WAS_SEGURAR`:** Cloudflare > Workers & Pages > was-mapa-dados > Settings > Variables and Secrets > Add, tipo **Secret**, valor `1`, Deploy. Segura o portal na hora, ou o fecha depois; o link secreto continua mostrando o portal. Abrir de novo: apagar a chave e Deploy. **Conferir às 20h30 que ela não está ligada.**

## Desfazer
```
P=ferramentas/protecao-abertura-2026-12-28/patches
git apply -R $P/3-*.patch && git apply -R $P/2-*.patch && git apply -R $P/1-*.patch
```
Ou, no painel: Deployments > versão anterior > Rollback.

## Testes
O `seo_teste` dá 1 falha com e sem os remendos: ele espera fichas da equipe que já saíram do índice.
`testes/roda.sh` compara hoje x novo: os 5 do ensaio, `6_espera.mjs` (textos, línguas, datas, disparo, tentativas, multidão), `7_hoje_x_novo.mjs` (23.800 pedidos, um a um: só podem mudar os erros do Webflow e o link secreto depois da hora) e `telas` (Chrome, 5 tamanhos, claro e escuro).
Efeito do remendo 2: depois de publicar uma mudança, a primeira pessoa ainda pode ver a versão anterior da página; a seguinte vê a nova.
