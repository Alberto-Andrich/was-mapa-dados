# Barra de rolagem branca no tema escuro (25/12/2026)
Nada foi publicado, nem mexido no Webflow, nem enviado ao git.

## O que era
Em navegador com barra fixa, a barra das fileiras vinha com o fundo branco padrão. A correção só dá cor à barra (`scrollbar-color`) na própria fileira. Tamanho e layout iguais.

## Arquivos novos
| Arquivo | Base | SRI |
|---|---|---|
| `v1/plantao/home-plantao-1.0.8.js` | 1.0.7 | `sha384-uieRsQcl3xpfugUA9JqsTXwxWAzgZAxYN6wbqzPGhzOKU0RghmOVe/YbFcKEFKC7` |
| `v1/neste-dia/calendario-1.2.3.js` | 1.2.2 | `sha384-smTTIbpJUH6wLKokxiEz0A7HZe0izQ9FFrwzGjE0KL4RTH7C4MUY+sXK4IaoqX2z` |
| `v1/menu/menu-3.58.js` | 3.57 | `(o arquivo ganhou a gaveta e o painel grande depois do teste; usado sem SRI)` |

**Página do Plantão (`/news-now`, plantao-1.0.26.js): não precisa de versão nova.** A fileira de categorias já esconde a barra (`scrollbar-width:none`), e no teste ela não aparece. Pintar ali seria mexer numa barra escondida.

## Onde trocar
Antes, os três arquivos têm de responder no Worker. Ler o valor no ar e guardar em `backup-webflow/`.

| # | Onde | Sai | Entra | Desfazer |
|---|---|---|---|---|
| 1 | Home (`64deae254b5dc28b31804160`), rodapé, script **registrado** `wasplantaohome` | 1.0.7 | registrar 1.0.8 com o SRI acima e aplicar na Home, mantendo os outros scripts e a ordem | voltar o registro para 1.0.7 |
| 2 | `/on-this-day` (`6b0a3068afb3fe157194a78a`), código do rodapé da página | `calendario-1.2.2.js` | `calendario-1.2.3.js` | 1.2.2 |
| 3 | Rodapé do **site todo** | `menu-3.57.js` | `menu-3.58.js` | 3.57 |

Nas trocas 2 e 3, os registros do repo mostram a linha sem `integrity`: basta o número. Se a linha no ar tiver `integrity`, trocar os dois juntos.

As versões "em uso" vêm do `dossies/DOSSIE-2026-12-25-1145.md`; o site não foi aberto.

## Cores
| Tema | Barra | Fundo | Contraste |
|---|---|---|---|
| escuro | `#647080` | transparente | 3,8 a 3,9 |
| claro | `#857f72` | transparente | 3,4 |

O menu é escuro nos dois temas, então usa sempre a cor do escuro.

## Visto no caminho, sem mexer
- A gaveta do menu no celular (`.wn-dr`) tem barra vertical própria, também branca, quando o conteúdo passa da tela (visto em 390). Ficou fora por não estar no pedido. Conserto: `scrollbar-color:#647080 transparent` em `.wn-dr`, em versão nova do menu.
- O painel grande do menu (`.wn-mega`) e a janela do dia no calendário (`.ndc-dl`) também rolam na vertical. Não foram testados.

## Testado
Chromium local, páginas imitadas com os scripts do repositório e o tema 1.1.37, antes e depois, claro e escuro:
- Home, Plantão e Neste dia em 390, 768 e 1440; gaveta do menu em 390 e 768 (não existe em 1440).
- Espessura da barra igual (15 px na home e no menu, 10 px nos meses), posição e tamanho dos elementos medidos iguais, nenhuma barra nova. Em 1440 as fileiras cabem inteiras e não há barra.
- Troca de tema com a página aberta (390): a cor acompanha. Celular simulado (390), com barra que flutua: continua sem ocupar espaço.
- `node --check` nos três, sem erro de script nas páginas.

## Não testado
Site real, Safari, Firefox, Windows e Mac.
