# Linha do tempo vazia na home — 13/12/2026

**Sintoma:** na home do espelho, a Linha do tempo montava a moldura (abas, temas, régua, botões, cartão), mas nenhum marco aparecia.

**Causa:** um erro de escopo em `linha-do-tempo-1.8.8.js`, que já vinha da 1.8.7.
- A função `vale()`, que decide se um marco aparece conforme os temas ligados (incluindo o th2, os temas secundários), ficou fora da função `iniciar()`.
- A variável `FILT` foi declarada dentro de `iniciar()`, então `vale()` não a enxergava.
- Resultado: `ReferenceError: FILT is not defined` dentro de `desenha()`.
- O erro era engolido pelo `.catch` do carregamento, depois que a mensagem "carregando" já tinha sido removida. Por isso não aparecia nenhum aviso.

**Correção:** `linha-do-tempo-1.8.9.js`, commit 8189780.
- Tem `var FILT={}` no escopo de fora, antes de `vale()`. Dentro de `iniciar()`, `FILT={}` vira só uma atribuição.
- O resto é igual à 1.8.8. O arquivo 1.8.8 não foi alterado.

**Webflow:**
- Embed da home: página 64deae254b5dc28b31804160, elemento 5dc554ad-87d5-9c37-ce6e-cb8e1a700152.
- Mudança: `F='linha-do-tempo-1.8.8.js'` passou para `'linha-do-tempo-1.8.9.js'`.
- Publicado só no espelho.

**Como desfazer:**
1. Colar `embed-home-antes.html` de volta nesse embed.
2. Publicar só o espelho.

Isso devolve a 1.8.8, que fica vazia.

**Varredura feita depois da correção:** não há outros lugares carregando `linha-do-tempo-1.8.8.js`.
- **Código geral do site** (head e footer): nenhuma referência.
- **Repositório:** só o backup acima.
- **HTML publicado no espelho:** /, /en, /es e /fr carregam a 1.8.9. Não carregam a Linha do tempo:
  - /sobre-a-was/linha-do-tempo, que é a história da WAS, outra coisa;
  - /en/sobre-a-was/linha-do-tempo;
  - /mundo-was/mapa-da-aventura;
  - /on-this-day;
  - /radar.
- **Embed da home:** é um só, e as 4 línguas herdam o código dele.
