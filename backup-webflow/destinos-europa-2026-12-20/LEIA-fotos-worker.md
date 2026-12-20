# Fotos da Suíça Saxônica e das Hautes Fagnes: do CMS para o Worker (20/12/2026 19h05)

Alberto, 18h57: "WORKER".

- 18h27: o campo Foto principal dos 2 itens (Destinos 6b0837c81c01a8c7356ac72e) foi gravado com as fotos do Worker; o Webflow copiou as fotos para o CDN dele (fileId 6b284840d0c722767ccaa82e e 6b284840d0c722767ccaa831).
- 19h05: campo esvaziado (null) nos 2 itens: high-fens (6b27ec6d4be7bfcbf38940eb) e saxon-switzerland-national-park (6b27e57fbb0c9ed04a60e716), locale PT.
- A home passou a usar v1/home/destinos-atlas-1.0.5.js, que põe a foto do Worker (tabela FOTOW) nos destinos do CMS sem foto.
- As 2 cópias no CDN continuam na lista de assets do Webflow (não usadas). Apagar só com ordem do Alberto.

Desfazer: rodapé da home volta para destinos-atlas-1.0.4.js e o campo volta a ter as URLs do Worker (leves-h/Bastei__24613217232_-e84334f5-1600.webp e leves-h/Paysage_des_Hautes_Fagnes-76cd0505-1600.webp).
