# Grandes exploradores, lote B1 (13/12/2026)

São os protagonistas dos novos Perrengues e Descobertas que ainda não tinham perfil no site. Foram feitos com o gerador do lote A3 (`ferramentas/exploradores/lote-b1/montar.py`), no padrão de Daniel Boone com a seção "Fato e debate". O ícone do cabeçalho vai nas 4 línguas.

| Perfil | slug | item id | Estado |
|---|---|---|---|
| Joshua Slocum | joshua-slocum | 6b1ee6060c40ff8c33c537a9 | Criado em PT, EN, ES e FR, isDraft false |
| Gago Coutinho | gago-coutinho | 6b1ee76ce6d471717303d698 | Criado em PT, EN, ES e FR, isDraft false, com vitral e ícone de avião (13/12, 15h46). Como desfazer: isDraft true nas 4 línguas e publicar só o espelho |
| Sacadura Cabral | sacadura-cabral | 6b1ee7659558554e0a53140f | Criado em PT, EN, ES e FR, isDraft false; publicado no espelho (c665b779) |
| Xuanzang | xuanzang | 6b1ee7a655d7b8ad2314f253 | Criado nas 4 línguas, isDraft false, capa Xuanzang_w (asset 6b1ee7a655d7b8ad2314f24f), ícone travessia; desfazer: isDraft true nas 4 línguas e publicar só o espelho | Pronto, mas a capa `Xuanzang_w` não saiu no Action. Alternativa que já está no Worker: `Portrait_of_Xuanzang__Genj___with_Attendant_MET_DP-15580-007-29794ffc` |
| Mungo Park | mungo-park | 6b1ee760a6d6b6275ee91743 | Criado em PT, EN, ES e FR, isDraft false, publicado no espelho (foto fileId 6b1ee760a6d6b6275ee9173e, ícone caiaque fileId 6b1edd8e60a1d8f8ab319083). Como desfazer: isDraft true nas 4 línguas e publicar só o espelho. |
| Alexandra David-Néel | alexandra-david-neel | 6b1ee75710761f8d126bb857 | criado nas 4 línguas, isDraft false, foto (fileId 6b1ee75710761f8d126bb833) e ícone travessia; espelho publicado em 13/12 |

## Para criar os que faltam
1. Rode `python3 montar.py <modulo>`.
2. Crie o item em PT com `<slug>-pt.json`, com `cmsLocaleIds` PT e isDraft false.
3. Acrescente EN, ES e FR com o mesmo id.
4. Nas línguas EN, ES e FR, troque a URL da foto e do ícone pelas URLs do CDN do Webflow que voltaram na criação em PT. Assim não se criam assets duplicados.

**Atenção:** cada gravação no Webflow devolve o corpo inteiro, cerca de 9 mil tokens. Vale fazer um perfil por agente.

**Foto que ainda falta:** o vitral de Gago Coutinho (`Vitral__Pedro__lvares_Cabral...-7e2aea64`) não saiu no Action. Antes de criar o perfil, confira se ele saiu ou tire a figura.

## Como desfazer
Marque o item 6b1ee6060c40ff8c33c537a9 como isDraft true nas 4 línguas e publique só o espelho. Não apague nada.


### Alexandra David-Néel (13/12, ~15h45)
Como desfazer: marcar o item 6b1ee75710761f8d126bb857 como isDraft true nas 4 línguas e publicar só o espelho. Nada foi apagado.

## Sacadura Cabral (13/12/2026)
- Item `6b1ee7659558554e0a53140f`, criado nas 4 línguas e publicado só no espelho (tarefa c665b779).
- Foto: asset `6b1ee7659558554e0a53140a`. Ícone: perereca-aviao, asset `6b0c6a4b67f0b8c243a7eeea`.
- A foto do Commons `Sacadura_cabral.JPG` é um busto de bronze, e não um retrato de uniforme. O alt e a legenda precisam ser corrigidos.
- O link para /explorers/gago-coutinho dá 404 até o perfil de Gago Coutinho ser criado.
- **Como desfazer:** marcar o item como isDraft true nas 4 línguas e publicar só o espelho. Não apagar nada.

## Aurel Stein (13/12, por volta das 16h)
- Item `6b1eeb8f668f9a7a43ea4d60`, slug `aurel-stein`. Criado nas 4 línguas com isDraft false.
- Foto: retrato da Wellcome Collection (CC BY 4.0), fileId `6b1eeb8f668f9a7a43ea4d5b`. Ícone: travessia.
- Dados: `ferramentas/exploradores/lote-b1/aurel_stein.py`. Fieldsets: `aurel-stein-{pt,en,es,fr}.json`.
- Ligação: a descoberta `dunhuang-library-cave` (6b1ee25d884bd409ec94ead6) recebeu `exploradores-ligados = [Stein]` nas 4 línguas. Antes o campo estava vazio (null).
- Como desfazer: marcar o item de Stein com isDraft true nas 4 línguas, esvaziar `exploradores-ligados` da descoberta de Dunhuang nas 4 línguas e publicar só o espelho.

## Paul Pelliot (13/12, por volta das 16h05)
- **Perfil:** item `6b1eeb8b5743661db87e12e3` (`/explorers/paul-pelliot`), nas 4 línguas, categoria Desertos e grandes travessias, com o ícone de travessia.
- **Foto principal:** Pelliot na gruta 17 em 1908, de Charles Nouette, domínio público. fileId `6b1eeb8b5743661db87e12dd`.
- **Bloco "Fato, dúvida e debate":** trata a retirada dos manuscritos como tema sensível e discutido.
- **Gerador:** `ferramentas/exploradores/pelliot/` (`dados.py` e `montar.py`). Os payloads estão em `paul-pelliot-{pt,en,es,fr}.json`.
- **Ligação:** em `dunhuang-library-cave` (`6b1ee25d884bd409ec94ead6`), o campo `exploradores-ligados` passou de `[6b1eeb8f668f9a7a43ea4d60]` para `[6b1eeb8f668f9a7a43ea4d60, 6b1eeb8b5743661db87e12e3]` nas 4 línguas.
- **Link para Aurel Stein:** não entrou no corpo, porque o perfil dele ainda respondia 404. Para pôr depois, rode `montar.fd(l, img, foto, True)` e reenvie o corpo.
- **Piri Reis em francês (`6b1ee8c03abe361cc1c8bea4`):** o corpo foi reenviado a partir de `ferramentas/herois/saida/piri-reis-fr.final.json`, o que corrigiu "inféchie" para "infléchie".
- **Como desfazer:**
  1. Marque Pelliot como rascunho nas 4 línguas.
  2. Na Descoberta, volte `exploradores-ligados` para `[6b1eeb8f668f9a7a43ea4d60]`.
  3. Publique só o espelho.
