# Criar "Acompanhe a WAS" (/about/follow-the-was) no espelho (30/12/2026)
**Nada foi gravado no Webflow.** Arquivo gerado por `monta.py 1.0.0`: não editar à mão.

## O caminho escolhido
Duplicar **/trip-plan** (`6b2c5f149e124f13db34d015`), que tem só menu, cabeçalho com um H1, uma seção curta, um bloco vazio e rodapé. O que fazemos (`64deae254b5dc28b318042a2`) teria muito mais coisa para apagar. A cópia guarda os mesmos ids e os textos das 4 línguas, e não traz o código da página (dossiê 20/12, item 154).
**Texto e Google:** o texto do RSS entra como texto de verdade do Webflow, traduzido por língua: sai no HTML e o Google lê sem script. Quatro embeds poriam as 4 línguas juntas em cada página, porque a API não grava embed por língua.
Só o esquema dos 4 caminhos e a caixa de copiar vêm de script. Se ele falhar, ficam o título e o texto, com o endereço do RSS por escrito.

## Arquivos
| Arquivo | O que é |
|---|---|
| `v1/acompanhe/acompanhe-1.0.0.js` (14539 bytes) | esquema e botão de copiar, 4 línguas |
| `v1/acompanhe/acompanhe-1.0.0.css` (6771 bytes) | estilo e ícone do cabeçalho |
| `v1/icones-cabecalho/acompanhe-1.svg` | ondas de sinal, em branco |
| `linguas.py`, `textos.json` | montam o JSON das traduções (passo 6) |
| `monta.py`, `acompanhe.src.js`, `passos.modelo.md`, `teste.py` | fontes e teste |

## Passos
Em toda chamada: `session_id`, `agent_id` e `context`. Nas de `data_element_tool` e `data_element_builder`, também `siteId` = `5c8fb586e1e6032286bcf1ef` e `pageId` = o id novo. O JSON abaixo é o valor de `actions`. **Trocar `ID_DA_PAGINA_NOVA` pelo id que o passo 1 devolver**, em todos os blocos.

### 0. Subir os 3 arquivos de `v1/`
Conferir que os três abrem no Worker (200) antes do passo 7. O `integrity` só vale para estes arquivos exatos.

### 1. Criar em rascunho: `data_pages_write_tool`
Pasta ABOUT = `64deae254b5dc28b318042de`. O endereço estava livre na leitura de hoje (211 páginas).
```json
[
 {
  "label": "criar",
  "create_page": {
   "site_id": "5c8fb586e1e6032286bcf1ef",
   "title": "Acompanhe a WAS",
   "slug": "follow-the-was",
   "parentFolderId": "64deae254b5dc28b318042de",
   "draft": true,
   "duplicateOf": "6b2c5f149e124f13db34d015",
   "seo": {
    "title": "Acompanhe a WAS: newsletter, redes e RSS",
    "description": "Quatro jeitos de acompanhar a World Adventure Society: newsletter, Instagram, YouTube e RSS. Veja como usar o RSS em três passos."
   },
   "openGraph": {
    "titleCopied": true,
    "descriptionCopied": true
   }
  }
 }
]
```
Conferir com `data_pages_read_tool`: `draft` = true, `publishedPath` = `/about/follow-the-was`.
```json
[
 {
  "label": "meta",
  "get_page_metadata": {
   "page_id": "ID_DA_PAGINA_NOVA"
  }
 }
]
```

### 2. Título e SEO em en, es e fr: `data_pages_write_tool`
```json
[
 {
  "label": "seo-linguas",
  "bulk_update_pages": {
   "site_id": "5c8fb586e1e6032286bcf1ef",
   "pages": [
    {
     "id": "ID_DA_PAGINA_NOVA",
     "localeId": "6b084c5316d65d07bf2c66d0",
     "title": "Follow WAS",
     "seo": {
      "title": "Follow WAS: newsletter, social media and RSS",
      "description": "Four ways to follow the World Adventure Society: newsletter, Instagram, YouTube and RSS. See how to use RSS in three steps."
     },
     "openGraph": {
      "titleCopied": true,
      "descriptionCopied": true
     }
    },
    {
     "id": "ID_DA_PAGINA_NOVA",
     "localeId": "6b084c5316d65d07bf2c66d1",
     "title": "Sigue a la WAS",
     "seo": {
      "title": "Sigue a la WAS: newsletter, redes y RSS",
      "description": "Cuatro maneras de seguir a la World Adventure Society: newsletter, Instagram, YouTube y RSS. Mira cómo usar el RSS en tres pasos."
     },
     "openGraph": {
      "titleCopied": true,
      "descriptionCopied": true
     }
    },
    {
     "id": "ID_DA_PAGINA_NOVA",
     "localeId": "6b0db0cbbd280a2da6c9d11a",
     "title": "Suivre la WAS",
     "seo": {
      "title": "Suivre la WAS : newsletter, réseaux et RSS",
      "description": "Quatre façons de suivre la World Adventure Society : newsletter, Instagram, YouTube et RSS. Voyez comment utiliser le RSS en trois étapes."
     },
     "openGraph": {
      "titleCopied": true,
      "descriptionCopied": true
     }
    }
   ]
  }
 }
]
```

