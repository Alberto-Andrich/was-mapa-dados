# Ordem de aplicação (conversa principal)

IDs de página e textos: `textos.json`. Não abrir muitas páginas: uma por formulário, mais uma amostra por língua.

## Antes de mexer
1. Respostas do Alberto (abaixo).
2. Cópia de segurança do site no Webflow e leitura completa dos elementos das 3 páginas (`data_element_tool`), salva aqui com data. Os `*-antes.json` ficam.
3. **Conferir se há reCAPTCHA** em cada uma das 3 páginas. O criador de elementos não tem um tipo "reCAPTCHA": se faltar, copiar da página Enviar Mensagem ou pedir ao Alberto que ponha no Designer, com passo a passo.
4. Ver se os envios antigos têm algo não lido (`data_forms_read_tool`). Não copiar dados pessoais para o repositório, que é público.

## Fazer, uma página por vez: a, depois c, depois b
5. **(a) register-contributor:** tirar os campos que sobram, ajustar textos, criar a lista "Como quer colaborar".
6. **(c) submit-content:** montar os campos dentro do formulário vazio (`data_element_builder`: FormTextInput, FormTextarea, FormSelect, FormCheckboxInput, FormBlockLabel, FormButton), com as mesmas classes de (a).
7. **(b) submit-photo-gallery:** manter os 8 botões de foto que já existem, trocar as três opções do começo pelo campo "Outras pessoas fotografaram?", tirar subtítulo, título reduzido e observações.
8. Em cada botão de foto, limitar a **.jpg, .jpeg, .png, .heic**. Se `data_element_settings_tool` não alcançar isso, é no Designer: escolher o botão > configurações > "Allow only specific file types" > Custom.
9. Dar nome próprio a cada formulário ("WAS Colaborar", "WAS Galeria", "WAS Conteúdo") e aos campos (`nome_interno`), iguais nas 4 línguas.
10. Ligar cada rótulo ao seu campo; ajuda visível; caixas desmarcadas e obrigatórias; "Enviar mensagem" com link para /contact/send-a-message.
11. Traduções en, es e fr: rótulos, ajudas, opções, botão, sucesso, erro e erros de foto. Conferir se as opções da lista e os erros aceitam tradução pela ferramenta; se não, Designer.
12. Título e descrição do Google por língua (`data_pages_write_tool`, com `localeId`) e ícones indicados em `textos.json`.
13. Porteiro (só a conversa principal): desvio 302, nas 4 línguas, de `upload-files` para `submit-content`; e, até janeiro, de `register-live` para `register-contributor` e de `register-operating-partner` para `/contact/send-a-message`. O desvio de associação e benefício continua.
14. Pôr um link para (a) em Enviar mensagem ou no menu Contato, e de (a) para (b) e (c). Sem isso ninguém acha os formulários.

## Testar antes de abrir
15. Publicar e fazer **um envio real de cada um no domínio oficial**, com dados de teste. O reCAPTCHA recusa workers.dev.
16. Em (b): foto normal, foto HEIC de iPhone, foto acima de 10 MB (deve recusar com a mensagem certa) e PDF (deve recusar).
17. Conferir se o aviso chegou por e-mail e se o link da foto **não** abre sem login.
18. Celular e computador, tema claro e escuro, incluindo sucesso, erro e as caixas; uma amostra em cada língua.
19. Apagar os envios de teste, com o sim do Alberto, porque não tem volta.

**Se algo falhar no dia 30:** deixar só (a) aberto e desviar (b) e (c) para ele.

## Só o Alberto decide (sim ou não)
1. A colaboração é voluntária, sem pagamento, e o texto pode dizer isso?
2. O crédito "Nome / WAS" vale para todo colaborador, mesmo quem não é da equipe?
3. Posso prometer retirada em até 15 dias e os prazos de guarda da `PROPOSTA.md`?
4. Live e parceiro ficam para janeiro, com os outros três abrindo no dia 31?
5. O jurídico da WAS lê a autorização antes de abrirmos? (Recomendo sim. Sem a leitura até o dia 30, abrir só o "Quero colaborar".)

## Para janeiro
Live, parceiro, associado, empresa de benefícios, página de política de privacidade, estudo do R2, lembrança mensal para apagar o que venceu, e como "Quero colaborar" conversa com a candidatura a Explorador WAS.
