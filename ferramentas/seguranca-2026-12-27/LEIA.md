# Avisos de segurança: as 115 trocas da Conta 2 viraram filas (27/12/2026)
Nada foi gravado nem publicado. Origem: `ferramentas/conta2-c/seguranca/` (fontes na `LISTA.md`). 37 páginas, 4 línguas, 148 itens, 532 trocas.

## 1. Ordem
| Fila (`ferramentas/cms/fila/`) | Páginas | Itens | Trocas |
|---|---|---|---|
| `seguranca-A-1.json` | old-havana, murmansk, northeast-passage, wrangel-island, cape-chelyuskin, lake-baikal, socotra, mount-etna, borobudur-merapi | 36 | 188 |
| `seguranca-A-2.json` | ayutthaya-and-sukhothai, khao-sok-national-park, volunteer-point, grytviken, hunza-valley, kamchatka-volcanoes, kizhi-island-karelia, lena-pillars | 32 | 112 |
| `seguranca-C-radar.json` | travel-safely-in-tense-times (Radar) | 4 | 36 |
| `seguranca-B-1.json` | bwindi, rwenzori, volcanoes-national-park, bromo, stromboli, villarrica, santa-ana, galapagos, saqqara | 36 | 108 |
| `seguranca-B-2.json` | petra, dead-sea, jebel-jais, karakul, salar-de-uyuni, lake-titicaca, tiwanaku, kgari, altai, putorana | 40 | 88 |

A-1 e A-2 são os urgentes do RETORNO-6, item 2. Foram divididos porque um "antes" que não bate para a fila inteira. As filas não têm página em comum: a ordem pode mudar.

Tudo está em Destinos (`6b0837c81c01a8c7356ac72e`), menos o Radar (`6b0980a99af63138cccd2430`). Nenhuma é de `/world/`. Todas as trocas são no campo `corpo`. Fora dele mudam só `atualizado-em` (27/12) e `titulo-seo` de murmansk e northeast-passage.

## 2. Como gravar
1. Enviar ao GitHub e rodar `bash ferramentas/cms/trava-e-grava.sh seguranca-A-1.json seguranca-A-2.json seguranca-C-radar.json seguranca-B-1.json seguranca-B-2.json`. Ele testa, passa pelo `confere_trava.py` e só grava com PODE GRAVAR.
2. Se der NÃO GRAVE, o CMS mudou depois das cópias do repositório. Rodar `rebase_fila.py <fila> <cópia do teste> <fila>`: se cada "antes" ainda existir uma vez, ele acerta as somas.
3. Publicar só o espelho e olhar por amostra, nos dois temas: `/destinations/murmansk`, `/destinations/mount-etna`, `/en/destinations/bwindi-mountain-gorillas`, `/fr/radar/travel-safely-in-tense-times`.
4. Rodar "Mapa: guias": o cartão do mapa ainda traz o "Antes de planejar" antigo.

**Conferir fora do CMS:** `python3 -B estado.py` (refaz o texto de hoje em `/tmp/w`), `monta.py confere` (cada "antes" uma vez, 4 línguas, etiquetas, somas) e `teste_gravar.py` (o `gravar.py` de verdade contra um CMS de mentira). Hoje: tudo certo.
Para mudar uma frase, mexer em `extras.py` e rodar `monta.py`. Não rodar `monta.py` depois de gravar.

## 3. Como desfazer
`python3 -B desfaz.py seguranca-A-1 [slug]` cria a fila `...-DESFAZER.json`, com trava. O texto inteiro de antes está em `antes-completo.json.gz`.

## 4. K'gari
A `seguranca-B-2` muda a frase da fogueira. A `kgari-2026-12-30` muda a das marés e soma uma fonte. Não se tocam e valem em qualquer ordem. Testei as duas juntas.
- Gravar a B-2 agora. Em 30/12, gravar `kgari-2026-12-30` e depois `kgari-campos-2026-12-30`.
- A `kgari-campos` espera a data de 25/12. Vai achar a de 27/12: é esta fila, pode seguir.
- Se a B-2 só for gravada depois de 30/12, a trava recusa por causa da soma. Usar o passo 2 acima.

## 5. O que acrescentei (4 línguas, fonte na LISTA)
| Página | Contradição | Ajuste |
|---|---|---|
| mount-etna | a abertura convida à borda das crateras, fechadas a todos | aviso na abertura, com a data de 12/10 |
| mount-etna | "nem suba sem guia", quando nem com guia se pode | "na pré-alerta, ninguém sobe" |
| mount-etna | as regras locais não citavam Milo | portaria n. 41 |
| borobudur-merapi | o cartão do jipe leva ao rio Kali Kuning; Segurança manda ficar fora dos vales | aviso no cartão |
| mount-bromo | "melhor hora para fotos da cratera"; só asmáticos longe da borda | fotos dos mirantes; borda fechada a todos |
| bwindi-mountain-gorillas | abria como convite e dizia "Reserve cedo", com os EUA no nível 4 | caixa no começo, igual à de Rwenzori; "Antes de reservar, leia os avisos" |
| karakul-lake-tajikistan | "a passagem está aberta", sem fonte oficial | confirmar com a agência na semana da viagem |
| altai e putorana | caixa com 26/12 e texto com 27/12 | as duas em 27/12 |
| 4 guias do Ártico russo | menu ainda dizia "Roteiros" | "Rotas" |
| murmansk e northeast-passage | título no Google: "como chegar", "como navegar" | "aviso de viagem" |
| travel-safely | "comunicador por satélite é o básico em qualquer expedição" | conferir se o país permite (Rússia, Jordânia) |

- **Pedidos do RETORNO-6:** link do ECDC trocado em rwenzori. Em travel-safely, saem The National e IBTimes de 24/12; entram travel.state.gov, IBTimes de 26/12 e EASA.
- **Forma:** em 7 guias russos o "Não viaje" entra numa caixa antes do texto, como no Elbrus, e não colado na primeira frase.

## 6. O que não casou
Das 114 trocas do CMS, 105 estavam iguais no HTML nas 4 línguas. As outras 9 foram acertadas:
- **6 com negrito no meio** (murmansk, northeast-passage, wrangel-island, cape-chelyuskin, lake-baikal, travel-safely): o negrito passou para o começo da frase nova.
- **3 repetidas** (kamchatka, kizhi, lena-pillars): a frase também está nos dados para o Google. O aviso entrou só na página.

A troca 97 é a ficha do Kīlauea, no mapa: ver `mapa/LEIA.md`. Nenhuma ficou de fora.

**Não vi o CMS.** O texto de hoje vem da cópia mais nova de cada página e do que foi gravado depois. Em 7 páginas com galeria de fotos, a última etapa foi refeita com o programa das galerias; na única que tinha leitura posterior (grytviken, português), o resultado foi idêntico. Se alguém mexeu direto no Webflow, a trava avisa.

## 7. Fica para decidir ou melhorar
1. Murmansk, Passagem Nordeste, Wrangel e Chelyuskin ainda têm "Como chegar" e "Custos". Bwindi ainda tem roteiros.
2. As páginas não ganharam linha nova em Fontes, fora rwenzori e travel-safely. As fontes estão no `TROCAS.json`.
3. As linhas "Avisos conferidos em 24, 25 ou 26 de dezembro" ficaram onde o Canadá ou outra fonte não abriu em 27/12.
4. `ferramentas/mapa/gerar_guias.py`, lista `NAOVA`: somar `Não viaje`, `Do not travel`, `No viajes?`, `Ne vous rendez pas`. Sem isso o cartão do mapa segue marcado "não viaje", mas com texto geral, e não com o do guia.
