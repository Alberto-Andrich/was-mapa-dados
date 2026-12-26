"""Correções das páginas fixas (26/12/2026). Dados puros. (antes, depois) ou (antes, depois, n vezes na página inteira).
Conferido contra: Conhecendo pt = leitura de 25/12; O que fazemos = leitura de 25/12 nas 4 línguas.
Quem somos, Onde estamos, Newsletter pt = só a cópia de 22/12 (VELHAS): se não bater, o texto já mudou; o montador avisa e segue."""
LOCALES = {'en': '6b084c5316d65d07bf2c66d0', 'es': '6b084c5316d65d07bf2c66d1', 'fr': '6b0db0cbbd280a2da6c9d11a'}
PAGINAS = {'conhecendo': '64deae254b5dc28b318041ec', 'o-que-fazemos': '64deae254b5dc28b318042a2', 'quem-somos': '64deae254b5dc28b318042c3',
           'onde-estamos': '64deae254b5dc28b318042a3', 'newsletter': '64deae254b5dc28b318041c1', 'contato': '64deae254b5dc28b3180425a'}
VELHAS = {'quem-somos', 'onde-estamos', 'newsletter'}
T = {
 ('conhecendo', 'pt'): [
  ('aproximar as pessoas e natureza, trazendo a aventura para suas vidas através do conhecimento gerado e do alto grau de inspiração gerado por nossas atividades', 'aproximar as pessoas da natureza, trazendo a aventura para suas vidas através do conhecimento e do alto grau de inspiração gerados por nossas atividades'),
  ('além da disseminação do conhecimento e motivação das pessoas', 'além da disseminação do conhecimento e da motivação das pessoas'),
  ('respeitar a mãe Terra', 'respeitar a Mãe Terra'),
  ('através das das nossas atividades', 'através das nossas atividades'),
  ('enquanto trabalha internamente seu próprio desenvolvimento', 'enquanto trabalham internamente seu próprio desenvolvimento'),
  ('tornar a as atividades', 'tornar as atividades'),
  ('como aventura e exploração são ferramentas poderosas para a educação e conscientização sobre a diversidade e fragilidade', 'como aventura e exploração, são ferramentas poderosas para a educação e a conscientização sobre a diversidade e a fragilidade'),
  ('Nesse sentido buscamos', 'Nesse sentido, buscamos'),
  ('interação co comunidades', 'interação com comunidades'),
  ('público especializado. Este último em constante', 'público especializado, este último em constante'),
  ('programas próprios ou através de parcerias em treinamento e capacitação, sustentabilidade, cultura, etc.', 'programas, próprios ou através de parcerias, em treinamento e capacitação, sustentabilidade, cultura etc.'),
  ('na ética, transparência e no respeito mútuo', 'na ética, na transparência e no respeito mútuo'),
  ('em prol da preservação da natureza e inserção do ser humano na mesma da forma', 'em prol da preservação da natureza e da inserção do ser humano nela da forma'),
  ('Advocacia Ambiental', 'Defesa Ambiental'),
  ('que visam a proteção da natureza e a promoção', 'que visam à proteção da natureza e à promoção'),
  ('esferas da sociedade.Ao unir', 'esferas da sociedade. Ao unir'),
  ('Embaixadores da WAS de Nepal e Singapura', 'Embaixadores da WAS do Nepal e de Singapura'),
  ('Leave no Trace', 'Leave No Trace', 2),
  ('estudantes de Kathmandu', 'estudantes de Katmandu'),
  ('durante uma das palestras enquanto', 'durante uma das palestras, enquanto'),
  ('auxiliar na identificação de áreas de melhoria, definir metas e indicadores de desempenho ambiental e social, e auxiliar na criação de programas', 'auxiliar na identificação de áreas de melhoria, na definição de metas e indicadores de desempenho ambiental e social e na criação de programas'),
  ('WAS organiza eventos emocionantes', 'A WAS organiza eventos emocionantes'),
  ('incentivar o respeito e preservação da natureza', 'incentivar o respeito à natureza e a sua preservação'),
  ('serviços e produtos parceiros', 'serviços e produtos de parceiros', 2),
  ('você contribui com nossa missão', 'você contribui para nossa missão')],
 ('o-que-fazemos', 'pt'): [
  ('disponibilizando o expertise', 'disponibilizando a expertise'),
  ('diversas áreas.Para disseminar', 'diversas áreas. Para disseminar'),
  ('exposições relevantes.Acreditamos que ao unir forças e compartilhar nosso conhecimento, podemos', 'exposições relevantes. Acreditamos que, ao unir forças e compartilhar nosso conhecimento, podemos'),
  ('os envolvidos.Se você', 'os envolvidos. Se você'),
  ('iní\xadcio', 'início'), ('ní\xadveis', 'níveis'),
  ('Em 30 de junho daquele ano foi realizado em São Paulo a primeira edição do evento que tem formato composto', 'Em 30 de junho daquele ano, foi realizada em São Paulo a primeira edição do evento, que tem formato composto'),
  ('(15 a 20min)', '(15 a 20 minutos)'),
  ('AMAN - Academia Militar Agulhas Negras', 'AMAN - Academia Militar das Agulhas Negras'),
  ('várias seções de bate-papo', 'várias sessões de bate-papo'),
  ('sustentabilidade antre outros', 'sustentabilidade, entre outros'),
  ('que não conhecem uns aos outros através', 'que não se conhecem, através'),
  ('numa cafeteria onde', 'numa cafeteria, onde'),
  ('que é mais uma de aproximar', 'que é mais uma forma de aproximar')],
 ('o-que-fazemos', 'es'): [('Academia Militar de Agulhas Negras', 'Academia Militar das Agulhas Negras')],
 ('o-que-fazemos', 'fr'): [('Académie militaire d’Agulhas Negras', 'Académie militaire des Agulhas Negras'), ('une sorte d’happy hour', 'une sorte de happy hour')],
 ('quem-somos', 'pt'): [('Bangladeche', 'Bangladesh'), ('suiça', 'Suíça'), ('Alaska', 'Alasca')],
 ('onde-estamos', 'pt'): [
  ('em dezenas de países e algumas regiões de todos os continentes', 'em dezenas de países, em algumas regiões de todos os continentes'),
  ('na missão de divulgar a vida outdoor e as pessoas a se aventurarem com mais segurança', 'na missão de divulgar a vida outdoor e de ajudar as pessoas a se aventurarem com mais segurança'),
  ('Bangladeche', 'Bangladesh', 2), ('suiça', 'Suíça'), ('Alaska', 'Alasca', 2), ('Chile , Colômbia', 'Chile, Colômbia'), ('Audrá ,Tiago', 'Audrá, Tiago')],
 ('newsletter', 'pt'): [('a me enviarem emails', 'a me enviarem e-mails'), ('Seu email foi cadastrado', 'Seu e-mail foi cadastrado')],
}
