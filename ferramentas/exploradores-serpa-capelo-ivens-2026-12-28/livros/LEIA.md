# Biblioteca: 3 livros (28/12/2026)

**Nada foi gravado no Webflow.** Nenhum dos três está no índice da busca. Conferir por slug na API antes de criar.
Modelo seguido: `ferramentas/livros/livros_lancamento_2026_12_24.py`, a leva mais recente que cria livros. As filas posteriores só alteram livros que já existem.

- `livros_africa_2026_12_28.py`: textos e conferência ("erros: nenhum"). Gera os dois arquivos abaixo.
- `livros-4-linguas.json`: fichas em pt, en, es, fr.
- `fila-modelo.json`: formato do `gravar.py`, com marcadores.

| Livro | Ler de graça (abertos em 28/12) | Imagem (Commons, domínio público, vista) |
|---|---|---|
| De Angola à contra-costa, 1886 | Internet Archive, [vol. 1](https://archive.org/details/deangolacontraco01cape) e [vol. 2](https://archive.org/details/deangolacontraco02cape) | capa original, página 1 do PDF `...(IA deangolacontrac02cape).pdf`. Tem etiqueta de código de barras à esquerda |
| De Benguela às terras de Iaca, 1881 | Internet Archive, [vol. 1](https://archive.org/details/debenguellasterr01cape) e [vol. 2](https://archive.org/details/debenguellasterr02cape) | folha de rosto, página 15 do PDF `De Benguella ás terras de Iácca (IA debenguellasterr01cape).pdf`. Tem carimbo do Smithsonian |
| Como eu atravessei a África, 1881 | Project Gutenberg, [vol. 1](https://www.gutenberg.org/ebooks/20508) e [vol. 2](https://www.gutenberg.org/ebooks/20783) | folha de rosto da edição **inglesa** de 1881, página 9 do PDF `How I crossed Africa... (IA howicrossedafric01serp).pdf`. Não achamos a portuguesa no Commons; o texto alternativo diz que é a inglesa |

## Antes de gravar
1. Trocar `ID:` pelos itens dos exploradores e dos livros, e `ORDEM` pela próxima ordem livre da estante Desertos e grandes travessias (`cbc2c6ded2213135bd532655de6e64ca`), lida na API.
2. Os três perfis têm de estar no ar, porque as fichas apontam para eles.
3. **Imagens:** são páginas de PDF, e o `commons.py` das fotos leves talvez não as aceite. Se não aceitar, salvar a página como imagem.
4. `tem-capa-do-livro` está `false`, como na leva de 24/12, cuja regra era nunca usar capa. Aqui a imagem é capa ou folha de rosto. Decidir se o campo muda.
5. O link de leitura está no fim de `analise`. Não achamos campo próprio para isso.
6. Não há ISBN: são edições do século XIX.

A Biblioteca Nacional de Portugal foi tentada (permalink 91104), mas a página abriu vazia e não entrou.
Edições em outras línguas, vistas em catálogo ou em folha de rosto na segunda leitura: inglês dos dois livros (Sampson Low, 1881 e 1882, tradução de Alfred Elwes); do de Serpa Pinto, também francês (Hachette, 1881), alemão (Hirt, 1881) e espanhol (F. Nacente, 1890, e Ediciones del Viento, ISBN 9788494788055).
