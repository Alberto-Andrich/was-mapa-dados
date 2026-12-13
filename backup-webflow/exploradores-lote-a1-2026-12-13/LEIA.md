# Lote A1 de Grandes exploradores (13/12/2026)

Coleção: Grandes exploradores (6b0837c0a87db1ef502abe95). Só o espelho was-mirror.webflow.io foi publicado; o site oficial não foi tocado.

## Perfis criados (PT, EN, ES e FR)
| Explorador | Slug | Item id | Categoria |
|---|---|---|---|
| James Weddell | james-weddell | 6b1ee2e6ba86a386071371ce | Polos |
| Theodore Roosevelt | theodore-roosevelt | 6b1ee3ebb4379c287c356202 | Sertão e povos indígenas |
| Aimé Bonpland | aime-bonpland | 6b1ee539c854890e51b824f3 | Ciência |
| Hjalmar Johansen | hjalmar-johansen | 6b1ee8189558554e0a53528e | Polos (criado 18:46–18:50Z; payload final em final/) |

Horários, ids de fotos e ícones: ver progresso.md. Textos enviados: pasta payload/.

## Ainda NÃO criados (payloads prontos em payload/)
- buzz-aldrin (Espaço e estratosfera; ícone perereca-globo; foto 6b1ee1c54c22920a9afbb2f2)

## Destinos alterados (só o campo exploradores-que-passaram-por-aqui, locale PT)
- panama-canal (6b097e9384c76d636ba9f2bc): + Roosevelt. Backup: panama-canal-pt-antes.json
- pantanal-matogrossense-national-park (6b085446f3f3bb23434f38e3): + Roosevelt. Backup: pantanal-matogrossense-national-park-pt-antes.json
- antarctic-peninsula: NÃO alterado (Weddell não chegou à península). Backup guardado por precaução.

## Como desfazer
- Perfil: no CMS, marcar o item como rascunho (isDraft true) ou despublicar e publicar o espelho. Nunca apagar.
- Destinos: regravar o campo exploradores-que-passaram-por-aqui com a lista do backup *-pt-antes.json e publicar o espelho.
- Workflow fotos-capas: voltar timeout-minutes de 90 para 20 (commit aa711ca).

## Buzz Aldrin (13/12, 15h48–15h51, Brasília)
- Item 6b1ee8704d8162bf8033ec7f, criado em PT/EN/ES/FR com isDraft false. Categoria Espaço e estratosfera. Ícone perereca-globo (fileId 6b1edd8e60a1d8f8ab31908b). Foto-principal hospedada no fileId 6b1ee8704d8162bf8033ec7a.
- Antes de publicar, conferido que ele estava vivo: em abril de 2026 assistiu ao lançamento da Artemis II. O texto não diz que ele é o astronauta mais velho vivo.
- Ligações nos Perrengues (campo exploradores-ligados, que estava vazio):
  - slocum-carpet-tacks (6b1ee40bc9fcd05935684686) → Joshua Slocum (6b1ee6060c40ff8c33c537a9);
  - gago-coutinho-three-planes (6b1ee46d2e6bf904e6d52093) → Gago Coutinho (6b1ee76ce6d471717303d698) e Sacadura Cabral (6b1ee7659558554e0a53140f).
- O perfil de Neil Armstrong não recebeu link para Aldrin: seria preciso regravar o corpo dele. Aldrin já liga para Armstrong.
- Como desfazer: marcar o item 6b1ee8704d8162bf8033ec7f como rascunho nas 4 línguas; nos 2 perrengues, voltar exploradores-ligados para vazio; publicar só o espelho.
