# Avisos que faltavam, guias 1 a 18 das "Importantes" (26/12/2026)
**Nada foi gravado no site. Segunda leitura feita: ver SEGUNDA-LEITURA.md, que vale mais que as dúvidas abaixo.**
Fila: `ferramentas/cms/fila/avisos-imp-1-2026-12-26.json` (17 guias, 4 línguas, 68 itens). Textos: `textos.py`. Fontes: `fontes.py`. Antes e depois em HTML: `base/` e `novo/`.
Refazer: `python3 base.py` (na raiz do repo), depois `python3 monta.py` e `python3 teste.py`.

## Como gravar
1. `gravar.py` em modo teste. 2. `python3 ferramentas/uma-foto/confere_trava.py <fila> <backup do teste>`. 3. Gravar só com PODE GRAVAR.
O `gravar.py` confere só os trechos "antes". Quem compara o SHA do corpo inteiro é o `confere_trava.py`: não pular o passo 2.

## Fora da fila: Puncak Jaya (`carstensz-pyramid`)
O risco existe, mas não achei fonte oficial. Só ExplorersWeb (13/03/2025: queda de pedra "somewhat common", https://explorersweb.com/carstensz-pyramid-a-climbers-guide/) e Global Rescue (03/11/2011: deslizamento de pedras no pé da montanha feriu carregadores, https://www.globalrescue.com/?p=24421).
Rascunho, se o Alberto aceitar fonte de montanhismo: "Caem pedras na parede com alguma frequência, segundo o site de montanhismo ExplorersWeb (março de 2025). Use capacete do começo ao fim, não fique embaixo de outra equipe e grite se soltar uma pedra."

## Conferir na segunda leitura
- As páginas foram lidas por ferramenta de resumo, muitas em cópia guardada. Não vi os originais inteiros.
- **Só imprensa, citando órgão oficial:** Aconcágua (queda, Los Andes), Lhotse (Everest Chronicle), Kamchatka (Tourdom; MSK1), Madeira (Diário de Notícias, RTP, Observador), Tayrona (El Heraldo, de 2020).
- **Sem data na página:** tabelas de malária da CDC, DAN, IFCN, Smartraveller, dicas do Havaí. O regulamento do Aconcágua é de 2018; o relatório da Fürstensteig, de 2021; o OSAC das Ilhas Marshall, de 2020; o folheto da CONAF, da temporada 2022-2023.
- **Bikini:** nenhuma fonte oficial fala de tubarão ali. "Há muitos tubarões" vem do próprio guia; os conselhos são do Havaí.
- **El Nido:** corrente não foi afirmada (o Reino Unido só diz que o mar pode ser muito perigoso). Câmara de Puerto Princesa: só o barco Aggressor; o texto diz que não confirmamos.
- **Dwejra:** o comunicado do governo de Malta não abriu; usei Malta Invest. O edital europeu TED de 24/07/2026 pede outra câmara para o mesmo hospital: conferir se a de março segue em uso.
- **Krakatoa:** a BMKG cita gás de forma geral. Em novembro o satélite não via enxofre. O Badan Geologi não lista gás entre os perigos.
- **Ngorongoro:** não achei a regra da NCAA sobre descer do carro. O texto usa o aviso britânico, e "não desça do jipe" é conselho.
- **Torres del Paine:** o guia já dizia "Use só as pontes e passarelas". Acrescentei o porquê e a regra do joelho. A ponte Guardas, no Circuito O, estava fechada em 12/08/2026 (g5noticias): não sei se reabriu e não mexi nisso.
- **Conselhos sem fonte própria, de bom senso:** não parar embaixo de paredão ou encosta com neve; capacete na Fürstensteig; crampons, piqueta e capacete no Aconcágua; esperar 24 horas para voar; perguntas ao operador em Bikini; segurar as crianças e não tocar na água em Kamchatka; não pôr braço para fora em Ngorongoro.
- A frase de data diz só o que foi conferido hoje em cada guia (por exemplo, "Aviso de malária conferido em 26 de dezembro de 2026"), e não "perigos naturais e de saúde", como no lote dos 14.
- `atualizado-em` passa para 26/12/2026, como no lote dos 14.
- Tema claro e escuro: não vi. Só usei classes que o guia já tem.
