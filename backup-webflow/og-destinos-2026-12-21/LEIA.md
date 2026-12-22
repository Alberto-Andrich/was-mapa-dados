# og:image dos destinos pelo Worker (21/12/2026, chat 71)
- Problema: destinos sem Foto principal (e61 em diante) saíam com og:image vazio; no WhatsApp e no Facebook o link aparecia sem foto.
- Solução: campo novo no CMS Destinos, `foto-de-compartilhamento-worker` (texto, endereço v1/leves-h/...-1600.webp), e uma linha no fim do head do modelo Destinos (página 6b0837c91c01a8c7356ac753):
  `<meta property="og:image" content="{{wf {&quot;path&quot;:&quot;foto-de-compartilhamento-worker&quot;,&quot;type&quot;:&quot;PlainText&quot;\} }}">`
- A API ACEITA campo do CMS dentro do código livre da página (set_page_freeform_code). Isto derruba a nota antiga de que o og:image só se ligava pelo Designer.
- O og:image vazio do Webflow continua antes do nosso. Conferir uma vez no depurador do Facebook quando o domínio oficial for publicado.
- Desfazer: tirar a última linha do head do modelo (o resto do head é igual a html-leve-2026-12-21/modelos/tpl_destinations_head.html, sem os comentários).
