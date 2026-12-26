# Lote 7: autores e ficha de Alvanir (26/12/2026)
**Estado:** 18 autores e a ficha lidos nas 4 línguas. Nada gravado. **Falta a segunda leitura** (`MUDANCAS.md`).

| Arquivo | O que é |
|---|---|
| `../../cms/fila/autores-lote7-2026-12-26.json` | 10 itens-língua de 8 autores, com id |
| `autores-SEM-ID.json` | 21 itens-língua de 9 autores. O id não existe no repositório: não rodar |
| `alvanir-ficha-SEM-ID.json` | a ficha nas 4 línguas (campo `apresentacao-curta`, 150 a 200 letras). Também sem id |
| `trocas.py`, `monta.py` | trocas e montagem |

## Falta fazer
1. Ler os ids no CMS (só leitura): coleção `64deae254b5dc28b318043d1`, slugs allan-piccinin, beto-pandiani, entre-trilhas-e-aventuras, fernando-barros, fred-furtado, marlon-macarini, rapha-raine, ruver-bandeira, sanner-moraes; coleção `64deae254b5dc28b318042a4`, slug alvanir-jornada-oliveira.
2. Salvar em `ids.json`: `{"allan-piccinin": "...", ..., "ficha-alvanir": "..."}` e rodar `python3 -B monta.py ids.json`. As filas saem completas, inclusive `alvanir-ficha-2026-12-26.json`.
3. `gravar.py` em teste, `ferramentas/uma-foto/confere_trava.py`, e gravar só com PODE GRAVAR.

## Atenção
- Só 5 autores têm cópia crua do CMS. Para os outros 13 e a ficha, o "antes" é o texto do índice da busca (26/12, 14h11 UTC), que troca quebra de linha por espaço. Se a trava recusar um deles, conferir isso antes de tudo.
- Rodar `monta.py` antes de gravar. Depois de o índice da busca ser refeito com os textos novos, ele para com erro, de propósito.
- 400 letras é um limite prudente (o texto mais longo de hoje tem 396). O limite real do campo não foi visto.
- Ficha: que o texto esteja em `apresentacao-curta` vem de `decisoes-2026-12-26/LEIA-2.md`. Outros campos da ficha (função, apresentação longa) não têm cópia aqui e podem estar em português também.
- O nome do casal Roy e Michelle muda em inglês ("and") e espanhol ("y"). O título da página vem desse campo.
