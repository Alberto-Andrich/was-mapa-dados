# Respostas 6, 9, 10 e 11 do Alberto: peças prontas (25/12/2026, noite)
**Segunda leitura feita em 26/12: ver `SEGUNDA-LEITURA.md` (mudou o mapa v104). A ordem de aplicar é a dos passos 9 a 13 de `ferramentas/consertos-2026-12-26/ORDEM-26-12.md`; onde este arquivo diferir, valem aqueles.**
Perguntas em `dossies/REVISAO-DECISOES.md`. **Nada foi aplicado:** sem git, sem Webflow, sem publicar; `v1/` e `worker/` não foram tocados. Tudo está nesta pasta. Os comandos rodam na raiz do repositório.

## Travas das filas 9 e 11
O `gravar.py` só trava o campo `corpo`, e estas filas usam outros campos. Por isso, sempre nesta ordem:
1. copiar a fila para `ferramentas/cms/fila/` e rodar o `gravar.py` em modo **teste**;
2. `python3 -B ferramentas/uma-foto/confere_trava.py <fila> <backup .json.gz que o teste criou>`;
3. gravar só com **PODE GRAVAR**. Se disser NÃO GRAVE, alguém mudou o texto: rodar de novo o `monta.py` sobre o texto novo.

## 9. Una Isi Kayawa sem as 2 fotos Huni Kuin (`livro-huni-kuin/`)
| Onde estão | O que são | Peça |
|---|---|---|
| CMS, livros `64deae254b5dc28b318043cb`, item `6b0ac5f232114668dd43aee5`, campos `foto-1` e `foto-2`, 4 línguas | as fotos da página do livro (`hk-t492` e `hk-t556`) | fila `hk-fotos-livro.json` |
| Mesmo item, `creditos-do-mosaico` | "Fotos: Sobre as Asas, 2015..." | a mesma fila: fica só "Capa: Dantes." |
| `v1/livros/wasmos47.json` | as mesmas 2 fotos no card do livro (Biblioteca, perfis, reportagens) | `saida/`: `wasmos48.json` e `wasmosaicolivros-1.2.49.js` |
| Corpo do texto, galeria, imagem de compartilhamento | nenhuma das 2 | nada |

**Aplicar**
1. Fila do CMS (travas acima). A página do livro fica resolvida aqui.
2. Card: copiar `saida/v1/` para `v1/` (6 arquivos novos), enviar e esperar o Worker responder 200. O mosaico novo chega por 4 scripts, que só mudam o número dele: `perfil-livros` 1.0.4, `perfil-livros-explorador` 1.0.4, `reportagem-livros` 1.0.3 e `bib-complemento` 1.0.3.
3. No Webflow, trocar cada um desses números onde a versão anterior estiver, e o registro do `wasmosaicolivros` 1.2.48 por 1.2.49 (Biblioteca e Rota Polar; ver `backup-webflow/trafego-2026-12-20/mosaico-1.2.48/`). O repositório não prova qual versão está em cada página: conferir antes.
4. Publicar e olhar a página do livro e o card na Biblioteca, claro e escuro.

**Desfazer** (quando o direito for confirmado): fila `hk-fotos-livro-DESFAZER.json`, com as mesmas travas, e voltar os números dos scripts. **Nada se apaga:** os valores antigos estão em `original.json`, e os arquivos das fotos continuam no Webflow e em `v1/leves/`. Ou seja, quem tiver o endereço direto da imagem ainda a abre.

## 11. O Arco de Pedras Secas (`pedras-secas/`)
| Língua | Antes | Depois |
|---|---|---|
| pt | Era o final da pandemia, em 2021, e as restrições ainda eram muitas. | Era 2021, em plena pandemia, e as restrições ainda eram muitas. |
| en | It was the end of the pandemic, in 2021, and there were still many restrictions. | It was 2021, in the middle of the pandemic, and there were still many restrictions. |
| es | Era el final de la pandemia, en 2021, y todavía había muchas restricciones. | Era 2021, en plena pandemia, y todavía había muchas restricciones. |
| fr | C’était la fin de la pandémie, en 2021, et les restrictions étaient encore nombreuses. | C’était en 2021, en pleine pandémie, et les restrictions étaient encore nombreuses. |

A frase existe uma vez em `historia` e uma em `historia-html`, e a fila troca as duas. Não aparece no destaque, no resumo da página de entrada, na busca nem na descrição: lá não há o que mudar. "Do modelo" (Lud Ivo) ficou como está.
**Aplicar:** fila `pedras-secas.json`, com as travas. **Desfazer:** `pedras-secas-DESFAZER.json`.

