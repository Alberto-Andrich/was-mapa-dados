# Três guias de observação de fauna (29/12/2026)
Onças de Porto Jofre, chimpanzés de Gombe, lêmures de Andasibe. **Nada foi gravado no Webflow, publicado nem enviado ao GitHub.** Nenhum arquivo que já existia mudou.

| Arquivo | O que é |
|---|---|
| `porto-jofre-jaguars.json`, `gombe-chimpanzees.json`, `andasibe-indri-lemurs.json` | dados prontos, 4 línguas, com `__ID_slug__` no lugar do id |
| `categorias.json` | 16 gravações (4 categorias x 4 línguas) |
| `porto_jofre.py`, `gombe.py`, `andasibe.py`, `comum29.py` | os textos. Corrigir aqui, nunca no JSON |
| `textos/` | os 12 textos para ler (`ler.py` refaz) |
| `gerar.py` | gera, confere e aplica |
| `FONTES.md` | fontes, discordâncias, o que falta abrir, fotos |
| `lista-commons.txt`, `consultas-commons.txt`, `consultas-extra.txt` | fotos para o robô |

O molde é o de K'gari e dos guias de 27/12. Há seis seções a mais: Regras, O que levar, Povos, Exploradores (com links), Por perto e Perguntas. Usam só classes que o site já tem.

## Passos, na raiz do repositório
1. **Segunda leitura: feita em 29/12, ver `LEITURA.md`.** O roteiro era: por quem não escreveu, começar pelos itens "(b)" e "abrir a página e conferir" do `FONTES.md`, e pela segurança. Mudou algo? `python3 -B ferramentas/destinos/fauna-2026-12-29/gerar.py gerar` e depois `ler.py`. Tem de terminar em "TUDO CERTO".
2. **Licença das fotos.** Pôr `consultas-commons.txt` e `consultas-extra.txt` em `ferramentas/buscar-commons/consultas.txt` (ver antes se ninguém está usando) e rodar o "Buscar Commons". Depois: `gerar.py fotos ferramentas/buscar-commons/resultados.json`. Só seguir com "ok" em todas. Olhar cada miniatura e acertar alt e legenda. Nunca cortar a cabeça do animal.
   - **Gombe:** a capa é de Kibale, em Uganda, e a legenda diz isso. Se aparecer foto livre de Gombe, trocar. O guia está sem galeria: pôr fotos em `D['galeria']`.
   - **Andasibe:** se a foto do indri falhar na licença ou tiver menos de 1600 px, escolher outra da categoria. Não usar camaleão na capa.
3. **Baixar as fotos:** acrescentar `lista-commons.txt` a `ferramentas/fotos-leves/commons-capas-2.txt`, sem repetir linhas. O robô grava 800 e 1600 px em `v1/leves-h`. O campo de imagem do CMS fica vazio.
4. **Criar os itens** na coleção Destinos com `criar-itens.json` (rascunho, 4 línguas). Copiar `ids-vazio.json` para `ids.json` e preencher.
5. `gerar.py ids ferramentas/destinos/fauna-2026-12-29/ids.json`. Grava as filas `destinos-fauna-2026-12-29-1.json` (12) e `-categorias.json` (16), e registra em alerta, atlas e gerador.
6. **Gravar os guias:** `ferramentas/cms/dispara.sh destinos-fauna-2026-12-29-1.json fim`. Esperado: 12 vezes "conferido igual".
7. **Categorias, depois dos guias.** A fila substitui a lista inteira. Rodar "CMS gravar" em teste e `gerar.py categorias <cópia>`. Só gravar com "PODE GRAVAR".
   Categorias: Parques e Vida selvagem nos três; Cachoeiras e rios em Porto Jofre; Trilhas em Gombe e Andasibe.
8. **Espelho:** ver as três páginas em claro e escuro, no celular e no computador, nas 4 línguas. Olhar o menu de 14 links, os cartões de exploradores e o aviso "Antes de ir". Depois, publicar.
9. Rodar as rotinas de mapa, índice da busca, totais e "Quando ir". Colar `entradas.txt` no alto do `ENTRADAS-NO-SITE.md`.
10. **Ligar de volta:** pôr link para os novos em Bwindi, Pantanal, Tsingy e nos perfis de Jane Goodall, Florence e Ida Pfeiffer.

## Validação rodada em 29/12
- `gerar.py gerar` e `conferir`: 3 guias, 12 textos, "TUDO CERTO" (campos, línguas, HTML, links internos no índice, travessões, tamanho, fundos alternados, pelo menos 3 exploradores com link).
- `gerar.py ids` numa cópia, com ids e fotos de mentira: filas de 12 e 16, sem marcador.
- **Não rodado:** `fotos` (sem acesso ao Commons) e `categorias` (precisa da cópia do CMS). Nenhuma página foi vista desenhada.

## Reler com data
| Quando | O quê |
|---|---|
| No dia de publicar | ebola (ECDC, próxima atualização em 07/01/2027), entrada em Madagascar para quem passa por Nairóbi, avisos dos três países |
| 01/01/2027 | visto de Madagascar: ver se o visto eletrônico e o da chegada subiram |
| janeiro de 2027 | entrada dos parques de Madagascar: o aumento está suspenso desde 10/11/2026 |
| janeiro de 2027 | novas regras do Parque Estadual Encontro das Águas, em preparo pela Sema |
| 05/01/2027 | ruas de Antananarivo |
| março de 2027 | hospedagem de Gombe |
| 01/07/2027 | tarifa da Tanapa |

## Quarto guia
Orangotangos do Kinabatangan: não escrito. Pesquisa feita: EUA nível 1 para a Malásia (22/02/2026) e nível 2 nas ilhas e no mar do leste de Sabah; o Reino Unido desaconselha as ilhas de Sandakan a Tawau, mas não o continente. Um hotel de Sukau suspendeu parte dos serviços em 23/04/2026: conferir. Faltam número de orangotangos no rio, regra oficial de distância e fotos. Links possíveis: Alfred Russel Wallace, Ali, Ida Pfeiffer.

## Desfazer
Antes de publicar: apagar os rascunhos e as duas filas. Depois: despublicar, gravar de volta a cópia das categorias e voltar a versão do atlas.
