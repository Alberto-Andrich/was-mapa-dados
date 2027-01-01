# "Everest sem oxigênio: quem repetiu Messner e Habeler"
Página `/world/everest-without-oxygen`, igual nas 4 línguas. Mesmo esquema de "As grandes extinções".

| Arquivo | O que é |
|---|---|
| `TEXTO-{PT,EN,ES,FR}.md` | o texto. `[palavras](#id)` aponta para `fontes.json` |
| `montagem/montar.py` | gera `publicar/`, `FOTOS.txt`, `lista-commons.txt` e `criar-pagina.json` |
| `montagem/rotulos.py` | ícone, data, SEO, fotos, mapa, "Leia também". Legendas em `fotos.json` |
| `montagem/info.py`, `meses.json` | o gráfico dos meses, que é uma tabela de verdade |
| `montagem/ouro_dados.py` | "Quem esteve lá" e "Lugares desta história" |
| `montagem/olha.py`, `previa.py` | testes na tela; prévia num arquivo só |

1. Fotos: `lista-commons.txt` vai para `ferramentas/fotos-leves/commons-capas-2.txt`. Esperar `-1600` e `-800` em `v1/leves-h`. A da abertura é obrigatória.
2. A foto de 1924 é recortada pelo `montar.py` (`RECORTE_NORTON`, em `rotulos.py`): sai `foto-norton-*.webp`.
3. Pôr a data do dia em `DATA` e `DIA`, rodar `montar.py` (OK nas 4 línguas, nenhum AVISO) e copiar `publicar/*` para `v1/reportagens/everest-sem-oxigenio/`. Depois de publicado, não reescrever: mudar `VER` em `montar.py` e `olha.py`.
4. Ícone: `v1/icones-cabecalho/explorar-montanhas-1.svg`, já no portal. O css da página o põe no quadrado vermelho.
5. Página no Webflow com `montagem/criar-pagina.json`; linha em `CORPOS`, em `worker/corpos.js`.

Desfazer: página em rascunho e tirar a linha de `CORPOS`.
