# Segunda leitura, lote 2 (26/12/2026)
Lido por quem não escreveu. **PODE GRAVAR** a fila principal (`avisos-imp-2`, 16 guias, 64 itens), depois do modo teste e do `confere_trava.py`.
**NÃO GRAVAR** a fila `avisos-imp-2b` (Ometepe e Bjeshkët, 8 itens): a base é antiga.
As fontes foram abertas por ferramenta de resumo, muitas em cópia guardada: não vi os originais inteiros.

| Guia | Veredito | O que mudou e por quê |
|---|---|---|
| rocky-mountain | corrigido | "Se o boletim falar em perigo" era vago. Agora, quem não sabe avaliar a neve fica fora de encosta com mais de 30 graus. A CBS News deu lugar ao relatório oficial do centro do Colorado. Entrou o guia Keyhole do parque, que faltava. |
| komodo | corrigido | O certificado de 2022 vem da agência Antara: dito no texto. Entrou "na dúvida, conte com o risco". |
| phnom-kulen | ajuste | Só redação ("nenhuma das duas fontes"). CDC e Reino Unido conferem. |
| picos-de-europa | corrigido | Saiu o nível dos dias 26 e 27. O texto não envelhece e aponta para o boletim mais novo, no mesmo endereço da AEMET. |
| sint-eustatius | corrigido | Sem fonte oficial: o texto cita o The Daily Herald e o Fodor’s e mantém que não achamos aviso do governo. |
| sutjeska | sem mudança | 70 a 80 ursos confere no plano. Minas já estão no guia. |
| tre-cime | corrigido | A fonte só diz que o caminho 101 sai do Rifugio Auronzo. Imprensa citada. Entrou o boletim oficial do dia da ARPAV. |
| death-valley | corrigido | "Ligue 911" sem avisar que quase não há sinal podia enganar: entrou o que fazer sem sinal (NPS). |
| vanoise, vavau, lake-assal, mount-aragats, bariloche | sem mudança | Números, telefones (DAN, 106), datas e níveis conferem. |
| banc-d-arguin | sem mudança | 6 mortos e 17 feridos de 2022 a março de 2026 conferem. |
| anavilhanas | corrigido | Band e Portal Amazônia deram lugar ao Ministério da Saúde e à FVS-RCP. Entrou lavar com água e sabão. Os ataques de jacaré são "ocasionais" na ficha do ICMBio. |
| azores | corrigido | Saíram V3 e V1 com data. O texto diz que o nível muda e manda ao CIVISA. Não pus a escala: as fontes divergem (V6 ou V7). |
| ometepe | fila 2b | Aviso americano, 118 e furto conferem. O táxi de placa vermelha é conselho britânico; o Canadá fala em táxi rosa com reserva. Falta no guia: os EUA citam risco sério de detenção indevida de americanos. |
| bjeshket | fila 2b | "À beira do abismo" virou "num ponto com risco de cair". Fonte: resgate do Kosovo, citado pelo Telegrafi. |

## Como refazer a 2b
1. `gravar.py` em modo teste com a fila 2b. 2. `python3 base.py`, `python3 monta.py`, `python3 teste.py 2b`. 3. Reler a segurança nova: o aviso pode já estar lá. 4. `python3 confere_trava.py BACKUP 2b`.

## Não conferido
- ivar.uac.pt abre, mas não mostrou os níveis: não sei o nível de hoje nos Açores.
- Não achei fonte oficial para Zeelandia, para o caminho 101 nem para a pedra no Sasso di Landro.
- O número de cobras (mais de 1.800) é da FVS-RCP, lido no Portal Amazônia.
- Tema claro e escuro: não vi na tela. Só classes que o guia já tem.
