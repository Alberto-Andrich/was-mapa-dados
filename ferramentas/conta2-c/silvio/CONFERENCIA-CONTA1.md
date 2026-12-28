# Silvio Martins: conferência da Conta 1

28/12/2026. **Veredito: PODE gravar.** A fila é `silvio-martins-1.json` (4 línguas; corpo, resumo, título e descrição de busca). Nada foi gravado nem publicado.

## O que mudou nos corpos (4 línguas)
1. **Saiu o link do YouTube.** A página do vídeo existe e o oembed responde, mas o tocador pediu login para provar que não é robô. Não deu para provar que toca, e não contornamos.
2. A frase "pode ser visto no YouTube" virou "está publicado no YouTube", que é o que se viu. O título do filme ficou, sem link.
3. No francês, um espaço duplo na lista de fontes.

`campos.json` não mudou.

## O que foi conferido
- **As 4 línguas:** mesma ordem de blocos, mesmo número de parágrafos, mesma linha do tempo, mesmos fatos. Sem travessão.
- **Molde:** todas as âncoras do BASE continuam. A única classe nova é `dw-link`, que o site já usa.
- **BASE e site:** o BASE é igual ao corpo lido no CMS às 14h31 (cópia em `backup-webflow/cms-gravar/`), menos o comentário do alto. Por isso a fila leva o corpo **sem** esse comentário.
- **Links internos:** Antártica, Pantanal, Machu Picchu e Itatiaia estão em `v1/busca/indice.json`, nas 4 línguas.
- **Fotos:** os 12 arquivos leves existem em `v1/leves/`; todas têm crédito.
- **Mapa:** um só, da WAS, com 8 pontos, igual nas 4 línguas.
- **Dados pessoais:** nenhum e-mail, telefone ou endereço. Do nascimento, só o ano.
- **O que ficou de fora** (1994, 1995, 2006, 2010, Amyr Klink, altitude, construção da Comandante Ferraz) não aparece.

## Fontes reabertas agora
- **INCT da Criosfera, UFRGS** (no navegador): confere. A legenda traz "Sílvio Martins, alpinista (CAP)", março de 2013, gás carbônico nos lagos e recuo das geleiras. Fecha a dúvida 1 da segunda leitura.
- **Descrição do vídeo no YouTube:** confere 1990, coordenação e imagens de Silvio, texto de Ana Lúcia Martins, Climb e Tapiri, Tiwanaku, Cusco, 5 dias a pé, VHS. Fecha a dúvida 2. A duração (47min57) não apareceu para mim; vale a leitura da Conta 2.
- **UERJ, notícia 662; Afinaidade; Rádio Câmara:** conferem.
- As outras fontes não foram reabertas agora; valem a segunda leitura.

## Folha de 29/04/1994
Fora do texto. O endereço não está em `FONTES.md`; a busca não achou a matéria e o acesso ao site da Folha foi recusado.

## Foto da geleira Collins
É livre: Scw024000, CC BY-SA 4.0. O nome está em `FOTO-A-PEDIR.txt` e o trecho em `COLLINS.md`. Não está no corpo.
