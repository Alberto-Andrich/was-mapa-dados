# Capa v2 da home: troca no Designer (Alberto)

Por quê: hoje o script wascapamapaw 1.1.0 troca a foto depois que a página começa a carregar, mas o navegador ainda baixa a capa antiga do CDN do Webflow (capa-v12-rotas299, ~278 MB/mês). Trocando o elemento Image por um Code Embed, só a v2 do Worker é baixada.

1. Abra o Designer do site WAS e a página **Home** (idioma Português, o primário).
2. No **Navigator** (ícone de camadas, à esquerda), procure o bloco **wascapa-link** e, dentro dele, **wascapa-img**. Dentro está o elemento **Image** da capa.
3. Clique no Image para selecioná-lo. **Tire um print da tela** com o painel de configurações dele aberto (engrenagem, à direita) e mande para o Claude, antes de apagar.
4. Com o Image selecionado, abra o painel **Add** (tecla A, ou o +), arraste um **Code Embed** para dentro de **wascapa-img**, logo abaixo do Image (no Navigator ele deve aparecer no mesmo nível do Image, dentro de wascapa-img).
5. Na janela do Code Embed, cole o código abaixo e clique em **Save & Close**.
6. Selecione o **Image** antigo e aperte **Delete**.
7. **NÃO clique no botão azul Publish.** Avise o Claude: ele publica só no espelho, confere nos dois temas e tira o script provisório.

Código para colar:

```html
<img src="https://was-mapa-dados.albertoandrich.workers.dev/v1/home/mapa-capa-v2-1600.webp" srcset="https://was-mapa-dados.albertoandrich.workers.dev/v1/home/mapa-capa-v2-480.webp 480w, https://was-mapa-dados.albertoandrich.workers.dev/v1/home/mapa-capa-v2-960.webp 960w, https://was-mapa-dados.albertoandrich.workers.dev/v1/home/mapa-capa-v2-1600.webp 1600w, https://was-mapa-dados.albertoandrich.workers.dev/v1/home/mapa-capa-v2-2400.webp 2400w" sizes="100vw" width="2400" height="1216" fetchpriority="high" decoding="async" alt="Mapa-múndi do Alasca à Sibéria, da Groenlândia à Antártica, com os pontos de aventura da WAS e as rotas das grandes expedições">
```

Depois (Claude): tirar wascapamapaw da home, publicar o espelho, conferir a capa nas 4 línguas e nos 2 temas; se o texto alternativo em EN/ES/FR ficar em português, fazer um script pequeno que troca o alt pela língua.
Desfazer: apagar o Code Embed e pôr de volta um Image com a capa antiga (print do passo 3).
