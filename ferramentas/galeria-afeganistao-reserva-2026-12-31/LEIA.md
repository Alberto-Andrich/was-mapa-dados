# Galeria do Afeganistão em reserva (31/12/2026, 17h38, ok do Alberto)
Fica fora do ar até ele decidir. Nada foi apagado. O item `64deae264b5dc28b318046dc` (coleção `64deae254b5dc28b318043cd`) está ARQUIVADO no CMS, com "exibir" desligado, nas 4 línguas. Rascunho não bastou: o Webflow continuou mostrando.
O porteiro leva o endereço para `/content/photo-galleries` e tira o cartão do perfil do Roy e da Michelle. A busca não a oferece.
## Voltar
1. CMS: `isArchived` false e `exibir` true nas 4 línguas; publicar.
2. `worker/porteiro.js`: apagar a linha em FECHADAS e o trecho `a.ds-card[href*="weiss-afeganistao"]` (ensaio antes).
3. `ferramentas/busca/gerar_indice.py`: tirar o endereço de EXCL e atualizar o índice.