### 3. Conferir a cópia: `data_element_tool`
```json
[
 {
  "label": "arvore",
  "get_all_elements": {
   "depth": -1
  }
 }
]
```
Têm de aparecer, com `component` = id novo: H1 `029b97b6…`, `dw-wrap` `f69bc8ee…5c8b`, abertura `…5c7b`, nota `…5c8a`, bloco `8b36b7fb…f820`. **Se algum faltar, parar.** Guardar esta resposta.

### 4. H1 em português e apagar o que sobra da cópia: `data_element_tool`
**Olhar o `pageId` antes:** com o id de /trip-plan, apagaria a página de verdade.
```json
[
 {
  "label": "h1-pt",
  "set_text": {
   "id": {
    "component": "ID_DA_PAGINA_NOVA",
    "element": "029b97b6-9ae0-93fe-d849-21645a9b14f9"
   },
   "text": "Acompanhe a WAS"
  }
 },
 {
  "label": "tira-abertura",
  "remove_element": {
   "id": {
    "component": "ID_DA_PAGINA_NOVA",
    "element": "f69bc8ee-e7c3-6134-c730-db563fa65c7b"
   }
  }
 },
 {
  "label": "tira-nota",
  "remove_element": {
   "id": {
    "component": "ID_DA_PAGINA_NOVA",
    "element": "f69bc8ee-e7c3-6134-c730-db563fa65c8a"
   }
  }
 },
 {
  "label": "tira-plano",
  "remove_element": {
   "id": {
    "component": "ID_DA_PAGINA_NOVA",
    "element": "8b36b7fb-3f8d-f71e-9257-6b5d158df820"
   }
  }
 }
]
```

