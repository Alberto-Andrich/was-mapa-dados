# "Conservar não é preservar: seis palavras que a gente confunde"
Página `/world/conservation-and-preservation`, igual nas 4 línguas. Mesmo esquema de "As grandes extinções".

| Arquivo | O que é |
|---|---|
| `TEXTO-{PT,EN,ES,FR}.md` | o texto. `[palavras](#id)` aponta para `fontes.json` |
| `montagem/montar.py` | gera `publicar/`, `FOTOS.txt`, `lista-commons.txt` e `criar-pagina.json` |
| `montagem/rotulos.py` | ícone, data, SEO, fotos, mapa, "Leia também" |
| `montagem/info.py`, `info_dados.py` | a tabela das 12 categorias, o quadro das seis palavras e o teste. Sem script: tabela, lista e `<details>` |
| `montagem/ouro_dados.py` | "Quem esteve lá" e "Lugares desta história" |
| `montagem/olha.py`, `previa.py` | testes na tela; prévia num arquivo só |

1. Fotos: as 9 já estão em `v1/`. Foto nova: nome em `rotulos.py` e, para o robô, em `ferramentas/fotos-leves/commons-capas-2.txt`.
2. Pôr a data do dia em `DATA` e `DIA` (`rotulos.py`), rodar `montar.py` (OK nas 4 línguas, nenhum AVISO) e copiar `publicar/*` para `v1/reportagens/conservar-preservar/`. Depois de publicado, não reescrever: mudar `VER` em `montar.py` e `olha.py`.
3. Página no Webflow com `montagem/criar-pagina.json`; linha em `CORPOS`, em `worker/corpos.js`.
4. Ícone: `v1/icones-cabecalho/maos-com-planta-1.svg`. O css da página o põe no quadrado vermelho.

Desfazer: página em rascunho e tirar a linha de `CORPOS`.
