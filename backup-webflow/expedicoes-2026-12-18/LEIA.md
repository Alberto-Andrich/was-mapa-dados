# Expedições históricas dos Recordes (18/12/2026)

## Como funciona
- Gerador: `ferramentas/expedicoes/gerar_exped.py` + `build_exped.py <dados>`; dados em `ferramentas/expedicoes/dados/<nome>.py`.
- **Mapa:** a figura do mapa leva `data-mm` com a config do mini mapa interativo da WAS (k='V'), montada no próprio corpo do item. O rodapé do modelo de Expedições históricas (mini mapa v68) já lê `data-mm`; o SVG fica só como reserva sem JavaScript. Não foi preciso mexer no rodapé do modelo.
- O corpo NÃO aceita referência a arquivo (sha256): vai inline.
- Francês: o gerador faz a elisão "au sujet d’Apollo…".

## 1. Apollo 10 (slug apollo-10, item 6b24fd285c2f8ee5bdc664ce) — 06h37
- 4 línguas (ES com nome "Apolo 10"), foto principal no CDN (fileId 6b24fd285c2f8ee5bdc664b1), foto 2 e mapa SVG no Worker.
- Fatos conferidos: NASA (relatório da missão, páginas de história, SP-4029), Guinness, Naval History and Heritage Command, AP, Space.com.
- **Correção ao dossiê:** o candidato a Snoopy é **2018 AV2**, não "2018 AP4".
- **Critério:** velocidade NASA 39.897 km/h × Guinness 39.937,7 km/h; altura 14,4 km (medida) × 15,6 km (planejada). As duas opções estão na página.
- Recordes: card apollo-10 ganhou link (campo l) para /historic-expeditions/apollo-10. Desfazer: `recordes-dados-antes-apollo10.json` desta pasta.
- Espelho publicado; PT conferido na nuvem (navegador sem WebGL: o mapa interativo precisa ser visto num aparelho de verdade).
- Desfazer: isDraft true no item (4 línguas) e voltar o recordes-dados.json.

## 2. Artemis II (slug artemis-ii, item 6b250d109070a02877a5c9f1) — 07h42
- 4 línguas, foto principal no CDN (fileId 6b250d109070a02877a5c9e1, o pôr da Terra atrás da Lua), retrato da tripulação e mapa SVG no Worker; mapa interativo por data-mm.
- Fatos: NASA (comunicados de 06/04 e 10/04/2026), Scientific American, AP, Al Jazeera, Space.com. O recorde caiu pouco antes das 14h (EDT) de 06/04; o máximo foi 406.771 km.
- Critério: os "primeiros" da tripulação e a pequena diferença entre a previsão (406.788 km) e o número final (406.771 km) estão na página.
- Recordes: card artemis-ii ligado à página. Desfazer: `recordes-dados-antes-artemis.json` desta pasta.
- Desfazer: isDraft true no item (4 línguas).

## 3. Sodebo Ultim 3 (slug sodebo, item 6b250fc482944afa8e8a26fe) — 07h54
- 4 línguas; foto principal no CDN (fileId 6b250fc482944afa8e8a26cb, o trimarã no porto em 2019); segunda foto em Lorient (2021); mapa-múndi com trajeto aproximado em 2 trechos (antimeridiano), interativo por data-mm com pl=1.
- Fatos: site oficial do Troféu Jules Verne (40 d 10 h 45 min 50 s; 28.315 milhas; 29,17 nós; passagens), Yachting World, Sailing Scuttlebutt, Yacht.de, Boat International, Le Figaro Nautisme. Gabart 2017: Le Figaro Nautisme, Europe 1.
- Correção ao dossiê: média de 29,17 nós (não 27,17).
- Critério: volta mais rápida com tripulação (Sodebo) x em solitário (Gabart, 42 d 16 h 40 min). Não confirmado: homologação do WSSRC.
- gerar_exped.py: mm_cfg aceita spec['cores'] (uma cor para várias rotas).
- Recordes: card sodebo ligado à página. Desfazer: `recordes-dados-antes-sodebo.json`.
- Desfazer: isDraft true no item (4 línguas).
