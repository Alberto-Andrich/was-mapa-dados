# Diagrama no alto das páginas de Serviços (30/12/2026)
**APLICADA e no OFICIAL desde 31/12/2026, 13h23 (Conta 2). O que segue foi escrito antes.**
**Nada foi aplicado.** Preparado para a conversa principal enviar, gravar e publicar, primeiro só no espelho.

## O que é
Um arquivo só, `v1/servicos-abertura/servicos-abertura-1.0.0.js` (57 KB, sem biblioteca, sem imagem, sem pedido extra), com os 10 diagramas nas 4 línguas. Ele olha o endereço, vê qual é o serviço e põe o diagrama entre o título e o texto. Em qualquer outro endereço (inclusive /travel-requirements-nepal e /useful-links) não faz nada.
- Entra como primeiro filho de `#inicio`, antes do `.dw-lead`. Texto e ferramenta não mudam.
- **Só em /emergency-numbers** o texto de abertura inteiro (com o botão Compartilhar) passa para depois da ferramenta: título, diagrama, aviso e busca, guias, texto. Sem isso a busca sairia da primeira tela. Para não mover: tirar `antes: 1` em `servicos.js` e gerar 1.0.1.
- O botão vermelho rola até a ferramenta e põe o foco nela.
- Não aparece na impressão. Se o script não carregar, a página fica como hoje.

## Aplicar
1. Enviar o arquivo de `v1/` e conferir que ele abre no Worker (200, 57 KB) ANTES de gravar qualquer rodapé.
2. Para cada página: `get_page_freeform_code` (footer) tem de ser igual ao "antes". Se não for, alguém mexeu: acrescentar só as 2 linhas abaixo, antes do primeiro `<script`.
3. `set_page_freeform_code`, location `footer`, content = o "depois" inteiro. O head não muda. Reler e comparar.
4. Publicar SÓ no espelho. Publicar no oficial leva junto tudo o que estiver pendente.
5. Ver no espelho: /emergency-numbers (a busca na primeira tela), /alerts (o texto de abertura certo), /radar, /fr/trip-plan; claro e escuro; computador e celular.

As 2 linhas (iguais nas 10 páginas):
```
<!-- 30/12: diagrama no alto da página (servicos-abertura 1.0.0). Desfazer: apagar este comentário e a linha seguinte. -->
<script src="https://was-mapa-dados.albertoandrich.workers.dev/v1/servicos-abertura/servicos-abertura-1.0.0.js" integrity="sha384-6jLQK5LV0dTqgG2QjLX3afGVBcEz4/sw8prd/jWg+N9nGN/X9SV5j/4wGX2C3/+K" crossorigin="anonymous" defer></script>
```
O `integrity` só vale para este arquivo exato. Se o arquivo mudar, é versão nova e código novo.

| Página | page_id | Antes | Depois |
|---|---|---|---|
| /emergency-numbers | `6b2be9bca2411284e6fabf24` | `rodapes/emergency-numbers-antes.html` | `rodapes/emergency-numbers-depois.html` |
| /travel-health | `6b2be745aa1d90d85a1958fa` | `rodapes/travel-health-antes.html` | `rodapes/travel-health-depois.html` |
| /trip-plan | `6b2c5f149e124f13db34d015` | `rodapes/trip-plan-antes.html` | `rodapes/trip-plan-depois.html` |
| /packing-lists | `6b2c5f1526e271aad4805da8` | `rodapes/packing-lists-antes.html` | `rodapes/packing-lists-depois.html` |
| /when-to-go | `6b2c6a5af7eb7235a21f9ee0` | `rodapes/when-to-go-antes.html` | `rodapes/when-to-go-depois.html` |
| /adventure-calendar | `6b2c6a5a5a2bbb454b510faf` | `rodapes/adventure-calendar-antes.html` | `rodapes/adventure-calendar-depois.html` |
| /adventure-calculators | `6b2c6a5c5a2bbb454b511019` | `rodapes/adventure-calculators-antes.html` | `rodapes/adventure-calculators-depois.html` |
| /travel-requirements | `6b2740e198044dd0f43c036a` | `rodapes/travel-requirements-antes.html` | `rodapes/travel-requirements-depois.html` |
| /alerts | `6b247dc9699b26eac907a3bb` | `rodapes/alerts-antes.html` | `rodapes/alerts-depois.html` |
| /radar | `6b098554864ce792bcfd2c31` | `rodapes/radar-antes.html` | `rodapes/radar-depois.html` |

O rodapé da página vale para as 4 línguas.

## Desfazer
Gravar o "antes" no rodapé da página e publicar. Dá para desfazer uma página só. Nada mais foi tocado.

## Mudar
Fontes: `abertura.src.js` (encaixe), `servicos.js` (textos e desenhos), `estilo.css`. Montar: `python3 monta.py 1.0.1`. Nunca regravar versão no ar. Testar: `python3 teste.py 1.0.1 /tmp/x` (LARG=390 roda só uma largura) e `python3 teste_extra.py 1.0.1`.
- **Classes `wns-*`:** o passo automático do tema não repinta o que está dentro de `[class^="wn"]`.
- **Sem `<p>` no diagrama:** o alerta-was procura os `<p>` logo depois do cabeçalho e troca o texto deles. `monta.py` barra se aparecer um.
- **Calendário:** os ícones de cada mês foram tirados de `v1/calendario/eventos-2027-1.json` (mês em que o evento começa). Evento novo num mês ou de um tipo novo: atualizar `E` em `servicos.js`.
- **Alertas:** a lista de fontes repete as 7 de `v1/alerta/alertas.json` (`fontes_ok`). Se mudar uma fonte, mudar aqui.

## Testes
Chrome, scripts reais de v1/ com o tema 1.1.46 e o Worker simulado; o HTML e o CSS do Webflow foram imitados pelas medidas do espelho, e a letra Lato foi trocada pela Carlito, de mesma largura. O menu não entrou no teste. Falta ver no espelho depois de gravar.
