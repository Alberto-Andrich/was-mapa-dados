// Textos públicos nas 4 línguas do site. O certificado existe em pt, en e es; quem lê em francês recebe o e-mail na língua do certificado.
export const LINGUAS = ['pt', 'en', 'es', 'fr'];
export const T = {
  pt: { html: 'pt-BR', titulo: 'Certificado de Gratidão', sub: 'World Adventure Society · 10 anos', intro: 'A WAS chegou aos 10 anos porque muita gente deu tempo, talento, ajuda e confiança. Se você é uma dessas pessoas, o seu certificado está guardado aqui.',
    nome: 'Seu nome', nomeAjuda: 'Nome e sobrenome, como você costuma usar.', email: 'Seu e-mail', emailAjuda: 'É para lá que vai o link do seu certificado.', news: 'Quero receber também as newsletters da WAS (opcional).', botao: 'Receber meu certificado',
    ok: 'Pedido recebido', okTexto: 'Se o seu nome estiver na nossa lista, o link chega ao seu e-mail em alguns minutos. Olhe também a caixa de spam. Se não chegar hoje, não precisa pedir de novo: vamos conferir o seu pedido um a um.', outro: 'Fazer outro pedido',
    dados: 'Usamos o seu nome e o seu e-mail só para entregar e corrigir o certificado. Para apagar os seus dados, escreva para', erroNome: 'Escreva nome e sobrenome.', erroEmail: 'Confira o e-mail: parece faltar alguma coisa.', falha: 'Não deu certo agora. Tente de novo em alguns minutos.', enviando: 'Enviando…',
    seu: 'O seu certificado', gratos: 'Obrigado por ter caminhado conosco.', baixar: 'Baixar o certificado em PDF', confere: 'Seu nome está como você gosta?', muda: 'Pedir correção do nome', novo: 'Como o nome deve aparecer', manda: 'Enviar pedido', recebido: 'Pedido de correção recebido. Quando a nova versão estiver pronta, ela aparece neste mesmo link, e avisamos por e-mail.', guarda: 'Guarde este link: ele é só seu e continua valendo.', prepara: 'O arquivo está sendo preparado. Volte a este link em breve.', naoHa: 'Este link não existe', naoHaTexto: 'Confira se o endereço veio inteiro ou peça o seu certificado pela página inicial.', inicio: 'Ir para a página inicial', site: 'Conhecer o portal da WAS' },
  en: { html: 'en', titulo: 'Certificate of Gratitude', sub: 'World Adventure Society · 10 years', intro: 'WAS has reached its 10th year because many people gave their time, talent, help and trust. If you are one of them, your certificate is waiting here.',
    nome: 'Your name', nomeAjuda: 'First and last name, the way you usually write it.', email: 'Your email', emailAjuda: 'We will send the link to your certificate there.', news: 'I would also like to receive WAS newsletters (optional).', botao: 'Get my certificate',
    ok: 'Request received', okTexto: 'If your name is on our list, the link will reach your inbox in a few minutes. Please check your spam folder too. If it does not arrive today, there is no need to ask again: we will check your request personally.', outro: 'Make another request',
    dados: 'We use your name and email only to deliver and correct the certificate. To have your data deleted, write to', erroNome: 'Please write your first and last name.', erroEmail: 'Please check the email: something seems to be missing.', falha: 'It did not work this time. Please try again in a few minutes.', enviando: 'Sending…',
    seu: 'Your certificate', gratos: 'Thank you for walking with us.', baixar: 'Download the certificate (PDF)', confere: 'Is your name just the way you like it?', muda: 'Ask for a name correction', novo: 'How the name should appear', manda: 'Send request', recebido: 'Correction request received. When the new version is ready, it will appear at this same link, and we will let you know by email.', guarda: 'Keep this link: it is yours alone and will keep working.', prepara: 'The file is being prepared. Please come back to this link soon.', naoHa: 'This link does not exist', naoHaTexto: 'Check that the address is complete, or ask for your certificate on the home page.', inicio: 'Go to the home page', site: 'Visit the WAS portal' },
  es: { html: 'es', titulo: 'Certificado de Gratitud', sub: 'World Adventure Society · 10 años', intro: 'La WAS llegó a sus 10 años porque mucha gente dio su tiempo, su talento, su ayuda y su confianza. Si eres una de esas personas, tu certificado está guardado aquí.',
    nome: 'Tu nombre', nomeAjuda: 'Nombre y apellido, como sueles usarlos.', email: 'Tu correo electrónico', emailAjuda: 'Allí enviaremos el enlace de tu certificado.', news: 'También quiero recibir los boletines de la WAS (opcional).', botao: 'Recibir mi certificado',
    ok: 'Pedido recibido', okTexto: 'Si tu nombre está en nuestra lista, el enlace llegará a tu correo en unos minutos. Revisa también la carpeta de spam. Si no llega hoy, no hace falta pedirlo de nuevo: revisaremos tu pedido personalmente.', outro: 'Hacer otro pedido',
    dados: 'Usamos tu nombre y tu correo solo para entregar y corregir el certificado. Para borrar tus datos, escribe a', erroNome: 'Escribe nombre y apellido.', erroEmail: 'Revisa el correo: parece que falta algo.', falha: 'No funcionó en este momento. Inténtalo de nuevo en unos minutos.', enviando: 'Enviando…',
    seu: 'Tu certificado', gratos: 'Gracias por haber caminado con nosotros.', baixar: 'Descargar el certificado en PDF', confere: '¿Tu nombre está como te gusta?', muda: 'Pedir corrección del nombre', novo: 'Cómo debe aparecer el nombre', manda: 'Enviar pedido', recebido: 'Pedido de corrección recibido. Cuando la nueva versión esté lista, aparecerá en este mismo enlace y te avisaremos por correo.', guarda: 'Guarda este enlace: es solo tuyo y seguirá funcionando.', prepara: 'El archivo se está preparando. Vuelve pronto a este enlace.', naoHa: 'Este enlace no existe', naoHaTexto: 'Comprueba que la dirección esté completa o pide tu certificado en la página inicial.', inicio: 'Ir a la página inicial', site: 'Conocer el portal de la WAS' },
  fr: { html: 'fr', titulo: 'Certificat de gratitude', sub: 'World Adventure Society · 10 ans', intro: 'La WAS fête ses 10 ans grâce à toutes les personnes qui lui ont donné du temps, du talent, de l’aide et leur confiance. Si vous êtes l’une d’elles, votre certificat vous attend ici.',
    nome: 'Votre nom', nomeAjuda: 'Prénom et nom, comme vous les écrivez d’habitude.', email: 'Votre e-mail', emailAjuda: 'Nous y enverrons le lien de votre certificat.', news: 'Je souhaite aussi recevoir les newsletters de la WAS (facultatif).', botao: 'Recevoir mon certificat',
    ok: 'Demande reçue', okTexto: 'Si votre nom figure sur notre liste, le lien arrivera dans votre boîte en quelques minutes. Pensez à regarder les indésirables. S’il n’arrive pas aujourd’hui, inutile de refaire la demande : nous la vérifierons personnellement.', outro: 'Faire une autre demande',
    dados: 'Nous utilisons votre nom et votre e-mail uniquement pour remettre et corriger le certificat. Pour supprimer vos données, écrivez à', erroNome: 'Écrivez votre prénom et votre nom.', erroEmail: 'Vérifiez l’e-mail : il semble incomplet.', falha: 'Cela n’a pas fonctionné. Réessayez dans quelques minutes.', enviando: 'Envoi…',
    seu: 'Votre certificat', gratos: 'Merci d’avoir fait la route avec nous.', baixar: 'Télécharger le certificat (PDF)', confere: 'Votre nom est-il écrit comme vous le souhaitez ?', muda: 'Demander une correction du nom', novo: 'Comment le nom doit apparaître', manda: 'Envoyer la demande', recebido: 'Demande de correction reçue. La nouvelle version apparaîtra sur ce même lien, et nous vous préviendrons par e-mail.', guarda: 'Gardez ce lien : il est à vous seul et restera valable.', prepara: 'Le fichier est en préparation. Revenez bientôt sur ce lien.', naoHa: 'Ce lien n’existe pas', naoHaTexto: 'Vérifiez que l’adresse est complète ou demandez votre certificat sur la page d’accueil.', inicio: 'Aller à la page d’accueil', site: 'Découvrir le portail de la WAS' }
};
// E-mails. [nome] = como o Alberto chama a pessoa; [link] = endereço único
export const CARTAS = {
  link: {
    pt: ['O seu certificado de 10 anos da WAS', 'Salve, [nome]!', 'O seu Certificado de Gratidão pelos 10 anos da World Adventure Society está pronto. No link abaixo você confere o nome, baixa o PDF e, se quiser, pede uma correção.', 'Ver meu certificado', 'O link é só seu. Guarde este e-mail para baixar de novo quando quiser.', 'Você recebeu este e-mail porque pediu o seu certificado ou porque a WAS quis lhe agradecer. Se não era para você, desculpe: pode ignorar.'],
    en: ['Your WAS 10-year certificate', 'Hello, [nome]!', 'Your Certificate of Gratitude for the 10 years of the World Adventure Society is ready. At the link below you can check your name, download the PDF and, if you like, ask for a correction.', 'See my certificate', 'The link is yours alone. Keep this email so you can download it again whenever you like.', 'You received this email because you asked for your certificate or because WAS wanted to thank you. If it was not meant for you, we are sorry: please ignore it.'],
    es: ['Tu certificado de los 10 años de la WAS', '¡Hola, [nome]!', 'Tu Certificado de Gratitud por los 10 años de la World Adventure Society está listo. En el enlace de abajo puedes revisar tu nombre, descargar el PDF y, si quieres, pedir una corrección.', 'Ver mi certificado', 'El enlace es solo tuyo. Guarda este correo para descargarlo de nuevo cuando quieras.', 'Recibiste este correo porque pediste tu certificado o porque la WAS quiso darte las gracias. Si no era para ti, disculpa: puedes ignorarlo.'] },
  corrigido: {
    pt: ['O seu certificado da WAS foi corrigido', 'Salve, [nome]!', 'A versão corrigida do seu certificado já está no mesmo link. Confira se o nome ficou como você gosta.', 'Ver a versão corrigida', 'A versão nova substitui a anterior.', 'Você recebeu este e-mail porque pediu uma correção no seu certificado.'],
    en: ['Your WAS certificate has been corrected', 'Hello, [nome]!', 'The corrected version of your certificate is now at the same link. Please check that your name is just the way you like it.', 'See the corrected version', 'The new version replaces the previous one.', 'You received this email because you asked for a correction to your certificate.'],
    es: ['Tu certificado de la WAS fue corregido', '¡Hola, [nome]!', 'La versión corregida de tu certificado ya está en el mismo enlace. Revisa si el nombre quedó como te gusta.', 'Ver la versión corregida', 'La nueva versión sustituye a la anterior.', 'Recibiste este correo porque pediste una corrección en tu certificado.'] }
};
// WhatsApp. [portal] troca sozinho depois da abertura (31/12/2026, 23h59 UTC)
export const PORTAL = {
  pt: ['E tenho uma novidade: o novo portal da WAS entra no ar no dia 31 de dezembro, às 20h59 (horário de Brasília), e eu gostaria muito de ter você com a gente nesse momento:', 'E tenho uma novidade: o novo portal da WAS já está no ar! Venha conhecer:'],
  en: ['I also have some news: the new WAS portal goes live on December 31 at 8:59 pm Brasília time (23:59 UTC), and I would love to have you with us at that moment:', 'I also have some news: the new WAS portal is now live! Come and see it:'],
  es: ['Y tengo una novedad: el nuevo portal de la WAS estará en línea el 31 de diciembre a las 20:59 (hora de Brasilia), y me gustaría mucho que nos acompañaras en ese momento:', 'Y tengo una novedad: ¡el nuevo portal de la WAS ya está en línea! Ven a conocerlo:']
};
export const ZAP = {
  pt: `Salve, [nome]! Tudo bem?

A World Adventure Society está fechando sua primeira década, e eu não queria deixar este momento passar sem lhe agradecer. A WAS existe porque você e tantos outros acreditaram nela, deram seu tempo, seu nome e sua amizade.

Por isso preparamos um certificado de gratidão em seu nome. Ele está guardado aqui, e você pode baixar quando quiser:
[link]

Veja se o seu nome está do jeito que você gosta. Se quiser mudar alguma coisa, é só pedir nessa mesma página.

[portal]
https://www.worldadventuresociety.org

Espero continuar contando com você nesta próxima década.

Um Ano Novo de paz, saúde e boas aventuras para você e sua família! 🎆`,
  en: `Hi, [nome]! How are you?

The World Adventure Society is closing its first decade, and I didn't want this moment to pass without thanking you. WAS exists because you and so many others believed in it and gave it your time, your name and your friendship.

That is why we have prepared a certificate of gratitude in your name. It is waiting for you here, and you can download it whenever you like:
[link]

Please check that your name is just the way you like it. If you would like to change anything, just ask on that same page.

[portal]
https://www.worldadventuresociety.org

I hope to keep counting on you in this next decade.

Wishing you and your family a New Year of peace, health and great adventures! 🎆`,
  es: `¡Hola, [nome]! ¿Cómo estás?

La World Adventure Society está cerrando su primera década, y no quería dejar pasar este momento sin darte las gracias. La WAS existe porque tú y tantos otros creyeron en ella y le dieron su tiempo, su nombre y su amistad.

Por eso preparamos un certificado de gratitud a tu nombre. Está guardado aquí, y puedes descargarlo cuando quieras:
[link]

Revisa si tu nombre está como a ti te gusta. Si quieres cambiar algo, pídelo en esa misma página.

[portal]
https://www.worldadventuresociety.org

Espero seguir contando contigo en esta próxima década.

¡Un Año Nuevo de paz, salud y buenas aventuras para ti y tu familia! 🎆`,
  geral: `Salve! Tudo bem?

A World Adventure Society está fechando sua primeira década, e preparamos um certificado de gratidão para cada pessoa que ajudou a construir essa história.

Se você participou de alguma expedição, evento, live, campanha ou projeto da WAS, busque o seu aqui:
[link]

É só escrever o seu nome e o seu e-mail, e o link do certificado chega para você.

[portal]
https://www.worldadventuresociety.org

Um Ano Novo de paz, saúde e boas aventuras! 🎆`,
  'c-pt': `Salve, [nome]! Tudo bem?

É uma alegria ter você no [conselho] da World Adventure Society.

O seu certificado está pronto. Você pode ver e baixar aqui quando quiser:
[link]

Veja se o seu nome está do jeito que você gosta. Se quiser mudar alguma coisa, é só pedir nessa mesma página.

[portal]
https://www.worldadventuresociety.org

Obrigado por colocar a sua experiência a serviço da WAS.`,
  'c-en': `Hi, [nome]! How are you?

It is a joy to have you on the [conselho] of the World Adventure Society.

Your certificate is ready. You can see it and download it here whenever you like:
[link]

Please check that your name is just the way you like it. If you would like to change anything, just ask on that same page.

[portal]
https://www.worldadventuresociety.org

Thank you for putting your experience at the service of WAS.`,
  'c-es': `¡Hola, [nome]! ¿Cómo estás?

Es una alegría tenerte en el [conselho] de la World Adventure Society.

Tu certificado está listo. Puedes verlo y descargarlo aquí cuando quieras:
[link]

Revisa si tu nombre está como a ti te gusta. Si quieres cambiar algo, pídelo en esa misma página.

[portal]
https://www.worldadventuresociety.org

Gracias por poner tu experiencia al servicio de la WAS.`
};
// Conselhos: página da pessoa e e-mail. [conselho] = nome do conselho na língua da pessoa
export const TC = {"pt": {"cert": "Certificado", "gratos": "Obrigado por fazer parte deste conselho.", "assinado": "Baixar o certificado assinado (PDF)", "original": "Baixar a versão sem assinatura digital", "confere": "A versão assinada leva a assinatura digital do gov.br. Para conferir, envie o arquivo em"}, "en": {"cert": "Certificate", "gratos": "Thank you for being part of this council.", "assinado": "Download the signed certificate (PDF)", "original": "Download the version without the digital signature", "confere": "The signed version carries a gov.br digital signature, from the Brazilian government. To verify it, upload the file at"}, "es": {"cert": "Certificado", "gratos": "Gracias por formar parte de este consejo.", "assinado": "Descargar el certificado firmado (PDF)", "original": "Descargar la versión sin firma digital", "confere": "La versión firmada lleva la firma digital de gov.br, del gobierno de Brasil. Para verificarla, sube el archivo en"}, "fr": {"cert": "Certificat", "gratos": "Merci de faire partie de ce conseil.", "assinado": "Télécharger le certificat signé (PDF)", "original": "Télécharger la version sans signature numérique", "confere": "La version signée porte la signature numérique gov.br, du gouvernement brésilien. Pour la vérifier, déposez le fichier sur"}};
export const CARTA_CONSELHO = {"pt": ["O seu certificado do [conselho] da WAS", "Salve, [nome]!", "O seu certificado do [conselho] da World Adventure Society está pronto. No link abaixo você confere o nome, baixa o PDF e, se quiser, pede uma correção.", "Ver meu certificado", "O link é só seu. Guarde este e-mail para baixar de novo quando quiser.", "Você recebeu este e-mail porque faz parte de um conselho da WAS. Se não era para você, desculpe: pode ignorar."], "en": ["Your WAS [conselho] certificate", "Hello, [nome]!", "Your [conselho] certificate from the World Adventure Society is ready. At the link below you can check your name, download the PDF and, if you like, ask for a correction.", "See my certificate", "The link is yours alone. Keep this email so you can download it again whenever you like.", "You received this email because you are a member of a WAS council. If it was not meant for you, we are sorry: please ignore it."], "es": ["Tu certificado del [conselho] de la WAS", "¡Hola, [nome]!", "Tu certificado del [conselho] de la World Adventure Society está listo. En el enlace de abajo puedes revisar tu nombre, descargar el PDF y, si quieres, pedir una corrección.", "Ver mi certificado", "El enlace es solo tuyo. Guarda este correo para descargarlo de nuevo cuando quieras.", "Recibiste este correo porque formas parte de un consejo de la WAS. Si no era para ti, disculpa: puedes ignorarlo."]};
