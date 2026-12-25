# Home com as séries: aplicar no site (24/12/2026, chat 75)
Nada foi gravado no Webflow nem publicado. **Não precisa criar elemento nem embed:** os scripts criam as faixas dentro de `#materias-home`.

## Arquivos novos
| Arquivo | O que faz | Peso (gzip) |
|---|---|---|
| `v1/home/serie-home-1.1.0.js` | = 1.0.0 + Tribunal, Sobreviventes, Mistérios, Para onde ir + próximas datas, Filmoteca e Serviços | 14 KB (1.0.0: cerca de 5) |
| `v1/home/rodizio-capas-2.3.0.js` | = 2.2.7 + ordem nova | 10 KB |
| `v1/home/series-home-1.0.0-{pt,en,es,fr}.json` | 6 casos, 9 histórias, 14 mistérios, 14 filmes | 11 KB, só ao chegar perto |
| `v1/menu/menu-3.55.js` | ver `dossies/PAGINAS-FORA-DO-MENU-2026-12-24.md` | 22 KB |

## Passos
1. Subir ao GitHub e esperar o Worker servir os 7 arquivos (`bash ferramentas/cms/espera-worker.sh`).
2. **Home** (`64deae254b5dc28b31804160`), código do rodapé, ler na hora e trocar só o número: `rodizio-capas-2.2.7.js` → `rodizio-capas-2.3.0.js`. A linha hoje não tem `integrity`; se tiver, usar o da tabela abaixo.
3. **Home**, scripts de página: registrar `seriehome` **1.1.0** (`register_hosted`) com
   `https://was-mapa-dados.albertoandrich.workers.dev/v1/home/serie-home-1.1.0.js` e, em `set_page_scripts`, trocar **só** `seriehome 1.0.0` por `1.1.0`, mantendo os outros e a ordem (ler a lista antes).
   Plano B, se o registro falhar: pôr no rodapé da Home, depois do rodízio, `<script src=".../v1/home/serie-home-1.1.0.js"></script>`. Pode ficar junto com o 1.0.0 (testado: não repete nada).
4. **Rodapé do site:** `menu-3.54.js` → `menu-3.55.js`.
5. Publicar só o espelho e conferir (lista abaixo). Só depois o oficial, com o sim do Alberto.

| Arquivo | integrity |
|---|---|
| serie-home-1.1.0.js | `sha384-Gf2pTayy/ITjgZMnASdpAFaXUgaRUj9pcIJNdsI74VA5Q2Ky2/qpUnXmuLEZilGH` |
| rodizio-capas-2.3.0.js | `sha384-we6lWCG0wx7UozLp5hAzOmMYe2VAPcLZ+p0BUOhvSMVDDK41Dy4thiCT5S5mCBpk` |
| menu-3.55.js | `sha384-j3DvXXAQPpavlnEpLT1+RPJKMqDanZi0BwH+ydy0H1CuHpB4H7NfFQCI0vK8tULj` |

Se alguém regerar um arquivo antes de publicar, o `integrity` muda: `openssl dgst -sha384 -binary ARQ | base64 -w0`.

## Ordem da home
Entre duas faixas fixas há sempre uma capa (regra do Alberto de 16/12). Capas: 10 reportagens e 6 guias, sem repetir; há 12 e 6.

1 Mapa · 2 Plantão · 3 última reportagem · **4 Serviços** · 5 último guia · 6 Radar · 7 penúltima reportagem · **8 O Tribunal da História** · 9 penúltimo guia · 10 Neste dia · 11 reportagem · **12 Para onde ir no mês + próximas datas** · 13 guia · 14 Destinos · 15 reportagem · **16 Sobreviventes** · 17 reportagem · 18 Recordes · 19 guia · 20 Exploradores · 21 reportagem · **22 Mistérios sem Resposta** · 23 reportagem · 24 Biblioteca · 25 guia · 26 Perrengues · 27 reportagem · **28 Filmoteca** · 29 guia · 30 Descobertas · 31 reportagem · 32 Galeria · 33 reportagem · 34 Alerta

Se ficar comprida demais: numa versão nova, tirar da lista `ORDEM` o `#faixa-filmes` e a capa ao lado (e o `filmes()` do serie-home, senão ela vai para o fim).

## Como funciona
- Cada faixa guarda a altura antes de carregar e só busca dados e fotos a 1.000 px da tela. Uma foto por série; as outras, só quando a pessoa troca. Trocar de item não muda a altura.
- Sem resposta do servidor, a faixa some. Perrengues e Descobertas seguem iguais, mas agora também esperam a pessoa chegar perto.
- Para onde ir: do dia 16 em diante mostra o mês seguinte; usa a lista diária `quando/meses-3`, que já tira os lugares que EUA ou Reino Unido pedem para não visitar. Datas: `calendario/eventos-2027-1.json`; evento passado some sozinho.
- Os nomes dos serviços estão em `SRV`, em `src/novas.js`. "Burocracia de viagem" já está com o nome novo, "Antes de embarcar", na home e no menu (24/12, ver `ferramentas/burocracia/APLICAR-ANTES-DE-EMBARCAR.md`).

## Caso novo numa série
Fila gravada no CMS → pôr o arquivo em `FILAS` se o nome não começar com `serie-` → `python3 -B ferramentas/home/gera-series.py 1.0.1` → trocar `V='1.0.0'` em `src/novas.js` → em `monta.py`, número novo do serie-home → montar, testar, subir. O bloco não se atualiza sozinho com o CMS.

## Testado (página de teste local, com o tema 1.1.37 de verdade)
- Computador, tablet e celular (1440, 820, 390; alturas também em 1920, 1100, 600 e 360), 4 línguas, claro e escuro (combinações variadas, não todas). As 29 fotos das séries vistas uma a uma no corte da home.
- Contraste: verificador da casa sem nenhum item nos blocos novos, nos 2 temas (pt e fr). Setas, Aleatório e Compartilhar; falha do servidor; versões antigas e novas misturadas.
- Peso: no começo, zero foto e zero dado dos blocos novos. Descendo tudo, os seis blocos somam cerca de 0,6 MB, do Worker (nada do Webflow).

## Conferir no espelho (não deu para testar daqui)
- A home de verdade: ordem, cores alternadas, margens iguais às das faixas vizinhas, letras do site.
- Os 6 casos do Tribunal abrindo pelo botão "Ler o caso", em pt e fr.
- Menu Histórias aberto no computador e no celular; cartão Igor Bely.

## Desfazer
Voltar `rodizio-capas-2.2.7.js`, `seriehome 1.0.0` e `menu-3.54.js`, e publicar.
