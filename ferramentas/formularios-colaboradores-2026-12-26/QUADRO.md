# Formulários de colaboradores: o que existe hoje (26/12/2026)

Base: `paginas-antes.json` e `formularios-antes.json`. As páginas no ar não foram abertas.
Decisão do Alberto (26/12, 13h13): nenhum fecha; revisar todos para voltar a usar.

| Página em /contact/members-area/ | O que é hoje | Principais erros | Recomendação |
|---|---|---|---|
| submit-photo-gallery | O formulário original: 8 fotos, 8 campos de texto e autorização | "galeira"; três títulos pedidos; "Informações" e "Observações" repetidas; pede para informar os fotógrafos longe da pergunta | **Manter** e simplificar (b) |
| submit-content | Só "Página em construção", com mensagem de sucesso e formulário sem campos | Não serve para nada hoje; "Enviar mais arquivos..." sem haver envio | **Manter** o endereço e fazer de novo (c) |
| upload-files | Cópia da galeria, com título "enviar arquivoS" | Só fala de fotos; diz "mais que 20 arquivos" e tem 8 botões; nomes internos quebrados ("Descri O Da Galeria") | **Juntar** com submit-content (c) |
| register-contributor | Cadastro próprio: nome, e-mail, celular, 3 mensageiros, biografia de 5 a 10 parágrafos, 9 redes, 6 vídeos, 9 fotos | 34 campos, demais para o celular; "deverá de 4MB"; "alguns tem"; pede muito antes de qualquer conversa | **Manter** com 7 campos (a) |
| register-live | Cópia da galeria | Pede título da galeria e fotos, nada sobre a live; a mensagem diz "Sua live foi cadastrada" sem nada marcado | **Manter**, refeito (d). Proposta: janeiro |
| register-operating-partner | Cópia da galeria, título "cadastro de parceiro institucional / operacional" | Não pergunta o nome da organização nem a proposta | **Manter**, refeito (e). Proposta: janeiro |
| register-member | Cópia da galeria, rascunho | Tudo trocado | **Janeiro** (associação suspensa). O porteiro já desvia |
| register-benefit-company | Cópia da galeria, rascunho | Tudo trocado; aviso de envio aparece duas vezes | **Janeiro** (benefícios suspensos). O porteiro já desvia |

Fora do pedido, mas achado: **Cadastrar Mailing** (página `64deae254b5dc28b318041c1`), antigo cadastro de e-mails com celular. Já existe a newsletter; sugiro desviar para ela. Não mexi nem li o texto.

## Erros que se repetem
1. **Seis páginas são o mesmo formulário de galeria** (upload-files, operating-partner, live, benefit-company, member e a original). Cinco têm os campos errados para o assunto. Todas se chamam "Envio de Galeria de Fotos", então os avisos por e-mail chegam iguais.
2. **As três opções do começo estão em dois grupos.** Os campos registrados são dois ("Tipo de Envio de..." e "Tipo de Envio Envio de..."), então dá para marcar duas respostas que se contradizem.
3. **Tradução:** para en, es e fr, a consulta das duas páginas principais (galeria e colaborador) voltou vazia. O provável é que apareçam em português. As outras não foram consultadas nas outras línguas.
4. **Tamanho do arquivo:** o texto diz 4 MB; o Webflow aceita 10 MB por arquivo. O pedido de 2400 a 3000 pixels só aparece em parte das páginas.
5. **Autorização genérica:** cita "seus parceiros" (menos no cadastro de colaborador), promoção para associados, programa de benefícios e "outros programas". A lei pede finalidade certa e anula autorização genérica (LGPD, art. 8º, § 4º). Também contraria a decisão 79, de hoje, que tirou os parceiros da newsletter.
6. **Falta em todas:** consentimento das pessoas fotografadas, autorização dos pais para menores, forma do crédito, quais dados ficam guardados, por quanto tempo, e que o Webflow e o Google participam. Só o cadastro de colaborador diz como cancelar, com prazo "de sua conveniência".
7. **Licença:** autoriza também "outros a serem enviados posteriormente", sem limite.
8. **reCAPTCHA:** não aparece nos dados copiados destas páginas, mas a cópia pode não listar esse elemento. Com a validação ligada, formulário sem ele não envia ([Webflow](https://webflow.com/blog/add-recaptcha-webflow-forms)). **É a primeira coisa a conferir.**
9. **Mensagens:** "Favor aguardar contato" não diz como nem por onde; o erro manda "verificar os campos" sem saída.
10. **Nome da pasta:** "members-area" sugere área fechada, mas as páginas abrem sem senha. Não trocar o endereço antes do dia 31.
