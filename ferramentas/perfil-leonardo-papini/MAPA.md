# Mapa da WAS no perfil de Leonardo Papini (26/12/2026)
Regra do Alberto (26/12, 19h06): perfil usa o mapa da WAS, um só, com tudo da pessoa. Sai o mapa desenhado. Nada foi publicado nem gravado.

## 1. Rodapé do modelo Aventureiros (v4 → v5)
Sai: `mini-mapa-aventureiros-v4.js` (integrity `sha384-TpW2ionfvPwRAItk3/Dysi2JxjuSoKPTG8jZNlq5XVkU4ra8RWE0o8XuFrxQXyiL`)
Entra (o arquivo precisa estar no Worker antes):
```html
<script src="https://was-mapa-dados.albertoandrich.workers.dev/v1/mini/mini-mapa-aventureiros-v5.js" integrity="sha384-BMhqEpk03QU5gNJ3mOdrT4f4kqcWUbZ8SYHZok1SIpnWYishinzEyVCblnBrqV8k" crossorigin="anonymous" defer></script>
```
Se a linha de hoje tiver outros atributos, manter e trocar só o nome e o integrity. **Desfazer:** voltar para a v4.

## 2. Texto do perfil
Fila `ferramentas/cms/fila/perfil-leonardo-papini-2.json` (refeita, 4 línguas, 23 trocas cada; as correções de antes continuam). Ordem: primeiro o rodapé, depois a fila. Com a v4, o lugar do mapa ficaria só com a legenda.
O lugar do mapa é `<figure class='dw-fig-map'>` só com a legenda, como em Mike O’Shea. O script acha pelo endereço (`leonardo-papini`).

## 3. O mapa
16 pontos e 1 rota (2022, traçado aproximado). `gerar-v5.py` faz a v5 e prova que, sem o cabeçalho e `leonardo-papini`, ela é a v4 byte a byte.
A rota antiga (`rota-2022.json`) cortava terra. `mapas/rota_mar.py` refez pelo mar: `rota-2022-mar.json`, 139 pontos, 0 em terra na curva desenhada, fora o canal do Panamá. O caminho exato entre as paradas não tem fonte.
Ficha de ponto: até 280 letras, porque o mapa corta o resto. O gerador recusa texto maior.

## 4. Fontes abertas em 26/12/2026 (além do FONTES.md)
- Cambridge Bay: Bahia Notícias, 13/11/2022, cita Beto Pandiani e Igor Bely pelo nome. O FONTES.md dizia que nenhuma fonte dava os nomes. Socci é só segundo Léo.
- Hilo, maio de 2022, com Léo a bordo: Jornal Grande Bahia, 20/6/2022.
- Trindade, acesso restrito a militares e pesquisadores: página da Marinha (secirm, node/592), notícia de 17/8/2023, na fala de um aluno do Colégio Naval. Não achei a regra escrita.
- Uyuni, altitude, chuva e agências: governo britânico, páginas Health e Safety and security da Bolívia.
- Antártica, autorização: governo britânico, Entry requirements (vale para expedição britânica); do lado do Brasil, só trecho de busca do Ministério do Meio Ambiente.
- Só do material dele: Uyuni em abril de 2016 (data no nome da foto) e Mar del Plata (nome da foto). Confirmar com o Léo.

## 5. Teste
`teste-mapa.py` (MapLibre real, Chrome sem tela): 390 e 1400 px, claro e escuro, em português; en, es e fr a 1400 claro. Satélite imitado com cor lisa. Não testado: espelho, satélite real, celular de verdade, e en, es, fr no celular e no escuro.
Os SVG (`mapas/` e `v1/exploradores/mapas/`) ficam sem uso.

## 6. Mapa completo (26/12/2026, à noite): v7, ainda não publicada
Pedido do Alberto: todas as viagens grandes. Rotas em `mapas/rotas_viagens.py` (`rotas-viagens.json`): 7 rotas de mar calculadas só pela água, conferidas na curva que o mapa desenha (0 pontos em terra, fora o canal do Panamá, a Lagoa dos Patos e até cerca de 40 km dos portos), e 1 ligação reta por terra (Atibaia a Uyuni, caminho não conhecido). Todas tracejadas: o trajeto entre as paradas é aproximado. Textos e gerador ficam com a conversa principal até a revisão do Léo.