### 5. Pôr o texto: `data_element_builder`
Usa classes que já existem (`dw-h2`, `dw-p`). Uma chamada só; se um elemento falhar, nada é gravado.
```json
[
 {
  "build_label": "texto-rss",
  "parent_element_id": {
   "component": "ID_DA_PAGINA_NOVA",
   "element": "f69bc8ee-e7c3-6134-c730-db563fa65c8b"
  },
  "creation_position": "append",
  "return_element_info": true,
  "element_schema": {
   "type": "DivBlock",
   "set_attributes": {
    "attributes": [
     {
      "name": "id",
      "value": "was-acompanhe-texto"
     }
    ]
   },
   "children": [
    {
     "type": "Heading",
     "set_style": {
      "style_names": [
       "dw-h2"
      ]
     },
     "set_text": {
      "text": "RSS: o que é"
     },
     "set_heading_level": {
      "heading_level": 2
     },
     "set_attributes": {
      "attributes": [
       {
        "name": "id",
        "value": "rss"
       }
      ]
     }
    },
    {
     "type": "Paragraph",
     "set_style": {
      "style_names": [
       "dw-p"
      ]
     },
     "set_text": {
      "text": "RSS é um endereço que mostra as páginas novas de um site. Um aplicativo leitor consulta esse endereço e reúne as novidades da WAS com as de outros sites que você segue."
     }
    },
    {
     "type": "DivBlock",
     "set_attributes": {
      "attributes": [
       {
        "name": "id",
        "value": "was-rss-endereco"
       }
      ]
     },
     "children": [
      {
       "type": "Paragraph",
       "set_style": {
        "style_names": [
         "dw-p"
        ]
       },
       "set_text": {
        "text": "Endereço do RSS em português: https://www.worldadventuresociety.org/rss.xml"
       }
      }
     ]
    },
    {
     "type": "Heading",
     "set_style": {
      "style_names": [
       "dw-h2"
      ]
     },
     "set_text": {
      "text": "Três passos"
     },
     "set_heading_level": {
      "heading_level": 2
     },
     "set_attributes": {
      "attributes": [
       {
        "name": "id",
        "value": "passos"
       }
      ]
     }
    },
    {
     "type": "DivBlock",
     "set_attributes": {
      "attributes": [
       {
        "name": "id",
        "value": "was-passos"
       },
       {
        "name": "role",
        "value": "list"
       }
      ]
     },
     "children": [
      {
       "type": "Paragraph",
       "set_style": {
        "style_names": [
         "dw-p"
        ]
       },
       "set_text": {
        "text": "Copie o endereço acima."
       },
       "set_attributes": {
        "attributes": [
         {
          "name": "role",
          "value": "listitem"
         }
        ]
       }
      },
      {
       "type": "Paragraph",
       "set_style": {
        "style_names": [
         "dw-p"
        ]
       },
       "set_text": {
        "text": "Abra um leitor de RSS, como Feedly ou Thunderbird."
       },
       "set_attributes": {
        "attributes": [
         {
          "name": "role",
          "value": "listitem"
         }
        ]
       }
      },
      {
       "type": "Paragraph",
       "set_style": {
        "style_names": [
         "dw-p"
        ]
       },
       "set_text": {
        "text": "Cole o endereço onde o leitor pede para adicionar um site."
       },
       "set_attributes": {
        "attributes": [
         {
          "name": "role",
          "value": "listitem"
         }
        ]
       }
      }
     ]
    },
    {
     "type": "Paragraph",
     "set_style": {
      "style_names": [
       "dw-p"
      ]
     },
     "set_text": {
      "text": "Se abrir o endereço no navegador, você verá código. É normal."
     }
    },
    {
     "type": "Heading",
     "set_style": {
      "style_names": [
       "dw-h2"
      ]
     },
     "set_text": {
      "text": "Para quem serve"
     },
     "set_heading_level": {
      "heading_level": 2
     },
     "set_attributes": {
      "attributes": [
       {
        "name": "id",
        "value": "para-quem"
       }
      ]
     }
    },
    {
     "type": "Paragraph",
     "set_style": {
      "style_names": [
       "dw-p"
      ]
     },
     "set_text": {
      "text": "Para quem quer saber das novidades sem deixar o e-mail e sem depender de rede social. Também ajuda professores, jornalistas e bibliotecas."
     }
    },
    {
     "type": "Paragraph",
     "set_style": {
      "style_names": [
       "dw-p"
      ]
     },
     "set_text": {
      "text": "A lista traz até 40 páginas recentes, entre guias, reportagens, histórias, exploradores e galerias. Cada uma vem com título, resumo e link."
     }
    }
   ]
  }
 }
]
```

### 6. Traduzir: `data_localization_tool`
Ler o português:
```json
[
 {
  "label": "pt",
  "get_page_content": {
   "page_id": "ID_DA_PAGINA_NOVA"
  }
 }
]
```
Guardar a resposta inteira num arquivo e rodar `python3 -B linguas.py ID_DA_PAGINA_NOVA resposta.json > actions.json`. Sai o `actions` pronto, com 12 textos por língua (H1 e 11 do corpo), para `data_localization_tool`. O programa para se o texto em português não for exatamente o esperado. Os ids dos parágrafos só existem depois do passo 5; por isso este JSON não pode vir pronto.

### 7. Código da página: `data_scripts_tool`
```json
[
 {
  "label": "head",
  "set_page_freeform_code": {
   "page_id": "ID_DA_PAGINA_NOVA",
   "location": "head",
   "content": "<!-- 30/12: estilo e ícone da página (acompanhe 1.0.0). Desfazer: apagar este comentário e a linha seguinte. -->\n<link rel=\"stylesheet\" href=\"https://was-mapa-dados.albertoandrich.workers.dev/v1/acompanhe/acompanhe-1.0.0.css\" integrity=\"sha384-P+wdqnRij6OmwXTklyCXRZySPFzifNSYckvHvFJmiIujrmAkdrGxgR1XIuZURxjz\" crossorigin=\"anonymous\">"
  }
 },
 {
  "label": "footer",
  "set_page_freeform_code": {
   "page_id": "ID_DA_PAGINA_NOVA",
   "location": "footer",
   "content": "<!-- 30/12: esquema dos 4 caminhos e botão de copiar (acompanhe 1.0.0). Desfazer: apagar este comentário e a linha seguinte. -->\n<script src=\"https://was-mapa-dados.albertoandrich.workers.dev/v1/acompanhe/acompanhe-1.0.0.js\" integrity=\"sha384-A0ARVEu2/Y+zbKxG/mkx/o0heuXTH40s7thFDNWg5dKjNgjXtX8J28ET08jO0Lsw\" crossorigin=\"anonymous\" defer></script>"
  }
 }
]
```