## 10. Mensagens (`mensagens/`)
`arthur-simoes.txt` e `alexandre-socci.txt`, prontas para copiar no WhatsApp. Quem envia é o Alberto. Os fatos vêm de `ferramentas/uma-foto/SEGUNDA-LEITURA.md` e `DUVIDAS.md`. Quando responderem: ver R1 em `dossies/DECISOES-ALBERTO.md`.

## 6. Mapa v104: fechamentos e regras no cartão do guia (`mapa/`)
**O que a v103 já mostra:** nas fichas de camada, os fechamentos entraram na v101. No **cartão do guia**, nada, nem no Huascarán, no Fuji, no Manaslu ou em Tubbataha (Tubbataha cita só o aviso americano, no resumo).

**O que a v104 faz:** caixa "Fechamentos e regras" em 33 guias, abaixo do resumo, com a data do guia. Cada frase é cópia do próprio guia, na mesma língua; nenhum fato novo. Frase com prazo some sozinha no dia seguinte (exemplo: nevados do Huascarán, 31/3/2027).

| Arquivo | Para quê |
|---|---|
| `regras_dos_guias.py` | tira as frases dos guias e grava `regras.json`; com `--conferir`, avisa se um guia mudou |
| `versao_104.py` | gera `saida/v1/mapa-aventura/` a partir da v103; com `--testar`, confere |
| `teste_v104.py` | teste no navegador local |

**Aplicar**
1. Copiar `mapa/saida/v1/` para `v1/`: `mapa-aventura-v104.js` e `guias/regras-1-{pt,en,es,fr}.json`. Enviar e esperar 200 nos 5.
2. No rodapé da página do mapa (`6b072e4ec1da4130bfc80325`), trocar só `mapa-aventura-v103.js` por `mapa-aventura-v104.js`. Publicar e olhar o Huascarán em cada tema.

**Desfazer:** voltar a linha para v103. Nenhum arquivo que ela lê mudou.
**Quando um guia mudar:** rodar `regras_dos_guias.py --conferir`. Se mudou, rodar sem opção e gerar `regras-2-*.json` com versão nova do mapa. A rotina diária do mapa não refaz estas frases.
**Reler no guia e aqui:** Mykines, Le Morne, Rinjani (cachoeiras), Rialto (Olympic), Bromo, Krakatoa e Svínafellsjökull em janeiro; Mesa Verde e Yosemite em maio; Fuji em junho.

**Achados, sem mexer**
- Grand Canyon, Yosemite, Moremi, Sagarmatha, Vatnajökull e Kilimanjaro são destaques da WAS: a busca abre a ficha do destaque, não o cartão do guia. Nos cinco primeiros, a ficha já traz a regra desde a v101. No Kilimanjaro, a v104 agora diz que o guia é obrigatório.
- Os guias do Everest e do Annapurna não diziam que o guia licenciado é exigido: resolvido na fila `guia-obrigatorio-2026-12-26.json`.
- Em espanhol, a frase das cavernas do Vatnajökull usa "Entre", e o resto do guia trata por "tú".
- Outros guias têm regras menores (reservas, horários, trechos fechados) que ficaram fora, para a caixa valer por segurança.

**Testado em 25 e 26/12, no navegador local (mapa sem satélite de verdade)**
- Primeira rodada: 274 de 296 certas. As 22 falhas eram do teste, que buscava os 6 destaques pela busca; a segunda passou a abri-los pelo botão Próximo, e nela todos passaram nas 4 línguas (en 1440 e pt 390 completos; es e fr só os 6 destaques, mais as comparações: 74 de 74).
- Os textos saem inteiros, cabem na caixa e têm contraste mínimo de 10,8 (pt e es em 390 px, en e fr em 1440).
- Tirando a caixa, 6 cartões abertos na v103 e na v104 são iguais, letra por letra. Se o arquivo de regras falhar, o cartão fica como na v103.
- Com a data em 1/4/2027, o fechamento do Huascarán some e a regra da Laguna 69 fica.
- O código da v104, desfeitas as 4 trocas, volta a ser a v103 inteira.

**Não conferido**
- Nada foi visto no site, no Webflow nem no celular de verdade. "Hoje" é a última cópia de cada texto no repositório.
- A página do livro com `foto-1` e `foto-2` vazias e o card com uma foto só não foram vistos em tela: olhar se sobra espaço vazio.
- As fontes dos guias não foram reabertas: a caixa repete o que o guia já diz.
- As frases novas em inglês, espanhol e francês não tiveram segundo leitor.
