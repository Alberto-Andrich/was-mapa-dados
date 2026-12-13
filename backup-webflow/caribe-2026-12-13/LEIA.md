# Caribe → "América Central e Caribe" (13/12/2026, 14h02–14h20)

O que foi pedido: juntar o Caribe à América Central nos destinos.

## O que foi encontrado (apenas leitura, nada foi alterado)

- O campo "Continente" da coleção Destinos tem 141 itens:
  - América do Sul: 32
  - Ásia: 31
  - Europa: 21
  - América do Norte: 15
  - Oceania: 15
  - África: 14
  - América Central: 8 (Great Blue Hole, Tikal, Copán, Santa Ana, Ometepe, Tortuguero, Canal do Panamá, Corcovado)
  - Antártida: 5
- Nenhum destino do Caribe insular existe hoje. Não havia nada para mover. A lista das Américas antes de qualquer mudança está em `americas-pt-antes.json`.
- O site não tem página que liste destinos por continente. A região só aparece:
  - no kicker do corpo ("… · América Central"), em 6 dos 8 itens;
  - no rótulo interno da opção do CMS.
- O dicionário do menu (v3.25) ainda tem "América do Norte e Central", mas esse rótulo não é usado em nenhuma parte visível do menu.

## O que não foi feito, e por quê

- **Rótulo da opção do CMS:** a API do Webflow não permite renomear o rótulo de uma opção. Isso se faz na interface: CMS → Destinos → campo Continente → opção "América Central" → renomear para "América Central e Caribe". O id b1781d39… é mantido.
- **Kicker dos 6 itens nas 4 línguas:** não foi trocado. Seriam 24 regravações de corpo inteiro, de cerca de 17 KB cada, com risco de corromper o HTML por uma mudança só de rótulo.

## Como desfazer

Nada foi alterado.

## Atualização das 14h25: mudanças feitas

1. **Faixa Destinos da home**
   - O que é: a faixa "Destinos" (id `destinos-home`, script `was-destinos-atlas-js` no rodapé da home, página 64deae254b5dc28b31804160).
   - Mudanças:
     - Título "Destinos" → "Destinos de Aventura" / "Adventure Destinations" / "Destinos de Aventura" / "Destinations d’aventure".
     - Aba "América Central" → "América Central e Caribe" / "Central America & the Caribbean" / "Centroamérica y el Caribe" / "Amérique centrale et Caraïbes".
     - Continentes em EN e ES agora traduzidos (antes saíam em PT).
     - O script junta várias Collection Lists `.dst-list` sem repetir slug, para passar de 100 itens.
   - Backup: `home-footer-antes.html`. Versão nova: `home-footer-novo.html`.
2. **Template dos destinos (página 6b0837c91c01a8c7356ac753)**
   - Script `was-regiao-caribe-js` no rodapé.
   - Troca o fim do kicker "· América Central" pelo nome novo, nas 4 línguas. O corpo no CMS não foi regravado.
   - Backup: `template-destinos-footer-antes.html`.
3. **Publicação:** só no espelho (tarefa a85ed34d).

## Limite de 100

- A Collection List da faixa mostra no máximo 100 itens, que é o limite do Webflow. O CMS tem 141.
- A correção que se atualiza sozinha precisa ser feita no Designer:
  1. Em `destinos-home`, duplicar a Collection List `dst-list`.
  2. Em Settings, marcar "Start at item 101" (limite 100).
  3. Para passar de 200, fazer uma terceira lista a partir do 201.
- O script já junta essas listas e conta todas.

## Como desfazer

1. Colar `home-footer-antes.html` no rodapé da home.
2. Colar `template-destinos-footer-antes.html` no rodapé do template Destinos.
3. Publicar só o espelho.
