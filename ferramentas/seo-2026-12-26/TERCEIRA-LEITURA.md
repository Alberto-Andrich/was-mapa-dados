# Terceira leitura do porteiro (26/12/2026)
**PODE SUBIR.** O arquivo é `porteiro/porteiro.js`, montado de novo hoje. Nada foi aplicado: `worker/` e `v1/` não mudaram, e `worker/porteiro.js` segue igual a `porteiro/porteiro-antes.js`.

## O que mudei
1. **Ficha do fundador (`al-andrich`) fora de `SO_NOME`.** Ficam 157 fichas, 628 endereços nas 4 línguas. Ajustados `fichas-so-nome.txt`, o teste e o LEIA. Até ganhar texto, `fichas.mjs` a mostra em "sem texto e FORA da lista": é esperado.
2. **Rede de proteção.** As peças novas (língua da entrada, fichas, endereços antigos, cabeçalho da entrada) rodavam sem proteção: um erro nelas daria página de erro. Não achei pedido que cause esse erro, mas agora, se uma falhar, a página sai como hoje. Foi feito em `monta.mjs`, com a função `rede`.
3. **Teste novo, `testes/terceira_leitura.mjs`,** já incluído no `roda.sh`.

## O que procurei no diff
| Pergunta | Resposta |
|---|---|
| Abre o portal antes da hora? | Não. Data, chave e teaser são os mesmos. Sem o link secreto, 1 segundo e 1 milésimo antes, tudo sai igual a hoje. Exceção já conhecida: alguns leitores do Google e de assistentes de IA passam a ler `/` em português |
| Laço de desvio? | Não no porteiro. Só `/` desvia, e `/en`, `/es` e `/fr` não. Os destinos dos endereços antigos testados abrem direto e estão no índice |
| Cópia guardada na língua errada? | Não. O desvio vem antes da cópia e não é guardado. O Webflow não recebe a língua nem o país do visitante |
| noindex em página errada? | Não. Só nas 157 fichas, com resposta 200. As demais páginas do índice saem idênticas |
| `req.cf` ausente, nulo ou sem país? | Vale o inglês, sem erro. Robô e pedido sem língua continuam em português |

## Testes
- `testes/roda.sh`: TUDO CERTO.
- `terceira_leitura.mjs`: 96.662 de 96.662. São 51 endereços, com GET, HEAD, POST e OPTIONS, em 5 horas: 1 segundo e 1 milésimo antes, no instante exato, 1 milésimo e 1 segundo depois. Inclui barra dupla, maiúsculas, `%` solto, cookies estragados e repetidos, cabeçalhos vazios e enormes, resposta 304, 204, 302, 404 e 500 do Webflow.
- O mesmo teste compara com hoje uma versão com as peças novas quebradas de propósito. Contra o porteiro sem a rede, ele falha 7.128 vezes; com ela, nenhuma.
- `worker/index.js` com o porteiro novo, antes da abertura: 18 respostas com estado, destino e tamanho iguais aos de hoje.

## Processamento
O plano é o Workers Paid, assinado em 21/12 (`dossies/DECISOES-ALBERTO.md`). O limite padrão dele é [30 segundos de CPU por pedido](https://developers.cloudflare.com/workers/platform/limits/), e `wrangler.jsonc` não o reduz.

| Medida, nesta máquina | Hoje | Novo |
|---|---|---|
| Limpar o mapa do site, 8.480 endereços, 5,1 MB (CPU) | 8 a 10 ms | 15 a 17 ms |
| Página com 6.000 cartões (ida e volta) | cerca de 85 ms | cerca de 85 ms |
| Endereço de 15 mil barras (ida e volta) | 211 a 224 ms | 222 a 240 ms |

Se a conta voltasse ao plano grátis (10 ms), o mapa do site poderia falhar. O teaser não o usa.

## Não conferido, e o que olhar
- **Localize do Webflow:** o desvio automático por língua tem de estar desligado; as notas ainda o listam como "conferir antes". Só pode atrapalhar depois da abertura ou com o link secreto, não a contagem regressiva.
- Não abri o site, o Webflow nem a Cloudflare. O mapa do site foi simulado a partir do índice da busca. Os testes usam a data de compatibilidade 2026-08-01; a do site é 2026-11-01.
- As notas dizem que o menu 3.60 está no ar e que as 3 páginas antigas de teste não existem (25/12, 22h02).

**Logo depois de subir:** ver o teaser e a contagem nas 4 línguas (`ferramentas/cms/ver-oficial.sh`). **Desfazer:** voltar `porteiro/porteiro-antes.js`.
