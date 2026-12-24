# Aplicar: calculadoras, saúde, emergência e plano (preparado em 24/12/2026)
Nada foi publicado. Os arquivos estão só na pasta de trabalho, sem commit. Nenhum arquivo já publicado foi alterado.

## Ordem
1. Enviar ao repositório os 7 arquivos novos de `v1/` e esperar o Worker publicar.
2. Abrir no navegador os 7 endereços e ver se respondem. Só então trocar o rodapé das páginas.
3. Trocar uma linha no rodapé de cada página (Webflow, código da própria página). As outras linhas ficam como estão. Ler o rodapé atual antes: a cópia no repositório é de 23/12.
4. Publicar o site e conferir uma página de cada, nos dois temas.

| Página | Id no Webflow | Sai | Entra |
|---|---|---|---|
| /adventure-calculators | 6b2c6a5c5a2bbb454b511019 | calculadoras-1.0.0.js | calculadoras-1.0.1.js |
| /travel-health | 6b2be745aa1d90d85a1958fa | saude-1.0.5.js | saude-1.0.6.js (lê guias-2.json) |
| /emergency-numbers | 6b2be9bca2411284e6fabf24 | emergencia-1.0.2.js | emergencia-1.0.3.js (lê paises-3.json) |
| /trip-plan | 6b2c5f149e124f13db34d015 | plano-1.0.1.js | plano-1.0.2.js (lê telefones-2.json) |

Linhas novas:
```html
<script src="https://was-mapa-dados.albertoandrich.workers.dev/v1/calculadoras/calculadoras-1.0.1.js" integrity="sha384-PuMVNIqOB9FDIC8v5hstw7JVmB/l1rtrjzy7/ezwzAaJmCr9Tsmt4I+6AS1oNU7x" crossorigin="anonymous" defer></script>
<script src="https://was-mapa-dados.albertoandrich.workers.dev/v1/saude/saude-1.0.6.js" integrity="sha384-+pcaBakGYch9IhQBjmSXMcG98WxVOPaSysahZ2YeuGoJVE7gy8kUSripkv9NUOb8" crossorigin="anonymous" defer></script>
<script src="https://was-mapa-dados.albertoandrich.workers.dev/v1/emergencia/emergencia-1.0.3.js" integrity="sha384-rKgpY9fGVVxpvPgYxWCTse9C/j1lxm4pOPBVFt91ojYypd+pyukJR3GQunfpr6zT" crossorigin="anonymous" defer></script>
<script src="https://was-mapa-dados.albertoandrich.workers.dev/v1/plano/plano-1.0.2.js" integrity="sha384-lThVC84xbWS6Y+xrOdZr8+GHqcyk/GrxLcLzv9W4Fn8qhzKVtKKWQpSQyoytRTIu" crossorigin="anonymous" defer></script>
```

## Textos no Webflow (/travel-health)
A abertura da página e a descrição para o Google dizem 7 guias; agora são 8. Trocar nas 4 línguas:
- PT: Febre amarela, malária e vacinas por país, com fontes oficiais e data, e 8 guias curtos: altitude, raiva, água, frio, calor, mergulho, kit e seguro.
- EN: Yellow fever, malaria and vaccines by country, with official sources and dates, plus 8 short guides: altitude, rabies, water, cold, heat, diving, kit, insurance.
- ES: Fiebre amarilla, malaria y vacunas por país, con fuentes oficiales y fecha, y 8 guías cortas: altitud, rabia, agua, frío, calor, buceo, botiquín y seguro.
- FR : Fièvre jaune, paludisme et vaccins par pays, avec sources officielles et dates, et 8 guides courts : altitude, rage, eau, froid, chaleur, plongée, trousse, assurance.
- Na abertura, conferir na página se está escrito “sete guias” e trocar por “oito”.

## Quem mais lê esses dados
| Leitor | O que lê | O que fazer |
|---|---|---|
| Plano “Se eu não voltar” | telefones-1.json, cópia dos telefones | Trocar para plano-1.0.2 (pronto). Sem isso, o plano segue com o Canadá incompleto |
| Quadro “Antes de ir” (servicos-destino-1.0.3, template de Destinos) | altitudes-2.json e o país; o resto são ligações | Nada |
| Listas, quando ir, outros-servicos, menu | Só ligações para as páginas | Nada |
| Busca (v1/busca/indice.json) | Título e descrição das páginas | Nada à mão: o índice é refeito a partir do site. Conferir depois se já diz 8 guias |
| Worker | Só entrega os arquivos; não lê esses dados | Nada |

## Erro achado de passagem
A emergencia-1.0.2 diz usar paises-2.json, mas pede paises.json. Por isso o espanhol com “tú” nunca foi ao ar nessa página. A 1.0.3 resolve.

## Como desfazer
Voltar no rodapé a versão da coluna “Sai” e publicar. Os arquivos antigos continuam no lugar. Se voltar a saude-1.0.5, voltar também a “7 guias”.

## Arquivos e SRI
- `v1/calculadoras/calculadoras-1.0.1.js`: `sha384-PuMVNIqOB9FDIC8v5hstw7JVmB/l1rtrjzy7/ezwzAaJmCr9Tsmt4I+6AS1oNU7x`
- `v1/saude/saude-1.0.6.js`: `sha384-+pcaBakGYch9IhQBjmSXMcG98WxVOPaSysahZ2YeuGoJVE7gy8kUSripkv9NUOb8`
- `v1/saude/guias-2.json`: `sha384-8YCpN/83X5vULYtm7AGdMfI5gky/j4wFY9Kyx4HpZNioQfFbjfILc7atGBJIC8YZ`
- `v1/emergencia/emergencia-1.0.3.js`: `sha384-rKgpY9fGVVxpvPgYxWCTse9C/j1lxm4pOPBVFt91ojYypd+pyukJR3GQunfpr6zT`
- `v1/emergencia/paises-3.json`: `sha384-dyn/GKfZq1RSypsoEHA4yV/csumRbY4V/ZH6aJFPn44Z7y/d7k16uuBCo44BdWS8`
- `v1/plano/plano-1.0.2.js`: `sha384-lThVC84xbWS6Y+xrOdZr8+GHqcyk/GrxLcLzv9W4Fn8qhzKVtKKWQpSQyoytRTIu`
- `v1/plano/telefones-2.json`: `sha384-qNy72RTmvpXoDhne45UzlzZRMp/YL6KjBd+XziOkGBwKqaaXnHaW2Q+ctyG6gE1f`

## Fontes e montagem
- Calculadoras: `ferramentas/servicos/calculadoras/calculadoras.src.js`; plano: `ferramentas/servicos/plano/plano.src.js`; montar com `monta.py`.
- Saúde, emergência e telefones do plano: `ferramentas/servicos/conferencia-2026-12-24/gera.py`. Depois de publicar, não rodar por cima: fazer versão nova.
- Testes: `node ferramentas/servicos/testes/calculadoras.test.js` e `NODE_PATH=/opt/npm-tools/node_modules node ferramentas/servicos/testes/tela.js`.

## Falta
- Segunda leitura feita em 24/12/2026: ver `SERVICOS-2a-LEITURA-2026-12-24.md`. Os SRI acima já são os de depois das correções. Ainda seria bom ter um profissional de saúde e leitores nativos de espanhol e francês.
- Nenhum telefone foi testado por ligação.
- Teste na página de verdade, com o cabeçalho e o rodapé do site: aqui foi uma página simulada.
