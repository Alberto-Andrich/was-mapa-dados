# Modelo Grandes exploradores, 24/12/2026
Antes: imagem de compartilhamento nas configurações da página = campo `foto-principal` (ImageRef); head vazio; footer com mini-mapa-v133.js.
Depois: configuração vazia; head com uma linha `og:image` que junta `foto-principal` e `foto-de-compartilhamento-worker` (igual ao modelo dos livros); footer com v134.
Desfazer: pôr de volta `openGraph.imageUrl` = {{wf {"path":"foto-principal","type":"ImageRef"\} }} e esvaziar o head.