### 8. Conferir antes de publicar
`data_localization_tool`: 12 textos em cada língua, nenhum de "Se eu não voltar".
```json
[
 {
  "label": "pt",
  "get_page_content": {
   "page_id": "ID_DA_PAGINA_NOVA"
  }
 },
 {
  "label": "en",
  "get_page_content": {
   "page_id": "ID_DA_PAGINA_NOVA",
   "localeId": "6b084c5316d65d07bf2c66d0"
  }
 },
 {
  "label": "es",
  "get_page_content": {
   "page_id": "ID_DA_PAGINA_NOVA",
   "localeId": "6b084c5316d65d07bf2c66d1"
  }
 },
 {
  "label": "fr",
  "get_page_content": {
   "page_id": "ID_DA_PAGINA_NOVA",
   "localeId": "6b0db0cbbd280a2da6c9d11a"
  }
 }
]
```
`data_scripts_tool`: igual ao passo 7.
```json
[
 {
  "label": "cod",
  "get_page_freeform_code": {
   "page_id": "ID_DA_PAGINA_NOVA"
  }
 }
]
```

### 9. Tirar do rascunho: `data_pages_write_tool`
A partir daqui, **qualquer publicação no oficial leva a página junto**.
```json
[
 {
  "label": "tirar-do-rascunho",
  "update_page_settings": {
   "page_id": "ID_DA_PAGINA_NOVA",
   "draft": false
  }
 }
]
```

### 10. Publicar só o espelho: `data_publish_tool`
```json
[
 {
  "label": "so-espelho",
  "publish_site": {
   "site_id": "5c8fb586e1e6032286bcf1ef",
   "customDomains": [],
   "publishToWebflowSubdomain": true
  }
 }
]
```

### 11. Olhar no espelho
`/about/follow-the-was`, `/en/…`, `/es/…`, `/fr/…`, em 1440 e 390, claro e escuro: um H1; ícone das ondas; esquema antes do texto; botão "Ver como" desce até o RSS; copiar funciona; menu e rodapé iguais aos das outras.

## Depois
- **Busca:** nenhum arquivo para mudar à mão. O índice é refeito a partir do espelho e pega página nova sozinho. Uma linha em `ENTRADAS-NO-SITE.md` dispara a rodada; fazer isso só **depois** do passo 10. Na busca entram título e descrição nas 4 línguas.
- **Menu e rodapé:** nenhum link aponta para a página ainda. O botão de RSS não foi tocado.
- **Endereço do RSS:** a página mostra o do site oficial. No espelho o texto é o mesmo.

## Desfazer
- Página inteira: voltar ao rascunho e publicar o espelho (e o oficial, se já tiver ido).
```json
[
 {
  "label": "rascunho",
  "update_page_settings": {
   "page_id": "ID_DA_PAGINA_NOVA",
   "draft": true
  }
 }
]
```
- Só o esquema: apagar as 2 linhas do rodapé da página. Só o ícone e o estilo: as 2 linhas do head (volta o ícone herdado).
- Trocar o ícone: arquivo novo `acompanhe-2.svg`, `monta.py` com versão nova e o head da página.

## Testado
`python3 -B teste.py 1.0.0 PASTA`: Chrome, 4 línguas, claro e escuro, 1440, 820, 390 e 320, mais sem script em 390. Mede contraste, rolagem lateral, cortes, H1, ids repetidos, ícone, copiar, âncora, `integrity` e o `linguas.py`.
**Atenção para quem mexer:** enquanto a página carrega, o tema troca `/about/` por `/sobre-a-was/` no endereço. O script aceita os dois.
**Não testado:** as chamadas da API, a página real, o rodapé de verdade, Safari e Firefox. O HTML foi imitado com as medidas das classes lidas do Webflow, e a letra Lato foi trocada pela Carlito.
