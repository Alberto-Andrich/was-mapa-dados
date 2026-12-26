# Mapas dos perfis do lote 11, aventureiros B (26/12/2026)
Nada foi publicado e nenhum arquivo publicado foi mexido. Gerador: `gerar.py`, nesta pasta.

## Atenção: não é a v142 que desenha o mapa do Mike
| Modelo no Webflow | Endereço | Mini mapa de hoje |
|---|---|---|
| **Aventureiros** (Mike, Igor, Beto, Socci, Alberto, Ziller) | `/aventureiros-e-exploradores/...` | **`mini-mapa-v74.js`** |
| Grandes exploradores | `/explorers/...` | `mini-mapa-v142.js` |

Fonte: `backup-webflow/rodada-2026-12-26/depois.json` (rodapés `avent` e `expl`, manhã de 26/12). Nos corpos do CMS (backup de 26/12, 18h15 UTC) não há `data-mm` nem script de mapa: o mapa vem só do rodapé do modelo, pelo endereço da página. A v142 traz os mesmos dados destes perfis, mas nenhum deles usa esse modelo. Trocar só a v142 não mudaria nada na página do Mike.

## Arquivos novos
| Arquivo | Base | Onde trocar | integrity |
|---|---|---|---|
| `v1/mini/mini-mapa-aventureiros-v1.js` | v74 | rodapé do modelo **Aventureiros**, no lugar de `mini-mapa-v74.js` | `sha384-jOxHDR308ldcPjjE1c+PSzrNLe20vpafKgedcuSliOak0zCzeb9mVpmM90T24UfB` |
| `v1/mini/mini-mapa-v143.js` | v142 | sem pressa: modelo Grandes exploradores, na próxima troca. Não muda nada na tela de lá; serve para a próxima versão já nascer certa | `sha384-19BiTZ63Zj540gktI7NagFl1qrrAoXSqOXoQGYxJVrAVkKZLffZXwu7Z1r7IZZKB` |

**Não pôr o arquivo dos aventureiros no modelo Grandes exploradores**: ele é da linha v74 e não tem os mapas feitos depois.
As linhas de hoje não têm `integrity`. Se puser, junte `crossorigin="anonymous"`.
Ordem: gravar antes os textos do lote 11 no CMS e depois trocar o mapa, para perfil e mapa dizerem o mesmo.

**Desfazer:** voltar o rodapé para `mini-mapa-v74.js` (Aventureiros) ou `mini-mapa-v142.js` (exploradores).

## O que mudou (4 línguas, 66 textos em cada arquivo; o código é o mesmo)
| Perfil | Antes | Depois |
|---|---|---|
| Mike, Mizen Head e Malin Head | Junho de 2014 | Maio de 2014 |
| Mike, Mizen Head | Ponto mais ao sul da Irlanda | Extremo sudoeste da Irlanda |
| Mike, Malin Head | Ponto mais ao norte da Irlanda | Extremo norte da Irlanda |
| Mike, Groenlândia | cerca de 575 km de trenó de cães, numa equipe de seis | com esquis e trenós de cães, cerca de 570 km em 24 dias |
| Mike, Possession Bay | 2015–2016 | Fim de 2015 |
| Igor e Beto, nome da rota | a Passagem Noroeste | a Passagem Noroeste até Arctic Bay |
| Igor e Beto, rota e ponto Arctic Bay | cerca de 3.100 quilômetros | cerca de 3.100 quilômetros, segundo a expedição |
| Igor, Atlântico (só espanhol) | la pareja | el dúo |
| Socci, Kilauea | sem aviso | "Não repita: a lava que entra no mar solta vapor ácido e pode causar explosões." (frase do perfil; USGS, 28/7/2016) |

O Igor está duas vezes na tabela (`igor-bely` e o endereço antigo `igor-belly`); as duas mudaram.

## Ficou como estava, à espera de resposta
- Alberto: nada mudou. Socci: "travessia" na Rota Polar.
- Partida de Tuktoyaktuk em 19 de julho; quem desceu a geleira em Svalbard; se a lava foi dentro do parque; "primeiro a cruzar o Pacífico Sul" (já atribuído ao site do Beto); quem dirigiu Brejões Connection (os mapas do Socci e do Alberto dizem os dois).

## Achado fora da tarefa, de segurança
O modelo Aventureiros parou na linha v74: as camadas (cumes, vulcões, mergulho e outras) vêm de arquivos antigos no CDN do Webflow, **sem os avisos** e sem a caixa "Regras e riscos" que os exploradores já têm. O mapa do Mike usa a camada dos cumes. O arquivo novo mantém isso, porque a tarefa era só trocar dados.
Saída possível: usar `mini-mapa-v143.js` também no modelo Aventureiros. As configurações dos mapas da v74 e da v142 só diferem em 7 páginas, nenhuma de aventureiro. Mas o código é outro: antes, testar na tela, claro e escuro, computador e celular.

## Conferido
`node --check` nos dois; comparação antigo e novo (só o comentário do topo e a linha `CFG` mudam, e nela só os 66 textos); sha384 por dois meios (Python e openssl).

## Não conferido
- Nada na tela: nem tamanho das fichas, nem temas, nem celular. Os nomes de rota ficaram mais longos e a ficha do Kilauea cresceu.
- O rodapé do Webflow agora: vale a cópia da manhã de 26/12. Confirmar na hora da troca.
- As fontes não foram reabertas; valem as de `ferramentas/conteudo-antigo-2026-12-26/aventureiros-b/`.
- Outras cópias dos mesmos dados, sem uso nesses perfis (`mini-mapa-destinos-*`), não foram mexidas.
