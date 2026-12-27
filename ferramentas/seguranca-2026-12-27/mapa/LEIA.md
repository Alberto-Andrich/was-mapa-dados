# Ficha do Kīlauea no Mapa da aventura: borda fechada e gás (27/12/2026)
Separado das filas do CMS. Nada foi copiado para `v1/`. Gerador: `gerar.py`. Somas: `somas.json`.

| Em `v1-novos/` | Base | Muda |
|---|---|---|
| `mapa-aventura/mapa-vulcoes-v5.json` | v4 | só o campo `fazer` do Kīlauea |
| `i18n/dados-v9-{en,es,fr}.json` | v8 | entra a frase nova. A antiga fica, e voltam 4 frases que a v8 tirou, para servir também aos mini-mapas |
| `mapa-aventura/mapa-aventura-v113.js` | v112 | 2 endereços; código igual |

## Quem aponta para as versões antigas
| Script mais novo em `v1/` | Vulcões | Dicionário | Página |
|---|---|---|---|
| `mapa-aventura-v112.js` | v4 | dados-v8 | Mapa da aventura (`6b072e4ec1da4130bfc80325`), rodapé |
| `mini-mapa-v149.js` | v4 | dados-v6 | modelo dos exploradores |
| `mini-mapa-destinos-v93.js` | v4 | dados-v6 | modelo dos guias, com a página do Kīlauea |
| `mini-mapa-reportagens-v8.js` | v4 | dados-v6 | reportagens |
| `mini-mapa-expedicoes-v2.js` | v4 | dados-v6 | expedições |
| `mini-mapa-aventureiros-v9.js` | v2, no Webflow | dados sem número | aventureiros: já estava atrás das outras; não mexi |

O nome da página dos mini-mapas vem do nome do arquivo. Não abri o Webflow para ver qual versão está no ar.

## Aplicar
1. Copiar `v1-novos/` para `v1/`, enviar e esperar 200 nos 4 `.json`.
2. No rodapé do Mapa da aventura, trocar o número para `mapa-aventura-v113.js`. Se a página não estiver na v112, ver antes o que a v112 traz.
3. **Mini-mapas:** `python3 -B gerar.py --minis` cria os 4 (uns 9,5 MB), sempre a versão mais nova de `v1/` + 1. Atenção: `ferramentas/exploradores-16-2026-12-27/` já tem um `mini-mapa-v150.js` a caminho. Esperar ele entrar em `v1/` e só então gerar. Testei a geração e a sintaxe; não deixei os arquivos.

**Desfazer:** voltar o número no rodapé. Nenhum arquivo antigo mudou.
**Testes:** diferença dos dados (só o Kīlauea), sintaxe dos scripts. Não abri o mapa na tela.
