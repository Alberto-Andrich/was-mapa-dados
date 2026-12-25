# Crédito "/WAS" nas fotos dos autores da casa (24/12/2026)
Pedido do Alberto: "Foto: Alexandre Socci/WAS". Vale para Alberto Andrich, Ruver Bandeira, Alexandre Socci, Valter Patrial, Roy Rudnick, Michelle Weiss e, desde 24/12 às 19h31, Arthur Simões e Igor Bely; às 21h27, Mike O'Shea.

| arquivo | para quê |
|---|---|
| `regra.py` | a regra, a lista de nomes e as classes de caso |
| `creditos_was.py` | lê o CMS pela API, nas 4 línguas, e troca (`teste`, `gravar`, `desfazer <pasta>`) |
| `levanta.py`, `corpus.py` | contam os créditos nos backups e em v1/, sem rede |
| `testes.py` | testes locais, com os corpos reais dos backups e uma API de mentira |
| `relatorio.md` | contagens, exemplos, dúvidas e arquivos de v1/ que pedem versão nova |

## A regra
Desde 24/12 20h29 (Alberto): ganha " / WAS", com espaços ("Nome / WAS"), só quando o texto visível diz que a pessoa é autora da foto: "Foto: Nome", "Foto de abertura e galeria: Nome", "© Nome", "Fotos: galerias, Nome; ..." ou campo próprio de crédito. Dois ou mais nomes da lista juntos ganham um só "/WAS" no fim ("Roy Rudnick e Michelle Weiss/WAS"), como no teaser.
Não muda: título, livro, perfil, texto corrido, alt, dados estruturados, "Foto: arquivo de Nome", "Foto de Nome" (pode ser foto DA pessoa), "Imagem:" (quadro de filme), licença livre, crédito dividido com quem não é da lista e o que já traz a WAS.
Opções: `PADRONIZAR=sim` troca "Nome / WAS" e "Nome / World Adventure Society" por "Nome/WAS". `OUTRA=somar` troca "Nome / Rota Polar" por "Nome/WAS / Rota Polar".

## Como rodar
1. GitHub → Actions → Creditos WAS → Run workflow, `modo` = teste. Não muda nada no site. Sai `backup-webflow/creditos-was-<data>-<hora>/relatorio-teste.md`.
2. Ler as trocas no relatório. Rodar de novo com `modo` = gravar e as MESMAS opções.
3. Publicar só o espelho e conferir uma página por tipo, em tema claro e escuro.
Na gravação, cada item é relido antes; se alguém mexeu nele no meio, é pulado. Depois é relido e conferido.
Desfazer: `PADRONIZAR=... OUTRA=... python3 ferramentas/creditos-was/creditos_was.py desfazer <pasta>`, com as opções usadas ao gravar. O workflow não tem esse modo; precisa do segredo no ambiente.
