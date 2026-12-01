"use strict";
/* Botão "Apoie no Apoia.se" (rodapé). Enquanto apoiaSeUrl estiver vazio, o botão NÃO aparece.
   Cole o endereço da sua página, por exemplo: "https://apoia.se/radarcampinas" */
window.APOIO = {
  apoiaSeUrl: "https://apoia.se/radarcampinassp",
};

/* Medição de visitas (GoatCounter: sem cookies, feito para não identificar quem visita) e e-mail de contato.
   Enquanto estiverem vazios, nada disso aparece nem é carregado.
   goatcounter: só o código da sua conta, ex.: "radarcampinas" (endereço radarcampinas.goatcounter.com)
   contatoEmail: e-mail do projeto, ex.: "contato@exemplo.com" */
window.SITE = {
  goatcounter: "radarcampinas",
  contatoEmail: "campinasradar@gmail.com",
};

/* Google AdSense. Enquanto "cliente" estiver vazio, nada de anúncio é carregado e a página de privacidade continua dizendo que não há anúncios.
   cliente: o código da sua conta, ex.: "ca-pub-1234567890123456" (AdSense > Conta > Informações da conta).
   espacos: o número ("data-ad-slot") de cada bloco de anúncio criado no AdSense depois da aprovação. Vazio = o espaço não aparece.
   Depois de mudar aqui, rode scripts/gerar_paginas.py (ou espere a atualização noturna): ele atualiza o index.html, as páginas e o ads.txt. */
window.ANUNCIOS = {
  cliente: "ca-pub-7085717883908509",
  espacos: {
    inicio: "",     // página inicial, entre os números e "Dinheiro público"
    vereador: "",   // página do vereador, depois dos números
    paginas: "",    // fim das páginas estáticas (as que o Google indexa)
  },
};
