# Ordem das línguas: inglês, português, espanhol, francês (28/12/2026)
Decisão do Alberto, 28/12. Vale no menu, nos textos e nas mensagens, e substitui a de 26/12, 22h36 (inglês, francês, espanhol, português).
**Nada foi aplicado.** `v1-novos/` tem 10 arquivos; `versoes.json`, as trocas exatas; `gerar.py` refaz tudo.

## A frase nova
| | Dentro de um texto | Lista curta |
|---|---|---|
| pt | em 4 idiomas: inglês, português, espanhol e francês | English · Português · Español · Français |
| en | in 4 languages: English, Portuguese, Spanish and French | (igual nas 4) |
| es | en 4 idiomas: inglés, portugués, español y francés | |
| fr | en 4 langues : anglais, portugais, espagnol et français | |

## O que muda
| Onde o visitante vê | Arquivo novo | Sai | Onde trocar |
|---|---|---|---|
| Menu: lista da barra e linha no pé da gaveta do celular | `menu/menu-3.69.js` | 3.68 | rodapé do site |
| Busca: dica com as 4 línguas e aviso "encontrado em" | `busca/wasbusca-1.1.6.js` | 1.1.5 | página /search `64deae254b5dc28b318042c8`, elemento `e0630471-5205-9c99-efa6-aa0dc807de28`, `src` |
| O que fazemos: frase em WAS History | `site/o-que-fazemos-1.1.1.js` | 1.1.0 | rodapé da página `64deae254b5dc28b318042a2` |
| Biblioteca, "Monte a sua coleção": caixas de língua | `literatura/busca-assunto-1.2.4.js` | 1.2.3 | script registrado `wasbuscaassunto`, página `64deae254b5dc28b3180426b` |
| Selos de língua dos livros (PT EN ES FR) | `site/wasidiomas-1.0.3.js` | 1.0.2 | rodapé da home `64deae254b5dc28b31804160` e da Biblioteca |
| Os mesmos selos, nos scripts que os chamam | `home/livros-home-1.0.6.js` | 1.0.5 | rodapé da home, id `was-livros-home-js` |
| | `livros/perfil-livros-1.0.9.js` | 1.0.8 | rodapé do modelo Aventureiros |
| | `livros/perfil-livros-explorador-1.0.6.js` | 1.0.5 | rodapé do modelo Grandes exploradores |
| | `livros/reportagem-livros-1.0.5.js` | 1.0.4 | script registrado `reportagemlivros` (Rota Polar) |
| | `biblioteca/bib-complemento-1.0.5.js` | 1.0.4 | script registrado `bibcomplemento` (Biblioteca) |

- O menu não tem bandeiras: mostra os nomes das línguas. Cada nome continua no endereço de antes.
- Nos selos, a língua original do livro continua em primeiro; depois vêm as 4 na ordem nova e as outras (alemão etc.).
- Na coleção continuam marcadas a língua da página e o inglês. A marcação dependia da posição na lista; agora depende da língua.

## Só no Webflow ou fora de v1/ (não mexi)
1. **Conhecendo a WAS**, aba Conteúdo, texto `72562666-997c-dbf6-028c-4d610fa44874`, 4 línguas: "Conteúdo próprio em 4 idiomas: português, inglês..." Trocar pela frase nova.
2. **O que fazemos**, texto antigo `cb7135d8-a2be-8d17-f889-791dd2cdca4c`, a mesma frase. Trocar também, mesmo que esteja escondido.
3. **Blocos "Para ler"** dos modelos Destinos (`6b0837c91c01a8c7356ac753`) e Grandes exploradores (`6b0837c0a87db1ef502abea0`): o último registro (25/12) diz que ainda chamam `wasidiomas-1.0.0` do CDN do Webflow, por um bloco que só muda no Designer. Enquanto isso, Destinos fica na ordem antiga, e em Exploradores vale o script que rodar primeiro.
4. **Menu antigo:** a classe `menu-languageicons` não aparece no repositório. O menu novo esconde `.menu-languagediv`, onde ela deve estar. Não conferi no Webflow.
5. **Convite da Brevo** (`ferramentas/brevo-2026-12-26/convite-exploradores/`, ainda não enviado): está em inglês, francês, espanhol, português. Mudar em `textos.py`, linhas 14, 69, 124 e 179, e rodar `gerar.py` de lá.
6. **Formulário das lives** (`ferramentas/formularios-colaboradores-2026-12-26/`, rascunho): a lista "Idioma da live" começa em português. Mudar em `textos.json` e `TEXTOS.md` antes de criar.

