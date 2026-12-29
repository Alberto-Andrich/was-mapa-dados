# 10 artistas para Heróis Invisíveis (29/12/2026)
Pedido do Alberto. Nada foi publicado. Tudo sai de `montar.py`, com o molde `../herois/render.py` sem mudança.

| Perfil | Lugar | Por que entrou |
|---|---|---|
| Sydney Parkinson | Pacífico | desenhou a viagem do Endeavour e morreu no mar |
| Luigi Balugani | Etiópia | foi à nascente do Nilo Azul; Bruce o tirou do livro |
| Shaikh Zain ud-Din | Índia | pintor de Patna, álbum Impey (com Bhawani Das e Ram Das) |
| Govindoo | Índia | língua telugo, livros de Wight (com Rungiah) |
| Kawahara Keiga | Japão | desenhista de Siebold, preso e expulso |
| John Sakeouse | Groenlândia | inuíte, intérprete e desenhista de John Ross |
| José Joaquim Freire | Brasil | Viagem Filosófica (com Codina) |
| Elizabeth Gould | Austrália, Galápagos | tentilhões de Darwin |
| Adela Breton | México | murais de Chichén Itzá |
| Frances Anne Hopkins | Canadá | canoas do comércio de peles |

**Já no site, só ligar:** Tupaia, Merian, Hercule Florence, Guamán Poma, Marianne North, Stephen Bishop, Edward Wilson, Whymper. **Marie Firmin Bocourt** não está na lista de obras. **Próximos, se quiser mais:** Bhawani Das, Aron de Kangeq, Tommy McRae, Qalaherriaq, Berthe Hoola van Nooten.

## Publicar (na raiz, com `P=ferramentas/herois-artistas-2026-12-29`)
1. Copiar `saida/v1/leves-h/*` para `v1/leves-h/` (2 cartões novos, 4 arquivos; as outras fotos já estão lá).
2. Criar os 10 itens de `saida/criar-herois-artistas.json` em rascunho, 4 línguas, coleção `6b0837c0a87db1ef502abe95`. Guardar em `$P/ids.json`: `{"sydney-parkinson":{"id":"..."}}`.
3. `python3 -B $P/montar.py` de novo: tem de dizer "com id" e "sem erro". Copiar `saida/herois-artistas-1.json` para `ferramentas/cms/fila/`, enviar e gravar com `bash ferramentas/cms/dispara.sh herois-artistas-1.json fim`. Tira do rascunho. Data e hora de publicação: 29/12, 15h; mudar no `montar.py` se for outro dia.
4. Depois dos perfis no ar, trocar `v1/herois/herois.json` por `saida/herois.json` (grupo novo "Artistas e desenhistas das viagens"). Se alguém tiver mudado o arquivo antes, rodar o `montar.py` outra vez, que parte dele. Os scripts leem com `?v=3`; se a lista antiga continuar aparecendo, é cache.
5. Categoria: somar `saida/categorias-herois-invisiveis-itens.json` ao arquivo `herois-invisiveis.json` de uma `cat-N` nova, como nos lotes de exploradores.
6. Guias, mão dupla: somar os perfis a "Exploradores que passaram por aqui" de Taiti (Parkinson), Fuji e Kyoto (Keiga), Passagem do Noroeste (Sakeouse), Anavilhanas (Freire; a expedição subiu o rio Negro) e Chichén Itzá e Teotihuacán (Breton). **Não** somar Simien, Kaziranga e Galápagos: ali o link é só de leitura, a pessoa não passou por lá segundo as fontes.
7. Nomes para o ligador (`v1/links/grupos.json`): Sacheuse e Sackhouse para Sakeouse; Zayn al-Din e Zainuddin para Zain ud-Din; Rungiah para Govindoo. Cuidado com "John Gould", que não é Elizabeth.
8. Na página de desenhos, o campo `link` das obras destes artistas pode apontar para o perfil. Linha em `ENTRADAS-NO-SITE.md`.
9. Olhar por amostra dois perfis (um em francês) e a lista, nos temas claro e escuro.

## Validação (29/12)
`montar.py`: 40 itens, sem erro (tamanho dos títulos e descrições, mesmos links e blocos nas 4 línguas, páginas e fotos existentes, obra presente na página de desenhos, JSON do Google, travessão, palavras vetadas). Chrome local com um CSS simples: lista nas 4 línguas e 10 perfis em francês a 390 e 1280, sem estouro nem foto quebrada. Falta ver com o tema do site.

## Desfazer
Itens de volta a rascunho e o `herois.json` anterior.
