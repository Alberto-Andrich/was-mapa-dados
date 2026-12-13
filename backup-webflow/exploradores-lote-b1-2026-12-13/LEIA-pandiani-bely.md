# Beto Pandiani e Igor Bely — Grandes exploradores (13/12/2026)

Pedido do Alberto (16:20): incluir Beto Pandiani e Igor Bely na lista de exploradores brasileiros, área Oceanos e navegação.

## O que foi feito
- Coleção Grandes exploradores (6b0837c0a87db1ef502abe95), itens NOVOS, isDraft false, 4 línguas (PT/EN/ES/FR):
  - beto-pandiani · item 6b1ef1d1308ef738e3eb5076 · paises "br", pais-principal "br" · capa 6b1ef1d1308ef738e3eb5070 (Bransfield Strait, Godot13, CC BY-SA 4.0)
  - igor-bely · item 6b1ef28b324727c95a9bd9ca · paises "br fr", pais-principal "br" (francês de nascimento; entra na lista brasileira a pedido do Alberto) · capa 6b1ef28b324727c95a9bd9c4 (Antarctic Sound, Godot13, CC BY-SA 4.0)
- Ícone perereca-bussola (fileId 6b1edd8d60a1d8f8ab319069) nas 4 línguas.
- Os perfis WAS já existentes (/aventureiros-e-exploradores/beto-pandiani e /igor-belly) NÃO foram mexidos; os novos perfis apontam para eles e um para o outro.
- Só o espelho (was-mirror.webflow.io) foi publicado. O site oficial não.
- Fontes dos dados: ferramentas/exploradores/lote-b1/beto_pandiani.py e igor_bely.py (gerados com montar.py). JSON de cada língua nesta pasta (*.json = como gerado; *.cms.json = como enviado).
- montar.py: passou a apagar "deathDate": null do JSON-LD (pessoas vivas). Não muda perfis antigos.

## Pontos em aberto (estão no bloco "Fato e debate")
- Kotic II ou Kotik: as fontes usam Kotic II; falta confirmar a grafia e se foi o mesmo barco no Drake (2003) e na Rota Boreal (2005).
- Rota Polar: ExplorersWeb fala em ~2.500 km e lembra que Arctic Bay fica a menos de 400 km de Pond Inlet (fim da Passagem Noroeste); a expedição fala em ~3.100 km.
- "Primeiro a cruzar o Pacífico Sul sem cabine": só o site do Beto afirma.
- Milhagem do Igor (200 mil em 2008, 300 mil em 2023): só entrevistas.
- Crédito da foto do Bransfield Strait (Godot13) não foi conferido na página do Commons (o Commons estava bloqueado nesta sessão). Conferir.

## Como desfazer
Nunca apagar. Para tirar do ar: data_cms_tool > update_collection_items com isDraft true nos itens 6b1ef1d1308ef738e3eb5076 e 6b1ef28b324727c95a9bd9ca, nas 4 línguas (cmsLocaleId 64deae2f4b5dc28b318084c2, 6b084c5316d65d07bf2c66dc, 6b084c5316d65d07bf2c66dd, 6b0db0cbbd280a2da6c9d11f), e publicar só o espelho (customDomains [], publishToWebflowSubdomain true).
Para corrigir texto: editar o módulo .py, rodar `python3 montar.py beto_pandiani` (ou igor_bely) e atualizar o item com update_collection_items.
Para voltar o montar.py: remover a linha `c = c.replace(', "deathDate": null', '')`.
