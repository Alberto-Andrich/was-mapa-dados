# Auditoria das capas dos destinos (13/12/2026)

## Método
- 154 páginas de destino em PT, tiradas do sitemap do espelho.
- Para cada uma: a foto de abertura (`.ds-hero-img`) e o tamanho real dela.
- A capa aparece num recorte largo, de 1380×560 no computador (proporção 2,46), com `object-fit: cover` e `object-position: 50% 20%`.
- Folha de contato com os 154 recortes, olhada uma por uma.

## Resultado
- **Retrato (proporção < 1,3):** só Bwindi, com 1920×2400. A foto mostrava só a testa e os olhos do gorila. **Foto trocada.**
- **Proporção entre 1,30 e 1,45 (4:3 e parecidas):** 24 capas. O recorte largo fica aceitável em quase todas.
- **Assunto embaixo e céu demais no recorte:** 7 capas. Corrigidas com ponto de foco, pelo script `was-capa-foco-js` no rodapé do template Destinos.

  | Destino | Ponto de foco |
  |---|---|
  | tijuca-national-park | 50% 100% |
  | pico-da-neblina-national-park | 50% 90% |
  | ojos-del-salado | 50% 80% |
  | santorini-volcano | 50% 75% |
  | ometepe | 50% 85% |
  | bering-strait | 50% 95% |
  | kilimanjaro-national-park | 50% 75% |
- **Resolução baixa:** tortuguero-national-park, com 1280×853.
- **Candidatas a troca de foto (para o Alberto decidir):**
  - **Tijuca:** o pôr do sol é quase todo céu laranja, e o Corcovado fica pequeno.
  - **Pico da Neblina:** a serra fica pequena no recorte.
  - **Ometepe:** a silhueta é escura.
  - **Estreito de Bering:** a foto é quase toda nuvens.
  - **Tortuguero:** a resolução é baixa.
  - **Havana:** a foto é HDR forçado, e outro fork já está trocando.
