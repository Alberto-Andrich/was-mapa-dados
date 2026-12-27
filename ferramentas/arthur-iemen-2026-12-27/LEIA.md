# As Aparências Enganam (Arthur Simões): volta ao site. PRONTO, NÃO APLICADO (27/12/2026)
Textos nas 4 línguas: `TEXTOS.md`. Nada foi gravado nem mudado em `worker/`, `v1/` ou na busca. "Um Amigo na Fronteira" continua fora.

## Antes de gravar
1. **Quem apertou o botão, em qual foto?** A pergunta mandada ao Arthur (pendência 107) era sobre "Nos Trilhos da Vida", e o texto dos trilhos diz que ele pediu a uma pessoa que estava por perto. No Iêmen, a foto mostra os soldados. A resposta da francesa pode ser dos trilhos. O pacote está montado para o Iêmen, como pedido. Se for dos trilhos: `python3 -B ferramentas/arthur-iemen-2026-12-27/monta.py --acervo trilhos` (ou `ambas`); muda também os `integrity` abaixo (o script mostra).
2. **Aceite do texto.** "Cinco" virou "oito" e "dias" virou "meses" numa frase do Arthur.
3. Abrir os 3 links da nota: foram lidos só no resultado da busca.

## Fatos (busca de 27/12/2026)
| Ponto | Resultado | Fonte |
|---|---|---|
| Marib, 2/7/2007 | 8 espanhóis e 2 motoristas iemenitas mortos. Os jornais do dia dizem 7 espanhóis | [Al Jazeera, 2015](https://www.aljazeera.com/amp/news/2015/6/9/probe-urged-into-attack-on-spanish-tourists-in-yemen), [Jamestown](https://jamestown.org/brief/yemen-faces-second-generation-of-islamist-militants/) |
| Hadramaut, 18/1/2008 | 2 belgas mortas; iemenitas também (1 ou 2, conforme a fonte) | [Arab News](https://arabnews.com/node/307925), [Dawn](https://www.dawn.com/news/amp/285444) |
| Itamaraty | "Não viajar". Publicado em 4/7/2026, atualizado em 17/8/2026 | [gov.br](https://www.gov.br/mre/pt-br/assuntos/portal-consular/alertas%20e%20noticias/alertas/alerta-consular-oriente-medio) |
| Reino Unido | contra qualquer viagem, Socotra incluída. Atualizado em 10/12/2026, em vigor em 26/12/2026 | [gov.uk](https://www.gov.uk/foreign-travel-advice/yemen) |
| EUA | nível 4, não viajar. 23/10/2026 | [travel.state.gov](https://travel.state.gov/en/international-travel/travel-advisories/yemen.html) |

As belgas ficaram só na nota da WAS: o Arthur não falou delas. A "janela relativamente pacífica", frase dele, ficou de fora: ao lado de dois ataques, soaria contraditória.

## Aplicar, nesta ordem
**A. Arquivos.** `cp -n ferramentas/arthur-iemen-2026-12-27/{entrada-1.1.8.js,entrada-1.0.4.json,historia-1.0.7.js} v1/uma-foto/`. Enviar com a fila e esperar o Worker.

**B. CMS** (`ferramentas/cms/fila/arthur-iemen-2026-12-27.json`, 4 itens). Não há leitura de hoje: as somas são da exportação de 25/12, e o campo da descrição é suposto vazio.
```
gh api -X POST repos/Alberto-Andrich/was-mapa-dados/actions/workflows/cms-gravar.yml/dispatches -f ref=main -f "inputs[arquivo]=ferramentas/cms/fila/arthur-iemen-2026-12-27.json" -f "inputs[modo]=teste"
git pull --rebase --autostash; B=$(ls -t backup-webflow/cms-gravar/arthur-iemen-2026-12-27-*.json.gz | head -1)
python3 -B ferramentas/arthur-iemen-2026-12-27/monta.py --backup $B      # com o mesmo --acervo de antes; ano-da-foto tem de ser 2008
python3 -B ferramentas/uma-foto/confere_trava.py ferramentas/cms/fila/arthur-iemen-2026-12-27.json $B
bash ferramentas/cms/dispara.sh arthur-iemen-2026-12-27.json fim          # só com PODE GRAVAR; tira do rascunho nas 4 línguas
```
**C. Webflow, trocar números, e publicar.**
| Onde | De | Para | integrity, se houver |
|---|---|---|---|
| rodapé da página 64deae254b5dc28b31804315 | `entrada-1.1.7.js` | `entrada-1.1.8.js` | `sha384-6ie1TlE7cNHhzj846NN1BB7WplqC6A5NNzLmpjKo0yIDc5xHBUi7kCf9i4peaOdL` |
| rodapé do modelo 64deae254b5dc28b3180422a | `historia-1.0.6.js` | `historia-1.0.7.js` | `sha384-VkDDLkkSj7oqD4G2QxjRGDJhGOFuEHEwAbOcoWK/WFEsrBx+UkHp1c6qux0UHBQi` |

**D. Porteiro, por último,** para ninguém ver o texto velho: `patch -p1 < ferramentas/arthur-iemen-2026-12-27/porteiro.diff` (só tira o nome de `RETIDAS`; reabre a página, os cartões e os links).

**E. Busca.** `patch -p1 < ferramentas/arthur-iemen-2026-12-27/busca.diff`, enviar e rodar "Índice da busca".

**F. Testes antigos que ainda esperam a história fora:** `ferramentas/decisoes-2026-12-25/testes/decisoes_teste.mjs` (lista `FORA`, linha 7) e `ferramentas/seo-2026-12-26/testes/seo_teste.mjs` (linha 44). Conferir também `ferramentas/rss-2026-12-26/testes/rss_teste.mjs`, que lê `RETIDAS`.

**G. Ver na tela,** claro e escuro, celular e computador: a história nas 4 línguas (a ficha tem de dizer "Foto: acervo..."), a série com 12 cartões e /autores/arthur-simoes. Depois, tirar a história do quadro da reserva em `dossies/DECISOES-ALBERTO.md` (R1).

**Desfazer:** nome de volta em `RETIDAS` e `EXCL`, os dois números de volta, e o backup do passo B.

## Testes (sem rede)
- Porteiro com o diff: 32 de 32 (a história abre nas 4 línguas; Um Amigo na Fronteira segue desviado).
- Telas: 32 da série (4 larguras, 2 temas, 4 línguas) e 16 da história, tudo certo; contraste mínimo 5,65.
- Trava simulada, sem o campo `historia` (dele só há a soma): aceita o texto certo e recusa um alterado.

**Não conferido:** a página real, o CMS de hoje e a foto. A ficha do teste é imitada; a troca do rótulo "Fotógrafo" precisa ser vista na tela. O cartão usa a miniatura do Webflow (720 px), porque a foto ainda não existe em `v1/leves`.
