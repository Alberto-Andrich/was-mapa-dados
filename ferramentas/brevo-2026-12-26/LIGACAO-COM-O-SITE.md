# Ligar o formulário do site à Brevo (plano, nada programado)

Escrito em 26/12/2026.

## Hoje
- O "Avise-me" (`v1/teaser/teaser-3.1.19.js`) manda para o formulário "Cadastrar Mailing" do Webflow, com reCAPTCHA. Campos: nome, e-mail, autorização, texto aceito, língua, origem e, se houver, telefone e aceite do WhatsApp.
- A página `/contact/cadastrar-mailing` é a casa desse formulário no Webflow. Não conferi as configurações dela no painel.
- O Worker `was-mapa-dados` já atende o domínio oficial. Caminhos `/v1/` não passam pelo porteiro.

## Como ficaria

1. A pessoa preenche nome, e-mail e a caixa de aceite, que começa desmarcada.
2. A página manda para uma rota nova do Worker, por exemplo `POST /v1/newsletter`.
3. O Worker confere se é gente, valida os campos e escolhe o modelo da língua.
4. O Worker chama a Brevo no caminho de **confirmação dupla**: `POST /v3/contacts/doubleOptinConfirmation`.
5. A Brevo manda o e-mail "Confirme sua inscrição".
6. A pessoa clica, entra na lista e cai na página de obrigado, na língua dela.

A Brevo exige nessa chamada: `email`, `includeListIds`, `redirectionUrl` e `templateId`. Os campos extras precisam existir antes na conta. O modelo tem de ser do tipo confirmação dupla. [Fonte](https://developers.brevo.com/reference/create-doi-contact)

No Webflow ficam só o formulário e um script pequeno, servido pela Cloudflare. Nada do formulário pronto da Brevo.

## Segredos
- **Só o Alberto** cria a chave: Brevo, **Settings > SMTP & API > API Keys & MCP > Generate API key**.
- Escolher **Restricted**, com acesso de escrita só a contatos. No teste, ver se a confirmação dupla pede mais alguma permissão.
- A chave aparece uma vez só. Ele cola direto na Cloudflare: **Workers & Pages > was-mapa-dados > Settings > Variables and Secrets > Add > Secret**, nome `BREVO_API_KEY`. Nunca no chat nem no repositório.
- Chave sem uso por 90 dias é desativada, mesmo sem prazo. O plano precisa de um aviso quando a chamada falhar.
- Fontes: [chave da Brevo](https://help.brevo.com/hc/en-us/articles/209467485-Create-and-manage-your-API-keys), [segredos na Cloudflare](https://developers.cloudflare.com/workers/configuration/secrets/)

## Contra robôs
- **Turnstile**, da Cloudflare: grátis, até 20 widgets e 10 endereços por widget. O Worker precisa validar o código no servidor; só o quadrinho na página não protege. [Planos](https://developers.cloudflare.com/turnstile/plans/), [validação](https://developers.cloudflare.com/use-cases/solutions/protect-sensitive-forms-fraud-abuse/)
- Em 21/12 o Alberto decidiu manter o reCAPTCHA dos formulários. Trocar **neste** formulário depende do sim dele.
- Limite de pedidos por visitante no Worker, campo-isca invisível e tamanho máximo dos campos. O limite da Cloudflare é aproximado. [Fonte](https://developers.cloudflare.com/workers/runtime-apis/bindings/rate-limit/)
- Responder sempre a mesma frase, exista ou não o e-mail na lista, para ninguém descobrir quem é inscrito.
- Não gravar e-mails nos registros do Worker.

## 4 línguas
- 4 modelos de confirmação e 4 páginas de obrigado (pt, en, es, fr). O campo LINGUA vem da página.
- O e-mail de confirmação repete o texto aceito. A Brevo recomenda isso como prova. [Fonte](https://help.brevo.com/hc/en-us/articles/360019540880-Create-a-custom-double-opt-in-DOI-email-template-for-a-sign-up-form-created-in-Brevo)
- Página de saída nas 4 línguas; a padrão pode não estar na língua da pessoa. [Fonte](https://help.brevo.com/hc/en-us/articles/209553645-Insert-a-custom-unsubscribe-link-in-your-emails)
- Os textos dos campos em en, es e fr estão prontos em `ferramentas/conteudo-antigo-2026-12-26/institucional/paginas/formulario-newsletter.json`, ainda sem teste.

## Pontos fracos a resolver
- **300 por dia:** as confirmações são e-mails enviados. Pelo que li, devem disputar o mesmo limite com a newsletter; confirmar no teste. No lançamento, não disparar 300 newsletters no mesmo dia de muitas inscrições.
- **Se a Brevo falhar:** mostrar erro claro e pedir para tentar de novo. Não dizer "pronto".
- **Prova:** guardar na Brevo data, origem, língua e versão do texto aceito.
- **Bloqueio por IP na Brevo:** a Brevo recomenda, mas pode barrar o Worker, cujo endereço de saída pode mudar. Avaliar antes de ligar.

## Ordem
1. Conta validada e domínio autenticado.
2. Resposta à pergunta 79 e texto novo do aceite, nas 4 línguas.
3. Política de privacidade citando a Brevo.
4. Lista, campos, 4 modelos e 4 páginas de obrigado.
5. Alberto cola a chave. Programar e testar fora do ar, nos dois temas.
6. Trocar primeiro a página da newsletter. O "Avise-me" fica como está até o dia 31.

**Recomendação:** não mexer no formulário antes do lançamento. Até lá, exportar do Webflow e importar na Brevo resolve.
