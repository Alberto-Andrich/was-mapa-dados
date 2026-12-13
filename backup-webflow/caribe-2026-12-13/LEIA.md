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
