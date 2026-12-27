# Segunda leitura da parte C (27/12/2026)

Li as 10 trocas nas 4 línguas. Script: cada "antes" aparece uma vez no txt da língua, nenhuma troca se sobrepõe a outra, sem travessão, `C.json` e `C.md` iguais. No mapa, o "antes" aparece uma vez no dado em português e uma vez em cada tradução.

## Mudanças (número = posição no `C.json`, a partir de 0)

- 0 (mount-bromo), pt e en: "quando o parque reabrir" virou "quando o parque liberar a borda". O parque está aberto; quem está fechada é a borda.
- 5 (mount-etna), 4 línguas: voltou o "é proibido". A troca dizia só "distância mínima" e tinha ficado mais fraca que a frase antiga.
- 8 (villarrica-volcano), pt e en: "sem sinal antes" ficou mais claro.
- 9 (mapa, Kīlauea), 4 línguas: "asma ou doença do coração" virou "problema de respiração ou do coração", e entraram os bebês, como diz o parque.

## Vereditos

| Slug | Veredito | Base |
|---|---|---|
| mount-bromo | PODE | 118, 112 e 110 confirmados (Reino Unido, cópia de 27/12). O nível II e o limite de 1 km não foram reabertos por mim: MAGMA recusa, e a base é imprensa |
| borobudur-merapi | PODE | Agência Geológica, 21/12 (cópia 27/12): nível III, distâncias iguais, atividade proibida na zona de perigo. Suara, 26/12 (cópia 27/12), cita o BPPTKG: nuvem de 1,7 km; Kalitalang até o posto 3, sem data de fim. Nenhuma das duas fala de jipe |
| mount-etna | PODE | Milo n. 41, 13/8: 200 m, até nova ordem. Belpasso n. 135, 10/8: 50 m; crateras fechadas a todos no pré-alerta. O nível verde e o último aviso de 12/10 não foram reabertos por mim: valem pela primeira leitura |
| stromboli | PODE | Só li a frase e as línguas. A lava de 21/12 e o amarelo não foram reabertos por mim: valem pela primeira leitura |
| villarrica-volcano | PODE | Senapred, ao vivo em 27/12: alerta em vigor desde 4/9, última atualização 20/10, explosão súbita sem sinal possível. Nível de hoje no SERNAGEOMIN: não aberto |
| MAPA-vulcoes:Kīlauea | PODE, só com o cuidado abaixo | USGS, 26/12: borda fechada desde 2008; episódio 59 previsto de 27/12 a 2/1. Parque (cópia 23/12): não entrar em área fechada; gás e grupos de risco |

## Kīlauea: qual tradução está no ar

- O mapa mais novo do repositório é o `mapa-aventura-v112.js`. Ele usa `mapa-vulcoes-v4.json` e `v1/i18n/dados-v8-{en,es,fr}.json`. Não abri o site para ver se a v112 é a que está publicada.
- **Cuidado:** nesses três arquivos, a chave é a própria frase em português. Quem trocar o português no `mapa-vulcoes` precisa trocar também a chave nos três `dados-v8`, junto com a tradução. Se não, a ficha perde a tradução.

## Endereço do ingresso do Bromo: manter bromotenggersemeru.id

- **NÃO CONSEGUI ABRIR fonte oficial.** O site do parque no Ministério (bromotenggersemeru.ksdae.kehutanan.go.id) e o portal antigo não abriram. O próprio bromotenggersemeru.id deu prova de humano na primeira leitura e, hoje, uma cópia sem data com passeios de Londres e Istambul; a página de regras deu erro.
- **A imprensa aponta para ele:** Detik, 19/3/2026, atribui o endereço ao parque (https://www.detik.com/jatim/berita/d-8407828/libur-lebaran-ke-bromo-akses-diperketat-wajib-booking-online). Tangselxpress, 6/12/2026, cita o parque como fonte das regras (https://tangselxpress.com/2026/12/06/libur-nataru-ke-gunung-bromo-cek-syarat-masuk-aturan-kendaraan-hingga-15-larangan-wisatawan/). Radar Batu, 8/12/2026, dá o mesmo.
- O endereço antigo, bookingbromo.bromotenggersemeru.org, aparece na Antara de 29/1/2025. Não voltar para ele.
- **Não pus troca no JSON.** Uma pessoa deve abrir o portal antes de 31/12. Se não der, sugiro este acréscimo (a decidir):
  - pt antes: só online, no portal bromotenggersemeru.id; não há venda no portão
  - pt depois: só online, no portal bromotenggersemeru.id; não há venda no portão. Digite o endereço você mesmo e só pague se a página for a do parque
  - en antes: online only, on the bromotenggersemeru.id portal; no sales at the gate
  - en depois: online only, on the bromotenggersemeru.id portal; no sales at the gate. Type the address yourself and pay only if the page is the park’s
  - es antes: solo en línea, en el portal bromotenggersemeru.id; no se vende en la puerta
  - es depois: solo en línea, en el portal bromotenggersemeru.id; no se vende en la puerta. Escribe tú mismo la dirección y paga solo si la página es la del parque
  - fr antes: uniquement en ligne, sur le portail bromotenggersemeru.id ; aucune vente à l’entrée
  - fr depois: uniquement en ligne, sur le portail bromotenggersemeru.id ; aucune vente à l’entrée. Tapez l’adresse vous-même et ne payez que si la page est bien celle du parc