## Olhei e fica como está
- Página de espera (`teaser-3.1.22`, `worker/teaser-html.js`): já está na ordem nova.
- Painel de visitas: lista as línguas por número de visitas. O resto de `worker/` só tem ordem interna, hreflang e língua por país.
- Rodapé, /lives, "Ajude a melhorar", sugestões, aviso de cookies e 404: não listam línguas. Não achei "Outras línguas" nos perfis; o que há são os selos dos livros.
- Plantão: o código monta botões PT EN ES FR, mas não os põe na página.
- "Ler de graça" dos livros: mostra uma língua por vez.

**Como procurei:** na versão mais nova de cada arquivo de `v1/` e em `worker/`. Não abri o portal nem li o Webflow; o que cito dele vem dos backups. Um texto do CMS que liste as línguas pode ter escapado.

## Aplicar
1. Conferir no Webflow se a versão no ar é a da coluna "Sai". Pontos de dúvida:
   - `perfil-livros`: o último backup mostra 1.0.7. A 1.0.9 traz também a lista da 1.0.8 (Leonardo Papini).
   - `wasbuscaassunto`: comparar o arquivo que está no ar com `v1/literatura/busca-assunto-1.2.3.js`.
2. Ver se nenhum desses números foi usado em `v1/` nesse meio-tempo. Se foi, mudar em `gerar.py` e rodar de novo.
3. Copiar e enviar ao git, pela conversa principal: `cp -rn ferramentas/ordem-linguas-2026-12-28/v1-novos/. v1/`. Esperar `bash ferramentas/cms/espera-worker.sh` dizer PRONTO.
4. Guardar os rodapés atuais em `backup-webflow/` e trocar os números da tabela. Onde a linha tiver `integrity`, usar o de `versoes.json` (a do `wasidiomas` na home tem). Os 3 scripts registrados pedem versão nova registrada, com o endereço do Worker e o `integrity`.
5. Trocar **juntos**, na mesma publicação, `wasidiomas` e os 5 scripts que o chamam: o primeiro a rodar decide a ordem do selo.
6. Trocar os textos 1 e 2 da lista do Webflow.
7. Publicar o espelho e olhar, claro e escuro, computador e celular: home, um destino em /fr, /search, Biblioteca, O que fazemos e um perfil com livros. Depois, o oficial.
8. Para a mudança não se perder: em `ferramentas/o-que-fazemos-verbos-2026-12-27/`, pôr a frase nova em `textos.py` (linhas 35 a 38) e `VERSAO = '1.1.1'` em `gerar.py`.

**Outro menu pendente:** o crédito de revisão (`respostas-1632-2026-12-27/creditos-revisao/gera_menu.py`) parte do menu mais novo. Depois do 3.69 em `v1/`, rodar de novo; ele fará o 3.70.

## Desfazer
Voltar os números da coluna "Sai" (com o `integrity` antigo), os dois textos do Webflow e publicar. Os arquivos antigos continuam em `v1/`.

## Teste
`JSDOM=/tmp/jd/node_modules/jsdom node teste/teste.js` (precisa do pacote `jsdom`; sem rede e sem navegador). **50 certos, 0 falhas:**
- cada arquivo novo, com as trocas desfeitas, volta a ser o antigo letra por letra;
- menu: 5 tipos de página × 4 línguas, com e sem hreflang; cada nome no seu endereço, o resto do menu idêntico, o clique grava a língua certa;
- selos: 579 combinações em cada língua; caixas da coleção; frases de O que fazemos.

Na busca, o teste confere o texto e a função, não a página inteira. Não testado: a tela real, os dois temas e o celular.
